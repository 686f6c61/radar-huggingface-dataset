# niuhw649/IVT-Guard

## Resumen

IVT-Guard es un modelo multimodal de deteccion de contenido generado por IA que unifica la deteccion de imagenes, videos y texto en un unico sistema. Lo desarrolla el usuario niuhw649 y se publica bajo licencia Apache 2.0 en Hugging Face, acompanado del paper arXiv 2609.33585, el repositorio de codigo nhw649/IVT-Guard y el dataset de entrenamiento IVT-Set.

El modelo no se limita a emitir una etiqueta binaria: identifica evidencia forense, explica como esa evidencia sustenta el juicio y devuelve un veredicto final en el formato de etiquetas answer con valores real o fake. Se distribuye en seis checkpoints construidos sobre tres backbones distintos (Qwen3-VL-8B-Instruct, InternVL3.5-8B y GLM-4.6V-Flash de 9B), cada uno en dos variantes: A2E-SFT y EVC-GRPO.

Es relevante ahora porque aborda la deteccion de deepfakes y contenido sintetico como un problema de razonamiento explicable en lugar de una simple clasificacion, y lo hace con modelos de ~8-9B parametros desplegables con vLLM. El repositorio ocupa 116.6 GB, lo que refleja la inclusion de los seis checkpoints, los encoders compartidos y los modulos de fusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone VLM transformer (Qwen3-VL-8B, InternVL3.5-8B o GLM-4.6V-Flash) con encoders visuales CLIP ViT-L/14 y PE-Core-L14 a 336 px y modulos de fusion |
| Parametros totales | No disponible de forma agregada; los backbones son de 8B a 9B parametros |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de servido con vLLM usa max-model-len 16384 |
| Tipos de cuantizacion | No disponible (los pesos se publican en bfloat16 segun el ejemplo de Transformers) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta huggingface/ en cada checkpoint) mas clip_fusion.pt y pe_fusion.pt; encoders AAP compartidos en aap/ |

## Arquitectura y entrenamiento

IVT-Guard combina un modelo de lenguaje-vision como backbone con dos encoders visuales dedicados, CLIP ViT-L/14 y PE-Core-L14, ambos a resolucion de 336 px. La entrada puede ser una imagen, un video, una secuencia de fotogramas con marca temporal o un pasaje de texto, y la salida incluye un analisis, las caracteristicas clave, una explicacion y un veredicto final en etiquetas answer con real o fake.

El entrenamiento se articula en tres fases segun la model card: Artifact-Aware Pre-training (AAP), Artifact-to-Evidence Supervised Fine-Tuning (A2E-SFT) y Evidence-Verdict Consistency GRPO (EVC-GRPO). La fase de RL con GRPO busca que la evidencia identificada sea coherente con el veredicto emitido, una idea que ataca uno de los fallos tipicos de los detectores explicables. El dataset de entrenamiento es IVT-Set, publicado por el mismo autor. No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo tecnicas adicionales como DPO.

## Capacidades

- Deteccion de imagenes generadas por IA con explicacion de la evidencia forense.
- Deteccion de videos generados por IA, incluyendo secuencias de fotogramas con marca temporal.
- Deteccion de texto generado por IA.
- Razonamiento explicable: devuelve analisis, caracteristicas clave y explicacion antes del veredicto.
- Salida estructurada en el formato de etiquetas answer con real o fake, apta para parseo programatico.
- Capacidades heredadas del backbone VLM (razonamiento visual y comprension de imagen), sin detalle cuantificado en la model card.
- Servido via vLLM con endpoint compatible con OpenAI /v1/chat/completions para imagenes, videos y texto.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Moderacion de plataformas de contenido: moderadores y sistemas automaticos de una plataforma pueden enviar imagenes, videos y texto a un endpoint vLLM compartido y recibir un veredicto mas la explicacion de la evidencia, lo que permite auditar decisiones y escalar casos dudosos a revision humana.
- Verificacion en medios de comunicacion: un redactor puede consultar fotos y clips sospechosos antes de publicarlos; la explicacion forense ayuda a documentar por que una pieza se considera sintetica.
- Plataformas academicas y antifraude documental: comprobacion de documentos, capturas de pantalla o imagenes presentadas como evidencia, con la explicacion como respaldo.
- Investigacion en deteccion forense: el autor publica dos variantes por backbone (A2E-SFT y EVC-GRPO) para comparar antes y despues del RL o iniciar nuevos experimentos de RL, lo que convierte a IVT-Guard en base para estudios reproducibles.
- Clasificacion de texto en redes sociales y mercados digitales: deteccion de resenas o publicaciones generadas para manipular la opinion, usando la misma tuberia de inferencia.
- Automatizacion de revision de metadatos en pipelines de inmobiliarias, seguros o marketplaces: imagenes de propiedades o danos pueden pasar por un detector antes de aceptarse como fotos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: cada checkpoint tiene un backbone de 8B-9B parametros; en bfloat16 el backbone solo ronda los 16-18 GB, mas el coste de los encoders CLIP ViT-L/14 y PE-Core-L14 y los modulos de fusion, por lo que se recomienda al menos 24 GB de VRAM para inferencia de una imagen en Transformers.
- Para el pipeline completo de evaluacion de imagen y video (encoders AAP, clip_fusion.pt y pe_fusion.pt) los requisitos de VRAM son mayores que los del ejemplo de imagen unica, aunque no se publican cifras exactas.
- GPU recomendadas: A100 40 GB o H100 para servido concurrente con vLLM; RTX 4090 24 GB puede bastar para inferencia single-request en bfloat16, sin datos confirmados.
- El ejemplo de la model card usa device_map="auto", lo que permite repartir el modelo entre varias GPUs.
- Opciones de despliegue documentadas: vLLM (servidor con /v1/chat/completions, max-model-len 16384) y Transformers en un proceso Python local. No se documentan llama.cpp, GGUF ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| IVT-Guard (EVC-GRPO) | Detector multimodal IA (imagen, video y texto) con razonamiento | Backbone 8B-9B segun variante | No disponible | Apache 2.0 | Publicado en HF |
| IVT-Guard (A2E-SFT) | Detector multimodal IA, fase previa al RL | Backbone 8B-9B segun variante | No disponible | Apache 2.0 | Publicado en HF |
| Qwen3-VL-8B-Instruct | VLM generalista, backbone base | 8B | No disponible | Segun repositorio base | Publicado en HF |
| InternVL3.5-8B | VLM generalista, backbone base | 8B | No disponible | Segun repositorio base | Publicado en HF |
| GLM-4.6V-Flash | VLM generalista, backbone base | 9B | No disponible | Segun repositorio base | Publicado en HF |

