# Xylolabs/Qwen3.5-9B-EXL3-8.0bpw

## Resumen

Qwen3.5-9B-EXL3-8.0bpw es una cuantización en formato EXL3 de ExLlamaV3 del modelo Qwen3.5-9B de Qwen, publicada por Xylolabs bajo licencia Apache-2.0. El objetivo de la ficha es ofrecer una versión de pesos reducida y apta para inferencia con ExLlamaV3 y TabbyAPI, manteniendo alta fidelidad respecto al modelo base en BF16.

La cuantización utiliza 8.0 bits por peso (bpw) de media y reduce las capas de visión elegibles a 6 bpw, generando dos ficheros safetensors que ocupan 10,418224 GB. El modelo base tiene 5.208.984.960 parámetros y, según los metadatos del Hub, la arquitectura y longitud de contexto no están disponibles en la información proporcionada.

Es relevante porque permite ejecutar un modelo Qwen3.5-9B a 8 bits con pérdida de calidad muy baja frente a BF16: el autor reporta una divergencia KL media de 0,000398612 y una coincidencia top-1 media del 98,9819 % en sus pruebas con ExLlamaV3 1.7.5 sobre NVIDIA H200. Al ser una cuantización de un modelo multimodal con capas de visión, resulta útil para despliegues de texto y visión en entornos con restricciones de VRAM y con stack ExLlamaV3/TabbyAPI. No hay descargas ni "likes" registrados al crear esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada; el modelo base es Qwen3.5-9B y la librería es exllamav3 |
| Parametros totales | 5.208.984.960 (según metadatos del Hub); el nombre comercial indica 9B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3, 8.0 bpw de media; capas de visión elegibles a 6 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en dos ficheros: `model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`; tamaño total 10,418224 GB |

## Arquitectura y entrenamiento

Se trata de una cuantización post-entrenamiento de Qwen/Qwen3.5-9B (revisión del modelo base `c202236235762e1c871ad0ccb60c8ee5ba337b9a`), realizada por Xylolabs con el método EXL3 de ExLlamaV3. La información disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atención, MoE o capas híbridas), ni el número de tokens de entrenamiento, ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifican datos sobre el dataset del modelo base.

La innovación destacable de esta ficha es el propio proceso de cuantización: se asignan 8.0 bpw de media y se rebajan a 6 bpw las capas de visión elegibles, lo que reduce el peso total a 10,418224 GB. El autor evalúa la fidelidad frente a BF16 con ExLlamaV3 1.7.5 en una NVIDIA H200 sobre 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out, reportando KL media de 0,000398612 y top-1 media de 98,9819 %. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y conversación: el pipeline declarado es `text-generation` y las etiquetas incluyen `conversational`.
- Visión: la model card menciona capas de visión elegibles cuantizadas a 6 bpw, lo que implica soporte de entrada visual en el modelo base; no se detallan tareas concretas.
- Razonamiento, código y matemáticas: no disponible como capacidades verificadas en la información proporcionada.
- Tool calling y function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el campo de idiomas del Hub está vacío.
- Capacidades especiales: no disponible; no se documenta modo de razonamiento ni audio.

## Casos de uso

- Despliegue local con ExLlamaV3 y TabbyAPI: descargar el checkpoint en el directorio `models` de TabbyAPI y arrancar con `./start.sh --model-name Qwen3.5-9B-EXL3-8.0bpw`. Es el flujo documentado por el autor y encaja en servidores con GPU de 16-24 GB de VRAM.
- Servidor de chat conversacional: la etiqueta `conversational` y el pipeline de generación de texto permiten exponer una API compatible con OpenAI en TabbyAPI para asistentes multi-turno, siempre que se valide la longitud de contexto real del modelo base antes de producción.
- Prototipado de aplicaciones texto-visión: al conservar capas de visión a 6 bpw, puede usarse para probar pipelines de descripción de imágenes o extracción de información de capturas, aunque la información disponible no detalla las tareas visuales soportadas.
- Evaluación de cuantizaciones en laboratorio: la ficha incluye KL y top-1 frente a BF16, por lo que sirve como referencia reproducible para comparar EXL3 a 8 bpw con otros formatos (GGUF, AWQ, GPTQ) en el mismo hardware.
- Inferencia en estaciones de trabajo con una sola GPU: el tamaño de 10,418224 GB permite cargar el modelo en GPUs consumer de gama alta (24 GB) con margen para caché KV, útil para demos internas y pruebas de calidad.
- Integración en pipelines de evaluación automatizada: el formato safetensors con ExLlamaV3 facilita scripts de benchmark reproducibles sobre WikiText-2 y conjuntos de chat, como los usados por el autor.
- Distribución bajo licencia permisiva: al ser Apache-2.0, puede incorporarse en productos comerciales con las obligaciones de atribución y aviso correspondientes, algo relevante para equipos que necesitan un modelo de ~9B con licencia permisiva.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a BF16, ejecutadas con ExLlamaV3 1.7.5 sobre una NVIDIA H200. No se publican benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) ni comparativas con modelos similares.

