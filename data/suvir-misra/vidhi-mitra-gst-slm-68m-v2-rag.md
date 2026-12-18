# Suvir-Misra/Vidhi-Mitra-GST-SLM-68M-v2-RAG

## Resumen

Vidhi-Mitra GST SLM v2 es un modelo de lenguaje pequeno (SLM) de 67,9 millones de parametros, desarrollado por Suvir-Misra, especializado en derecho fiscal indirecto indio (GST: CGST, IGST y aduanas). Se construye sobre una arquitectura Llama de 16 capas y amplia el modelo v1.2 de 48,5 millones de parametros y 1.024 tokens de contexto hasta 4.096 tokens mediante Depth Up-Scaling al estilo SOLAR y extension de contexto con YaRN.

El modelo se distribuye junto a una base de datos FTS5 de 9.773 fragmentos estatutarios y de preguntas y respuestas (18,23 MB) para recuperacion aumentada (RAG) en dispositivo, con un script de inferencia (`rag_inference.py`). Su entrenamiento combina preentrenamiento continuado, SFT, RLVR con verificador determinista de estatutos (OC-GRPO + CEPO), ORPO y WiSE-FT.

Es relevante porque demuestra que un modelo de menos de 70 millones de parametros puede alcanzar precision de citas del 90,77 % en tareas de adjudicacion fiscal cuando se combina con RAG estructurado y verificacion simbolica, lo que lo hace desplegable en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (16 capas, ampliada desde 10 por Depth Up-Scaling) |
| Parametros totales | 67.912.192 (67,9 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (ampliada desde 1.024 con YaRN, `rope_theta = 200.000,0`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama de 10 capas y 48,5 millones de parametros de la version v1.2. Mediante Depth Up-Scaling al estilo SOLAR se duplican bloques hasta alcanzar 16 capas, con inicializacion residual casi nula en los bloques duplicados, lo que permite una expansion zero-shot sin degradar el modelo base. La extension de contexto de 1.024 a 4.096 tokens se realiza con YaRN (`rope_theta = 200.000,0`) y preentrenamiento continuado sobre 6,42 millones de tokens de pasajes de GSTAT, HC, SC y textos legales sin comentario (bare-act) de 2026.

Durante el preentrenamiento continuado y el SFT se emplea un entrenamiento auxiliar de prediccion multi-token (MTP) de un paso, que se elimina en la exportacion para inferencia. El ajuste final combina RLVR anti-colapso (OC-GRPO con rescate de acantilado fuera de contexto y CEPO) contra un verificador AST determinista de CGST/IGST/aduanas (`statute_verifier.py`), ORPO dirigido contra repeticiones y WiSE-FT. El paquete incluye una base FTS5 (`gst_bare_act.db`) con 9.773 fragmentos indexados.

## Capacidades

- Generacion de texto especializada en derecho fiscal indirecto indio (GST, CGST, IGST, aduanas).
- Adjudicacion y analisis de casos con estructura IRAC (Issue, Rule, Application, Conclusion).
- Citas de secciones estatutarias con precision medida del 90,77 % en el conjunto de evaluacion del autor.
- Recuperacion aumentada (RAG) integrada en dispositivo mediante FTS5 y `rag_inference.py`.
- Razonamiento multi-paso limitado por el contexto de 4.096 tokens.
- Soporte bilingue ingles-hindi.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistencia en consultas fiscales de GST: el modelo responde preguntas sobre secciones aplicables (por ejemplo, notificaciones consolidadas de demanda de GST) usando la base FTS5 incluida, con citas verificables y contexto de 4.096 tokens.
- Clasificacion y redaccion de notificaciones fiscales: genera borradores con estructura IRAC que un profesional revisa antes de emitir, aprovechando el ajuste con verificador de estatutos.
- Despliegue en dispositivo o en entornos sin GPU: con 67,9 millones de parametros cabe en CPU y en GPUs de consumo, lo que permite usarlo en portales de ayuda fiscal sin infraestructura cloud.
- Filtro de primera linea en atencion al contribuyente: clasifica consultas y responde las de baja complejidad en ingles o hindi, derivando las complejas a un asesor humano.
- Generacion de conjuntos de entrenamiento y evaluacion: sirve como modelo de referencia para destilar o comparar sistemas RAG legales mas grandes en tareas de citas y consistencia IRAC.
- Verificacion de cobertura de secciones (K2V): comprueba si una respuesta cubre las secciones estatutarias relevantes, con una puntuacion de cobertura del 33,59 % en la suite del autor.
- Prototipado de asistentes legales bilingues: el soporte de ingles e hindi permite atender consultas en ambos idiomas con el mismo modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la suite de adjudicacion, proforma y trampas estatutarias (N = 26), comparando v1.2 (48,5 M, 1k) con v2 (68,2 M, 4k + RAG):

| Metrica | v1.2 (48,5 M, 1k) | v2 (68,2 M, 4k + RAG) | Delta |
|---|---:|---:|---:|
| Recompensa compuesta media | 0,5800 | 0,6194 | +0,0394 |
| Precision de citas | 0,8885 | 0,9077 | +0,0192 |
| Consistencia IRAC | 0,5885 | 0,6865 | +0,0980 |
| Cobertura de secciones K2V | 0,3064 | 0,3359 | +0,0295 |
| Puntuacion de formato | 0,6731 | 0,7308 | +0,0577 |
| Tasa de finalizacion EOS | 0,3077 | 0,3846 | +0,0769 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (67,9 M de parametros, unos 272 MB de pesos) y alrededor de 0,14 GB en int8; el repo completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 4090, A100 y H100 sin aprovechar su capacidad, y es viable en GPUs de consumo basicas y en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna y tambien en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags; no se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Vidhi-Mitra GST SLM v2 | 67,9 M | 4.096 | Derecho fiscal indio + RAG FTS5 | Apache 2.0 | Hugging Face |
| Vidhi-Mitra GST SLM v1.2 | 48,5 M | 1.024 | Derecho fiscal indio | Apache 2.0 | Hugging Face (mismo autor) |
| Modelos SLM generalistas de ~70 M | ~70 M | variable | Proposito general | variable | No disponible como comparativa especifica |

No se dispone de comparativas con modelos de la misma categoria y tarea (SLM legales indios) en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto maximo de 4.096 tokens, insuficiente para documentos legales largos sin fragmentacion previa.
- Cobertura de secciones K2V baja (33,59 %) y tasa de finalizacion EOS del 38,46 %: el modelo puede truncar respuestas o no cerrar correctamente la generacion.
- Riesgo de alucinacion en citas estatutarias fuera del dominio cubierto por la base FTS5; la verificacion con `statute_verifier.py` solo aplica al pipeline de entrenamiento, no a la inferencia del usuario.
- Entrenado y evaluado unicamente en ingles e hindi; no hay datos de rendimiento en otros idiomas.
- La evaluacion se limita a N = 26 casos del autor, sin validacion externa ni benchmarks estandar publicados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no sustituye asesoramiento legal profesional y sus salidas deben revisarse por un experto.
- El modelo no incluye soporte documentado de tool calling ni de agentes, lo que limita su integracion en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Suvir-Misra/Vidhi-Mitra-GST-SLM-68M-v2-RAG
- Modelo base v1.2: https://huggingface.co/Suvir-Misra/Vidhi-Mitra-GST-SLM-48M (referenciado en la model card)
