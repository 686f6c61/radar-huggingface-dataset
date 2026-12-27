# Prashantchandela/Qwen3.8-27B-GGUF

## Resumen

Qwen3.8-27B-GGUF es una reproducción cuantizada del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario Prashantchandela a partir del trabajo de cuantización de bartowski con llama.cpp (release b10896). El modelo original, desarrollado por Qwen (Alibaba), procesa entradas de texto e imagen (pipeline `image-text-to-text`) y cuenta con aproximadamente 28 000 millones de parámetros, con un total de pesos en metadatos del Hub de 27 320 697 856 parámetros. El repositorio ofrece múltiples archivos GGUF desde Q2_K hasta Q8_0, además del archivo mmproj necesario para el procesamiento de imagen.

El modelo resuelve tareas de generación conversacional y razonamiento multimodal con modo de pensamiento (etiquetas think), soporta decodificación especulativa mediante MTP (multi-token prediction) y emplea calibración imatrix para reducir la pérdida de calidad en cuantizaciones bajas. Su relevancia actual reside en que permite ejecutar un modelo de 27B con capacidades de visión en hardware de consumo mediante llama.cpp, con métricas objetivas de perplejidad y KLD publicadas para cada cuantización, y con licencia Apache 2.0.

La ficha se basa únicamente en la información disponible en el repositorio y en la model card; los datos no publicados se marcan explícitamente como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen); detalles internos no disponibles |
| Parámetros totales | 27 320 697 856 (≈28B según la model card) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, IQ3_M, Q3_K_L, Q3_K_M, IQ3_XS, Q3_K_S, IQ3_XXS, IQ2_M, Q2_K (y Q2_K_L, Q3_K_XL, Q5_K_L heredadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivo mmproj para imagen) |
| Tamaño del repositorio | 497,8 GB |
| Versión de llama.cpp | b10896 |
| Decodificación especulativa | sí (MTP) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Qwen/Qwen3.8-27B más allá de su naturaleza transformer multimodal (entrada de texto e imagen vía mmproj) y la presencia de decodificación especulativa mediante MTP (multi-token prediction). El formato de prompt emplea etiquetas de chat tipo `im_start`/`im_end` con un bloque de razonamiento que abre con la etiqueta think y permite configurar el esfuerzo de razonamiento (por ejemplo, "xhigh").

El proceso de cuantización sí está documentado: se ejecutó con llama.cpp b10896, con calibración imatrix y una nueva distribución de tensores (tensor-layout) publicada el 11-09-2026. La model card incluye mediciones de perplejidad (PPL) y divergencia KL (KLD) frente al modelo original, así como el porcentaje de coincidencia "same top-p", lo que permite evaluar objetivamente la degradación de cada cuantización. Los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional con modo de razonamiento explícito (etiquetas think) y control del esfuerzo de razonamiento.
- Procesamiento de imagen junto con texto (entrada `image-text-to-text`) mediante el archivo mmproj.
- Decodificación especulativa mediante MTP, orientada a aumentar la velocidad de generación.
- Soporte de cuantizaciones agresivas con calidad medida (PPL, KLD, same top-p) para despliegue en hardware limitado.
- Compatibilidad con endpoints (tag `endpoints_compatible` del Hub) y con el ecosistema llama.cpp.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente local con visión: desplegar el modelo con llama.cpp y el archivo mmproj para responder preguntas sobre capturas de pantalla, fotografías o documentos escaneados sin depender de servicios en la nube.
- Atención al cliente automatizada: gestionar conversaciones multi-turno con razonamiento configurable (esfuerzo "high" o "xhigh") para tareas complejas y esfuerzo bajo para respuestas rápidas. La longitud de contexto debe consultarse en la model card del modelo original.
- Análisis de documentos con imágenes: extraer información de facturas, gráficos o formularios combinando la entrada de imagen con el modo de razonamiento del modelo.
- Despliegue en estación de trabajo con GPU de consumo: usar Q4_K_M (17,44 GB, KLD 0,0139) o IQ4_XS (15,48 GB, KLD 0,0188) para ejecutar un modelo de 27B con visión en tarjetas de 24 GB.
- Aplicaciones de investigación con presupuesto de memoria restringido: emplear cuantizaciones Q3 o Q2 (entre 10,82 GB y 14,86 GB) cuando el hardware es limitado, aceptando una mayor degradación medida (PPL de 6,90 a 7,44 frente a 6,75 en Q8_0).
- Servicios de inferencia con endpoints compatibles: integrar los GGUF en servidores de inferencia tipo llama.cpp server que expongan una API compatible con endpoints, aprovechando MTP para reducir latencia.
- Generación asistida por imagen en entornos offline: procesar imágenes localmente sin conexión a internet, útil en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de cuantización (perplejidad, KLD y coincidencia top-p) frente al modelo original:

