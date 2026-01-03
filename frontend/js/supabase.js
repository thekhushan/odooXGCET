import { createClient } from "https://cdn.jsdelivr.net/npm/@supabase/supabase-js/+esm";
export const supabase = createClient(
  "https://bnojpqhmqevaatqgeirn.supabase.co",
  "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImJub2pwcWhtcWV2YWF0cWdlaXJuIiwicm9sZSI6ImFub24iLCJpYXQiOjE3Njc0MDkwODAsImV4cCI6MjA4Mjk4NTA4MH0.1Q0iEDK6ghTSlO6axvPSFSIkWHHcVaPcIQZ_nMnpbzY"
);