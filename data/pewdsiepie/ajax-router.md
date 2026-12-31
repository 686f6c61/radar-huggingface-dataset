# pewdsiepie/Ajax-Router

## Resumen

Ajax Router es un adaptador LoRA (PEFT) de un modelo base muy pequeno, `mstrasser/jeff-base`, que la model card describe como una version ajustada de Qwen 3.5 0.8B. Su funcion es actuar como enrutador de herramientas dentro del sistema Odysseus: en cada paso selecciona las 8 herramientas mas relevantes de un catalogo de aproximadamente 100 y las ofrece a Ajax-9B, un modelo mayor que se encarga de la generacion final. El repositorio pesa 0,1 GB e incluye los ficheros del adaptador en formato safetensors.

El modelo resuelve un problema concreto de los agentes con tool calling: enchufar decenas de herramientas a un modelo grande encarece y ensucia el prompt. Segun la model card, el enrutador acierta el 95,9 % de las elecciones en un conjunto de 344 preguntas de seleccion de herramienta con listas cortas, y tarda unos 33 ms por decision en una RTX 4090 D. Existe un segundo adaptador opcional, `ajax-think-router`, que decide si Ajax debe pensar antes de responder (acierto en 138 de 143 mensajes).

Es relevante ahora porque muestra una tendencia practica en sistemas agente: separar la seleccion de herramienta (un modelo de menos de 1 B y ~42 MB de adaptador) del razonamiento y la ejecucion (un modelo de 9 B). Ambos adaptadores se distribuyen tambien en la carpeta `router` de cada descarga de Ajax-9B. El repositorio no tiene descargas ni likes en el momento de esta ficha y no incluye idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base de tipo transformer, `mstrasser/jeff-base` (version ajustada de Qwen 3.5 0.8B) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 0,8 B de parametros (1,7 GB en peso) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el repo ocupa 0,1 GB |

## Arquitectura y entrenamiento

Ajax Router es un adaptador LoRA de rango 16 sobre `mstrasser/jeff-base`, que la model card identifica como Qwen 3.5 0.8B en la version ajustada por Jeff (firelex/jeff). El adaptador pesa 42 MB. La tarea es de clasificacion/seleccion: dado un historial y un catalogo de unas 100 herramientas, devuelve las 8 mejores para el modelo Ajax-9B. No hay detalles publicados sobre la dimension del contexto ni sobre la composicion del conjunto de entrenamiento mas alla del total.

El entrenamiento se hizo con 35 181 ejemplos, LoRA r=16, tasa de aprendizaje 2e-4 y 275 pasos. No se indica si hubo RLHF, DPO u otra fase de alineamiento. El adaptador complementario `ajax-think-router`, de 42 MB y entrenado sobre el mismo base, decide si Ajax-9B debe activar una fase de razonamiento previa (etiquetas think). Las mediciones de la model card son 95,9 % de acierto en 344 preguntas de seleccion de herramienta con listas cortas (para `ajax-router`) y 138 de 143 mensajes correctos (para `ajax-think-router`), con ~33 ms por decision en una RTX 4090 D.

## Capacidades

- Seleccion de herramientas: elige 8 de unas 100 en cada paso para pasarlas a Ajax-9B.
- Enrutamiento de modo de razonamiento: `ajax-think-router` decide si el modelo principal debe pensar antes de responder (etiquetas think).
- Integracion agente: pensado para el framework Odysseus, donde se arranca automaticamente junto con Ajax-9B.
- Baja latencia: ~33 ms por decision en GPU RTX 4090 D, segun la model card.
- Distribucion empaquetada: los ficheros se incluyen en la carpeta `router` de cada descarga de Ajax-9B.
- Generacion de texto, codigo, matematicas, vision, audio o tool calling directo: no disponible; el adaptador solo enruta, no ejecuta herramientas.

## Casos de uso

