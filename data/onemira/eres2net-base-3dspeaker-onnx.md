# onemira/eres2net-base-3dspeaker-onnx

## Resumen

eres2net-base-3dspeaker-onnx es un espejo sin modificaciones del modelo de reconocimiento de hablante (speaker verification) ERes2Net-Base entrenado por 3D-Speaker y distribuido originalmente a traves de ModelScope por el grupo iic. No es un modelo de lenguaje: es un extractor de embeddings de voz (voiceprints) que convierte segmentos de audio de 16 kHz en vectores compactos que permiten verificar la identidad de un hablante o agrupar intervenciones de la misma persona en una reunion. El repositorio lo publica onemira como artefacto ONNX byte a byte identico al original, con el unico proposito de integrarlo en su pipeline local de transcripcion y diarizacion.

La relevancia de esta ficha es acotada: se trata de un artefacto de infraestructura para procesamiento de voz en local, no de un modelo generativo. Su utilidad practica reside en que el formato ONNX permite ejecutarlo con ONNX Runtime en macOS, Windows e iOS sin dependencias de nube, y en que la licencia Apache 2.0 del modelo upstream facilita su redistribucion. El tamano del fichero de pesos es de 39.593.761 bytes (aproximadamente 39,6 MB), lo que lo hace apto para dispositivos de consumo.

La model card no aporta informacion sobre arquitectura interna, numero de parametros, datos de entrenamiento ni benchmarks; toda la documentacion disponible se limita a la procedencia, el rol en el pipeline y los enlaces al modelo original en ModelScope y a la release de sherpa-onnx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings de hablante; la denominacion ERes2Net sugiere red residual con atencion, sin confirmar en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesa segmentos de audio, no texto) |
| Tipos de cuantizacion | no disponible; se distribuye un unico fichero ONNX de 39.593.761 bytes |
| Idiomas soportados | no disponibles en la model card; el modelo upstream se denomina `zh-cn`, lo que sugiere entrenamiento principal en chino mandarin |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna en la model card proporcionada. El nombre del modelo upstream (`speech_eres2net_base_sv_zh-cn_3dspeaker_16k`) indica que se trata de una variante base de ERes2Net para speaker verification, entrenada sobre el corpus 3D-Speaker y operando a una frecuencia de muestreo de 16 kHz. La model card no detalla el numero de tokens de audio, la composicion del dataset, ni si se emplearon tecnicas de aumento de datos o funciones de perdida especificas (por ejemplo, AAM-Softmax), por lo que estos datos deben considerarse no disponibles.

La innovacion tecnica relevante en este repositorio no esta en el modelo sino en su empaquetado: la conversion a ONNX distribuida por sherpa-onnx permite ejecutar la inferencia con ONNX Runtime en CPU sin necesidad de framework de deep learning completo. El autor declara explicitamente que no se han modificado pesos ni metadatos y que se conservan las notas de licencia y procedencia (`LICENSE`, `LICENSE.sherpa-onnx`, `source-metadata.json`).

## Capacidades

- Extraccion de embeddings de hablante (voiceprints) a partir de audio de 16 kHz.
- Verificacion de hablante: comparacion de dos embeddings mediante similitud coseno para decidir si pertenecen a la misma persona.
- Diarizacion de hablantes: agrupamiento (clustering) de segmentos de audio para separar participantes recurrentes en una reunion, entrevista o llamada.
- Ejecucion local en dispositivo mediante ONNX Runtime, sin subida obligatoria a la nube.
- Integracion en pipelines de reconocimiento de voz como etapa previa o posterior a la transcripcion.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modos de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Diarizacion de reuniones: se extrae un embedding por segmento de voz y se agrupan los vectores para etiquetar quien habla en cada intervencion, lo que permite generar actas con atribucion de turnos sin procesar el audio en servidores externos.
- Identificacion de participantes recurrentes: almacenando los voiceprints de los asistentes habituales, el sistema puede reconocer automaticamente a la misma persona en reuniones posteriores y evitar reetiquetados manuales.
- Grabadoras de voz personales: en dispositivos como la OneMira C1, el modelo separa hablantes en grabaciones de campo o entrevistas y asocia cada fragmento al interlocutor correcto antes de la transcripcion.
- Transcripcion con etiquetas de hablante en local: combinado con un ASR offline, permite producir transcripciones anotadas con interlocutor en macOS, Windows o iOS sin cuota de minutos ni conexion.
- Verificacion de identidad por voz en aplicaciones de acceso: comparar el embedding de una muestra con el voiceprint registrado del usuario para un control de acceso de baja criticidad ejecutado en el propio dispositivo.
- Analisis forense o de calidad de audio: agrupar fragmentos de una grabacion larga por hablante para localizar rapidamente las intervenciones de una persona concreta.
- Preprocesado para pipelines de subtitulado: separar hablantes antes de generar subtitulos con colores o etiquetas por interlocutor en herramientas de edicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de EER (equal error rate), accuracy de verificacion ni comparaciones con otros modelos de speaker embedding.