| Metrica | Valor |
|---|---:|
| Tamano del checkpoint | 10,418224 GB |
| WikiText-2 KL | 0,000323460 |
| Chat KL | 0,000587166 |
| Held-out KL | 0,000285212 |
| KL media | 0,000398612 |
| Top-1 medio frente a BF16 | 98,9819 % |

Contexto de la evaluación: 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out, con ExLlamaV3 1.7.5 en NVIDIA H200.

## Requisitos de hardware

- VRAM estimada: el checkout ocupa 10,418224 GB en disco; en inferencia hay que sumar caché KV y buffers de ejecución. Con contexto desconocido, no se puede dar una cifra cerrada de VRAM, pero 10,4 GB de pesos dejan margen en GPUs de 16 GB con contextos moderados y en GPUs de 24 GB con contextos amplios.
- GPU recomendadas: NVIDIA H200 es la plataforma usada por el autor para las pruebas de fidelidad. Para producción, GPUs de 24 GB como RTX 4090, L4 o A10G son candidatas razonables; las de 80 GB (A100, H100) permiten contextos más largos y mayor concurrencia.
- GPU consumer: sí cabe en GPUs consumer de 24 GB (RTX 3090, RTX 4090) siempre que el contexto y el batch sean moderados; en 16 GB (RTX 4080, 4060 Ti 16 GB) requiere reducir contexto y batch.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI son el flujo documentado. No se mencionan llama.cpp, Ollama ni TGI, y el formato EXL3 no es compatible con GGUF.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo ni latencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-EXL3-8.0bpw | 5.208.984.960 (metadatos Hub); nombre comercial 9B | No disponible | KL media 0,000398612 y top-1 medio 98,9819 % frente a BF16 (ExLlamaV3 1.7.5, H200) | Apache-2.0 | Hugging Face, formato EXL3 safetensors |
| Qwen/Qwen3.5-9B (modelo base) | No disponible en la información proporcionada | No disponible | Referencia BF16 de la cuantización | No disponible en la información proporcionada | Hugging Face, revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a` |
| Otras cuantizaciones del mismo modelo base | Depende del formato | No disponible | No disponible | Depende del autor | No disponible en la información proporcionada |

No se dispone de datos sobre alternativas de otros autores para esta ficha; la única comparativa documentada es frente al modelo base en BF16 mediante KL y top-1.

## Limitaciones y advertencias

- La cuantización introduce pérdida frente a BF16: KL media de 0,000398612 y top-1 medio de 98,9819 %, lo que implica pequeñas desviaciones en la distribución de salida.
- Las capas de visión elegibles se cuantizan a 6 bpw, por debajo de los 8.0 bpw medios; la calidad visual puede degradarse más que la del texto.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; es imprescindible verificar el modelo base antes de usarlo en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de seguridad para esta cuantización.
- Dependencia de herramienta: el checkpoint está en formato EXL3 y requiere ExLlamaV3 o TabbyAPI; no es cargable directamente con llama.cpp, Ollama o TGI en GGUF.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar LICENSE y NOTICE con la atribución y las notas de copyright de Jiyong Youn (hletrd) y Xylolabs Inc.
- El modelo tiene 0 descargas y 0 "likes" en el Hub en el momento de crear esta ficha, y fue actualizado el mismo día de su publicación: carece de validación por parte de la comunidad.
- Antes de usarlo en producción, conviene reproducir las métricas de KL y top-1 en el hardware objetivo, ya que las cifras publicadas proceden de una NVIDIA H200 con ExLlamaV3 1.7.5.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-EXL3-8.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de evaluación: BENCHMARKS.md (en el repositorio del modelo)
- Datos de precisión por tamaño: accuracy-by-size.csv (en el repositorio del modelo)
- Licencia y avisos: LICENSE y NOTICE (en el repositorio del modelo)
