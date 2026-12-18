# Suvir-Misra/Vidhi-Mitra-GST-SLM-94M-24L-RAG

## Resumen

Vidhi-Mitra-GST-SLM-94M-24L-RAG es un modelo de lenguaje pequeno (SLM) de 93,6 millones de parametros especializado en derecho fiscal indirecto indio (GST) y legislacion estatutaria. Lo desarrolla el autor independiente Suvir-Misra y se distribuye en Hugging Face bajo licencia Apache 2.0. El modelo parte de una arquitectura LLaMA Pro de 24 capas obtenida mediante expansion intercalada de identidad desde una version previa de 16 capas, con extension de contexto a 4.096 tokens mediante YaRN (`rope_theta=200.000`).

Su propuesta diferencial es un pipeline de entrenamiento hibrido que combina destilacion de cadenas de razonamiento legal (CoT) desde un profesor de 12.000 millones de parametros, aprendizaje por refuerzo con verificacion (RLVR) mediante OC-GRPO y CEPO, y auto-juego on-policy con ORPO y WiSE-FT. Ademas, se distribuye junto a un indice SQLite FTS5 de 48.410 fragmentos ("Bare-Act RAG") que cubre las leyes CGST, IGST, Aduanas, la Finance Act 2024-2026 (incluida la Seccion 74A), 34.244 secciones estatutarias indias y 4.394 preguntas y respuestas sobre la Constitucion.

