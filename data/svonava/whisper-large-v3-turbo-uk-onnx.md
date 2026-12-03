# svonava/whisper-large-v3-turbo-uk-onnx

## Resumen

`svonava/whisper-large-v3-turbo-uk-onnx` es una conversión a ONNX y cuantización del modelo de reconocimiento automático del habla `ihnatov-yuri/whisper-large-v3-turbo-uk`, que a su vez es un ajuste fino de `openai/whisper-large-v3-turbo` sobre ucraniano. El objetivo de esta conversión es hacer viable la inferencia en el navegador mediante WebGPU y WebAssembly con Transformers.js y ONNX Runtime Web, algo que el repositorio original no ofrecía (solo publicaba pesos PyTorch y Core ML).

El modelo resuelve el problema de transcribir audio en ucraniano (con soporte secundario de inglés) sin necesidad de servidor ni backend de GPU: todo el pipeline se ejecuta en el cliente. La conversión fragmenta los tensores en ficheros `.onnx_data` de menos de 256 MB para sortear los límites de carga de los navegadores y mantiene las capas de alineación de atención cruzada en los índices 2 y 3, lo que permite obtener marcas de tiempo a nivel de palabra.

Es relevante para desarrolladores que necesitan ASR multilingüe (ucraniano/inglés) en aplicaciones web con privacidad por diseño, sin coste de infraestructura y con latencia local. El repositorio ocupa 1,6 GB y ofrece variantes cuantizadas específicas para WebGPU (`q4f16`) y para CPU/WASM (`uint8` en el encoder y `q4` en el decoder).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | q4f16 (WebGPU), uint8 (encoder WASM), q4 (decoder WASM) |
| Idiomas soportados | ucraniano (uk), ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (con shards `.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper large-v3-turbo, un transformer encoder-decoder con atención estándar (no usa atención lineal ni SSM). La variante "turbo" de OpenAI reduce el número de capas del decoder respecto a large-v3 para acelerar la inferencia. Esta ficha corresponde exclusivamente a la exportación ONNX; el ajuste fino sobre ucraniano lo realizó Yuri Ihnatov partiendo de `openai/whisper-large-v3-turbo`.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset de ajuste fino ni si se aplicaron técnicas de RLHF o DPO (Whisper es un modelo supervisado de ASR, no un modelo de lenguaje con alineamiento por preferencias). La innovación técnica de este repositorio es la propia conversión: sharding de tensores por debajo de 256 MB, preservación de las capas de alineación de atención cruzada `[2, 3]` para timestamps por palabra y publicación de variantes cuantizadas separadas para WebGPU y WASM.

## Capacidades

- Transcripción de voz a texto en ucraniano e inglés.
- Traducción de voz (tarea `translate` de Whisper, según la API de Transformers.js) hacia inglés.
- Marcas de tiempo a nivel de palabra (`return_timestamps: "word"`), gracias a las capas de alineación preservadas.
- Ejecución en cliente: WebGPU (navegador con soporte de GPU) o WASM/CPU (compatibilidad amplia).
- Procesamiento por segmentos de audio de hasta 30 segundos por ventana, con encadenamiento para audios más largos.
- No soporta tool calling ni function calling: es un modelo puramente de ASR.
- No dispone de modo de razonamiento ni capacidades de visión o audio más allá de la transcripción.

## Casos de uso

- Subtitulado en ucraniano en el navegador: integración en un editor web que transcribe audio subido por el usuario y genera subtítulos con timestamps por palabra, sin enviar el audio a ningún servidor.
- Transcripción de reuniones con privacidad por diseño: aplicación de escritorio o web (Electron, PWA) que procesa el audio localmente con la variante WebGPU `q4f16`, evitando el envío de datos sensibles a la nube.
- Herramientas de accesibilidad: dictado y subtitulado en vivo para hablantes de ucraniano en entornos educativos o institucionales, con despliegue en CPU/WASM (`uint8` + `q4`) para equipos sin GPU.
- Procesamiento por lotes en el cliente: aplicaciones de periodismo o investigación que transcriben entrevistas en ucraniano sin coste de API, aprovechando la ejecución local.
- Prototipado rápido en Transformers.js: validación de pipelines ASR en demos web y notebooks sin necesidad de montar infraestructura de inferencia.
- Traducción de audio ucraniano a texto en inglés: uso de la tarea `translate` de Whisper para generar borradores de traducción en flujos de documentación o archivo.
- Filtrado y búsqueda de contenido: indexación de archivos de audio en aplicaciones de archivo digital, generando transcripciones buscables con marcas de tiempo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas WER, MMLU, HumanEval ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por tamaño de ficheros, la variante WebGPU `q4f16` suma aproximadamente 573 MB de pesos (encoder ~353 MB y decoder ~220 MB), y la variante WASM `uint8`/`q4` ronda los 968 MB (encoder ~615 MB y decoder ~358 MB).
- GPU recomendadas: cualquier GPU integrada o dedicada accesible desde WebGPU en el navegador (no se especifican modelos concretos como A100, H100 o RTX 4090, ya que el destino es el cliente).
- Cabe en GPU de consumo: sí, al estar diseñado para navegador y ejecución en cliente; no requiere GPU de datacenter.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con ONNX Runtime Web, en modo WebGPU o WASM/CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| svonava/whisper-large-v3-turbo-uk-onnx | no disponible | ventana de 30 s por segmento | uk, en | MIT | ONNX (q4f16, uint8, q4) | Hugging Face, transformers.js |
| ihnatov-yuri/whisper-large-v3-turbo-uk | no disponible | ventana de 30 s por segmento | uk, en | MIT | PyTorch, Core ML | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | ventana de 30 s por segmento | multilingüe | MIT | PyTorch, safetensors | Hugging Face, OpenAI API |

La comparativa se limita a la familia Whisper porque la información disponible no incluye otros modelos ASR comparables con datos verificables. Las diferencias clave son el formato (ONNX frente a PyTorch/Core ML), el destino de ejecución (navegador frente a servidor) y la especialización lingüística (ajuste fino en ucraniano frente al modelo multilingüe original).

## Limitaciones y advertencias

- El modelo está especializado en ucraniano e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación en ASR: Whisper puede generar texto plausible en segmentos con silencio, ruido o audio de baja calidad.
- Ventana de audio de 30 segundos por segmento; audios largos requieren segmentación y encadenamiento, con posible pérdida de contexto entre segmentos.
- No es un modelo de lenguaje general: no soporta tool calling, agentes ni razonamiento multi-paso.
- La licencia MIT permite uso comercial, pero la model card advierte que el modelo se ofrece "tal cual", sin garantías, y que el usuario debe evaluar la idoneidad de su uso (especialmente el comercial).
- La conversión ONNX puede introducir pequeñas diferencias numéricas respecto a los pesos PyTorch originales por la cuantización (q4, q4f16, uint8).
- El tamaño del repositorio (1,6 GB) y el sharding en múltiples ficheros pueden complicar la carga en entornos con límites de red o almacenamiento.
- No se han publicado evaluaciones de sesgo ni métricas de calidad (WER) para esta conversión concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/svonava/whisper-large-v3-turbo-uk-onnx
- Modelo base (ajuste fino ucraniano): https://huggingface.co/ihnatov-yuri/whisper-large-v3-turbo-uk
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Sitio del autor del ajuste fino: https://ihnatov.nl
