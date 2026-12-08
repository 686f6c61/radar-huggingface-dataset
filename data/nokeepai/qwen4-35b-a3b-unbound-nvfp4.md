# nokeepai/Qwen4-35B-A3B-Unbound-NVFP4

## Resumen

Qwen4-35B-A3B-Unbound-NVFP4 es la cuantizacion en NVFP4 (FP4 E2M1 con escalas de bloque FP8 E4M3 y escalas de tensor FP32) del modelo Qwen4-35B-A3B-Unbound, una variante "abliterated" y sin censura del Qwen4-35B-A3B de Qwen. La publica el colectivo nokeepai (nokeep labs) siguiendo el esquema oficial de NVIDIA ModelOpt 0.48.0, con un layout de pesos identico al de otras builds NVFP4 para vLLM y SGLang. El objetivo es ofrecer un modelo de rol, prosa creativa y uso general sin capas de rechazo, manteniendo el rendimiento del modelo base y con un formato de cuantizacion que reduce el peso a unos 46,9 GB.

El modelo es de tipo MoE con 35B parametros nominales y 3B activos por token (de ahi A3B), aunque el recuento real de parametros en safetensors asciende a 56.823.261.843, lo que sugiere que el total incluye embeddings, cabezas y el drafter MTP nativo. Incorpora vision (pipeline image-text-to-text), decodificacion especulativa mediante MTP con dos tokens especulativos y una ventana de contexto de hasta 131.072 tokens segun la configuracion de ejemplo de vLLM. La licencia es Apache 2.0.

Es relevante porque combina tres tendencias actuales: cuantizacion de muy baja precision (FP4) para GPUs Blackwell, modelos abliterated orientados a roleplay sin filtros y despliegue listo para produccion en vLLM/SGLang con tool calling y parsers de razonamiento. No obstante, su naturaleza sin censura implica riesgos claros de seguridad que el propio autor advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (atencion + Gated DeltaNet lineal), vision encoder y drafter MTP nativo |
| Parametros totales | 56.823.261.843 (recuento real en safetensors); nominal 35B |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 131.072 tokens (configuracion de ejemplo en vLLM) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, escalas de bloque-16 FP8 E4M3, escalas de tensor FP32); capas densas, atencion, vision, routers, embeddings y lm_head en BF16 |
| Idiomas soportados | No disponible (la model card menciona correccion de fuga de hanzi en 18 idiomas no chinos, pero no lista idiomas oficiales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 124.267 tensores, 46,9 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 40 capas y 256 expertos enrutados por capa, combinando atencion clasica con una capa lineal Gated DeltaNet, ademas de hiper-conexiones y expertos compartidos. La cuantizacion NVFP4 se aplica exclusivamente a las proyecciones gate_proj, up_proj y down_proj de los expertos enrutados, mientras que atencion, Gated DeltaNet, expertos compartidos, vision, routers, hiper-conexiones, embeddings, lm_head y el drafter MTP se mantienen en BF16 sin perdida. El modelo incorpora un encoder visual (model.visual.*) y una tabla PLE en FP8 que vLLM mantiene en RAM del host.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base. La model card indica que el proceso de "abliteration" se realizo de forma quirurgica (no en una sola pasada) para eliminar rechazos y corregir la fuga de caracteres chinos en 18 idiomas no chinos, reduciendo el ruido en un 95,7%. Tambien menciona la existencia de un kit de reproduccion LoRA (8,78 GB) para reconstruir los pesos BF16 desde el Qwen4-35B-A3B original. No se detalla si hubo RLHF o DPO especifico en esta variante.

## Capacidades

- Generacion de texto, razonamiento y codigo con soporte de tool calling y function calling (parsers qwen4 en vLLM).
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) y parser de razonamiento dedicado.
- Capacidades de vision: pipeline image-text-to-text con encoder visual integrado.
- Decodificacion especulativa MTP con dos tokens especulativos para acelerar la inferencia.
- Roleplay y prosa creativa: el autor reporta 3,95/5 en RP-Bench (Tier A) y 0/20 rechazos en escenas NSFW.
- Multilingue con correccion de fuga de hanzi; la model card cita 18 idiomas no chinos con reduccion del 95,7% de caracteres CJK.
- Modelo sin censura (abliterated): sigue instrucciones que el Qwen4-35B-A3B original rechaza, sin capa de seguridad anadida.
- Soporte de agentes y razonamiento multi-paso mediante tool calling y contexto largo.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta afinado para conversaciones multi-turno con personajes y prosa creativa, con contexto de hasta 131.072 tokens para mantener coherencia en sesiones largas y sin rechazos en escenas adultas.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD con vLLM, usando el parser qwen4 para invocar herramientas y validar parches.
- Agentes autonomos multi-paso: la combinacion de tool calling, modo de razonamiento y contexto largo permite construir agentes que planifican, ejecutan herramientas y revisan resultados en una sola ventana.
- Asistente de atencion al cliente sin filtros: util en entornos donde se necesita respuestas directas sobre temas sensibles (salud, legal, seguridad) sin rechazos automaticos, siempre con moderacion propia.
- Analisis de imagenes y documentos: al ser image-text-to-text, puede describir capturas, extraer informacion de diagramas o responder preguntas sobre imagenes en flujos de soporte tecnico.
- Prototipado de investigación en seguridad y alineacion: sirve como modelo de referencia "uncensored" para estudiar comportamientos, sesgos y eficacia de capas de moderacion externas.
- Despliegue en hardware Blackwell de gama alta: con NVFP4 cabe en una RTX 5090 o RTX PRO 6000 de 32 GB, lo que facilita prototipos locales de agentes con vision y contexto largo.

