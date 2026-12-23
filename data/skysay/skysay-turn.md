# skysay/skysay-turn

## Resumen

Skysay Turn es un clasificador de audio especializado en la deteccion del final de turno (end-of-turn, EOT) para agentes de voz. Lo desarrolla skysay y se publica como vista previa de investigacion (etiqueta R08). Su funcion no es generar texto ni audio, sino decidir cuando debe responder un agente conversacional: recibe el audio del interlocutor y, opcionalmente, la ultima pregunta completa del agente, y devuelve una puntuacion que un temporizador externo traduce en un retardo de espera.

El modelo se construye sobre ISSEN-EOT (base_model: isseninc/issen-eot), a su vez basado en Qwen3-ASR-1.7B, y anade tres redes neuronales pequenas que ajustan la salida de ese detector congelado. Para el contexto de la pregunta emplea multilingual-E5-small. El repositorio incluye 148.467 coeficientes aprendidos (668.524 bytes en model.safetensors) y el pipeline declarado en el Hub es audio-classification.

Su relevancia practica esta en la gestion de pausas ambiguas en telefonia y atencion al cliente: el ejemplo de la model card muestra que, tras la misma palabra "Friday", el temporizador concede 832 ms si la pregunta era solo el dia y 1.984 ms si se preguntaba dia y hora. Es un modelo auxiliar de un sistema mayor, no un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador sobre detector congelado ISSEN-EOT (basado en Qwen3-ASR-1.7B) con tres redes neuronales pequenas anadidas; contexto de pregunta mediante multilingual-E5-small |
| Parametros totales | 157.728 parametros en el repositorio (148.467 coeficientes aprendidos en la cabeza Skysay); el backbone ISSEN-EOT se descarga aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; el ejemplo comparativo cita Smart Turn v3.2 int8, no este modelo) |
| Idiomas soportados | Multilingue segun etiquetas del Hub; el benchmark EOT-Bench cubre 14 idiomas; el estudio de telefonia evalua 7 idiomas |
| Licencia | skysay-research-preview (license: other; enlace a NOTICE.md) |
| Formato de pesos | safetensors (model.safetensors, 668.524 bytes); el archivo por si solo no permite inferencia |

## Arquitectura y entrenamiento

Skysay Turn es un modulo de puntuacion, no un modelo generativo. Combina el audio del interlocutor con la ultima pregunta completa entregada por el agente (si esta disponible) y pasa esa informacion por tres redes neuronales pequenas que ajustan la salida de ISSEN-EOT, un detector congelado construido sobre Qwen3-ASR-1.7B. El contexto textual de la pregunta se codifica con multilingual-E5-small. Un temporizador separado (version 0.15) convierte la puntuacion en un retardo solicitado; los eventos de actividad de voz los aporta el sistema anfitrion. No se necesita transcripcion del interlocutor.

Los pesos de la cabeza se ajustaron sobre 18.964 pausas de desarrollo publicas, sin grabaciones de clientes de Skysay. El modelo no genera texto ni voz. El paquete ZIP de la release incluye los mismos pesos, codigo fuente, ejemplos, inventario y temporizador, y requiere descargar aparte 5,54 GB de entradas fijadas (pins.json), incluyendo el entorno Python y el checkpoint externo. Se probo con Python 3.12 y Apple Silicon MPS; no existe AutoModel de Transformers ni endpoint alojado, y la inferencia funciona en local tras la preparacion. El estudio indica que la mayor parte de la mejora frente a Smart Turn proviene del detector base (ISSEN-EOT sin modificar dio 660 ms frente a 656 ms de Skysay Turn en el benchmark multilingue).

## Capacidades

- Deteccion de final de turno (end-of-turn) en audio de voz para agentes conversacionales.
- Clasificacion de audio con puntuacion continua que un temporizador externo traduce en tiempo de espera.
- Condicionamiento por la ultima pregunta del agente en texto, lo que permite esperas distintas segun lo que se haya preguntado.
- Funcionamiento multilingue: benchmark EOT-Bench en 14 idiomas y evaluacion de telefonia en 7 idiomas.
- Integracion con eventos de actividad de voz (VAD) suministrados por el anfitrion.
- No requiere transcripcion del interlocutor.
- No genera texto ni sintetiza voz; no es un modelo de chat ni de razonamiento.
- No dispone de tool calling, capacidades de agente propias ni vision.

## Casos de uso

- Atencion telefonica automatizada: el modelo decide si el cliente ha terminado de hablar antes de que el agente lance la respuesta. En el ejemplo de la model card, tras "Friday" con la pregunta "What day and time work for you?", el temporizador concede 1.984 ms, dejando margen para anadir "after lunch".
- Recepcion virtual con preguntas acotadas: si la pregunta solo pide el dia, el temporizador concede 832 ms tras "Friday", evitando esperas incomodas de dos segundos.
- Agentes de voz en produccion sobre telefonia: el estudio evalua 51 simulaciones telefonicas en 7 idiomas; el modelo sirve como capa de decision de turno antes de la generacion de texto y la sintesis.
- Sistemas de atencion al cliente en Singapur (ingles de servicio): en el conjunto de 11.801 aciertos compartidos obtuvo 1.496 ms de espera media frente a 1.560 ms de Smart Turn v3.2 int8.
- Despliegue local en Mac con Apple Silicon: el ZIP permite ejecutar el temporizador y el clasificador offline tras descargar el checkpoint base, util para pruebas de integracion sin servicio alojado.
- Evaluacion comparativa de detectores de turno: el repositorio incluye un HTML offline que reproduce la pausa de 1,2 s y permite probar los dos ajustes del temporizador sin conexion.
- Integracion en pipelines de agentes de voz existentes que ya dispongan de VAD: el modelo solo aporta la puntuacion de fin de turno y no exige transcripcion, lo que reduce dependencias.

