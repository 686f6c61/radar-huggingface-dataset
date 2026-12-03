# prithivMLmods/JOSIE-3-9B-OSS-GGUF

## Resumen

JOSIE-3-9B-OSS es un asistente multimodal de pesos abiertos de 9.197 millones de parametros, desarrollado por Gökdeniz Gülmez (josie-labs) mediante fine-tuning supervisado con LoRA de extremo a extremo sobre Apple Silicon usando MLX. Se construye sobre `josie-labs/Qwen3.5-9B-gabliterated`, una derivacion con proyeccion de rechazos del modelo Qwen3.5-9B de Qwen. La version aqui descrita es la cuantizacion GGUF publicada por prithivMLmods, orientada a despliegue local con llama.cpp y llama-cli.

El modelo conserva la arquitectura hibrida de Qwen3.5-9B, que combina Gated DeltaNet con atencion completa, una ventana de contexto de 262.144 tokens y un codificador de vision de 27 capas. Introduce una persona mas directa gobernada por la "constitucion JOSIE", tool calling nativo en estilo OpenAI con XML entrenado sobre trazas reales de cinco entornos de agentes de codigo (Codex CLI, Nativ, Hermes Agent, OpenCode y Claude Code) y cinco niveles de razonamiento seleccionables (`none`, `low`, `medium`, `high`, `ultra`) controlados desde la plantilla de chat.

