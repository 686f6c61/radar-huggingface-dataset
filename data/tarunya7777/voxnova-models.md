# Tarunya7777/voxnova-models

## Resumen

VOXNOVA models (BHASHA AI 2.0) es un conjunto de modelos ONNX y CTranslate2publicados por el usuario de Hugging Face Tarunya7777, desarrollados como base del prototipo de voz a accion BHASHA AI 2.0 (AICUXORA 2027, PS-02: reconocimiento de intenciones a partir de habla con mezcla de codigos). El repositorio agrupa un modelo conjunto de clasificacion de intenciones y extraccion de slots (NLU) basado en `google/muril-base-cased`, y varios modelos de reconocimiento automatico del habla basados en Whisper small adaptados al kannada, hindi y telugu.

El problema que resuelve es el procesamiento de habla code-mixed (Kanglish, Hinglish, Tenglish) en idiomas indios, un escenario poco cubierto por los modelos multilingues genericos. El NLU se distribuye en version ONNX con cuantizacion de 4 bits solo de pesos, y los modelos ASR en CTranslate2 int8, lo que reduce el peso del repositorio a 2,1 GB y facilita el despliegue en entornos con recursos limitados.

Es relevante ahora por su enfoque especifico en interacciones de voz con mezcla de idiomas y por su licencia Apache 2.0 en todos los componentes derivados, aunque el proyecto es muy reciente (creado el 19 de diciembre de 2026), sin descargas ni likes registrados y sin resultados de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer (MuRIL base) para NLU conjunto de intencion y slots; Whisper small (encoder-decoder Transformer) para ASR |
| Parametros totales | No disponible (MurIL base y Whisper small; cifras exactas no publicadas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX 4-bit weight-only (NLU); CTranslate2 int8 (ASR) |
| Idiomas soportados | Kannada (kn), telugu (te), hindi (hi), ingles (en); habla code-mixed (Kanglish, Hinglish, Tenglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX y CTranslate2; tamano total del repositorio 2,1 GB |

## Arquitectura y entrenamiento

El componente NLU (`voxnova-nlu` y `voxnova-nlu-newtypes`) es un modelo conjunto de intencion y slots derivado de `google/muril-base-cased`, un encoder Transformer preentrenado con tecnicas de enmascaramiento especificas de idiomas indios. La variante `voxnova-nlu-newtypes` amplia el espacio de intenciones a 17 tipos de peticion (anade compras, peliculas, mensajes, medios y controles de Windows) y solo se consulta cuando se detecta una palabra de aplicacion o dispositivo. Ambos se entrenaron sobre datos sinteticos de Kanglish, Hinglish y Tenglish y se exportaron a ONNX con cuantizacion de 4 bits solo de pesos.

El componente ASR incluye `voxnova-whisper-kn-ct2` (kannada) y `voxnova-whisper-hi-ct2` (hindi), afinados con LoRA sobre `vasista22/whisper-kannada-small` y `vasista22/whisper-hindi-small`, respectivamente. El ajuste de kannada uso el dataset AI4Bharat IndicVoices con aumento de ruido de calle; el de hindi uso Google FLEURS. Ambos se convirtieron a CTranslate2 int8. Se incluyen tambien `whisper-telugu-small-ct2` y `whisper-hindi-small-ct2` como respaldo cuando no hay un afinado disponible. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en kannada, hindi y telugu, con soporte para habla con ruido de calle en el modelo de kannada.
- Clasificacion de intenciones y extraccion de slots en una sola pasada sobre texto transcrito.
- Manejo de habla code-mixed (Kanglish, Hinglish, Tenglish).
- Clasificacion ampliada a 17 tipos de peticion en la variante `voxnova-nlu-newtypes`, con activacion condicionada por palabras de aplicacion o dispositivo.
- Despliegue ligero mediante ONNX (4-bit) y CTranslate2 int8, sin necesidad de GPU de gran formato.
- No se documentan capacidades de generacion de texto abierta, razonamiento multi-paso, tool calling, agentes ni vision.

## Casos de uso

- Asistentes de voz para dispositivos: el pipeline ASR transcribe una orden en hindi o kannada y el NLU extrae la intencion y los slots (por ejemplo, aplicacion, accion, objeto) para ejecutar comandos en el dispositivo.
- Control de aplicaciones de escritorio en Windows: la variante `voxnova-nlu-newtypes` cubre intenciones de control de Windows, medios, mensajes y compras, activandose solo al detectar palabras clave de dispositivo o aplicacion.
- Atencion al cliente en mercados indios: permite interpretar consultas habladas mezclando ingles con hindi, kannada o telugu, algo frecuente en usuarios bilingues.
- Aplicaciones de accesibilidad: dictado y ejecucion de ordenes por voz para usuarios con dificultades motrices, desplegando los modelos ONNX/CT2 en dispositivos de bajo consumo.
- Prototipos de investigacion sobre habla code-mixed: el conjunto sirve como linea base reproducible con licencia Apache 2.0 para experimentar con NLU y ASR en escenarios Kanglish, Hinglish y Tenglish.
- Integracion en edge devices: el formato CTranslate2 int8 y el ONNX 4-bit permiten ejecutar el pipeline completo en CPU o GPUs consumer, adecuado para asistentes embebidos.
- Filtrado y enrutado de peticiones: la consulta condicional a `voxnova-nlu-newtypes` reduce el coste de inferencia al invocar el modelo ampliado solo cuando aparece una entidad de dispositivo o aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; los modelos NLU en ONNX 4-bit y los ASR en CTranslate2 int8 estan disenados para ejecutarse en CPU y GPUs consumer, y el repositorio completo ocupa 2,1 GB.
- GPU recomendadas: no se especifican; por el formato cuantizado, cualquier GPU consumer reciente (RTX 3060 o superior) deberia ser suficiente, aunque no hay datos confirmados.
- Cabe en GPU consumer: si, segun los formatos cuantizados indicados, aunque no se publican requisitos minimos verificados.
- Opciones de despliegue: ONNX Runtime para los modelos NLU; CTranslate2 para los modelos Whisper; el autor menciona notebooks de entrenamiento y codigo en el repositorio del proyecto, sin detallar integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VOXNOVA models (este repo) | NLU + ASR code-mixed (kn, te, hi, en) | No disponible | No disponible | Apache-2.0 | Hugging Face, ONNX y CTranslate2 |
| google/muril-base-cased | Encoder multilingue indio | Base (cifra exacta no indicada) | No disponible | Apache-2.0 | Hugging Face |
| vasista22/whisper-kannada-small | ASR Whisper small | Small (cifra exacta no indicada) | No disponible | Apache-2.0 | Hugging Face |
| vasista22/whisper-hindi-small | ASR Whisper small | Small (cifra exacta no indicada) | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No hay benchmarks ni evaluaciones publicadas; el rendimiento real en produccion no esta verificado.
- El NLU se entreno con datos sinteticos de Kanglish, Hinglish y Tenglish, lo que puede introducir sesgos de distribucion y pobre generalizacion a habla real no representada.
- Riesgo de alucinacion en la transcripcion ASR en entornos ruidosos o con acentos no cubiertos, especialmente en los modelos no afinados usados como respaldo.
- La longitud de contexto no esta documentada, lo que limita el diseno de conversaciones multi-turno largas.
- El proyecto tiene 0 descargas y 0 likes y fue creado el 19 de diciembre de 2026; es un prototipo de competicion (AICUXORA 2027), no un modelo validado para produccion.
- La licencia Apache 2.0 permite uso comercial, pero los datasets de entrenamiento (IndicVoices y FLEURS, CC-BY-4.0) imponen obligaciones de atribucion que deben revisarse.
- No se documentan capacidades de generacion abierta, tool calling ni agentes; el uso queda restringido a clasificacion de intenciones, extraccion de slots y transcripcion.

## Enlaces

- Hugging Face: https://huggingface.co/Tarunya7777/voxnova-models
- google/muril-base-cased: https://huggingface.co/google/muril-base-cased
- vasista22/whisper-kannada-small: https://huggingface.co/vasista22/whisper-kannada-small
- vasista22/whisper-hindi-small: https://huggingface.co/vasista22/whisper-hindi-small
- AI4Bharat IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Repositorio del proyecto: no disponible (la model card lo menciona sin enlace)
