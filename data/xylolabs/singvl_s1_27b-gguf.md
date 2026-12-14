# Xylolabs/SingVL_S1_27B-GGUF

## Resumen

SingVL S1 27B GGUF es la versión cuantizada del modelo multimodal SingVL S1 27B desarrollado por inclusionAI, publicada por Xylolabs. El modelo original se construye sobre Qwen3.5-27B y se presenta como un "modelo de decisión" multimodal: no genera texto libre, sino que responde preguntas con nombre sobre texto o JSON y hasta cuatro imágenes, puntuando etiquetas candidatas en la última posición de entrada. Esta ficha cubre la distribución GGUF, pensada para su uso con llama.cpp y con un proyector visual separado.

La relevancia de esta versión radica en que permite ejecutar un modelo multimodal de 27B en hardware de consumo mediante cuantizaciones Q4_K_M, Q6_K y Q8_0, con un proyector de visión F16 o Q8_0 independiente. Xylolabs publica además una matriz de importancia (imatrix) y métricas de fidelidad frente al decodificador BF16 original, lo que facilita evaluar la pérdida de precisión antes de desplegar.

El modelo soporta tres modos de decisión (Choice, Noul y Score), lo que lo orienta a tareas de clasificación, verificación de proposiciones y puntuación graduada sobre entradas multimodales. La licencia Apache 2.0 del modelo base se mantiene en esta distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador Qwen3.5-27B con atención bidireccional completa y Gated DeltaNet causal) + proyector visual |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32K en la mayoría de configuraciones de hardware; 16K en RTX 4090/3090 con Q4_K_M; 65.536 tokens de prompt máximo en evaluación de texto (modelo original) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (decodificador); F16 y Q8_0 (proyector visual) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 69,1 GB |
| Tamano de ficheros | Q4_K_M: 16,817 GB; Q6_K: 22,083 GB; Q8_0: 28,596 GB; mmproj F16: 0,928 GB; mmproj Q8_0: 0,626 GB; imatrix: 27,341 MB |
| Version minima de llama.cpp | b7990 |

## Arquitectura y entrenamiento

El modelo base SingVL S1 27B se construye sobre Qwen3.5-27B y combina atención bidireccional completa con Gated DeltaNet (GDN) causal. Cada pregunta se codifica como un prompt completo y el modelo puntúa las etiquetas candidatas en la última posición de entrada. El modo de decisión se articula en tres variantes: Choice (selecciona una opción y devuelve probabilidad por candidato), Noul (probabilidad de que una proposición sí/no sea verdadera) y Score (puntuación sobre 2-10 niveles ordenados de menor a mayor, devolviendo probabilidad por nivel y nivel esperado indexado desde cero).

La distribución GGUF cuantiza el decodificador y mantiene un proyector visual en F16 (o Q8_0), con el componente MTP omitido. El Decision Index requiere el checkpoint original y su código de inferencia. Xylolabs publica una imatrix generada para mejorar la cuantización y métricas de fidelidad frente al decodificador BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Respuesta a preguntas con nombre sobre texto o JSON y hasta cuatro imágenes.
- Modo Choice: selección de una opción entre candidatas con probabilidad por etiqueta.
- Modo Noul: verificación de proposiciones sí/no con probabilidad de veracidad.
- Modo Score: puntuación graduada en 2-10 niveles con nivel esperado.
- Procesamiento multimodal imagen-texto (image-text-to-text) con proyector visual separado.
- Inferencia sobre texto y JSON estructurado.
- Evaluación con prompts de hasta 65.536 tokens en texto y hasta 10.000 en visión (modelo original).
- Soporte de llama.cpp para entrada de texto e imagen (llama-mtmd-cli).
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modo thinking en la información disponible.

## Casos de uso

