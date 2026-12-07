# ponyzwizard/gemma-4-26B-A4B-it-equestria-v5-dpo-GGUF

## Resumen
Este modelo es una compilación GGUF cuantizada y ajustada finamente de `google/gemma-4-26B-A4B-it`, un transformer MoE de 26.000 millones de parámetros totales con 4.000 millones activos, 128 expertos y 8 activos por token. El autor, ponyzwizard, lo ha especializado para diálogo de personajes en tiempo real, conversaciones entre múltiples personajes y etiquetas estructuradas de acción y estado dentro del proyecto de juego Home: Equestria (versión 0.3.2+ Ponyville Overhaul). El entrenamiento se realizó en dos fases: SFT con QLoRA de 4 bits (v4) y DPO con QLoRA de 4 bits (v5), ambas con el modo de razonamiento desactivado (`enable_thinking=False`) para minimizar la latencia en inferencia local.

La relevancia de esta ficha radica en que muestra un caso de uso muy concreto de adaptación de un modelo base grande a un dominio cerrado mediante técnicas de bajo coste (QLoRA y DPO) y cuantización con matriz de importancia (imatrix). El resultado es un GGUF de 14,79 GB que cabe en una GPU de consumo de 24 GB con offload completo y contexto de 16K a 32K, lo que lo hace desplegable en estaciones de trabajo locales. No obstante, su alcance es deliberadamente estrecho: no está pensado como modelo de razonamiento general ni de código.

El modelo conserva la arquitectura MoE del base y la licencia Apache 2.0, lo que permite uso comercial con las condiciones de la licencia original. La versión publicada incluye únicamente los pesos del modelo de lenguaje, sin proyector de visión.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), 128 expertos, 8 activos |
| Parametros totales | 26B |
| Parametros activos | 4B |
| Longitud de contexto | 16K–32K recomendado en la configuración de llama.cpp (entrenado con max sequence length 8192) |
| Tipos de cuantizacion | imatrix IQ4_XS con atención Q8_0 (iIQ4_XS_Q8attn); embeddings Q6_K; routers y normas en F32 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) con 26.000 millones de parámetros totales y 4.000 millones activos, organizado en 128 expertos con 8 activos por token. El ajuste fino se realizó con Unsloth y TRL, con `enable_thinking=False` y longitud máxima de secuencia de 8192. La primera fase (SFT, v4) empleó QLoRA de 4 bits con r=16, alpha=16 y enmascaramiento de pérdida solo en la respuesta, sobre 562 ejemplos de entrenamiento y 62 de validación validados contra los parsers de producción del juego (0 etiquetas descartadas, 0 defectos de formato). Se entrenó con lr=8.5e-5 durante 2.5 épocas y se fusionó de nuevo en los pesos BF16 del base.

La segunda fase (DPO, v5) aplicó un DPO conservador con QLoRA de 4 bits (r=8, alpha=16, beta=0.12, pérdida sigmoide, router MoE congelado y logprobs de referencia precalculados) sobre 224 pares de preferencia de entrenamiento y 25 de validación, abarcando turnos de 16 personajes individuales y conversaciones grupales. Se usó lr=1.5e-5, schedule coseno y 2.0 épocas, y el resultado se fusionó en BF16 y se cuantizó a iIQ4_XS_Q8attn. La cuantización usó una matriz de importancia específica del dominio (120 fragmentos de calibración, 295 entradas) con precisión mixta: proyecciones de atención en Q8_0 (115 tensores) y normas en F32 (90 tensores), expertos MoE en IQ4_XS (30 tensores) e IQ4_NL (30 tensores) con routers y escalas en F32 (30 tensores), y embeddings de tokens en Q6_K. El router MoE se mantuvo congelado durante el DPO, lo que preserva la compatibilidad con la cabeza draft MTP del modelo base para decodificación especulativa.

## Capacidades
- Generación de texto conversacional y diálogo de personajes en tiempo real, con estilo y voz consistentes por personaje.
- Conversaciones entre múltiples personajes (multi-character banter) con gestión de turnos.
- Emisión de etiquetas estructuradas de acción, grupo y habla compatibles con los parsers del juego Home: Equestria.
- Cumplimiento de formato estricto: 0 etiquetas descartadas en la sonda de voz de personaje (46 casos, 16 personajes).
- Modo de razonamiento desactivado de forma nativa (`enable_thinking=False`), orientado a baja latencia.
- Compatibilidad con decodificación especulativa MTP mediante la cabeza draft `mtp-gemma-4-26B-A4B-it.gguf`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible; el autor indica explícitamente que no está pensado como modelo de razonamiento general.
- Capacidades multilingües: solo inglés.
- Capacidades de visión: no incluidas en este GGUF (sin archivo `mmproj`).

