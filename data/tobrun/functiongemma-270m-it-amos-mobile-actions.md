# tobrun/functiongemma-270m-it-amos-mobile-actions

## Resumen
FunctionGemma 270M para AMOS Mobile Actions es un ajuste fino de `google/functiongemma-270m-it` publicado por el usuario tobrun, orientado a convertir una peticion breve en ingles dirigida a un telefono en una unica llamada a funcion. El modelo cubre exactamente ocho herramientas de un asistente movil (`open_app`, `set_alarm`, `create_event`, `share_text`, `get_location`, `get_calendar`, `find_contact` y `get_notifications`) y responde `SERVER` para cualquier otra peticion, delegando en un modelo mayor.

Su relevancia viene de su tamano: 268 millones de parametros permiten ejecutar la decision de enrutamiento en el propio dispositivo, evitando enviar texto del usuario al servidor cuando la accion puede resolverse localmente. El entrenamiento se hizo sobre el dataset `tobrun/amos-mobile-actions` y el autor advierte explicitamente de que no es un modelo general de function calling: solo es valido para esas ocho herramientas y debe acompanarse del codigo de validacion proporcionado en `copied.py`.

La model card reporta 95,1% de aciertos en el conjunto de validacion (800 lineas) y solo un 0,1% de llamadas erroneas, frente al 20,1% de llamadas erroneas del modelo base sin ajustar. No obstante, muchos conjuntos de evaluacion influyeron en el desarrollo, por lo que las cifras deben leerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer decoder-only) |
| Parametros totales | 268.098.176 (~270M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma |
| Formato de pesos | safetensors |
| Modelo base | google/functiongemma-270m-it |
| Dataset de entrenamiento | tobrun/amos-mobile-actions |
| Tamano del repositorio | 0,6 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo parte de `google/functiongemma-270m-it`, una variante de 268 millones de parametros adaptada por Google para function calling sobre la arquitectura `gemma3_text`. El ajuste se realizo sobre el dataset `tobrun/amos-mobile-actions`, cuyas lineas se componen de peticiones en ingles etiquetadas por tipo de accion (`find_contact`, `steps`, `get_notifications`, `unclear`, `create_event`, `question`, `set_alarm`, `get_location`, `negation`, `get_calendar`, `open_app` y `share_text`). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de RLHF o DPO.

La innovacion operativa no esta en la arquitectura, sino en el protocolo de uso. El modelo emite llamadas en el formato de FunctionGemma (etiquetas de funcion y respuesta) y debe detenerse en `<end_of_turn>` y `<start_function_response>`. El autor exige acompanarlo de un filtro en codigo (`copied.py`) que rechaza cualquier llamada en la que el nombre de una app, el titulo de un evento, un texto compartido o el nombre de un contacto no aparezca literalmente en la peticion; en ese caso la peticion se reenvia al servidor. Sin ese filtro, el modelo solo no respetaba los limites definidos (2% de llamadas erroneas en `unseen` y 1 llamada erronea como maximo en `test2`).

## Capacidades
- Enrutamiento de peticiones en ingles a una de ocho funciones concretas de dispositivo movil.
- Generacion de argumentos estructurados para cada funcion: consulta de app, hora de alarma, titulo de evento, texto a compartir o nombre de contacto.
- Decision de abandono controlada: devuelve `SERVER` cuando la peticion no corresponde a ninguna de las ocho herramientas.
- Manejo de casos de intencion no clara (`unclear`), preguntas (`question`) y negaciones (`negation`).
- Ajuste a las convenciones de FunctionGemma: salida con etiquetas de funcion y respuesta, pensadas para integrarse con el formato estandar de tool calling de Gemma.
- Ejecucion en dispositivo: el tamano de 270M hace viable la inferencia local en Android.
- Multi-step reasoning: no disponible; el modelo emite como maximo una llamada a funcion por peticion.
- Vision, audio y capacidades multimodales: no disponibles.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso
- Asistente de voz en Android con enrutamiento local: el modelo recibe la transcripcion y decide si la accion puede ejecutarse en el telefono (por ejemplo, `set_alarm`) o si requiere el servidor (`SERVER`), reduciendo el trafico de red y la exposicion de datos del usuario.
- Control de aplicaciones instaladas: un comando como "start up my plantpal app" se traduce en una llamada `open_app` con el nombre de la app; el filtro en `copied.py` verifica que el nombre aparezca literalmente en la peticion antes de ejecutar.
- Gestion de alarmas y eventos de calendario: las peticiones de crear alarma o evento generan argumentos estructurados que el sistema operativo puede aplicar directamente, sin requerir un modelo en la nube.
- Consulta de contactos y ubicacion: `find_contact` y `get_location` permiten resolver acciones rapidas como buscar un contacto o consultar coordenadas cuando el argumento es explicito; en caso contrario el modelo emite `SERVER`.
- Comparticion de texto: `share_text` enruta peticiones de compartir a la hoja de compartir del sistema, con el texto extraido literalmente de la peticion.
- Clasificacion previa a backend como capa de triaje: por debajo del umbral de confianza o ante peticiones que no corresponden a las ocho herramientas, el modelo responde `SERVER` y delega en un LLM mayor, reduciendo coste de tokens en la nube.
- Integracion en pipelines de asistentes corporativos: como primer eslabon de una cadena de agentes, el modelo apenas consume CPU y decide de forma determinista si la peticion exige el clasificador completo; la validacion en codigo protege frente a llamadas erroneas.

## Benchmarks y rendimiento
La model card no publica MMLU, HumanEval, GSM8K ni benchmarks de proposito general. Los datos disponibles son resultados especificos para el dominio de herramientas moviles, generados por el autor:

| Conjunto | Lineas | Llamadas erroneas, modelo solo | Acierto en herramientas, modelo solo | Llamadas erroneas, con filtro | Acierto en herramientas, con filtro |
|---|---:|---:|---:|---:|---:|
| `validation` | 800 | 1 (0,1%) | 95,1% | 1 (0,1%) | 95,1% |
| `unseen` | 360 | 8 (2,2%) | 89,2% | 2 (0,6%) | 89,6% |
| `outside` | 1.073 | 6 (0,6%) | 90,3% | 2 (0,2%) | 90,3% |
| `test2` | 60 | 2 (3,3%) | 92,5% | 1 (1,7%) | 92,5% |

El modelo base `google/functiongemma-270m-it` sin ajustar obtiene 20,1% de llamadas erroneas y 40,7% de acierto en herramientas sobre `validation`. El autor advierte de que `validation` y `unseen` se usaron durante el desarrollo (se compararon muchos modelos y se decidio el filtro tras ver los errores en `unseen`), por lo que sus cifras estan optimistamente sesgadas. `test2` se ejecuto una sola vez y consta de 60 peticiones escritas por un agente de IA, sin revision humana, por lo que un solo error altera el resultado.

Desglose de `validation` por tipo con filtro: `steps` 96 aciertos, `get_notifications` 67, `open_app` 67, `get_location` 67, `set_alarm` 66, `create_event` 64 (1 llamada erronea, 2 fallbacks), `share_text` 63, `get_calendar` 60, `find_contact` 56 (11 fallbacks, el mayor volumen), `unclear` 54, `negation` 34 y `question` 80; total 774 aciertos, 1 llamada erronea y 25 fallbacks.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 0,6 GB en safetensors, coherente con ~1,07 GB en FP32 o ~0,54 GB en BF16; en cuantizacion de 8 bits cabria en menos de 400 MB y en 4 bits en torno a 200 MB, aunque los tipos de cuantizacion no estan documentados por el autor.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tambien puede ejecutarse en CPU.
- GPU consumer: cabe en RTX 3050, RTX 4060, RTX 4090 y practicamente cualquier tarjeta moderna, con margen amplio.
- Despliegue: compatible con transformers y con text-generation-inference segun los metadatos del repositorio; tambien es viable en llama.cpp u Ollama si se convierte a GGUF, aunque no se publican pesos en ese formato. Para Android, el escenario natural es inferencia en dispositivo con LiteRT o librerias de transformers para movil.
- Latencia y throughput: no disponibles. Por tamano, un modelo de 270M es apto para respuestas subsegundo en GPU consumer y de pocos cientos de milisegundos en CPU moderna, pero esto no esta medido en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tobrun/functiongemma-270m-it-amos-mobile-actions | 268M | no disponible | 8 herramientas moviles concretas | Gemma | Hugging Face, safetensors |
| google/functiongemma-270m-it | 268M | no disponible | Function calling general sobre FunctionGemma | Gemma | Hugging Face |
| google/gemma-3-270m | 268M | no disponible | Modelo base de texto | Gemma | Hugging Face |

El modelo ajustado empeora intencionadamente la generalidad para ganar precision en las ocho herramientas: frente al base de Google, pasa de 20,1% de llamadas erroneas a 0,1% sobre `validation`. A cambio, cualquier herramienta distinta de las ocho queda fuera de su alcance y responde `SERVER`. No se dispone de datos comparativos con modelos de function calling como Qwen o Llama en esta ficha.

## Limitaciones y advertencias
- Entrenado exclusivamente para ocho herramientas; no debe usarse como modelo general de function calling y nadie lo ha probado con otras herramientas.
- Solo soporta ingles; las peticiones en otro idioma no estan cubiertas.
- Requiere obligatoriamente el filtro en codigo (`copied.py`) que compara nombres de app, titulos, textos y contactos contra la peticion original. Sin el, el modelo supera los limites definidos de llamadas erroneas en `unseen` (2,2%) y `test2` (2 llamadas).
- Riesgo de alucinacion en argumentos: aunque el filtro reduce llamadas erroneas, se han observado casos como `find Teun in my contacts` resuelto como `Tees` o `start up my plantpal app` produciendo una llamada `open_app` imperfecta.
- Cifras de evaluacion sesgadas: `validation` y `unseen` participaron en la seleccion del modelo y del filtro; `test2` tiene solo 60 lineas escritas por un agente de IA sin revision humana.
- En `outside` (peticiones ajenas) el modelo solo baja al 0,6% de llamadas erroneas, y no se fijo limite para ese conjunto.
- Volumen notable de fallbacks: en `validation` se derivaron 25 peticiones al servidor, 11 de ellas en `find_contact`, lo que indica menor cobertura en esa herramienta.
- Licencia Gemma: tiene condiciones de uso especificas que pueden restringir el uso comercial y los fines prohibidos; conviene revisarlas antes de desplegar en producto.
- El modelo no hace razonamiento multi-paso: como maximo emite una llamada por peticion.
- Sin datos publicados de cuantizacion, latencia ni contexto maximo, lo que dificulta estimar coste en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tobrun/functiongemma-270m-it-amos-mobile-actions
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Dataset de entrenamiento: https://huggingface.co/datasets/tobrun/amos-mobile-actions
