# vilassn/whispernote-models

## Resumen

WhisperNote models es un repositorio de archivos ONNX derivados de los modelos Whisper de OpenAI, publicado por el usuario vilassn. Su proposito no es entrenar un modelo nuevo, sino servir como espejo de los ficheros de reconocimiento de voz que la aplicacion Android WhisperNote descarga cuando Google Play no puede entregar sus paquetes de modelos. El repositorio incluye dos variantes: `tiny/`, descrita como modelo rapido, y `small/`, descrita como modelo preciso.

La relevancia practica es de infraestructura: permite a la aplicacion obtener los pesos en formato ONNX de forma directa desde Hugging Face, sin depender de la distribucion de Google Play. Los modelos base son Whisper de OpenAI, con el export a ONNX y los ficheros del modelo `small` procedentes del proyecto RTranslator de niedev, ambos bajo licencias permisivas (MIT y Apache-2.0 respectivamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para reconocimiento de voz) |
| Parametros totales | no disponible (variantes Whisper tiny y small; cifras exactas no indicadas en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen ficheros ONNX) |
| Idiomas soportados | no disponible en la model card (Whisper base es multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: redistribuye conversiones a ONNX de dos variantes de Whisper de OpenAI. Whisper es una arquitectura transformer encoder-decoder disenada para reconocimiento automatico del habla, entrenada originalmente por OpenAI con datos de audio y transcripciones a gran escala. La model card no aporta detalles sobre el proceso de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO.

La innovacion tecnica relevante aqui es el propio export a ONNX, que permite ejecutar la inferencia en entornos Android mediante runtimes compatibles con ONNX. Los ficheros de la variante `small` provienen del proyecto RTranslator de niedev, que documenta el enfoque de exportacion. El tamano total del repositorio es de 0.4 GB, coherente con la inclusion de dos variantes de Whisper en formato ONNX.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante Whisper.
- Dos perfiles de rendimiento: `tiny/` orientado a velocidad y `small/` orientado a precision.
- Ejecucion local en Android a traves de ONNX, sin depender de Google Play para la entrega de modelos.
- Capacidades multilingues heredadas de Whisper (la model card no detalla la lista de idiomas).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de voz en la aplicacion WhisperNote: el modelo se descarga directamente desde Hugging Face cuando Google Play no puede entregar los paquetes de modelos, garantizando la disponibilidad de la funcion de dictado.
- Dictado offline en dispositivos Android: al ejecutarse en ONNX localmente, permite transcribir audio sin conexion y sin enviar datos a servidores externos.
- Seleccion de modelo segun recursos del dispositivo: `tiny/` para telefonos con poca memoria o requisitos de baja latencia, y `small/` para dispositivos con mas recursos que priorizan precision.
- Integracion en pipelines de transcripcion en servidor: los ficheros ONNX pueden cargarse con runtimes como ONNX Runtime para procesar lotes de audio en entornos con CPU.
- Aplicaciones de accesibilidad: transcripcion de voz a texto en tiempo real para usuarios con dificultades de escritura, ejecutada integramente en el dispositivo.
- Prototipado de funciones de voz en apps Android: el repositorio ofrece un punto de descarga estable y versionado de los pesos ONNX para equipos que desarrollan sobre WhisperNote.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al tratarse de variantes Whisper tiny y small en ONNX, el consumo es reducido y apto para ejecucion en CPU.
- GPU recomendadas: no disponible; el uso previsto es en dispositivos Android y entornos ONNX Runtime, no en GPUs de datacenter.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna, aunque el caso de uso principal es CPU movil.
- Opciones de despliegue: ONNX Runtime (incluido en Android), y cualquier runtime compatible con ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WhisperNote models (`tiny/`, `small/`) | no disponible | no disponible | ONNX | Apache-2.0 | Hugging Face (vilassn/whispernote-models) |
| Whisper de OpenAI (original) | tiny y small (cifras exactas no indicadas aqui) | no disponible | PyTorch / safetensors | MIT | Hugging Face (openai/whisper-*) |
| RTranslator (niedev) | no disponible | no disponible | ONNX y otros | Apache-2.0 | GitHub (niedev/RTranslator) |

La diferencia principal frente a Whisper original es el formato: este repositorio ofrece exclusivamente ficheros ONNX listos para Android, mientras que OpenAI distribuye los pesos en formato PyTorch. Frente a RTranslator, el repositorio de vilassn actua como espejo de los ficheros `small` y anade una variante `tiny` propia.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado por el autor; es una redistribucion de conversiones ONNX de Whisper, por lo que hereda las limitaciones de Whisper (alucinaciones en audio ruidoso o silencioso, sesgos del dataset original).
- La model card no especifica la lista de idiomas soportados ni la longitud de contexto; hay que consultar la documentacion de Whisper original para esos datos.
- No hay informacion sobre cuantizacion ni sobre el proceso exacto de conversion a ONNX de la variante `tiny`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.
- Aunque la licencia es Apache-2.0, los modelos base de Whisper son MIT y los ficheros `small` provienen de RTranslator (Apache-2.0); conviene conservar las atribuciones indicadas en la model card al redistribuir.
- No se documentan benchmarks ni metricas de calidad, por lo que no es posible evaluar el impacto del export a ONNX en la precision de transcripcion.

## Enlaces

- Hugging Face: https://huggingface.co/vilassn/whispernote-models
- RTranslator (niedev): https://github.com/niedev/RTranslator
- Whisper de OpenAI (referencia de los modelos base): https://github.com/openai/whisper