Es relevante por su enfoque en tool use realista y por los ficheros GGUF con Multi-Token Prediction (MTP), que integran decodificacion especulativa en los propios pesos para acelerar la inferencia local sin necesidad de un modelo borrador separado. La licencia Apache 2.0 facilita su adopcion comercial, si bien los propios desarrolladores advierten que la edicion "gabliterated" no persistio del todo y el modelo sigue siendo propenso a rechazos, especialmente con el razonamiento activo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet + atencion completa, con codificador de vision de 27 capas |
| Parametros totales | 9.197.093.888 (9,2 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ademas de pesos bfloat16 fusionados en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y mantiene su arquitectura hibrida, que alterna capas de Gated DeltaNet (un mecanismo de estado recurrente lineal) con capas de atencion completa, lo que permite sostener un contexto de 262.144 tokens con un coste de atencion contenido. Incorpora un codificador de vision de 27 capas que lo habilita para tareas image-text-to-text. El entrenamiento consistio en un fine-tuning supervisado (SFT) con LoRA de extremo a extremo ejecutado en Apple Silicon con MLX sobre la variante `Qwen3.5-9B-gabliterated`, que es una edicion de proyeccion de rechazos del modelo original.

La innovacion mas destacable en esta version GGUF es la integracion de Multi-Token Prediction (MTP): los ficheros incluyen cabeceras de salida adicionales dentro de la arquitectura que predicen varios tokens futuros en una sola pasada, incorporando decodificacion especulativa directamente en los pesos sin requerir un modelo borrador aparte. El tool calling se entreno sobre trazas de ejecucion reales de cinco harness de agentes de codigo, con formato XML estilo OpenAI. Los cinco niveles de razonamiento se controlan mediante la plantilla de chat. No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento con cinco profundidades seleccionables (`none`, `low`, `medium`, `high`, `ultra`) configurables desde la plantilla de chat.
- Comprension de imagenes y texto (pipeline image-text-to-text) gracias al codificador de vision de 27 capas.
- Tool calling / function calling nativo en formato XML estilo OpenAI, entrenado sobre trazas reales de agentes de codigo.
- Soporte de agentes y razonamiento multi-paso, orientado a flujos de codificacion automatizada.
- Uso en tareas de codigo, derivado de su entrenamiento con harness como Codex CLI, OpenCode y Claude Code.
- Capacidades multilingues limitadas al ingles.
- Decodificacion especulativa integrada via MTP en los ficheros GGUF, para acelerar la inferencia local.
- Persona "candid" gobernada por la constitucion JOSIE, con menor tendencia al rechazo (aunque no eliminada del todo).

## Casos de uso

- Agentes de codificacion local: el modelo puede integrarse en harness tipo Codex CLI u OpenCode para tareas de edicion y refactorizacion de codigo, aprovechando su tool calling entrenado sobre trazas reales de ejecucion.
- Asistente de desarrollo en estaciones de trabajo sin GPU dedicada: con cuantizaciones IQ3 o Q4 (4-6 GB) cabe en equipos consumer y permite autocompletado y explicacion de codigo en local.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre capturas, diagramas o formularios combinados con texto.
- Automatizacion de pipelines con contexto largo: sus 262.144 tokens permiten analizar repositorios o logs extensos en una sola ventana para tareas de resumen y diagnostico.
- Razonamiento configurable por coste: en produccion se puede fijar el nivel `none` o `low` para respuestas rapidas y `high`/`ultra` para tareas analiticas, ajustando latencia y calidad.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite integrarlo en productos comerciales sin las restricciones de otros modelos.
- Prototipado rapido con llama.cpp / llama-cli: los ficheros GGUF con MTP permiten iterar localmente con aceleracion por decodificacion especulativa sin infraestructura adicional.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-Challenge | 94,5 % de acierto | Medido con el razonamiento (thinking) desactivado |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otras comparativas numericas con modelos similares.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: IQ2_XXS ~3,36 GB; IQ2_M ~3,84 GB; IQ3_M ~4,61 GB; IQ4_XS ~5,4 GB; Q4_K_M ~5,83 GB; Q5_K_M ~6,67 GB; BF16 ~18,4 GB.
- Cabe en GPU consumer: las cuantizaciones de 4 bits (Q4_K_M, IQ4_XS, IQ4_NL) encajan en tarjetas de 8 GB; las de 5-6 bits requieren 8-12 GB. La version BF16 necesita ~18-20 GB, viable en RTX 4090 (24 GB) o superiores.
- GPU recomendadas: RTX 3060/4060 (8 GB) para IQ4; RTX 4070/4080 (12-16 GB) para Q5; RTX 4090, A100 o H100 para BF16 y contextos largos.
- Despliegue: llama.cpp y llama-cli de forma nativa (formato GGUF); el modelo base admite Transformers y mlx-vlm. Compatible con endpoints y text-generation-inference segun los tags.
- Aceleracion: los ficheros MTP incorporan decodificacion especulativa en los pesos, lo que reduce la latencia frente a GGUF convencionales sin modelo borrador.
- Latencia y throughput: no disponible (no se han publicado mediciones concretas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| JOSIE-3-9B-OSS | 9,2 B | 262.144 | Apache 2.0 | GGUF, BF16 | Multimodal, tool calling, MTP, 5 niveles de razonamiento |
| Qwen3.5-9B (base) | 9 B aprox. | 262.144 | no disponible en la informacion | safetensors | Modelo original sin la persona JOSIE ni el SFT de tool use |
| Qwen3.5-9B-gabliterated | 9 B aprox. | 262.144 | no disponible en la informacion | safetensors | Derivado con proyeccion de rechazos, base directa de JOSIE-3 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los desarrolladores advierten que la edicion "gabliterated" no persistio del todo: el modelo sigue siendo propenso a rechazos y evasivas, especialmente cuando el razonamiento esta activo.
- Solo soporta ingles; no hay capacidades multilingues verificadas.
- Riesgo de alucinacion inherente a modelos de este tamano; no se han publicado evaluaciones de factualidad.
- El unico benchmark disponible (ARC-Challenge, 94,5 %) se midio con thinking desactivado, por lo que no refleja el rendimiento con razonamiento activo.
- No se documentan sesgos especificos ni evaluaciones de seguridad mas alla de la nota sobre rechazos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el derivado gabliterated tienen condiciones no detalladas en la informacion; conviene verificar la cadena de licencias antes de produccion.
- El pipeline declarado es image-text-to-text, pero no se detallan evaluaciones de calidad en tareas de vision.
- El tamano del repo (114,3 GB) refleja el conjunto completo de cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/prithivMLmods/JOSIE-3-9B-OSS-GGUF
- Modelo base: https://huggingface.co/josie-labs/JOSIE-3-9B-OSS
- Derivado gabliterated: https://huggingface.co/josie-labs/Qwen3.5-9B-gabliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Fichero BF16: https://huggingface.co/prithivMLmods/JOSIE-3-9B-OSS-GGUF/blob/main/JOSIE-3-9B-OSS.BF16.gguf
- Fichero Q4_K_M: https://huggingface.co/prithivMLmods/JOSIE-3-9B-OSS-GGUF/blob/main/JOSIE-3-9B-OSS.Q4_K_M.gguf
- Fichero IQ4_XS: https://huggingface.co/prithivMLmods/JOSIE-3-9B-OSS-GGUF/blob/main/JOSIE-3-9B-OSS.IQ4_XS.gguf
