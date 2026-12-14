# Xylolabs/Hy4-GGUF

## Resumen

Hy4 es un modelo multimodal de tipo image-text-to-text desarrollado por Tencent, publicado originalmente como `tencent/Hy4` y distribuido en este repositorio por Xylolabs en formato GGUF para inferencia con llama.cpp. Se trata de un modelo de arquitectura MoE (mixture of experts) con aproximadamente 770 mil millones de parámetros totales, orientado a tareas conversacionales y de razonamiento multimodal que combinan texto e imagen. Su relevancia actual radica en que permite ejecutar un modelo de escala frontier en hardware de gama alta mediante cuantización agresiva, algo impensable hace pocos años para un modelo de este tamaño.

El repositorio ofrece cinco niveles de cuantización (Q8_0, Q6_K, Q4_K_M, IQ3_S e IQ2_XXS), cada uno dividido en 13 partes para facilitar la descarga y el despliegue. Incluye además proyectores de visión en BF16 y Q8_0, y ficheros imatrix para calibración de cuantizaciones de baja precisión. La model card proporciona tablas detalladas de divergencia KL y acuerdo top-1 frente al modelo BF16 original, lo que permite evaluar con precisión el coste de cada nivel de compresión.

El modelo soporta únicamente inglés y chino según los metadatos, y se distribuye bajo la Tencent Hy License, versión 1.0, una licencia propia que debe revisarse antes de cualquier uso comercial. El soporte en llama.cpp depende todavía de un pull request no fusionado, lo que implica que los usuarios deben compilar una rama específica para poder ejecutarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | 769.907.408.797 (~770B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (segun hardware y cuantizacion; 32K con offload en GPU unica) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ3_S, IQ2_XXS; proyectores de vision en BF16 y Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | Tencent Hy License, Version 1.0 (license_name: tencent-hy-license) |
| Formato de pesos | GGUF (13 partes por cuantizacion) + mmproj + imatrix |

## Arquitectura y entrenamiento

Hy4 es un transformer con arquitectura de mezcla de expertos (MoE) y capacidad multimodal, capaz de procesar entradas de imagen y texto de forma conjunta. El modelo base fue entrenado por Tencent; los detalles sobre número de tokens de entrenamiento, composición del dataset y uso de RLHF o DPO no están disponibles en la información proporcionada. La naturaleza MoE explica el elevado número de parámetros totales (~770B) frente a un coste de inferencia por token presumiblemente mucho menor, aunque el número de parámetros activos no se especifica en la model card.

La innovación técnica más destacable de esta distribución es el trabajo de cuantización realizado por Xylolabs, que incluye ficheros imatrix (`Hy4.imatrix.gguf` y `Hy4.imatrix.ub12288.gguf`) para calibrar las cuantizaciones IQ de baja precisión. El soporte de llama.cpp se implementa mediante el pull request #32517, que añade la arquitectura Hy4 al runtime. La model card advierte que el tamaño de ubatch debe mantenerse en 8192 o inferior, ya que valores superiores pueden producir salidas incorrectas en esta compilación.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Comprensión de imágenes y respuestas image-text-to-text (pipeline `image-text-to-text`).
- Razonamiento multimodal combinando contexto visual y textual.
- Modo conversacional (tag `conversational` en los metadatos).
- Inferencia con llama.cpp mediante `llama-cli` y `llama-server`, con soporte de plantillas Jinja (`--jinja`).
- Despliegue con offload de expertos a RAM del sistema (`--n-cpu-moe`), lo que permite ejecutar el modelo en configuraciones con VRAM limitada.
- Soporte de contexto largo: hasta 1M tokens en configuraciones de 8×H200 o 8×B200 con Q8_0.

## Casos de uso

- Análisis de documentos con imágenes: el modelo puede procesar capturas, diagramas o páginas escaneadas junto con texto gracias a su pipeline image-text-to-text, adecuado para extracción de información estructurada en flujos documentales.
- Asistentes conversacionales multilingües en inglés y chino: su modo conversacional y ventana de contexto amplia permiten gestionar diálogos largos con historial extenso, útil en atención al cliente para mercados anglófonos y sinófonos.
- Procesamiento de contexto masivo: con hasta 1M tokens de contexto en configuraciones de 8 GPU, resulta viable para análisis de corpus completos, revisiones de código extensas o investigación sobre documentación técnica voluminosa.
- Investigación en cuantización: los ficheros imatrix y las tablas de divergencia KL publicadas lo convierten en un banco de pruebas útil para estudiar el impacto de la cuantización en modelos MoE de gran escala.
- Despliegue en clústeres de gama alta: en entornos con 4×H200 o 8×B200 se puede servir como backend de inferencia multimodal con Q4_K_M o Q8_0, adecuado para equipos con infraestructura propia.
- Evaluación comparativa de modelos frontier: al estar disponible en GGUF con métricas de fidelidad frente al BF16, sirve como referencia para comparar calidad entre niveles de compresión y frente a otros modelos abiertos.
- Prototipado en estaciones de trabajo con memoria unificada: en Mac Studio M5 Ultra con 512 GB se puede ejecutar IQ3_S con 512K de contexto, útil para desarrolladores que necesitan probar cargas multimodales sin acceso a clústeres GPU.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (divergencia KL media y acuerdo top-1 frente al modelo BF16) sobre WikiText-2, chat y texto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 818.5 GB | 0.0373 | 94.6% | 0.1187 | 93.3% | 0.0173 | 96.0% |
| Q6_K | 638.3 GB | 0.0431 | 93.8% | 0.1235 | 92.8% | 0.0188 | 95.5% |
| Q4_K_M | 464.1 GB | 0.0920 | 90.8% | 0.1590 | 91.3% | 0.0408 | 93.8% |
| IQ3_S | 328.0 GB | 0.3237 | 82.8% | 0.2851 | 87.3% | 0.1535 | 88.1% |
| IQ2_XXS | 219.4 GB | 0.8881 | 70.1% | 0.5610 | 80.7% | 0.4522 | 80.3% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde 219.4 GB (IQ2_XXS) hasta 818.5 GB (Q8_0) para los pesos del modelo de texto, más 1.6–2.7 GB del proyector de visión.
- GPU recomendadas: H100 (80 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB), RTX PRO 6000 Blackwell (96 GB), RTX 6000 Ada (48 GB) y RTX 5090 (32 GB) con offload de expertos.
- No cabe en GPU de consumo de 24 GB (RTX 4090, RTX 3090): la model card indica explícitamente "none" para estas.
- RTX 5090 (32 GB) y configuraciones de 48 GB permiten ejecución con offload a 32K de contexto.
- Memoria unificada: Mac Studio M5 Ultra con 256 GB ejecuta IQ2_XXS a 64K; con 512 GB ejecuta IQ3_S a 512K. DGX Spark (128 GB) y Mac Studio M5 Max (128 GB) no pueden cargar ninguna cuantización completa.
- Despliegue: llama.cpp (pull request #32517), con `llama-cli` y `llama-server`. Opción de offload de expertos a RAM del sistema mediante `--n-cpu-moe 78`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (multimodales MoE de escala frontier) que permitan una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano ni en otras lenguas.
- Licencia Tencent Hy License 1.0: es una licencia propia, no estándar, que debe revisarse íntegramente antes de cualquier uso comercial o redistribución.
- El soporte en llama.cpp depende de un pull request no fusionado (#32517); la API y el comportamiento pueden cambiar y no hay garantía de estabilidad en producción.
- Restricción técnica: el ubatch debe mantenerse en 8192 o inferior; valores superiores producen salidas incorrectas en esta compilación.
- Las cuantizaciones de baja precisión degradan notablemente la fidelidad: IQ2_XXS cae a 70.1% de acuerdo top-1 en WikiText-2 frente al BF16.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se han publicado evaluaciones específicas de sesgo en la información disponible.
- El repositorio ocupa 2477.3 GB, lo que exige planificación de almacenamiento y ancho de banda considerables para la descarga.
- El modelo base (tencent/Hy4) no incluye en esta información detalles sobre datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Hy4-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32517
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy4-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Hy4-GGUF/blob/main/LICENSE
