# swedishembedded/sten-tts

## Resumen

Sten-TTS-1.7B es un modelo de sintesis de voz (text-to-speech) en sueco desarrollado por Swedish Embedded AB, con Martin Schröder como autor principal. Se trata de un fine-tune de Qwen/Qwen3-TTS-12Hz-1.7B-Base que anade el sueco como idioma principal manteniendo el ingles entrenado en paralelo, de modo que las palabras y nombres en ingles dentro de frases suecas conservan su pronunciacion original. El modelo incorpora 12 voces con nombre propio (6 femeninas y 6 masculinas) procedentes de 6 regiones de Suecia y genera audio a 24 kHz.

El modelo resuelve un problema concreto: la ausencia de opciones de TTS sueco de calidad que puedan desplegarse en servidores propios sin enviar texto de usuarios a servicios en la nube. Esta orientado a equipos de producto, servicios del sector publico y fabricantes de dispositivos que necesitan salida de voz en sueco o nordico con control sobre la infraestructura. Con 1.916 millones de parametros, se carga directamente en el paquete upstream `qwen-tts` sin conversion y se distribuye bajo licencia Apache-2.0.

La relevancia actual radica en su enfoque de entrenamiento eficiente: 420 horas de voz (194.769 enunciados) procesadas en 32 minutos sobre 11 GPU. En frases de test FLEURS sv_se nunca vistas durante el entrenamiento, la tasa de error de caracteres (CER) medida con un reconocedor automatico es de 0.064, frente a 0.102 del modelo base. El dataset de entrenamiento se publica abiertamente junto con los conjuntos de validacion, fuentes y licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (transformer para sintesis de voz, 12 Hz de frame rate), fine-tune de Qwen/Qwen3-TTS-12Hz-1.7B-Base |
| Parametros totales | 1.916.676.352 (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card menciona carga en bfloat16 y float32) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de audio | 24 kHz |
| Voces incluidas | 12 (6 femeninas, 6 masculinas) de 6 regiones de Suecia |
| Tamano del repositorio | 10.3 GB |
| Datos de entrenamiento | 420 horas de voz, 194.769 enunciados (dataset swedishembedded/sten-tts-voice) |
| Tiempo de entrenamiento | 32 minutos sobre 11 GPU |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-TTS, la arquitectura de sintesis de voz de la familia Qwen3 con una tasa de frames de 12 Hz. Es un fine-tune directo del checkpoint Qwen/Qwen3-TTS-12Hz-1.7B-Base, sobre el que se anade el sueco como idioma principal. El entrenamiento se realizo sobre 420 horas de habla (194.769 enunciados) recogidas en el dataset Sten-TTS Voice, que se publica junto con conjuntos de validacion, fuentes y licencias. El proceso completo se ejecuto en 32 minutos sobre 11 GPU, lo que indica un pipeline de entrenamiento altamente optimizado.

Una decision tecnica destacable es el entrenamiento bilingue paralelo: el ingles se mantiene activo durante el fine-tune, de forma que el modelo alterna correctamente entre pronunciacion sueca e inglesa segun el contexto de la frase. El modelo produce audio a 24 kHz y se carga sin conversion en el paquete upstream `qwen-tts` (probado con la version 0.1.1). La model card no detalla la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles.

## Capacidades

- Sintesis de voz en sueco con 12 voces con nombre propio, 6 femeninas y 6 masculinas, asociadas a 6 regiones de Suecia (Dalarna, Suecia central, Estocolmo, Gotemburgo, sur occidental y Norrland).
- Pronunciacion bilingue: las palabras y nombres en ingles dentro de frases suecas conservan su pronunciacion inglesa.
- Generacion de audio a 24 kHz.
- Seleccion de voz mediante el parametro `speaker` en Python o `voice` en la API HTTP.
- Seleccion explicita de idioma mediante el parametro `language`; es obligatorio enviar `"language": "swedish"`, ya que sin el el texto se pronuncia como ingles.
- Carga directa en el paquete `qwen-tts` sin conversion de pesos.
- Inferencia en GPU (bfloat16) y en CPU (float32).
- Servicio mediante API compatible con OpenAI a traves de la herramienta `brain` (endpoint `/v1/audio/speech`).
- No se documentan capacidades de clonacion de voz, control de emocion, tool calling ni razonamiento multi-paso; no disponibles.

## Casos de uso

- **Atencion al cliente automatizada en sueco**: el modelo puede generar respuestas habladas en sueco para sistemas de IVR o asistentes telefonicos, con la ventaja de que el texto del usuario no sale de la infraestructura propia. La seleccion entre 12 voces permite asignar una voz coherente a cada marca o canal.
- **Servicios publicos y accesibilidad**: lectura en voz alta de documentos oficiales, formularios o contenido web en sueco para personas con discapacidad visual, desplegado en servidores del propio organismo sin dependencia de la nube.
- **Locucion y doblaje de contenido**: generacion de narracion en sueco para videos, cursos online o audiolibros, con voces regionales que aportan variedad y permiten ajustar el registro al publico objetivo.
- **Integracion en dispositivos edge**: el modelo de 1.7B puede ejecutarse en CPU con float32 o en GPU consumer, lo que permite incorporar salida de voz sueca en dispositivos fisicos (quioscos, electrodomesticos, sistemas de navegacion) sin conexion a internet.
- **Prototipado rapido de productos de voz**: el despliegue mediante API compatible con OpenAI (`/v1/audio/speech`) permite sustituir un proveedor de TTS en la nube por este modelo sin cambiar el codigo de la aplicacion, facilitando pruebas y migraciones.
- **Contenido educativo y de aprendizaje de idiomas**: generacion de ejercicios de escucha en sueco con distintas voces y acentos regionales, aprovechando que el modelo mantiene la pronunciacion inglesa para terminos extranjeros.
- **Sistemas de megafonia y anuncios automatizados**: sintesis de anuncios en estaciones, aeropuertos o comercios con voces claras y regionalmente reconocibles, ejecutandose localmente.
- **Personalizacion de marca**: la propia empresa ofrece adaptar la voz de marca, anadir idiomas o dialectos y ajustar la pronunciacion de nombres de producto y terminologia especifica, lo que convierte al modelo en base para desarrollos a medida.

