# Xylolabs/gemma-4-E4B-it-GGUF

## Resumen

`Xylolabs/gemma-4-E4B-it-GGUF` es una colección de cuantizaciones en formato GGUF del modelo `google/gemma-4-E4B-it`, preparada por Xylolabs para su uso con llama.cpp y otros motores compatibles con GGUF. El modelo base es un modelo de generación de texto de Google, del que esta ficha cubre únicamente la variante cuantizada en GGUF, con las torres de visión y audio omitidas en los pesos principales y ofrecidas como proyectores multimodales (`mmproj`) separados.

El repositorio publica un abanico amplio de cuantizaciones, desde `IQ1_S` (2,93 GB) hasta `Q8_0` (8,03 GB), además de un fichero de importancia (`imatrix`) de 8,89 MB y dos proyectores multimodales (`mmproj` en BF16 y Q8_0). La métrica de pesos completos en metadatos del Hub es de 7.518.069.290 parámetros, aunque el nombre "E4B" sugiere una arquitectura con parámetros activos reducidos; no se dispone de confirmación de si es MoE en la información proporcionada.

Su relevancia radica en que permite ejecutar el modelo base en hardware de consumo y en servidores con llama.cpp, con cuantizaciones de 2 a 8 bits por peso, soporte de contexto de hasta 128K según la guía de hardware del autor y la posibilidad de añadir entrada multimodal mediante `mmproj`. La licencia declarada es Apache 2.0 y los idiomas listados son inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B; familia Gemma de Google; no se especifica si es transformer denso o MoE) |
| Parametros totales | 7.518.069.290 (según metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128K según la tabla de hardware del autor (el comando de ejemplo usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye imatrix y proyectores mmproj en BF16 y Q8_0 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base `google/gemma-4-E4B-it` en la información proporcionada: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de RLHF o DPO. El nombre "E4B" sugiere un modelo con parámetros activos del orden de 4B, pero no se confirma en la documentación disponible.

La información disponible se centra en el proceso de cuantización: el autor publica un fichero `imatrix` (8,89 MB) empleado para guiar la cuantización, y varias cuantizaciones IQ (IQ1, IQ2, IQ3, IQ4) que dependen de esa matriz de importancia. Las cuantizaciones por debajo de 4,5 bits por peso están marcadas como "for memory-limited use". Además, el repositorio separa las torres de visión y audio en proyectores `mmproj` independientes (BF16 de 0,992 GB y Q8_0 de 0,560 GB), lo que permite usar el modelo como texto puro o añadir multimodalidad con `llama-mtmd-cli`.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Modo de razonamiento opcional: la model card menciona `enable_thinking` como parámetro de la plantilla de chat; se puede desactivar para respuestas directas.
- Entrada multimodal (visión y audio) mediante los ficheros `mmproj` separados, usando `llama-mtmd-cli` con `--mmproj`.
- Compatibilidad con plantillas de chat tipo Jinja (`--jinja` en llama.cpp).
- Ejecución en llama.cpp (versión b12531 o posterior) y en `llama-server`.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües limitadas a los idiomas declarados (en, ko); no se declara soporte de español.

## Casos de uso

- Asistente conversacional local en inglés o coreano: el modelo puede desplegarse con `llama-server` en una GPU de consumo (por ejemplo, RTX 4090 con `Q6_K`) y servir conversaciones multi-turno con contexto de hasta 128K, adecuado para prototipos y entornos con requisitos de privacidad.
- Procesamiento de documentos largos: con la ventana de 128K declarada en la guía de hardware, se pueden resumir o analizar documentos extensos en inglés o coreano sin troceado agresivo, usando cuantizaciones Q5_K_M o Q6_K para preservar calidad.
- Análisis de imágenes con `mmproj`: pasando `--mmproj mmproj-gemma-4-E4B-it-BF16.gguf` a `llama-mtmd-cli`, el modelo puede describir o responder preguntas sobre imágenes, útil para prototipos de OCR o moderación visual en local.
- Transcripción o análisis de audio con `mmproj`: el proyector multimodal incluye torre de audio, lo que permite prototipar tareas de comprensión de audio en local sin depender de API externas.
- Despliegue en hardware con memoria limitada: las cuantizaciones IQ2/IQ3 (3,0-4,1 GB) permiten ejecutar el modelo en equipos con 8-12 GB de VRAM o en Mac con memoria unificada, para tareas de generación de texto donde la fidelidad al BF16 no es crítica.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de divergencia KL y coincidencia top-1 frente a BF16 en WikiText-2 y conversaciones held-out, lo que permite a un equipo elegir el punto de equilibrio tamaño/calidad para su caso de uso.
- Fine-tuning o experimentación con llama.cpp: el fichero `imatrix` y las cuantizaciones IQ permiten reproducir el pipeline de cuantización o adaptar el modelo a tareas específicas en entornos de investigación.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente a BF16 (divergencia KL y coincidencia top-1) en WikiText-2, conversaciones held-out y un conjunto held-out adicional. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL (held-out) | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 3,643 GB | 0,116908 | 86,627% | 0,097999 | 90,284% | 0,114853 | 88,618% |
| IQ3_M | 3,717 GB | 0,101507 | 87,417% | 0,086792 | 90,873% | 0,104041 | 89,147% |
| Q3_K_M | 4,058 GB | 0,064535 | 89,745% | 0,061062 | 91,863% | 0,061970 | 91,382% |
| IQ4_XS | 4,715 GB | 0,027604 | 93,299% | 0,027729 | 94,676% | 0,026384 | 94,304% |
| Q4_K_S | 4,845 GB | 0,027684 | 93,275% | 0,023422 | 95,078% | 0,024669 | 94,627% |
| Q4_K_M | 4,977 GB | 0,022757 | 94,020% | 0,020117 | 95,412% | 0,019967 | 95,020% |
| Q5_K_M | 5,482 GB | 0,013250 | 95,319% | 0,010749 | 96,578% | 0,011395 | 96,255% |
| Q6_K | 7,073 GB | 0,005638 | 96,961% | 0,004307 | 98,108% | 0,004469 | 97,549% |
| Q5_K_S | 5,405 GB | 0,014282 | 95,020% | 0,011529 | 96,343% | 0,012316 | 96,098% |
| IQ2_M | 3,545 GB | 0,145291 | 85,123% | 0,120633 | 88,990% | 0,138921 | 87,559% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~3,2 GB (IQ1_S) y ~8,0 GB (Q8_0) solo para pesos; hay que sumar el espacio del contexto KV, que a 128K puede ser significativo.
- GPU recomendadas según la guía del autor: RTX 4090 / RTX 3090 (24 GB) con `Q6_K` y contexto 128K; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); DGX Spark (128 GB unificada); Mac Studio M5 Max (128 GB unificada); GPU de centro de datos con 141 GB; B200 (192 GB); Mac Studio M5 Ultra (256 GB y 512 GB unificados).
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M (4,98 GB) o inferiores en tarjetas de 8-12 GB; con `Q6_K` (7,07 GB) en tarjetas de 12 GB o más.
- Opciones de despliegue: llama.cpp (versión b12531 o posterior) con `llama-cli`, `llama-server` y `llama-mtmd-cli` para multimodal; cualquier motor compatible con GGUF (no se enumeran otros en la documentación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (no se listan alternativas con parámetros, contexto, rendimiento o licencia). La comparativa se limita a las distintas cuantizaciones del propio repositorio, cuyas métricas de fidelidad frente a BF16 se recogen en la sección de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-GGUF | 7.518.069.290 (pesos completos) | hasta 128K | KL y top-1 frente a BF16 publicados | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas declarados únicamente inglés y coreano; no se declara soporte de español, por lo que la calidad en castellano no está garantizada.
- Las torres de visión y audio no están incluidas en los pesos principales; para multimodalidad hay que cargar los ficheros `mmproj` adicionales.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1, IQ2, IQ3 y Q2_K) están marcadas por el autor como "for memory-limited use" y muestran una divergencia KL notablemente mayor frente a BF16 (por ejemplo, IQ2_M con KL 0,145 en WikiText-2 frente a 0,0056 de Q6_K).
- Riesgo de alucinación: no se documenta en la información proporcionada; como cualquier modelo de lenguaje, existe riesgo, pero no hay datos específicos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es de Google y no se detallan términos adicionales del modelo original en la información proporcionada.
- Algunos ficheros del repositorio están marcados como "pending" (IQ4_NL, Q8_0, IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S), lo que indica que pueden no estar disponibles o completos en el momento de la consulta.
- El comando de ejemplo usa `-c 8192`; el contexto de 128K aparece en la guía de hardware, pero no se detalla el consumo de memoria KV a esa longitud.
- La plantilla de chat requiere `--jinja`; sin ella, el comportamiento conversacional puede degradarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