## Requisitos de hardware

- VRAM estimada: no disponible; el fichero ONNX ocupa unos 39,6 MB, por lo que la inferencia cabe holgadamente en memoria de cualquier dispositivo moderno.
- GPU recomendadas: no se especifican; el modelo esta pensado para ONNX Runtime en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede acelerar la inferencia si se configura el provider CUDA de ONNX Runtime, aunque no hay datos publicados de rendimiento.
- Cabe en GPU de consumo: si, y tambien en CPU de portatiles y telefonos; el tamano del artefacto lo hace apto para ejecucion en dispositivo.
- Opciones de despliegue: ONNX Runtime (runtime local declarado en la model card); sherpa-onnx como distribuidor del modelo convertido; integracion en aplicaciones de escritorio y moviles de OneMira.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La model card no incluye comparaciones con otros modelos de speaker embedding (por ejemplo, ECAPA-TDNN, CAM++, WavLM-based speaker models) ni datos de rendimiento que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a instrucciones; cualquier uso fuera de la extraccion de embeddings de hablante es inadecuado.
- El modelo upstream esta etiquetado como `zh-cn`; su rendimiento en otros idiomas o en audio con acentos marcados no esta documentado y podria degradarse.
- La model card no documenta sesgos demograficos, de genero o de edad en los embeddings; en produccion conviene auditar la tasa de error por subgrupos.
- Riesgo de confusion entre hablantes con voces similares o en audio con ruido, reverberacion o solapamiento de turnos; no hay metricas publicadas que cuantifiquen este riesgo.
- Es un espejo no oficial: la procedencia se documenta y se conservan las licencias, pero el autor declara que no existe respaldo del publicador original.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse `LICENSE`, `LICENSE.sherpa-onnx`, los metadatos embebidos y el aviso de procedencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre este artefacto concreto.
- El uso de voiceprints biometricos puede estar sujeto a normativa de proteccion de datos (RGPD) y requiere consentimiento y medidas de seguridad adecuadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemira/eres2net-base-3dspeaker-onnx
- Modelo upstream en ModelScope: https://modelscope.cn/models/iic/speech_eres2net_base_sv_zh-cn_3dspeaker_16k
- Distribucion original ONNX (sherpa-onnx): https://github.com/k2-fsa/sherpa-onnx/releases/download/speaker-recongition-models/3dspeaker_speech_eres2net_base_sv_zh-cn_3dspeaker_16k.onnx
- Producto OneMira C1: https://onemira.com/products/c1
- OneMira C1 en Amazon US: https://www.amazon.com/dp/B0HM6YDLJ4
- Comparativas de grabadoras de voz con IA: https://onemira.com/compare
- Guia de grabadoras sin suscripcion: https://onemira.com/ai-voice-recorder-without-subscription
- Dataset de TCO de grabadoras de voz: https://huggingface.co/datasets/onemira/ai-voice-recorder-without-subscription-2026
- Servidor MCP OKF Wiki: https://github.com/onemira-space/okf-wiki-mcp
- Registro oficial de MCP: https://registry.modelcontextprotocol.io/v0.1/servers?search=okf-wiki-mcp
- Validador de Markdown OKF: https://www.npmjs.com/package/okf-markdown
- Tarjeta del servidor MCP: https://onemira.com/.well-known/mcp/server-card.json
- Plantillas de actas de reunion: https://onemira.com/meeting-minutes-templates
