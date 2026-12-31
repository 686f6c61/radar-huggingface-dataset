# SiddhantShakyaHere/Wan2.1-T2V-1.3B

## Resumen

Wan2.1-T2V-1.3B es un modelo de generación de vídeo a partir de texto (text-to-video) desarrollado por Wan-AI, una iniciativa open source asociada al ecosistema de Alibaba (con presencia en ModelScope). Esta ficha corresponde a la réplica publicada por el usuario SiddhantShakyaHere en Hugging Face, que redistribuye los pesos originales del modelo de 1,3 B de parámetros bajo licencia Apache 2.0.

El modelo resuelve la generación de clips de vídeo de forma local: recibe un prompt textual y produce secuencias de vídeo de 480P (y 720P con menor estabilidad), con soporte para generar texto legible tanto en inglés como en chino dentro de la propia imagen generada. Su relevancia radica en que es una de las pocas alternativas abiertas de generación de vídeo que cabe en GPU de consumo: según la model card, requiere 8,19 GB de VRAM, lo que permite ejecutarlo en tarjetas como la RTX 4090.

La arquitectura no está detallada en la información disponible; los metadatos del Hub indican 1.418.996.800 parámetros totales, formato safetensors, librería diffusers y un tamaño de repositorio de 17,6 GB. La model card menciona además un VAE propio (Wan-VAE) capaz de codificar y decodificar vídeo a 1080P preservando información temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusión para vídeo; la model card no detalla la arquitectura) |
| Parametros totales | 1.418.996.800 (1,3 B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card indica que no se aplican técnicas de cuantización en las cifras de VRAM/tiempo publicadas) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. Los metadatos del Hub lo etiquetan como un pipeline de tipo text-to-video basado en difusión y distribuido con la librería diffusers, pero la model card no detalla el tipo de backbone (DiT, U-Net u otro), la composición del dataset ni el número de tokens de entrenamiento o de pasos de difusión empleados.

La única innovación técnica documentada de forma explícita es Wan-VAE, un codificador automático variacional propio que la model card describe como capaz de codificar y decodificar vídeo a 1080P de cualquier duración preservando la información temporal. Tampoco se detalla si el entrenamiento incluyó RLHF, DPO u otras etapas de alineación; no hay información disponible al respecto.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en resolución 480P, con 720P posible pero con resultados menos estables según la model card.
- Generación de texto visual: la model card la presenta como la primera familia de modelos de vídeo capaz de generar texto en inglés y en chino dentro del propio vídeo.
- Soporte multilingüe de prompts en inglés (en) y chino (zh).
- Cabe en GPU de consumo: la model card indica un requisito de 8,19 GB de VRAM para el modelo de 1,3 B.
- El suite Wan2.1 (del que este checkpoint forma parte) cubre también image-to-video, edición de vídeo, text-to-image y video-to-audio; para el checkpoint T2V-1.3B en concreto la model card solo documenta la tarea de text-to-video.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes ni modos de razonamiento, ya que es un modelo de generación de vídeo, no un modelo de lenguaje conversacional.

## Casos de uso

- Prototipado de ideas creativas en local: un estudio pequeño puede generar clips de 5 segundos a 480P desde prompts de texto en una RTX 4090, con un tiempo aproximado de 4 minutos por clip según la model card, sin depender de API de pago.
- Investigación académica con presupuesto limitado: la model card señala explícitamente que el modelo busca servir a equipos académicos con recursos de cómputo reducidos, al requerir solo 8,19 GB de VRAM.
- Generación de contenido para redes sociales: producción de clips cortos con texto en pantalla en inglés o chino, aprovechando la capacidad de generación de texto visual del modelo.
- Creación de material de marketing publicitario de bajo coste: generación de planos cortos de producto o paisaje a 480P que después se escalan o se integran en una pieza mayor.
- Integración en pipelines de automatización con diffusers: el tag de librería diffusers permite cargar el modelo desde Python y encadenar generaciones en lotes, útil para generar variaciones de un mismo prompt.
- Banco de pruebas de generación de vídeo abierta: comparar el modelo de 1,3 B contra los checkpoints de 14 B del mismo suite (T2V-14B) o contra alternativas cerradas, aprovechando la licencia Apache 2.0 para experimentar sin restricciones de uso comercial.
- Generación de vídeo en entornos con GPU única (workstation o portátil con GPU dedicada de gama alta): al caber en 8,19 GB de VRAM, es viable en configuraciones de una sola tarjeta.

