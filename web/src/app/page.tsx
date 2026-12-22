import { redirect } from "next/navigation";

export default async function Page() {
  // Glyph Animals is the LUCARIO front page (static file at public/glyph/index.html).
  // The classic chat UI remains at /app.
  redirect("/glyph/index.html");
}