Es relevante porque demuestra que un modelo por debajo de 100 millones de parametros, acoplado a recuperacion documental y entrenado con RL verificable, puede mejorar de forma sustancial en tareas de razonamiento juridico estructurado (IRAC, trampas estatutarias) frente a versiones anteriores mas pequenas, con un coste de inferencia muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA Pro (24 capas, expansion intercalada de identidad desde 16 capas) |
| Parametros totales | 93.610.496 (93,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (extension YaRN, `rope_theta=200.000`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) e hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas y 93,6 millones de parametros construido sobre el esquema LLaMA Pro. La expansion desde la version de 16 capas (68,2 M) se realiza insertando 8 bloques intercalados con inicializacion a cero, entrenados en dos fases: una primera con la base congelada y una segunda de co-adaptacion completa. La ventana de contexto se amplia a 4.096 tokens mediante YaRN con `rope_theta=200.000`.

El entrenamiento combina varias tecnicas: destilacion de trazas de razonamiento legal (CoT) verificadas desde el profesor `Suvir-Misra/Gemma-Vidhi-Nyaya-Tarka-12B-Fused`, aprendizaje por refuerzo con verificacion (RLVR) usando OC-GRPO y CEPO, y auto-juego on-policy con ORPO y WiSE-FT. El modelo se acompana de un indice RAG SQLite FTS5 de 48.410 fragmentos (`legal_rag_v2.db`) que cubre CGST, IGST, Aduanas, la Finance Act 2024-2026 (Seccion 74A), 34.244 secciones estatutarias indias y 4.394 pares de preguntas y respuestas constitucionales. La model card menciona etiquetas think en las trazas de razonamiento destiladas.

## Capacidades

- Generacion de texto en ingles e hindi orientada a consultas legales y fiscales.
- Razonamiento juridico estructurado segun el esquema IRAC (Issue, Rule, Application, Conclusion).
- Resolucion de "trampas estatutarias" (casos disenados para distinguir la seccion o norma aplicable).
- Recuperacion aumentada (RAG) integrada mediante el indice SQLite FTS5 empaquetado.
- Modo de razonamiento con etiquetas think (heredado de la destilacion CoT).
- Generacion de respuestas con formato controlado (puntuacion de formato medida en la evaluacion).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Asistencia en consultas de GST: el modelo responde preguntas sobre secciones aplicables (por ejemplo, notificaciones consolidadas de demanda de GST en el ejercicio 2024-25) apoyandose en el indice RAG de 48.410 fragmentos y la ventana de 4.096 tokens.
- Clasificacion y explicacion de trampas estatutarias: util en formacion de asesores fiscales para distinguir entre CGST, IGST, Aduanas y la Finance Act 2024-2026 (Seccion 74A) en supuestos ambiguos.
- Generacion de borradores con estructura IRAC: produce respuestas con Issue, Rule, Application y Conclusion para revision humana en despachos pequenos.
- Despliegue en entornos con recursos limitados: al tener 93,6 M de parametros, puede ejecutarse en CPU o GPU consumer para prototipos de atencion legal en hindi e ingles.
- Filtrado previo en pipelines de soporte fiscal: actua como primera capa de triaje que cita la seccion relevante antes de derivar a un sistema mayor o a un profesional.
- Investigacion en RL verificable para dominio legal: sirve como banco de pruebas reproducible (Apache 2.0) para estudiar OC-GRPO, CEPO, ORPO y WiSE-FT en modelos pequenos.
- Evaluacion de RAG legal: el indice Bare-Act y el script `rag_inference.py` permiten medir recuperacion y generacion en un corpus estatutario indio concreto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre una suite de 26 casos de GST y trampas estatutarias:

| Metrica | v1.2 (10L, 48,5M) | v2 (16L, 68,2M) | v3 (24L LLaMA Pro, 93,9M) |
|---|---:|---:|---:|
| Composite Avg Reward | 0,5800 | 0,6194 | 0,7142 |
| IRAC Consistency | 0,5885 | 0,6865 | 0,8231 |
| Format Score | 0,6731 | 0,7308 | 0,8558 |
| Repetition Cleanliness | 0,9487 | 0,5321 | 0,8013 |
| EOS Completion Rate | 0,3077 | 0,3846 | 0,5000 |
| Statutory Trap Reward | 0,6733 | 0,4906 | 0,7500 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 93,6 M de parametros en fp32 el peso ocupa aproximadamente 0,37 GB (coherente con el tamano del repo de 0,4 GB).
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es sobrada; tambien es viable en CPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); no se confirma compatibilidad con llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Vidhi-Mitra-GST-SLM-94M-24L-RAG | 93,6 M | 4.096 | SLM legal GST/India + RAG | Apache 2.0 | Hugging Face |
| Vidhi-Mitra-GST-SLM-48M (v1.2) | 48,5 M | no disponible | SLM legal GST/India | no disponible | Hugging Face (mismo autor) |
| Vidhi-Mitra-GST-SLM-68M (v2) | 68,2 M | no disponible | SLM legal GST/India | no disponible | Hugging Face (mismo autor) |
| Gemma-Vidhi-Nyaya-Tarka-12B-Fused | ~12.000 M | no disponible | Profesor legal usado para destilacion | no disponible | Hugging Face (mismo autor) |

No se dispone de comparativas con modelos legales externos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: derecho fiscal indirecto indio y legislacion estatutaria; fuera de ese ambito el rendimiento no esta documentado.
- Solo ingles e hindi; no se garantiza soporte de otros idiomas.
- Riesgo de alucinacion en citas de secciones y normativa, especialmente si la recuperacion RAG no devuelve el fragmento correcto.
- La tasa de finalizacion EOS es del 50% en la suite de evaluacion, lo que indica que la mitad de las generaciones no termina de forma limpia.
- La limpieza de repeticiones baja respecto a v1.2 (0,9487 a 0,8013), aunque mejora frente a v2 (0,5321).
- La evaluacion se basa en una suite propia de 26 casos, sin benchmarks publicos independientes.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no sustituye asesoramiento legal profesional; conviene anadir revision humana en produccion.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Suvir-Misra/Vidhi-Mitra-GST-SLM-94M-24L-RAG
- Profesor de destilacion: https://huggingface.co/Suvir-Misra/Gemma-Vidhi-Nyaya-Tarka-12B-Fused
