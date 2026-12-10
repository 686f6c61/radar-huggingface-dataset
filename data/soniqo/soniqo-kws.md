# soniqo/soniqo-kws

## Resumen

Soniqo KWS v1 es un clasificador de palabras clave (keyword spotting o detección de wake word) desarrollado por Soniqo, diseñado para reconocer localmente las activaciones "Hey Soniqo", "Hi Soniqo" y "Hello Soniqo". Se trata de una red convolucional temporal pequena (temporal convolutional network, TCN) entrenada desde cero, con el preprocesado log-mel fijado dentro del propio grafo del modelo. No depende de embeddings acusticos preentrenados compartidos, lo que simplifica su despliegue en dispositivos.

El modelo se distribuye en formatos CoreML y ONNX, lo que lo orienta a inferencia en el dispositivo (on-device), especialmente en iOS, aunque el formato ONNX permite usarlo en otras plataformas. Esta pensado como un componente experimental de activacion por voz y no como un sistema de reconocimiento de voz general.

La relevancia actual radica en la demanda de wake-word detection privada y de baja latencia que no requiera enviar audio a la nube. No obstante, su licencia restrictiva (todos los derechos reservados), su naturaleza experimental y la ausencia de datos publicos de entrenamiento y benchmarks limitan seriamente su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional temporal (TCN) con preprocesado log-mel fijado en el grafo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador de audio, no modelo generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | soniqo-all-rights-reserved (todos los derechos reservados) |
| Formato de pesos | CoreML y ONNX |

## Arquitectura y entrenamiento

El modelo es una red convolucional temporal de pequeno tamano entrenada desde cero. Incorpora el preprocesado log-mel dentro del propio grafo, de modo que la entrada es audio en bruto y el modelo gestiona internamente la extraccion de caracteristicas. No utiliza embeddings acusticos preentrenados compartidos con otros sistemas, lo que reduce dependencias externas y facilita el despliegue autonomo en el dispositivo.

El entrenamiento se realizo con voz sintetica generada por VoxCPM2, un modelo de sintesis de voz que no forma parte de esta distribucion. Las pronunciaciones objetivo incluyen variantes como "со́нико" y "сони́ко" (notacion cirilica en la model card), y se indica explicitamente que "Soniqo" a secas y "Okay Soniqo" no son activaciones previstas. El codigo de entrenamiento, el audio y los datasets son privados y no se incluyen. No se especifica el numero de tokens, horas de audio ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Deteccion de las wake words "Hey Soniqo", "Hi Soniqo" y "Hello Soniqo".
- Clasificacion binaria de activacion sobre audio en bruto con preprocesado log-mel integrado.
- Inferencia local en el dispositivo mediante CoreML (iOS) y ONNX (multiplataforma).
- Modelo de pequeno tamano orientado a baja latencia y bajo consumo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es multilingue: solo contempla ingles (con pronunciaciones objetivo indicadas).
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Activacion por voz en aplicaciones iOS: el modelo CoreML puede integrarse en una app nativa para despertar el asistente sin enviar audio a servidores, aprovechando el preprocesado log-mel embebido para reducir codigo de integracion.
- Deteccion de wake word en dispositivos embebidos: la version ONNX permite ejecutar el clasificador en placas con recursos limitados, manteniendo la privacidad del audio capturado por el microfono.
- Prototipado de asistentes de voz locales: util como primer componente de un pipeline que, tras la activacion, derive el audio a un modelo de reconocimiento de voz y a un LLM.
- Evaluacion de tecnicas de KWS con datos sinteticos: sirve como referencia experimental para comparar el uso de voz sintetica (VoxCPM2) frente a grabaciones reales en la deteccion de wake words.
- Control por voz en entornos de baja conectividad: al ejecutarse en el dispositivo, permite activar funciones sin conexion de red.
- Investigacion sobre robustez de pronunciaciones: las variantes "Hey/Hi/Hello Soniqo" y las pronunciaciones indicadas permiten estudiar la tolerancia del clasificador a distintas formas de articulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (modelo de audio de pequeno tamano; no se especifican parametros ni huella de memoria).
- GPU recomendadas: no disponible; al ser un modelo on-device, no requiere GPU dedicada.
- Compatibilidad con GPU de consumo: no disponible; el despliegue previsto es en CPU/Neural Engine via CoreML u ONNX Runtime.
- Opciones de despliegue: CoreML (iOS, con posible uso de Neural Engine) y ONNX Runtime (multiplataforma).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Soniqo KWS v1 | TCN de keyword spotting | Audio en bruto con log-mel integrado | Todos los derechos reservados | CoreML y ONNX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo califica como experimental, sin garantias de robustez en produccion.
- Licencia restrictiva: "soniqo-all-rights-reserved" no concede derechos amplios de reutilizacion ni redistribucion; el uso comercial requiere autorizacion expresa del titular.
- Entrenamiento con voz sintetica: el uso exclusivo de audio generado por VoxCPM2 puede reducir la generalizacion a voces, acentos y condiciones acusticas reales.
- Sin datos de entrenamiento publicos: codigo, audio y datasets son privados, lo que impide auditar sesgos o composicion del corpus.
- Solo ingles: no se contemplan otros idiomas ni variantes linguisticas.
- Activaciones limitadas: "Soniqo" a secas y "Okay Soniqo" no estan previstas como activaciones, lo que puede generar falsos negativos en uso real.
- Riesgo de falsos positivos y negativos no cuantificado: no hay benchmarks publicados que permitan estimar tasas de error.
- Soporte limitado: solo 9 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soniqo/soniqo-kws
