# Xylolabs/Qwen3.5-2B-EXL3-8.0bpw

## Resumen

Qwen3.5-2B-EXL3-8.0bpw es una cuantización EXL3 (ExLlamaV3) del modelo Qwen/Qwen3.5-2B, publicada por Xylolabs el 1 de enero de 2027. El checkpoint original tiene 1.606.226.752 parámetros y el autor lo recomprime a 8,0 bits por peso (6 bpw en las capas de visión elegibles), reduciendo el repositorio a 3,2 GB en `model.safetensors`, frente a los aproximadamente 3,2 GB de pesos en formato de precisión completa (BF16) que ocuparía el modelo base teniendo en cuenta sus 1,6 mil millones de parámetros.

El objetivo de esta publicación es ofrecer una versión de alto rendimiento y bajo consumo de VRAM para servir el modelo con ExLlamaV3 y TabbyAPI en GPU NVIDIA, manteniendo una fidelidad casi exacta respecto al modelo BF16: el autor reporta una divergencia KL media de 0,000476 y un 98,68 % de acuerdo top-1 sobre ventanas de WikiText-2, chat y conjunto reservado. Es relevante ahora porque permite desplegar un modelo de 2B con capacidades conversacionales y de visión en hardware modesto con una degradación de calidad medida y documentada, algo que muchas cuantizaciones no publican.

Cabe destacar que la model card solo documenta la cuantización, no las capacidades completas del modelo base; los datos de arquitectura, entrenamiento y rendimiento del Qwen3.5-2B original no aparecen en la información proporcionada y se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cuantización EXL3 del modelo base Qwen/Qwen3.5-2B (arquitectura del base no detallada en la información disponible) |
| Parámetros totales | 1.606.226.752 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 8,0 bpw; capas de visión elegibles a 6 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base Qwen/Qwen3.5-2B, por lo que no es posible detallar capas, numero de cabezas, mecanismo de atención ni composición del dataset de entrenamiento. Lo que sí documenta es el proceso de cuantización: pesos EXL3 generados a partir del checkpoint `15852e8c16` del modelo base, con 8,0 bits por peso como valor global y 6 bpw en las capas de visión que el pipeline de Xylolabs considera elegibles. El formato EXL3 está asociado a ExLlamaV3, la librería de inferencia del autor del formato.

No se indica en la información proporcionada si el modelo base emplea RLHF, DPO u otra etapa de alineación, ni cuántos tokens se usaron en el preentrenamiento. La única validación publicada es la tabla de fidelidad frente a BF16 obtenida con ExLlamaV3 1.7.5 sobre una NVIDIA H200, con 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas reservadas.

## Capacidades

- Generación de texto y conversación en modalidad `text-generation` y `conversational`, según las etiquetas del Hub.
- Procesamiento de visión: la model card hace referencia explícita a capas de visión, aunque no detalla el encoder ni las tareas soportadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Razonamiento, matemáticas, código, tool calling y agentes: no disponibles; la model card de la cuantización no los documenta.
- Modo thinking: no disponible.
- Integración con TabbyAPI y ExLlamaV3 como único backend documentado.

## Casos de uso

- Servicio de chat autoalojado: el modelo puede desplegarse con TabbyAPI en GPU de 24 GB o inferiores gracias a sus 3,2 GB de pesos, sirviendo conversaciones conversacionales con la fidelidad de cuantización publicada (98,68 % de acuerdo top-1 con BF16).
- Prototipado de aplicaciones con visión: al conservar las capas de visión a 6 bpw, permite crear demonstraciones locales de descripción o extracción de información de imágenes sin depender de infraestructura en la nube.
- Inferencia en entornos con VRAM limitada: en tarjetas como RTX 4090 o RTX 4080 la cuantización de 8 bpw encaja con holgura, dejando espacio para caché KV y procesamiento de contexto.
- Evaluación comparativa de cuantizaciones: los benchmarks de divergencia KL publicados por el autor permiten a investigadores comparar esta conversión de 8 bpw con otras variantes del mismo modelo base de forma reproducible.
- Despliegue edge o en estación de trabajo: con 3,2 GB de pesos en disco, el modelo puede coexistir con otras cargas de GPU o servirse desde almacenamiento externo.
- Integración en pipelines de generación de texto de baja latencia: al ser un modelo de 1,6 B parámetros cuantizado a 8 bpw, el coste por token es reducido, lo que facilita aplicaciones interactivas (chat, autocompletado, clasificación) que requieren tiempos de respuesta bajos.
- Investigación sobre cuantización: útil como referencia de cuantización EXL3 documentada para estudiar el efecto de 8 bpw (y 6 bpw en visión) en la pérdida de calidad respecto a BF16.

## Benchmarks y rendimiento

Tabla publicada por el autor (ExLlamaV3 1.7.5, NVIDIA H200, 80 ventanas WikiText-2, 40 de chat, 40 reservadas):

| Cuantización | Fichero | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Mean top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 8.0 bpw | `model.safetensors` | 3,212660 GB | 0,000345690 | 0,000564981 | 0,000518231 | 0,000476301 | 98,6833 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,2 GB de pesos, el modelo cabe en GPUs con 8 GB o más una vez sumada la caché KV y el contexto de trabajo; no se especifica overhead de ExLlamaV3.
- GPUs recomendadas: no documentadas en la model card; la medición de fidelidad se realizó en NVIDIA H200, pero por tamaño el modelo puede servirse en A100, H100, L40S, RTX 4090 o inferiores.
- Cabe en consumer GPU: sí, en RTX 4090, RTX 4080, RTX 3090 y, previsiblemente, en RTX 3080/4070 con 8-12 GB de VRAM.
- Opciones de despliegue: TabbyAPI (documentado por el autor), ExLlamaV3 como librería; llama.cpp, Ollama, vLLM y TGI no soportan EXL3 según la información disponible.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Xylolabs/Qwen3.5-2B-EXL3-8.0bpw | 1.606.226.752 (cuantizado 8,0 bpw) | no disponible | Apache-2.0 | Hugging Face, ExLlamaV3/TabbyAPI |
| Qwen/Qwen3.5-2B (BF16) | 1.606.226.752 | no disponible | Licencia del base, no disponible | Hugging Face, vLLM/Transformers |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | ~1,6B | no disponible | depende del autor | Hugging Face |

No se dispone en la información proporcionada de otros modelos comparables con datos medidos, por lo que la comparación se limita a variantes del propio Qwen3.5-2B.

## Limitaciones y advertencias

- La model card solo documenta el proceso de cuantización; licencia, idiomas, contexto y arquitectura del modelo base no están detallados y se marcan como no disponibles.
- La cuantización introduce divergencia, aunque pequeña: KL media 0,000476 y 98,68 % de acuerdo top-1 con BF16. Cualquier aplicación sensible a errores debería validar el modelo cuantizado frente al base.
- Las capas de visión se han cuantizado a 6 bpw, un nivel inferior al global; no se documenta la métrica de fidelidad específica de esas capas.
- El formato EXL3 es específico de ExLlamaV3/TabbyAPI, lo que restringe las opciones de despliegue frente a GGUF o safetensors estándar.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones de uso comercial del modelo base; la licencia del entregable es Apache-2.0, pero conviene verificar la del Qwen/Qwen3.5-2B original antes de producción.
- Repositorio recién creado (0 descargas, 0 likes en la información del Hub), sin validación externa independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-EXL3-8.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Detalles de benchmark (referenciados en la model card): BENCHMARKS.md y accuracy-by-size.csv del repositorio
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de Xylolabs (referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