- Agentes con catalogo amplio de herramientas: con ~100 herramientas disponibles, el enrutador reduce el prompt a las 8 relevantes, evitando meter 100 esquemas en el contexto de Ajax-9B y bajando coste y latencia por paso.
- Automatizacion de flujos internos: en un asistente que deba elegir entre APIs de CRM, facturacion, calendario o correo, el router decide que conjunto es relevante en cada turno y deja la ejecucion a Ajax-9B.
- Control de coste en produccion: un modelo de 0,8 B y un adaptador de 42 MB con 33 ms por decision pueden ejecutarse en CPU/GPU de gama media y liberar al modelo de 9 B de la tarea de seleccion.
- Despliegue dentro de Odysseus: al lanzar Ajax desde Cookbook, el router se configura solo, sin integracion adicional.
- Modo de razonamiento adaptativo: usar `ajax-think-router` para activar la fase think solo cuando la consulta lo requiere, ahorrando tokens en preguntas sencillas (138 de 143 decisiones correctas en la evaluacion).
- Investigacion sobre enrutamiento: el conjunto de 35 181 ejemplos y la evaluacion de 344 preguntas sirven como referencia para reproducir enrutadores de herramientas a escala reducida.
- Experimentacion con adaptadores LoRA: al ser PEFT sobre un base abierto con licencia Apache 2.0, es facil cambiar el base o reentrenar el adaptador para otro catalogo de herramientas.

## Benchmarks y rendimiento

| Prueba | Conjunto | Resultado |
|---|---|---|
| Seleccion de herramienta (`ajax-router`) | 344 preguntas con listas cortas | 95,9 % de acierto |
| Decision de pensar (`ajax-think-router`) | 143 mensajes | 138 correctos (96,5 %) |
| Latencia por decision | RTX 4090 D | ~33 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Adaptador: 42 MB; el modelo base de 0,8 B ocupa ~1,7 GB en pesos, por lo que la inferencia completa cabe en cualquier GPU consumer con 2-4 GB de VRAM.
- GPU recomendadas: la model card cita una RTX 4090 D con ~33 ms por decision; por el tamano, tambien cabe en RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter (A100, H100) sin problema.
- Despliegue: el adaptador es PEFT (transformers/PEFT), por lo que puede cargarse con transformers o vLLM; llama.cpp u Ollama no se mencionan, pero el base de 0,8 B suele convertirse a GGUF para CPU.
- Latencia: ~33 ms por decision en RTX 4090 D; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ajax Router (`pewdsiepie/Ajax-Router`) | 0,8 B base + LoRA r=16 (42 MB) | no disponible | 95,9 % en 344 preguntas de seleccion | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `ajax-think-router` (`pewdsiepie`) | 0,8 B base + LoRA r=16 (42 MB) | no disponible | 138/143 decisiones de modo think | Apache 2.0 | Misma familia, empaquetado en Ajax-9B |
| Qwen 3.5 0.8B (base original) | 0,8 B | no disponible en esta ficha | No enrutador; modelo general | no disponible en esta ficha | Hugging Face (referenciado en la model card) |
| mstrasser/jeff-base (base del adaptador) | 0,8 B | no disponible | No enrutador; modelo base ajustado | no disponible en esta ficha | Hugging Face (referenciado en la model card) |

No hay comparativas publicadas con otros enrutadores de herramientas de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en produccion.
- Evaluacion limitada: solo 344 preguntas con listas cortas; no se reportan resultados con catalogos de 100 herramientas completos ni en dominios distintos.
- Sin datos de contexto: no se indica la longitud de contexto del base ni del adaptador, lo que impide garantizar el manejo de historiales largos.
- Dependencia del base: el adaptador solo funciona con `mstrasser/jeff-base`; cambiar de base invalida los pesos.
- Idiomas no disponibles: la model card no declara idiomas soportados; no se puede asumir multilingue.
- Riesgo de seleccion erronea: un fallo del router deja fuera la herramienta correcta de las 8 ofrecidas y el agente no puede recuperarla en ese paso.
- Licencia Apache 2.0 en el adaptador: permisiva para uso comercial, pero conviene revisar la licencia del modelo base y de Qwen 3.5 0.8B antes de produccion.
- Sin benchmarks estandar: no hay MMLU, HumanEval ni similares, por lo que las cifras de 95,9 % y 138/143 no son comparables con las de modelos generales.
- El segundo adaptador (`ajax-think-router`) solo tiene 143 mensajes de evaluacion; la tasa de error (~3,5 %) empeora en casos de razonamiento ambiguo.

## Enlaces

- Hugging Face: https://huggingface.co/pewdsiepie/Ajax-Router
- Modelo base: https://huggingface.co/mstrasser/jeff-base
- Repositorio Odysseus: https://github.com/odysseus-dev/odysseus
- Proyecto Jeff: https://github.com/firelex/jeff
- Qwen 3.5 0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Ajax-9B: https://huggingface.co/pewdsiepie/Ajax-9B