IVT-Guard se diferencia de los backbones base en que estos son modelos generalistas, mientras que IVT-Guard anade la fase AAP, los encoders y modulos de fusion y el ajuste especifico para deteccion y explicacion. No hay en la informacion proporcionada comparativas numericas con detectores especificos de deepfakes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el modelo genera una explicacion de evidencia; no hay en la informacion disponible datos sobre la fiabilidad de esas explicaciones ni tasas de falsos positivos o negativos.
- Cobertura de idiomas: no disponible.
- Licencia Apache 2.0: permite uso comercial y modificaciones, con la obligacion de conservar avisos de licencia y atribucion. El autor no anade restricciones adicionales en la model card.
- El ejemplo rapido de Transformers usa solo el backbone Qwen3-VL fusionado; para la evaluacion de imagen y video del paper hay que usar el pipeline completo con los encoders AAP y los modulos de fusion, por lo que los resultados del ejemplo simplificado no equivalen a los del paper.
- Cada variante tiene un backbone distinto, de modo que los resultados comparativos entre checkpoints estan condicionados por el backbone elegido.
- El modelo emite un veredicto real o fake; no se documenta un umbral de confianza ni una categoria de caso incierto, por lo que se recomienda acompanarlo de revision humana en contextos sensibles.
- Repositorio de gran tamano (116.6 GB) con seis checkpoints; es necesario filtrar los patrones de descarga para evitar bajar todo el contenido.

## Enlaces

- [Modelo en Hugging Face: niuhw649/IVT-Guard](https://huggingface.co/niuhw649/IVT-Guard)
- [Paper arXiv 2609.33585](https://arxiv.org/abs/2609.33585)
- [Repositorio de codigo en GitHub](https://github.com/nhw649/IVT-Guard)
- [Dataset IVT-Set](https://huggingface.co/datasets/niuhw649/IVT-Set)
- [Documentacion de entrenamiento (EVC-GRPO)](https://github.com/nhw649/IVT-Guard/blob/main/docs/training.md#3-evc-grpo)
- [Documentacion de evaluacion](https://github.com/nhw649/IVT-Guard/blob/main/docs/evaluation.md)
- [Documentacion de instalacion](https://github.com/nhw649/IVT-Guard/blob/main/docs/installation.md#rollout-and-evaluation)
- [Prompts de deteccion del proyecto](https://github.com/nhw649/IVT-Guard/blob/main/ivt_guard/prompts.py)
- [Documentacion de vLLM para servido OpenAI-compatible](https://docs.vllm.ai/en/v0.18.0/serving/openai_compatible_server/)
- [Documentacion de vLLM para entradas multimodales](https://docs.vllm.ai/en/v0.18.0/features/multimodal_inputs/)
- [Backbone Qwen3-VL-8B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct)
- [Backbone InternVL3.5-8B](https://huggingface.co/OpenGVLab/InternVL3_5-8B)
- [Backbone GLM-4.6V-Flash](https://huggingface.co/zai-org/GLM-4.6V-Flash)