## Casos de uso
- Diálogo de personajes en tiempo real dentro de Home: Equestria: el modelo se integra con el constructor de prompts de Godot 4.5 y genera respuestas en la voz del personaje con etiquetas de acción y habla que los parsers del juego consumen directamente; su entrenamiento con `--reasoning off` reduce la latencia por turno.
- Banter entre múltiples personajes: permite generar intercambios entre varios personajes en una misma escena, con etiquetas de grupo que el motor del juego usa para enrutar cada línea al personaje correcto.
- Generación de etiquetas de movimiento y estado: el DPO mejoró casos como `movement_stop_stay` (de 3/9 a 7/9) y `movement_follow` (de 5/9 a 7/9), lo que lo hace adecuado para controlar animaciones y estados del mundo a partir de texto.
- Prototipado de mods y contenido narrativo: al ser un GGUF de 14,79 GB ejecutable en una RTX 4090 con offload completo, un modder puede iterar guiones y respuestas de personajes localmente sin depender de APIs externas.
- Servidor de inferencia local para pruebas de integración: `llama-server` con `--ctx-size 16384`, `--n-gpu-layers 99` y `--reasoning off` permite levantar un endpoint compatible con OpenAI para probar el pipeline de diálogo del juego de extremo a extremo.
- Evaluación de técnicas de alineación en dominios cerrados: el par SFT+DPO con datasets pequeños (562 y 224 ejemplos) y métricas de cumplimiento estricto sirve como referencia para experimentos de ajuste fino con QLoRA en modelos MoE.
- Despliegue con decodificación especulativa: emparejado con la cabeza MTP del base, alcanza aproximadamente 145–175 tok/s en una RTX 4090, útil para escenas con muchos turnos de diálogo en tiempo real.

## Benchmarks y rendimiento
| Modelo | Checks pass | Hygiene clean | Strict pass |
|---|---|---|---|
| v4 SFT (iIQ4_XS_Q8attn) | 47/60 (78,3 %) | 54/60 (90,0 %) | 44/60 (73,3 %) |
| v5-DPO (iIQ4_XS_Q8attn) | 50/60 (83,3 %) | 53/60 (88,3 %) | 48/60 (80,0 %) |
| google/gemma-4-26B-A4B-it QAT Q4_0 (referencia, suite de 36 casos) | 19/36 (52,8 %) | no disponible | 11/36 (30,6 %) |

Sonda de voz de personaje (46 casos, 16 personajes): 45/46 checks pass (97,8 %), 44/46 strict pass (95,7 %), 0 etiquetas descartadas, 0 LLM-ismos, 0 guiones largos, longitud media de habla de 24,6 palabras. Diversidad léxica entre personajes en prompts neutros compartidos: 0,930 / 0,944 frente a 0,902 / 0,932 de v4. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 14,79 GB de pesos; con offload completo en GPU y contexto de 16K–32K cabe en 24 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para offload completo con contexto de 16K–32K; A100 y H100 para mayor contexto o concurrencia.
- Cabe en GPU de consumo: sí, en RTX 4090 y GPUs de 24 GB o más. En GPUs de 16 GB requeriría offload parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de decodificación especulativa MTP mediante `--spec-type draft-mtp --spec-draft-n-max 3 --n-gpu-layers-draft 99`. Otras opciones (vLLM, Ollama, TGI) no están documentadas en la información disponible.
- Latencia y throughput: aproximadamente 145–175 tok/s en una RTX 4090 con decodificación especulativa MTP; sin MTP no se especifica.
- Parámetros de muestreo recomendados: temp 0.6, top-k 64, top-p 0.9, min-p 0.05, repeat-penalty 1.1, `--reasoning off`.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-equestria-v5-dpo (este) | 26B totales / 4B activos | 16K–32K en llama.cpp | 83,3 % checks pass, 80,0 % strict pass en suite de 60 casos | apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | 52,8 % checks pass, 30,6 % strict pass en suite de 36 casos (QAT Q4_0) | apache-2.0 | Pesos originales en Hugging Face |
| v4 SFT (iIQ4_XS_Q8attn) | 26B totales / 4B activos | 16K–32K en llama.cpp | 78,3 % checks pass, 73,3 % strict pass en suite de 60 casos | apache-2.0 | GGUF, versión previa del mismo autor |

No se dispone de datos de benchmarks estándar ni de comparaciones con otros modelos de rol o de diálogo en la información proporcionada.

## Limitaciones y advertencias
- Modelo especializado: no está pensado como modelo de razonamiento general ni de código; el autor lo indica explícitamente.
- Solo inglés: no se ha entrenado ni evaluado en otros idiomas.
- Sin visión: este GGUF no incluye proyector `mmproj`, por lo que no procesa imágenes.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Gemma 4, hereda los sesgos del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un ajuste con datasets pequeños, puede generar contenido fuera de personaje en entradas atípicas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe cumplir la licencia del modelo base `google/gemma-4-26B-A4B-it` y sus términos asociados.
- Cuantización IQ4_XS: el autor advierte que las salidas pueden diferir ocasionalmente de los pesos BF16 completos en casos límite.
- Dependencia de formato: el rendimiento medido depende del constructor de prompts y los parsers de Home: Equestria; fuera de ese pipeline los resultados pueden degradarse.
- Datasets de ajuste pequeños (562 ejemplos SFT y 224 pares DPO), lo que limita la generalización fuera del dominio.
- El router MoE se congeló durante el DPO; aunque preserva la compatibilidad con la cabeza MTP, no se ha validado su comportamiento en otros dominios.

## Enlaces
- Hugging Face: https://huggingface.co/ponyzwizard/gemma-4-26B-A4B-it-equestria-v5-dpo-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio del juego Home: Equestria: https://github.com/homedevanon/home-equestria
- Cabeza draft MTP: `mtp-gemma-4-26B-A4B-it.gguf` (referenciada en la model card, sin URL directa en la información disponible)
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