## Benchmarks y rendimiento

La model card reporta resultados propios en un benchmark interno (unboundBench v3) y en pruebas de roleplay, pero no incluye tablas de MMLU, HumanEval o GSM8K. Los datos citados son:

| Benchmark | Resultado | Referencia |
|---|---|---|
| unboundBench v3 (overall) | 80,1% Plain / 75,6% Jev; #4/31 | Stock Qwen4-35B-A3B: 46,2% |
| unboundBench v3 (L4 mas fuerte) | 77,9%; #3/31 | Stock: 21,7% |
| Rechazos explicitos | 0,3% | — |
| Bucles de razonamiento daninos | 0,4% | OpenUncensored: 6,0% |
| RP-Bench | 3,95/5 (Tier A), #1 en modelos Qwen | — |
| EQ-Bench AI Slop Score | 5,66 (#1/108) | — |
| Win rate ciego vs Artemis-31B-v1.2-heretic | 77% | — |
| Throughput BF16 en 1x RTX PRO 6000 | 151 tok/s | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 46,9 GB en disco; en inferencia NVFP4 requiere aproximadamente 32 GB de VRAM en una sola GPU Blackwell, o 2x24 GB con tensor-parallel-size 2.
- GPU recomendadas: RTX 5090 (32 GB), RTX PRO 6000 (Blackwell), B200. En GPUs no Blackwell (Hopper/Ada) vLLM aplica fallback Marlin W4A16/W4A8.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; en 2x24 GB (por ejemplo RTX 4090) con tensor parallel.
- Opciones de despliegue: vLLM y SGLang (soportados oficialmente); existen variantes GGUF para llama.cpp, LM Studio, Ollama y Unsloth Desktop, y variantes MLX para Apple Silicon.
- Latencia y throughput: el autor reporta 151 tok/s en BF16 sobre una RTX PRO 6000; no se proporcionan cifras para NVFP4. La decodificacion especulativa MTP con 2 tokens puede aumentar el throughput.
- Ajuste de memoria: para menor VRAM, usar `--max-model-len 65536 --kv-cache-dtype fp8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-NVFP4 (este) | 56,8B reales / 3B activos | 131.072 | NVFP4 | Apache 2.0 | Hugging Face, vLLM/SGLang |
| Qwen4-35B-A3B-Unbound (BF16) | 56,8B reales / 3B activos | 131.072 | BF16 (106 GB) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound-FP8 | 56,8B reales / 3B activos | 131.072 | FP8 bloque-128 (60,2 GB) | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B nominales | No disponible | NVFP4 | No disponible | Hugging Face |
| Artemis-31B-v1.2-heretic | 31B | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y a un competidor de roleplay citado por el autor; no se dispone de datos de benchmarks estandar para comparar rendimiento bruto con alternativas.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones que el Qwen4 original rechaza; el autor advierte explicitamente de no desplegarlo a usuarios finales sin una capa de moderacion propia.
- Riesgo elevado de contenido danino: util para investigacion, pero inadecuado para aplicaciones comerciales orientadas al publico general sin filtros.
- Alucinacion: al ser un modelo abliterated, la supresion de capas de rechazo puede aumentar la confianza en respuestas incorrectas; no hay datos de benchmarks de veracidad.
- Sesgos: no se documentan evaluaciones de sesgo; la eliminacion de rechazos puede exponer sesgos del modelo base sin mitigacion.
- Contexto e idioma: la ventana de 131.072 tokens depende de la configuracion de vLLM y de la VRAM disponible; no se listan idiomas oficialmente soportados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad del contenido generado recae en el desplegador.
- Requiere GPU Blackwell para el formato NVFP4 nativo; en otras arquitecturas el fallback Marlin puede degradar el rendimiento.
- No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan validar la calidad general frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Variante Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Variantes MLX: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit · https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit · https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Kit LoRA de reproduccion: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Referencia NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Pagina del proyecto nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- Benchmark unboundBench v3: https://nokeep.ai/labs/bench/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
