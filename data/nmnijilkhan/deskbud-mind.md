# nmnijilkhan/deskbud-mind

## Resumen

Deskbud Mind es un ajuste fino de Qwen/Qwen3.5-2B publicado por el usuario nmnijilkhan y pensado para funcionar como el modelo pequeno dentro de Deskbud, un asistente de escritorio open source para Windows. Su tarea no es el chat generalista, sino interpretar el contexto de escritorio (ventana activa, pestanas abiertas, botones visibles, historial reciente y notas aprendidas) y devolver acciones estructuradas linea a linea que la aplicacion ejecuta tras validarlas. Tambien resuelve tareas de escritura sobre texto seleccionado y automatizaciones expresadas en lenguaje natural.

El modelo deriva de una base de 2B parametros, se entrena con LoRA y se distribuye en GGUF cuantizado a 4 bits (Q4_K_M, 1,29 GB), por lo que puede ejecutarse enteramente en la CPU de un portatil con unos 1,3 GB de memoria y sin salida de datos al exterior. Se publica bajo licencia Apache-2.0 y esta orientado exclusivamente al ingles.

Su relevancia practica esta en el angulo: un asistente "on-device" que prioriza el control del escritorio y la privacidad, con un modelo ligeramente fine-tuned en lugar de prompts gigantes. No obstante, es un modelo cerrado a su tarea, con datos de entrenamiento sinteticos y sin benchmark publico, por lo que debe tratarse como un componente especializado y no como un LLM de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-2B (base no describa en detalle en la model card; conversion a GGUF para llama.cpp) |
| Parametros totales | No disponible (repositorio de 3,2 GB); el modelo base se identifica como Qwen3.5-2B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el comando de ejemplo con llama-server) |
| Tipos de cuantizacion | Q4_K_M (archivo principal, 1,29 GB); proyector de vision en F16 |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Otros | Enrutamiento de chat con la plantilla del modelo base y modo "thinking" desactivado (`enable_thinking: false`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante LoRA (r=128, alpha=128, aplicado a todas las capas lineales) sobre la plantilla de chat del modelo base, con el modo de razonamiento extendido desactivado. El ajuste se hizo en dos rondas: la ronda 9 se entrena desde la base y la ronda 10 continua desde la ronda 9 con 1 epoch y learning rate 1e-4. Los adaptadores se fusionan en los pesos y luego se convierten a GGUF y se cuantizan a Q4_K_M con llama.cpp. El proyector de vision es el del modelo base, sin cambios, tomado de unsloth/Qwen3.5-2B-GGUF.

Los datos de entrenamiento son mayoritariamente sinteticos: situaciones de control del escritorio generadas a partir de patrones escritos a mano; preguntas sobre lo que se muestra en pantalla elaboradas con paginas de practica generadas y con el dataset SQuAD 2.0 (Rajpurkar et al., CC BY-SA 4.0); y ejemplos de escritura y respuestas habladas cortas producidas por un modelo maestro externo, Qwen3-14B (AWQ, Apache-2.0), sobre textos inventados, con filtrado de respuestas que copiaban el texto, omitian hechos, anadian preambulos o no cumplian la longitud. No se incluyen datos reales de usuarios. El entrenamiento se realizo en GPUs gratuitas de Kaggle (2 x T4). La ronda 10 anade una capacidad nueva respecto a la 9: interpretar automatizaciones del tipo "cuando X, haz Y", mediante una bandera (`auto`) en el archivo de configuracion de capacidades.

## Capacidades

- Interpretacion de contexto de escritorio: recibe la ventana activa, el resto de ventanas y pestanas, los botones visibles, las ultimas frases del usuario y las notas aprendidas, y devuelve pasos ejecutables linea a linea (por ejemplo `tab_close | app=brave | q=gmail`).
- Capacidad de "long task": continuar un flujo tras observar pantalla y estado, ejecutando un paso detras de otro.
- Automatizaciones en lenguaje natural: traducir expresiones tipo "cuando abra Teams, baja el volumen al 30" en reglas ejecutables.
- Ayuda en edicion de texto sobre seleccion: corregir, reformular, hacer educado, acortar, explicar y resumir.
- Lectura de imagenes a traves del proyector de vision del modelo base, pensada para ordenar y buscar archivos por contenido. En la propia model card se reconoce que los digitos en imagen se leen con mas errores que el texto.
- Respuestas conversacionales cortas mediante el orquestador externo; el modelo en si no esta destinado ni entrenado para razonamiento general ni para responder conocimiento enciclopedico.

## Casos de uso

- Control del escritorio por voz o texto: el usuario dice "cierra la pestana de Gmail en Brave" y el modelo traduce de forma determinista a una accion que Deskbud valida antes de ejecutar.
- Automatizaciones personales: "cuando abra Teams, baja el volumen al 30"; el modelo interpreta el disparador y la accion, y la aplicacion las registra.
- Edicion asistida de texto seleccionado: corregir, acortar o hacer educado un parrafo sin enviar datos a la nube, aprovechando los 1,3 GB de memoria y la ejecucion en CPU.
- Ordenacion y busqueda de archivos por contenido visual: utiliza el proyector de vision del Qwen3.5-2B para clasificar y buscar imagenes por su contenido, aunque la lectura de digitos es fragil.
- Resumen y preguntas sobre paginas de practica o textos cortos abiertos en pantalla, apoyandose en ejemplos inspirados en SQuAD 2.0 y en el control del contexto proporcionado por Deskbud.
- Asistente con privacidad estricta para usuarios que no quieren salida de datos: todo el procesamiento ocurre en local con llama.cpp y sin telemetria del modelo.
- Integracion en pipelines de escritorio: al exponer una API compatible con endpoints y GGUF, puede usarse en prototipos de asistentes de escritorio con llama-server y una capa de validacion en codigo.

## Benchmarks y rendimiento

La model card publica una evaluacion interna de la ronda 10 frente a la 9, ambas en el archivo 4-bit, sobre situaciones reservadas no vistas en entrenamiento, evaluadas por significado:

| Prueba | Ronda 9 | Ronda 10 |
|---|---|---|
| Frases completas (escritas o habladas) | 84/160 | 136/160 |
| Automatizaciones ("cuando X, haz Y") | 15/150 | 137/150 |
| Peticiones cotidianas mas dificiles | 117/180 | 139/180 |
| Tareas largas, paso a paso | 31/120 | 90/120 |
| Cosas aprendidas del usuario | 21/21 | 20/21 |

Adicionalmente se indica que, cuando la ronda 10 estaba al menos 80 % segura en frases completas, acerto 123 de 136 veces; se identifica como puntos debiles el conocimiento general (7 de 15) y las preguntas sobre lo que hay en pantalla (9 de 15). La latencia declarada es de alrededor de 2 segundos por respuesta en CPU de portatil.

No hay resultados publicados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria estimada: unos 1,3 GB residentes en CPU usando el archivo Q4_K_M, segun la model card; el proyecto completo admite ejecucion solo en CPU con llama.cpp.
- GPU recomendadas: no disponible; el proyecto esta orientado a ejecucion en CPU.
- Cabe en GPU de consumo: no disponible como dato especifico, aunque el tamano 4-bit de ~1,3 GB encaja teoricamente en cualquier GPU con 4 GB o mas; no se aporta dato verificado.
- Despliegue: llama.cpp (el ejemplo usa `llama-server` con `--mmproj` para el proyector de vision y `-c 4096`), biblioteca GGUF; la model card menciona tambien que las respuestas deben solicitarse con `chat_template_kwargs: {"enable_thinking": false}`.
- Latencia y throughput: aproximadamente 2 s por respuesta en CPU de portatil; throughput en GPU no disponible.
- Vision: requiere cargar adicionalmente `deskbud-mind-mmproj-F16.gguf`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Deskbud Mind (este) | Base Qwen3.5-2B, no disponible en el modelo final | 4096 (uso de ejemplo) | Apache-2.0 | GGUF Q4_K_M (1,29 GB) en HF | Fine-tune especializado en control de escritorio, solo ingles |
| Qwen/Qwen3.5-2B | 2B (no se detalla en la card) | No disponible | Apache-2.0 | HF | Base generalista; admitido como modelo padre |
| Qwen3-14B (AWQ) | 14B, cuantizado AWQ | No disponible | Apache-2.0 | HF | Usado solo como modelo maestro para generar datos |
| Otros asistentes de escritorio con LLM local | No disponible | No disponible | Varia | No disponible | No hay datos publicados para comparar |

No se dispone de benchmarks comparativos frente a alternativas.

## Limitaciones y advertencias

- Es un modelo de 2B parametros: comete errores de interpretacion y puede equivocarse con confianza; Deskbud solo actua autonomamente cuando esta seguro y siempre pide confirmacion en acciones de riesgo.
- Solo ingles: no ha sido entrenado para castellano ni otros idiomas.
- Entrenado con situaciones sinteticas e inventadas; el propio autor avisa de que el uso real rendira peor que las pruebas internas y que las aplicaciones o formulaciones poco frecuentes son mas debiles.
- Lectura de digitos en imagenes mas fragilos que el texto; se cita el error "SK 482" leido como "SK42".
- Conocimiento general y respuestas sobre lo que hay en pantalla son puntos debiles medidos (7/15 y 9/15 respectivamente en la evaluacion del autor).
- Riesgo de prompt injection desde texto de paginas o documentos que lea; el proyecto mitiga esas acciones en codigo y no confiando en el modelo.
- Licencia Apache-2.0 coherente con la base, aunque los datos provenientes de SQuAD 2.0 estan bajo CC BY-SA 4.0 (atribucion en la card).
- Para uso en produccion se requiere un orquestador externo que valide comandos y confirme acciones destructivas, tal como hace Deskbud.
- No apto como modelo de chat general, de conocimiento o de razonamiento abierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nmnijilkhan/deskbud-mind
- Aplicacion Deskbud: https://github.com/nijil71/Deskbud
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF del modelo base (proyector de vision): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Dataset SQuAD 2.0: https://huggingface.co/datasets/rajpurkar/squad_v2
- Modelo maestro de datos: https://huggingface.co/Qwen/Qwen3-14B
- Licencia: LICENSE (en el repositorio de Hugging Face)
