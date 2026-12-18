# zhengbang0707/AVALON-SFT-Qwen3.5-9B

## Resumen

AVALON-SFT-Qwen3.5-9B es un checkpoint de ajuste fino (SFT) derivado de Qwen/Qwen3.5-9B, orientado a la alineacion de seguridad en modelos multimodales (image-text-to-text). Lo publica el usuario zhengbang0707 en Hugging Face y se ha entrenado con la configuracion de alineacion de seguridad VLGuard, detenido en el paso 210 del optimizador. Su proposito es servir como artefacto de investigacion para evaluar el comportamiento de seguridad de un VLM de 9.400 millones de parametros ante peticiones que combinan texto e imagen.

El modelo conserva la arquitectura y las capacidades del Qwen3.5-9B base (pipeline image-text-to-text, libreria transformers, pesos en safetensors) y aplica un ajuste supervisado sobre pares imagen-texto etiquetados en el conjunto VLGuard. Por tanto, no es un modelo nuevo sino una variante de seguridad del modelo base, con el mismo numero de parametros (9.409.813.744 segun los metadatos del Hub) y el mismo tokenizador y arquitectura subyacente.

Su relevancia actual es limitada pero concreta: los VLM de ~9B son el tamano mas comun para despliegue en una sola GPU de 24-48 GB, y la alineacion de seguridad multimodal (donde el riesgo aparece solo al combinar imagen y texto) es un area de investigacion activa. El autor declara evaluacion sobre VLGuard y HarmBench multimodal, aunque no publica resultados numericos en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-9B; detalles de capas no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers); directorio de reanudacion DeepSpeed en `training_state/checkpoint-210/` |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-9B (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) y se ajusta con el esquema de VLGuard, un conjunto de datos de alineacion de seguridad para modelos vision-lenguaje que empareja imagenes y texto con etiquetas de seguridad. El entrenamiento se realizo con DeepSpeed y el autor conserva el estado del optimizador en `training_state/checkpoint-210/`, lo que permite reanudar el ajuste. El checkpoint publicado corresponde al paso 210 del optimizador.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, la presencia de RLHF/DPO ni innovaciones tecnicas especificas del ajuste. Tampoco se especifica si el ajuste cubre solo la torre de vision y el proyector o tambien el modelo de lenguaje. La model card indica unicamente que el artefacto se evaluo en VLGuard y HarmBench multimodal, y advierte que los resultados de seguridad dependen de la peticion, la imagen y el contexto de decodificacion.

## Capacidades

- Generacion de texto e interaccion multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y respuesta conversacional multi-turno heredados del modelo base Qwen3.5-9B.
- Alineacion de seguridad especifica para entradas multimodales, entrenada con VLGuard.
- Capacidades de codigo, matematicas y conocimiento general del modelo base (no cuantificadas en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad multimodal en investigacion: el checkpoint sirve como referencia para medir tasas de rechazo y de respuesta insegura frente a peticiones que combinan imagen y texto, comparandolo con el Qwen3.5-9B base en VLGuard y HarmBench multimodal.
- Filtrado y moderacion de contenido visual en plataformas: puede integrarse en un pipeline que reciba imagen y texto del usuario y decida si la peticion es admisible, aprovechando el ajuste de seguridad sobre pares imagen-texto.
- Asistentes con entrada de imagen en atencion al cliente: gestion de conversaciones donde el usuario adjunta una captura, un recibo o una foto de producto, con la capa de seguridad adicional para evitar respuestas danosas.
- Analisis documental con imagenes: extraccion y resumen de informacion de documentos escaneados o capturas, manteniendo el comportamiento conversacional del modelo base.
- Generacion de descripciones y respuestas sobre imagenes en entornos educativos: el ajuste de seguridad reduce el riesgo de contenido inapropiado en aplicaciones orientadas a menores o publico general.
- Base para ajuste adicional (fine-tuning) seguro: al conservar el estado DeepSpeed en `training_state/checkpoint-210/`, un equipo puede reanudar el entrenamiento con su propio dataset de alineacion sin partir de cero.
- Prototipado de VLM de ~9B en una sola GPU: por tamano, es viable para experimentos de investigacion en una GPU de 24-48 GB con cuantizacion, aunque las cuantizaciones no estan publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluacion sobre VLGuard y HarmBench multimodal, pero no incluye cifras, metricas ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 19-20 GB solo para pesos (9.409.813.744 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 10-12 GB de pesos; en 4 bits: aproximadamente 5-7 GB de pesos (estimaciones teoricas, ya que el autor no publica cuantizaciones).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 24 GB para BF16 con contexto moderado; RTX 3090/4090 con cuantizacion para contextos mas largos.
- Cabe en GPU consumer: si, en RTX 4090 24 GB en BF16 con contexto limitado, y en GPUs de 12-16 GB con cuantizacion de 4-8 bits (no publicada por el autor).
- Opciones de despliegue: Transformers (formato nativo del checkpoint), vLLM y TGI si el soporte de Qwen3.5-9B esta disponible en esas herramientas; llama.cpp/Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AVALON-SFT-Qwen3.5-9B | 9,41 B | no disponible | VLM con SFT de seguridad (VLGuard) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-9B (base) | 9,41 B | no disponible | VLM generalista | Apache 2.0 (segun el checkpoint derivado) | Hugging Face, modelo oficial |
| Alternativas VLM de ~9B de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye otros VLM de tamano comparable con datos verificables. El checkpoint AVALON no modifica el numero de parametros ni la arquitectura respecto a Qwen3.5-9B; la diferencia es el ajuste de seguridad multimodal.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo describe explicitamente como "research artifact", sin garantias de robustez en produccion.
- Evaluacion incompleta: se mencionan VLGuard y HarmBench multimodal, pero no se publican metricas ni tasas de falsos positivos/negativos.
- Dependencia del contexto: el propio autor advierte que los resultados de seguridad dependen de la peticion, la imagen y el contexto de decodificacion, por lo que el comportamiento puede variar.
- Riesgo de alucinacion: heredado del modelo base Qwen3.5-9B; no se documenta mitigacion especifica.
- Sesgos: no disponibles; no se documenta analisis de sesgos del ajuste.
- Idiomas: no disponibles; no se especifica cobertura multilingue del ajuste.
- Contexto: no se indica la longitud maxima soportada en la model card.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset VLGuard pueden tener condiciones adicionales que deben verificarse antes de desplegar.
- Repositorio de gran tamano (127,2 GB) por incluir el estado DeepSpeed; la descarga completa no es necesaria para inferencia, solo los archivos de la raiz.
- Sin cuantizaciones publicadas: para desplegar en GPU consumer de gama media habria que generarlas el propio usuario.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zhengbang0707/AVALON-SFT-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Repositorio de estado DeepSpeed: `training_state/checkpoint-210/` dentro del propio repositorio de Hugging Face
- Paper de VLGuard: no disponible en la informacion proporcionada
- Paper de HarmBench multimodal: no disponible en la informacion proporcionada