- Clasificación de documentos con etiquetas candidatas: usar el modo Choice para asignar categorías a textos o JSON, aprovechando la devolución de probabilidad por candidato para umbralizar decisiones.
- Verificación de afirmaciones en pipelines de control de calidad: el modo Noul devuelve la probabilidad de que una proposición sea verdadera, útil para filtrar contenido dudoso antes de publicarlo.
- Puntuación graduada de reseñas o contenido: el modo Score permite ordenar entradas en 2-10 niveles y obtener el nivel esperado, adecuado para sistemas de ranking o moderación.
- Análisis de imágenes con hasta cuatro entradas: el proyector visual F16 permite responder preguntas sobre imágenes en tareas de inspección, etiquetado o descripción guiada.
- Despliegue en estación de trabajo con GPU de consumo: la cuantización Q4_K_M (16,817 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB con contexto de 16K, lo que permite prototipar sin infraestructura de centro de datos.
- Evaluación de modelos de decisión en investigación: la disponibilidad de imatrix y métricas de fidelidad (KL y top-1 frente a BF16) permite medir el impacto de la cuantización en experimentos reproducibles.
- Procesamiento por lotes en servidores con H100 o B200: la Q8_0 (28,596 GB) con proyector F16 se ejecuta en una sola GPU de 80 GB o superior con contexto de 32K, adecuada para volúmenes altos de peticiones de decisión.

## Benchmarks y rendimiento

Métricas de fidelidad de las cuantizaciones frente al decodificador BF16 (media de WikiText-2, chat y held-out, con llama.cpp estándar):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Q4_K_M | 16,817 GB | 0,036781 | 94,407% | 0,020147 | 93,618% | 0,018942 | 95,343% | 2/2 |
| Q6_K | 22,083 GB | 0,011689 | 97,436% | 0,003349 | 97,775% | 0,002990 | 98,137% | 2/2 |
| Q8_0 | 28,596 GB | 0,007702 | 98,490% | 0,001606 | 98,716% | 0,001278 | 98,843% | 2/2 |

Public Decision Index 0.3 del modelo original (adaptador Scheme1 v2, BF16 SDPA, una pasada por pregunta, temperatura 1):

| Panel | Public Index | Peticiones completadas | Errores de inferencia |
|---|---:|---:|---:|
| Texto | 74,50 | 140.178 | 0 |
| Visión | 84,496 | 12.210 | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M 16,817 GB + proyector F16 0,928 GB; Q6_K 22,083 GB + 0,928 GB; Q8_0 28,596 GB + 0,928 GB.
- RTX 4090 / RTX 3090 (24 GB): Q4_K_M + mmproj F16, contexto 16K.
- RTX 5090 (32 GB): Q6_K + mmproj F16, contexto 32K.
- RTX 6000 Ada o 2 x 24 GB (48 GB): Q8_0 + mmproj F16, contexto 32K.
- H100 (80 GB): Q8_0 + mmproj F16, contexto 32K.
- RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), GPU única de 141 GB, B200 (192 GB), Mac Studio M5 Ultra (256 GB y 512 GB unificadas), B300 (288 GB): Q8_0 + mmproj F16, contexto 32K.
- Cabe en GPU de consumo: sí, con Q4_K_M en 24 GB y Q6_K en 32 GB.
- Opciones de despliegue: llama.cpp (b7990 o superior) mediante llama-cli para texto y llama-mtmd-cli para imagen; endpoints compatibles según los tags del Hub.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SingVL S1 27B (GGUF) | ~26,9B | 32K (16K en Q4_K_M/24 GB) | Multimodal de decisión | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-27B (base) | 27B | no disponible | LLM de texto | no disponible | no disponible |
| Alternativas multimodales de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es un generador de texto libre: está diseñado para responder preguntas con nombre y puntuar etiquetas candidatas, lo que limita su uso en tareas generativas abiertas.
- El Decision Index requiere el checkpoint original y su código de inferencia; la distribución GGUF no lo incluye de forma autónoma.
- El componente MTP está omitido en esta cuantización.
- La cuantización Q4_K_M reduce la fidelidad frente a BF16 (top-1 del 93,6-95,3% según conjunto), lo que puede afectar a decisiones sensibles.
- El contexto se reduce a 16K en configuraciones de 24 GB con Q4_K_M.
- No se documentan idiomas soportados; el rendimiento multilingüe es desconocido.
- No se dispone de información sobre sesgos, tasas de alucinación ni limitaciones específicas de idioma.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del NOTICE.
- La fecha de creación del repositorio (2026-12-04) y la versión mínima de llama.cpp (b7990) deben verificarse antes de desplegar en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/SingVL_S1_27B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Model card del base (fijado): https://huggingface.co/inclusionAI/SingVL_S1_27B/blob/d8282123fdb9a345767477a676bd1e53faded594/README.md
- Código de inferencia del base: https://huggingface.co/inclusionAI/SingVL_S1_27B/tree/d8282123fdb9a345767477a676bd1e53faded594/inference
- Release de llama.cpp b7990: https://github.com/ggml-org/llama.cpp/releases/tag/b7990
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