| Cuantización | Tamaño | bpw | PPL | KLD medio | Same top-p |
|---|---|---|---|---|---|
| Q8_0 | 29,12 GB | 8,38 | 6,75 | 0,0009 | 98,7% |
| Q6_K_L | 24,96 GB | 7,19 | 6,74 | 0,0024 | 97,7% |
| Q6_K | 23,86 GB | 6,87 | 6,74 | 0,0030 | 97,4% |
| Q5_K_M | 20,92 GB | 6,03 | 6,75 | 0,0053 | 96,9% |
| Q4_K_L | 18,82 GB | 5,42 | 6,76 | 0,0106 | 95,5% |
| Q4_K_M | 17,44 GB | 5,02 | 6,76 | 0,0139 | 95,0% |
| IQ4_XS | 15,48 GB | 4,46 | 6,78 | 0,0188 | 94,1% |
| Q3_K_M | 13,40 GB | 3,86 | 7,03 | 0,0564 | 89,8% |
| Q2_K | 10,82 GB | 3,12 | 7,44 | 0,1612 | 83,5% |

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): entre 10,82 GB (Q2_K) y 29,12 GB (Q8_0); Q4_K_M ocupa 17,44 GB y Q5_K_M 20,92 GB. Hay que sumar el archivo mmproj para imagen y la memoria de la caché KV, cuyo tamaño depende de la longitud de contexto (no disponible).
- GPU recomendadas: el modelo cabe en GPU de consumo de 24 GB (RTX 3090, RTX 4090) con cuantizaciones IQ4_XS, Q4_K_M o Q4_K_L; Q5_K_M (20,92 GB) también entra en 24 GB con margen reducido. Para Q6_K_L y Q8_0 se recomienda GPU profesional (A100, H100) o RTX 5090 de 32 GB.
- Cabe en consumer GPU: sí, en tarjetas de 24 GB con cuantizaciones Q4; en tarjetas de 16 GB solo con cuantizaciones Q3 o Q2, con degradación medible (KLD de 0,0564 a 0,1612).
- Opciones de despliegue: llama.cpp (versión b10896 o superior, requerida por el tensor-layout nuevo), llama.cpp server, y cualquier frontend compatible con GGUF. No se mencionan vLLM, Ollama o TGI en la información disponible; al ser GGUF, Ollama es compatible de forma genérica, pero no se confirma.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa MTP está soportada y orientada a reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-GGUF (este repo) | ≈28B | no disponible | Texto e imagen | Apache 2.0 | GGUF vía Hugging Face |
| Qwen/Qwen3.8-27B (original) | ≈28B | no disponible | Texto e imagen | Apache 2.0 | Pesos originales en Hugging Face |
| Otras cuantizaciones de Qwen3.8-27B | ≈28B | no disponible | Texto e imagen | Apache 2.0 | Repositorio bartowski/Qwen3.8-27B-GGUF |

No se dispone de datos de rendimiento comparativo con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-27, el mismo día de la consulta; es un repositorio recién publicado y sin validación de la comunidad.
- La model card es en su mayor parte una copia de la de bartowski; los archivos enlazados apuntan al repositorio de bartowski, no al de este autor, por lo que conviene verificar la integridad de los pesos descargados.
- El autor del repositorio (Prashantchandela) difiere del cuantizador citado (bartowski); no se aclara la relación ni el procedimiento de republicación.
- Los archivos Q2_K_L, Q3_K_XL y Q5_K_L no se actualizaron con el nuevo tensor-layout y permanecen en el repositorio en su versión anterior.
- Las cuantizaciones Q2 y Q3 presentan degradación notable: Q2_K llega a PPL 7,44 y KLD 0,1612, con solo 83,5% de coincidencia top-p.
- El tamaño total del repositorio (497,8 GB) implica que la descarga completa no es práctica; hay que descargar únicamente los archivos necesarios y el mmproj.
- No hay datos sobre sesgos, riesgo de alucinación, idiomas soportados, longitud de contexto ni resultados de benchmarks del modelo original en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribución de la licencia del modelo base.
- El nuevo tensor-layout exige una versión de llama.cpp igual o superior a b10896; versiones anteriores pueden no cargar correctamente los archivos actualizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Prashantchandela/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de cuantizaciones de bartowski: https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b10896: https://github.com/ggml-org/llama.cpp/releases/tag/b10896
