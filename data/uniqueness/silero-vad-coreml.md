# Uniqueness/silero-vad-coreml

## Resumen

`Uniqueness/silero-vad-coreml` es un espejo (mirror) sin modificaciones del modelo Silero VAD v6.2.1 en formato Core ML, concretamente el fichero `silero-vad-unified-256ms-v6.2.1.mlmodelc` junto con su `config.json`, copiado del repositorio `FluidInference/silero-vad-coreml` en la revisión `b419383c55c110e2c9271fa6ee0ea83d03c70d96`. El modelo original lo desarrolla el Silero Team y la conversión a Core ML corre a cargo de FluidInference.

Se trata de un detector de actividad de voz (VAD, Voice Activity Detection) pensado para ejecutarse en el runtime FluidAudio mediante la clase `VadManager`. Su relevancia práctica es acotada: no es un modelo generativo ni de lenguaje, sino un componente auxiliar que segmenta audio en tramos con y sin habla, con una ventana unificada de 256 ms. El repositorio existe para que una aplicación pueda descargar el artefacto sin depender del repositorio upstream, y el autor publica un `MANIFEST.json` con el tamaño y el hash SHA-256 de cada fichero para verificar la integridad.

El repositorio no incluye parámetros, longitud de contexto ni idiomas en el sentido habitual de un modelo de lenguaje: es un clasificador de audio binario. El tamaño del repo figura como 0.0 GB en los metadatos de Hugging Face, lo que sugiere que los pesos no están indexados o que el artefacto es de muy pequeño tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para deteccion de actividad de voz (VAD), empaquetada en Core ML; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de audio unificada de 256 ms segun el nombre del artefacto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el VAD detecta actividad de voz, no transcribe ni depende de idioma) |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlmodelc`, directorio compilado) acompanado de `config.json` y `MANIFEST.json` |

## Arquitectura y entrenamiento

El repositorio contiene una copia sin modificar del artefacto `silero-vad-unified-256ms-v6.2.1.mlmodelc`, que es la version 6.2.1 del detector Silero VAD convertida a Core ML. La nomenclatura "unified 256 ms" indica una ventana de analisis unificada de 256 milisegundos, lo que determina la granularidad temporal de las decisiones de actividad de voz. La arquitectura interna de la red, el numero de capas, los parametros y el proceso de entrenamiento (dataset, horas de audio, estrategia de etiquetado) no se detallan en la informacion disponible.

El modelo original lo desarrolla el Silero Team y se distribuye bajo licencia MIT; la conversion a Core ML la realiza FluidInference. El autor del espejo indica explicitamente que no ha modificado el artefacto y que publica un `MANIFEST.json` con el tamano y el SHA-256 de cada fichero, lo que permite auditar la correspondencia con el upstream. No se menciona ningun proceso de ajuste fino, RLHF ni innovacion tecnica adicional en la model card.

## Capacidades

- Deteccion de actividad de voz (VAD) sobre flujo de audio, con ventana unificada de 256 ms.
- Segmentacion de audio en tramos con y sin habla, apta para preprocesado de pipelines de reconocimiento automatico del habla.
- Ejecucion en el runtime FluidAudio a traves de `VadManager`, orientado a entornos Apple con Core ML.
- Verificacion de integridad del artefacto mediante `MANIFEST.json` (tamano y SHA-256 por fichero).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente.
- No se documentan capacidades multilingues ni modo de razonamiento; el VAD no depende del idioma del habla.

## Casos de uso

- Preprocesado de audio para ASR en aplicaciones Apple: el modelo se integra via FluidAudio `VadManager` y filtra silencios antes de enviar audio a un motor de reconocimiento, reduciendo computo y falsos positivos.
- Deteccion de turnos de palabra en asistentes de voz: con ventana de 256 ms, el VAD marca inicio y fin de intervencion del usuario, lo que permite activar el reconocimiento solo cuando hay habla.
- Grabacion activada por voz en apps de notas: el detector dispara la grabacion al detectar actividad y la detiene tras un periodo de silencio, ahorrando almacenamiento y bateria.
- Moderacion y analisis de llamadas: segmentar grabaciones largas en tramos con voz para alimentar un pipeline de transcripcion y analitica sin procesar silencios.
- Telefonia VoIP y reuniones: eliminacion de tramos mudos en la transmision o en el almacenamiento, con la ventana de 256 ms como unidad de decision.
- Control de calidad de datasets de audio: descartar automaticamente ficheros o segmentos sin habla antes de entrenar o evaluar modelos de voz.
- Ahorro energetico en dispositivos: mantener el motor de reconocimiento en reposo hasta que el VAD confirme actividad de voz, reduciendo el consumo en movil y portatil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto es un `.mlmodelc` de deteccion de voz y los metadatos del repo indican 0.0 GB, por lo que su huella es muy reducida.
- GPU recomendadas: no disponible; al estar en formato Core ML, el destino natural son dispositivos Apple (Mac con Apple Silicon, iPhone, iPad) con aceleracion por Neural Engine o GPU.
- Cabe en hardware consumer: si, en equipos Apple compatibles con Core ML; no se documentan requisitos para GPU NVIDIA o AMD.
- Opciones de despliegue: runtime FluidAudio (`VadManager`) sobre Core ML; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Ventana / contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Uniqueness/silero-vad-coreml | VAD (espejo) | 256 ms | MIT | Core ML | Hugging Face (espejo) |
| FluidInference/silero-vad-coreml | VAD (upstream) | 256 ms | MIT | Core ML | Hugging Face |
| Silero VAD (snakers4/silero-vad) | VAD original | no disponible en la informacion | MIT | PyTorch / ONNX | GitHub |

La comparativa se limita a variantes del mismo modelo: el espejo de Uniqueness replica el artefacto de FluidInference, que a su vez convierte el Silero VAD original del Silero Team. No se dispone de datos de rendimiento para comparar con otros detectores de actividad de voz.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: cualquier correccion o actualizacion depende de que el autor resincronice con el upstream `FluidInference/silero-vad-coreml`.
- El repositorio no documenta parametros, arquitectura interna ni datos de entrenamiento, lo que dificulta evaluar su comportamiento fuera de los casos previstos.
- La ventana unificada de 256 ms fija la granularidad temporal; no se documenta el comportamiento en audio de muy baja latencia ni en solapamientos de habla.
- El VAD no transcribe ni identifica hablantes; solo indica presencia de voz, por lo que puede confundir musica, ruido o respiraciones con habla.
- La licencia MIT permite uso comercial, pero conviene conservar el aviso de copyright y verificar la licencia del artefacto upstream.
- Al estar en formato Core ML, el despliegue fuera del ecosistema Apple requiere conversion adicional.
- No se han publicado benchmarks ni metricas de precision/recall en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Uniqueness/silero-vad-coreml
- Upstream Core ML: https://huggingface.co/FluidInference/silero-vad-coreml
- Runtime FluidAudio: https://github.com/FluidInference/FluidAudio
- Silero VAD original: https://github.com/snakers4/silero-vad
