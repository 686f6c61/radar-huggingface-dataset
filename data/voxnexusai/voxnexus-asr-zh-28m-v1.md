# voxnexusai/VoxNexus-ASR-zh-28M-v1

## Resumen

VoxNexus-ASR-zh-28M-v1 es un modelo de reconocimiento automatico del habla (ASR) en mandarin (zh) desarrollado por voxnexusai, con aproximadamente 28 millones de parametros y disenado para inferencia en streaming. Se distribuye en formatos ONNX y MNN, con integracion especifica para el runtime sherpa-onnx, lo que lo orienta a despliegues en produccion de baja latencia y en dispositivos con recursos limitados.

El modelo emplea una arquitectura Zipformer, un diseno basado en transformers con atencion lineal y conexiones de tipo U-Net que ha demostrado buena relacion calidad/coste en tareas de reconocimiento de voz, especialmente en configuraciones de streaming. Su tamano compacto (28M) y el repositorio de 0,4 GB lo hacen adecuado para entornos edge, moviles o servidores modestos donde un modelo grande de ASR no seria viable.

La relevancia actual del modelo radica en su combinacion de streaming nativo, empaquetado en formatos ligeros (ONNX/MNN) y compatibilidad con sherpa-onnx, un ecosistema ampliamente usado para ASR embebido. El acceso esta restringido (gated) y la licencia es una licencia propia de la comunidad (voxnexus-asr-community-1.0), lo que condiciona su uso comercial y requiere aceptar terminos en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transformer con atencion lineal, streaming) |
| Parametros totales | ~28M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y MNN; cuantizaciones concretas no detalladas) |
| Idiomas soportados | chino (zh) |
| Licencia | voxnexus-asr-community-1.0 (acceso gated) |
| Formato de pesos | ONNX, MNN (compatible con sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo se basa en Zipformer, una arquitectura de transformer para ASR que combina atencion lineal con una estructura de codificador multi-resolucion inspirada en U-Net, lo que reduce el coste computacional frente a transformers convencionales y facilita la inferencia en streaming. El tag "streaming" indica que el modelo esta disenado para procesar audio de forma incremental, con latencia controlada, en lugar de requerir la frase completa antes de emitir transcripcion.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de aumento de datos, ni si se aplicaron fases de ajuste fino supervisado o tecnicas de destilacion. Tampoco se detallan innovaciones adicionales mas alla del propio diseno Zipformer y su empaquetado para sherpa-onnx. Todos estos datos deben considerarse "no disponibles" en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla en mandarin (zh) con salida de transcripcion de texto.
- Inferencia en streaming: procesa audio de forma incremental, adecuado para reconocimiento en tiempo real.
- Compatibilidad con sherpa-onnx, lo que permite integracion en aplicaciones de escritorio, moviles y embebidas.
- Formatos ONNX y MNN, orientados a despliegue en CPU y entornos con aceleracion limitada.
- Modelo unicamente de ASR: no se documentan capacidades de traduccion, diarizacion, puntuacion automatica ni tool calling.
- No se documentan capacidades de agentes, razonamiento multi-paso ni function calling.
- Capacidad multilingue limitada al chino (zh) segun los metadatos.

## Casos de uso

- Transcripcion en tiempo real de reuniones y llamadas en mandarin: el modo streaming permite emitir texto parcial mientras se habla, util para subtitulado en vivo o actas automaticas con latencia baja.
- Subtitulado de video y retransmisiones: al ser un modelo compacto y compatible con sherpa-onnx, puede ejecutarse en un servidor modesto para generar subtitulos en chino con bajo coste por hora de audio.
- Asistentes de voz en dispositivos edge: su tamano de 28M y los formatos ONNX/MNN permiten desplegarlo en moviles, raspberry pi o dispositivos IoT con recursos limitados, sin depender de la nube.
- Dictado y entrada de voz en aplicaciones de productividad: integracion en editores de texto o apps de notas para convertir voz en texto en chino, con inferencia local.
- Transcripcion de archivos de audio en pipelines por lotes: uso con sherpa-onnx para procesar grabaciones de centros de llamadas o archivos multimedia en mandarin de forma automatizada.
- Sistemas de atencion al cliente con IVR: reconocimiento de las respuestas del usuario en chino para enrutar llamadas o activar comandos por voz, aprovechando la baja latencia del modo streaming.
- Investigacion en ASR de bajo recursos: modelo ligero util como linea base para experimentos de adaptacion, cuantizacion o despliegue en entornos embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de ~28M de parametros, la huella de memoria es muy reducida; en FP32 rondaria los 110-120 MB de pesos, y en cuantizaciones de 8 bits o menores seria inferior a 50 MB. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En caso de usar GPU, cualquier tarjeta moderna (RTX 3060 o superior, A100, H100) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer e incluso en CPU y dispositivos embebidos; el cuello de botella sera la velocidad de procesamiento de audio, no la memoria.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime, MNN. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; el diseno streaming sugiere latencia baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| VoxNexus-ASR-zh-28M-v1 | ~28M | no disponible | zh | voxnexus-asr-community-1.0 (gated) | ONNX, MNN |
| Whisper tiny | ~39M | 30 s de audio | multilingue | MIT | PyTorch, ONNX, GGML |
| Zipformer (variantes de k2/icefall) | variable (decenas de M) | streaming | segun entrenamiento | Apache 2.0 (habitual) | ONNX, PyTorch |
| Paraformer (FunASR) | ~220M (variantes) | no streaming nativo | zh | Apache 2.0 (habitual) | PyTorch, ONNX |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo VoxNexus que permitan una comparacion cuantitativa con Whisper, Zipformer de k2/icefall o Paraformer. Las cifras de parametros y licencias de los modelos alternativos son aproximadas y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- El modelo solo soporta chino (zh); no se documenta soporte para otros idiomas ni code-switching.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluacion de robustez ante acentos, ruido o habla espontanea.
- Riesgo de alucinacion y errores de transcripcion inherente a todo modelo ASR, especialmente en audio ruidoso o dominios no vistos.
- Licencia propia (voxnexus-asr-community-1.0) y acceso restringido: es necesario aceptar condiciones en Hugging Face y revisar los terminos antes de cualquier uso comercial.
- Al ser un modelo de 28M, su precision sera previsiblemente inferior a la de modelos ASR de mayor tamano en condiciones dificiles; no se aportan metricas que lo confirmen.
- No se documentan mecanismos de puntuacion, normalizacion de texto ni diarizacion; podrian requerir componentes adicionales en produccion.
- El repo tiene pocas descargas (23) y likes (3), lo que sugiere poca validacion externa; conviene evaluarlo en el dominio objetivo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/voxnexusai/VoxNexus-ASR-zh-28M-v1
- sherpa-onnx (runtime compatible): https://github.com/k2-fsa/sherpa-onnx
- Zipformer (paper de referencia): https://arxiv.org/abs/2310.11230
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repos o demos especificos del modelo.