## Benchmarks y rendimiento

La model card proporciona la tasa de error de caracteres (CER) de un reconocedor automatico (Qwen/Qwen3-ASR-1.7B) transcribiendo cada clip generado a partir de una frase de test FLEURS sv_se no vista durante el entrenamiento. Se muestra el primer intento (semilla 1) sin seleccion posterior.

| Voz | Genero, region | CER |
|---|---|---|
| Axel | masculino, zona de Dalarna | 0.014 |
| Astrid | femenino, Suecia central | 0.072 |
| Erik | masculino, Suecia central | 0.000 |
| Linnea | femenino, zona de Estocolmo | 0.000 |
| Viktor | masculino, zona de Estocolmo | 0.029 |
| Elsa | femenino, zona de Gotemburgo | 0.000 |
| Oskar | masculino, zona de Gotemburgo | 0.014 |
| Maja | femenino, sur occidental | 0.216 |
| Nils | masculino, sur occidental | 0.000 |
| Signe | femenino, Norrland | 0.014 |
| Arvid | masculino, Norrland | 0.000 |
| Ingrid | femenino, zona de Dalarna | 0.007 |

Comparativa global frente al modelo base en el mismo conjunto de test FLEURS: CER de 0.064 para Sten-TTS frente a 0.102 para Qwen3-TTS-12Hz-1.7B-Base. No se han publicado resultados de otros benchmarks (MOS, similitud de hablante, WER) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con pesos en bfloat16, el modelo de 1.916 millones de parametros ocupa aproximadamente 3.8 GB solo en pesos; sumando activaciones y buffers de audio, se estima un uso de entre 5 y 8 GB de VRAM, aunque la cifra exacta no esta publicada.
- **GPU recomendadas**: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100, H100 o L40S para despliegues de produccion con concurrencia.
- **GPU consumer**: si cabe en tarjetas consumer con 8 GB o mas, como RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores.
- **CPU**: la model card indica que puede cargarse en CPU con `device_map="cpu", dtype=torch.float32`, aunque no se especifican latencias.
- **Opciones de despliegue**: paquete Python `qwen-tts` (version probada 0.1.1) con `soundfile`; servidor HTTP mediante la herramienta `brain` de Swedish Embedded, que expone una API compatible con OpenAI (`brain pull`, `brain serve --openai`) y endpoint `/v1/audio/speech`.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Voces | Licencia | Contexto | Rendimiento (CER en FLEURS sv_se) |
|---|---|---|---|---|---|---|
| Sten-TTS-1.7B | 1.7B | sv, en | 12 | Apache-2.0 | no disponible | 0.064 |
| Qwen3-TTS-12Hz-1.7B-Base (modelo base) | 1.7B | multilingue (sin sueco nativo) | no disponible | no disponible | no disponible | 0.102 |
| Alternativas de TTS sueco | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos de TTS especificos para sueco con los que comparar parametros, contexto o rendimiento. La unica comparacion documentada es frente al modelo base Qwen3-TTS, donde Sten-TTS mejora el CER de 0.102 a 0.064.

## Limitaciones y advertencias

- **Riesgo de alucinacion y errores de pronunciacion**: como todo modelo generativo de audio, puede producir pronunciaciones incorrectas en palabras poco frecuentes, nombres propios o terminos tecnicos; la model card recomienda adaptar la pronunciacion al dominio mediante fine-tune adicional.
- **Variabilidad entre voces**: el CER por voz oscila entre 0.000 y 0.216 (voz Maja), lo que indica que la calidad no es uniforme entre las 12 voces; conviene evaluar la voz concreta antes de usarla en produccion.
- **Idioma obligatorio**: si no se envia el parametro `"language": "swedish"`, el texto se pronuncia como ingles, lo que puede producir resultados no deseados en integraciones mal configuradas.
- **Cobertura limitada de idiomas**: solo sueco e ingles; no soporta otros idiomas nordicos ni castellano.
- **Sesgos**: no se documentan sesgos especificos, pero al entrenarse sobre 420 horas de habla de 6 regiones de Suecia, la representacion de acentos y hablantes fuera de esas regiones puede ser limitada.
- **Licencia**: Apache-2.0 permite uso comercial, pero el modelo base Qwen3-TTS puede tener condiciones adicionales que conviene revisar antes de un despliegue comercial.
- **Datos no disponibles**: no se publican especificaciones sobre cuantizacion, longitud de contexto, latencia ni throughput, lo que dificulta estimar costes de produccion con precision.
- **Dependencia de la herramienta `brain`**: el despliegue HTTP con API compatible con OpenAI se realiza mediante una herramienta propia de Swedish Embedded, no documentada en detalle en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swedishembedded/sten-tts
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/swedishembedded/sten-tts-voice
- Reconocedor usado para el CER: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Paper de referencia (arxiv:2305.18802): https://arxiv.org/abs/2305.18802
- LinkedIn del autor, Martin Schröder: https://www.linkedin.com/in/martinschroder/
- Contacto comercial: info@swedishembedded.com