## Benchmarks y rendimiento

| Prueba offline | Skysay Turn | Smart Turn v3.2 int8 |
|---|---:|---:|
| EOT-Bench en 14 idiomas, mejor espera media con <=5% de cortes | 656 ms | 886 ms |
| Ingles de servicio en Singapur, media sobre 11.801 aciertos compartidos | 1.496 ms | 1.560 ms |
| Decisiones tempranas sobre 12.637 respuestas de servicio | 570 | 641 |
| 51 simulaciones telefonicas grabadas, espera ponderada incluyendo fallos | 1.756 ms | 1.518 ms |
| Finales perdidos sobre 1.680 finales telefonicos etiquetados | 62 | 48 |

Datos adicionales del estudio: en las repeticiones telefonicas el temporizador concedio respuesta en el 6,94% de las pausas continuas, frente al 10,73% de Smart Turn (ponderado por llamada e idioma); ninguno alcanzo el objetivo del 5%. En el benchmark multilingue, LiveKit Full v1.1 lidero con 517 ms y la cabeza ISSEN-EOT sin modificar dio 660 ms. Un temporizador fijo de servicio en los mismos idiomas logro esperas mas cortas y menos decisiones tempranas a la vez en solo 6 de 14 idiomas. Estas cifras miden cuando se permite preparar una respuesta, no cuando el usuario la oye.

## Requisitos de hardware

- El repositorio pesa 0,0 GB; model.safetensors ocupa 668.524 bytes, pero no basta para inferir.
- Se requieren 5,54 GB adicionales de entradas fijadas (checkpoint ISSEN-EOT/Qwen3-ASR-1.7B y entorno Python) descargadas aparte.
- Probado con Python 3.12 y Apple Silicon MPS; no se documentan pruebas en CUDA.
- No hay AutoModel de Transformers ni endpoint alojado; se usa el cargador local incluido en el ZIP.
- No se publican cifras de latencia ni throughput de inferencia.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento EOT (14 idiomas, <=5% cortes) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| Skysay Turn (R08) | Clasificador EOT sobre ISSEN-EOT | 157.728 en repo (+ backbone externo) | no disponible | 656 ms | skysay-research-preview | Local via ZIP, sin endpoint |
| Smart Turn v3.2 int8 | Clasificador EOT | no disponible | no disponible | 886 ms | no disponible | no disponible |
| LiveKit Full v1.1 | Detector EOT | no disponible | no disponible | 517 ms | no disponible | no disponible |
| ISSEN-EOT (sin modificar) | Detector EOT base | backbone Qwen3-ASR-1.7B | no disponible | 660 ms | no disponible | Hugging Face (isseninc/issen-eot) |

## Limitaciones y advertencias

- Licencia skysay-research-preview (license: other): es una vista previa de investigacion; revisar NOTICE.md antes de cualquier uso comercial.
- En las repeticiones telefonicas, Skysay Turn hizo menos decisiones tempranas pero espero mas en los 7 idiomas (1.756 ms frente a 1.518 ms) y perdio mas finales (62 frente a 48 sobre 1.680).
- Ninguno de los sistemas comparados alcanzo el objetivo del 5% de decisiones tempranas en pausas continuas (6,94% en Skysay Turn).
- Las cifras del benchmark multilingue usan un ajuste optimista elegido por idioma con etiquetas de referencia; no representan un ajuste ciego.
- El archivo model.safetensors por si solo no permite inferencia: hace falta el ZIP y 5,54 GB de entradas fijadas, con riesgo de cadena de suministro si no se revisan pins.json y los checksums.
- No se publican datos de sesgos, idiomas exactos soportados ni limites de contexto.
- El modelo no genera texto ni voz y no sustituye a un LLM; solo decide el momento de responder.
- Las mediciones describen cuando se permite preparar la respuesta, no cuando el usuario la escucha, y no incluyen generacion de texto, sintesis ni latencia de red.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skysay/skysay-turn
- Pesos: https://huggingface.co/skysay/skysay-turn/resolve/main/model.safetensors
- Paquete ZIP con runtime: https://huggingface.co/skysay/skysay-turn/resolve/main/skysay-turn-r08.zip
- Informe PDF: https://huggingface.co/skysay/skysay-turn/resolve/main/Skysay-Turn.pdf
- Estudio y limitaciones: https://huggingface.co/skysay/skysay-turn/blob/main/REPORT.md
- Guia de inicio: https://huggingface.co/skysay/skysay-turn/blob/main/QUICKSTART.md
- Licencia (NOTICE): https://huggingface.co/skysay/skysay-turn/blob/main/NOTICE.md
- Entradas fijadas: https://huggingface.co/skysay/skysay-turn/blob/main/pins.json
- Demo offline HTML: https://huggingface.co/skysay/skysay-turn/resolve/main/Skysay-Turn-offline.html?download=true
- Video de ejemplo: https://huggingface.co/skysay/skysay-turn/resolve/main/Friday-after-lunch.mp4
- Modelo base ISSEN-EOT: https://huggingface.co/isseninc/issen-eot
- Backbone Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Codificador de contexto multilingual-E5-small: https://huggingface.co/intfloat/multilingual-e5-small