## Benchmarks y rendimiento

La model card afirma que Wan2.1 supera a los modelos open source existentes y a soluciones comerciales en múltiples benchmarks, pero no se incluyen tablas ni cifras concretas en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: 8,19 GB para el modelo T2V-1.3B según la model card, sin técnicas de cuantización.
- GPU recomendadas: RTX 4090 para las cifras de referencia (5 segundos de vídeo a 480P en aproximadamente 4 minutos). La model card afirma compatibilidad con casi todas las GPU de consumo.
- Cabe en GPU de consumo: sí, con 8,19 GB de VRAM; cualquier tarjeta con ese margen de memoria (por ejemplo, RTX 4090, RTX 4080 y superiores de esa generación) es compatible según la afirmación de la model card.
- Opciones de despliegue: la model card documenta la ejecución mediante el repositorio de GitHub de Wan2.1 (inferencia con código propio, soporte multi-GPU), una demo Gradio y descarga de pesos vía huggingface-cli o modelscope-cli. El tag de librería es diffusers, pero la model card lista la integración con diffusers como tarea pendiente (sin marcar). No se menciona vLLM, llama.cpp ni Ollama (son herramientas orientadas a modelos de lenguaje, no de vídeo). Se menciona la integración con ComfyUI como pendiente.
- Latencia y throughput: aproximadamente 4 minutos por vídeo de 5 segundos a 480P en una RTX 4090, sin cuantización.
- Tamaño del repositorio: 17,6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto/duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.1-T2V-1.3B (esta ficha) | 1,3 B | 480P (720P menos estable) | Vídeo de 5 s documentado en la cifra de referencia | Apache 2.0 | Hugging Face (redistribución por SiddhantShakyaHere) y original de Wan-AI |
| Wan2.1-T2V-14B | 14 B | 480P y 720P | No disponible en la información | Apache 2.0 (según la model card de 1.3B) | Hugging Face y ModelScope |
| Wan2.1-I2V-14B-720P | 14 B | 720P | No disponible en la información | No disponible | Hugging Face y ModelScope |
| Wan2.1-I2V-14B-480P | 14 B | 480P | No disponible en la información | No disponible | Hugging Face y ModelScope |

No hay datos de rendimiento comparativo entre checkpoints en la información disponible.

## Limitaciones y advertencias

- El modelo de 1,3 B genera vídeos a 720P, pero la model card advierte de que, por el entrenamiento limitado a esa resolución, los resultados son menos estables que a 480P; recomienda 480P para un rendimiento óptimo.
- Esta ficha corresponde a una réplica publicada por el usuario SiddhantShakyaHere (0 descargas, 0 likes en el momento de la consulta), no al repositorio oficial Wan-AI; conviene verificar la integridad de los pesos antes de usarlos en producción.
- La model card no detalla la arquitectura, los datos de entrenamiento ni los benchmarks, por lo que no se pueden verificar las afirmaciones de superioridad frente a modelos comerciales.
- Solo se documenta soporte de dos idiomas (inglés y chino) para los prompts y para el texto visual generado.
- Riesgo de sesgos y de alucinación visual: no hay información disponible en la model card; se recomienda revisión humana del contenido generado.
- La integración con diffusers aparece como pendiente en la model card del suite aunque el repo declare library_name: diffusers; la integración con ComfyUI también está pendiente.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene confirmar que la réplica mantiene los términos del modelo original (la model card mantiene la declaración apache-2.0).
- No se trata de un modelo de lenguaje: no sirve para razonamiento simbólico, código, agentes ni tool calling.

## Enlaces

- Modelo en Hugging Face (réplica): https://huggingface.co/SiddhantShakyaHere/Wan2.1-T2V-1.3B
- Modelo original Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Organización Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- Checkpoint Wan2.1-T2V-14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B
- Checkpoint Wan2.1-I2V-14B-720P: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-720P
- Checkpoint Wan2.1-I2V-14B-480P: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P
- Repositorio GitHub de Wan2.1: https://github.com/Wan-Video/Wan2.1
- Organización Wan-AI en ModelScope: https://modelscope.cn/organization/Wan-AI
- Blog de Wan: https://wanxai.com
- Grupo de WeChat (imagen QR): https://gw.alicdn.com/imgextra/i2/O1CN01tqjWFi1ByuyehkTSB_!!6000000000015-0-tps-611-1279.jpg
- Discord: https://discord.gg/p5XbdQV7
