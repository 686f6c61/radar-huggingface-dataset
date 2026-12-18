# sahilmahendrakar/Kinglet-2B

## Resumen

Kinglet-2B es un modelo pequeno de "computer use" disenado para controlar un Mac mediante voz, desarrollado por sahilmahendrakar y publicado en Hugging Face. No es un modelo generativo al uso: combina una compuerta (*gate*) de 23M parametros basada en MiniLM, que decide cuando hay que actuar, con un adaptador LoRA de 16,5M parametros sobre LiquidAI/d1-2B (1,9B parametros) que elige la accion concreta en un unico paso hacia delante, sin generar tokens.

El objetivo es resolver un problema de latencia en interfaces por voz: en lugar de esperar a que el usuario termine de hablar, Kinglet evalua tras cada palabra si ya hay intencion suficiente para actuar. Segun la model card, acierta el 86,8% de 356 comandos hablados sobre 12 pantallas y actua antes de la pausa final en el 52% de los pasos, con unos 265 ms de latencia mediana por paso en un M4 Pro.

El repositorio ocupa 0,2 GB e incluye, ademas del gate y el adaptador de un paso, un segundo adaptador LoRA para tareas multi-paso y un modelo de texto (MiniLM con cabeza de spans) que extrae lo que hay que teclear. Es el modelo detras de la aplicacion OpenDive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: gate MiniLM (encoder, 23M) + adaptador LoRA (rango 16, 16,5M) sobre LiquidAI/d1-2B (1,9B) con salida de clasificacion en un solo forward pass |
| Parametros totales | No disponible como cifra unica; el adaptador de accion tiene 16,5M y el gate 23M sobre una base de 1,9B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors/PyTorch; el gate se distribuye como `model.pt`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `lfm1.0` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Safetensors para los adaptadores LoRA; `model.pt` (state dict de PyTorch) para el gate; encoder MiniLM mas cabeza de spans para el modelo de texto |

## Arquitectura y entrenamiento

Kinglet separa el coste computacional en dos modelos. El **gate** es un MiniLM afinado de 23M parametros que corre en CPU: al empezar a hablar el usuario convierte cada accion candidata de la pantalla en un vector, y en cada palabra nueva solo codifica lo dicho hasta ese momento (unos 3 ms), devolviendo una lista corta de 16 candidatos y un si/no sobre si conviene despertar al modelo de accion. El **modelo de accion** es LiquidAI/d1-2B con un LoRA de rango 16 (16,5M parametros) que lee las palabras acumuladas y la lista corta, y elige en un unico forward pass una de tres salidas: un candidato, "not yet" o "hand off" a un modelo de razonamiento mayor. El gate puede dar falsos positivos sin coste, porque el modelo de accion tiene la ultima palabra sobre el momento de actuar.

La entrada de pantalla no son pixeles, sino la lista de elementos que las apps exponen a traves de la API de Accesibilidad de macOS (items de menu, botones, campos de texto, etc.). Se entrenaron el gate y el modelo de accion con 9.910 comandos hablados sinteticos (11.585 pasos) sobre 8 pantallas capturadas en un Mac: Finder, Spotify, Notes, Terminal, Obsidian, Preview y Messages, entre otras. Se anaden dos piezas menores: un segundo LoRA sobre el mismo d1-2B para tareas multi-paso (tras cada accion se relee la pantalla y el adaptador elige el siguiente paso o declara la tarea terminada) y un modelo de texto MiniLM con cabeza de spans que selecciona las palabras a teclear. No se mencionan RLHF ni DPO en la informacion disponible.

## Capacidades

- Decision de temporizacion por palabra: determina si ya hay intencion suficiente para actuar o si conviene esperar ("not yet").
- Seleccion de accion sobre la lista de elementos de la API de Accesibilidad de macOS, sin generacion de tokens.
- Salida de "hand off" para delegar en un modelo de razonamiento mayor cuando la tarea lo requiere.
- Tareas multi-paso de hasta 4 acciones mediante el adaptador especifico (por ejemplo, "play the Acquired podcast").
- Extraccion de texto a teclear a partir del enunciado hablado ("open notes and type *this is a new note*").
- Control por voz en tiempo real con deteccion de fin de intencion antes de la pausa del hablante.
- Ejecucion integra en local en un portatil Apple Silicon (CPU para el gate, GPU/Neural Engine para el modelo de accion).
- Sin capacidades de vision: no procesa pixeles ni puede hacer clic arbitrario por coordenadas.

## Casos de uso

- **Control de macOS por voz en local**: el modelo decide tras cada palabra si debe ejecutar una accion sobre la interfaz y cual, lo que permite operar Finder, Notes o Spotify sin esperar a que el usuario termine la frase. Es adecuado porque el gate filtra las llamadas al modelo grande y reduce la latencia percibida.
- **Asistentes de accesibilidad**: personas con movilidad reducida pueden dictar comandos y el modelo traduce el habla en acciones sobre los elementos de la API de Accesibilidad, sin depender de la nube ni enviar audio o pantalla a terceros.
- **Flujos multi-paso encadenados**: con el adaptador multi-paso, el modelo encadena hasta 4 acciones releyendo la pantalla entre pasos, util para tareas como reproducir un podcast o abrir una nota y escribir en ella.
- **Dictado estructurado**: el modelo de texto extrae del enunciado las palabras exactas que hay que teclear, lo que sirve para insertar texto en campos concretos sin transcribir toda la frase.
- **Automatizacion de escritorio con confirmacion humana**: las acciones irreversibles (enviar un mensaje, ejecutar un comando en Terminal) se derivan a confirmacion en OpenDive, de modo que el modelo puede usarse en produccion con una capa de seguridad por encima.
- **Enrutado a modelos mayores**: la salida "hand off" permite usar Kinglet como primera linea barata que decide cuando la peticion exige un modelo de razonamiento en la nube, reduciendo el coste frente a enviar todo a la nube.
- **Prototipado de interfaces de voz**: el codigo de OpenDive y los umbrales ajustados en `settings/` sirven como base para experimentar con deteccion de fin de intencion en otras aplicaciones de escritorio.

## Benchmarks y rendimiento

Conjunto de prueba: 356 comandos (416 pasos) sobre 12 pantallas capturadas en un Mac, con 8 apps en estados no vistos en entrenamiento y 4 apps nunca entrenadas (TextEdit, System Settings, Granola y Calendar). Cada comando se introduce palabra a palabra con los umbrales por defecto de OpenDive.

| Modelo | Ejecucion | Comandos totalmente correctos | Pasos ejecutados antes de la pausa |
|---|---|---|---|
| Kinglet | Mac local | 309 (86,8%) | 178 de 343 (52%) |
| d1-2B sin adaptar, tras el gate de Kinglet | Mac local | 250 (70,2%) | 90 de 342 (26%) |
| Jev (TypeSafe), tras el gate de Kinglet | Nube | 306 (86,0%) | 128 de 343 (37%) |
| GPT-6.1 Sol, consultado al terminar de hablar | Nube | 316 (88,8%) | ninguno (espera) |

Tareas multi-paso: en 58 tareas simples retenidas (hasta 4 acciones, Mac en la nube), el adaptador multi-paso completa 27 (47%), frente a 21 con el adaptador de un paso. En 23 tareas abiertas mas dificiles, completa 5; un modelo de razonamiento grande en la nube con capturas de pantalla completa 22 de 24.

Latencia en un M4 Pro: unos 3 ms por palabra para el gate en CPU y unos 265 ms (mediana) para el modelo de accion con 16 opciones. Un paso multi-paso tarda unos 1,5 s, principalmente porque la pantalla muestra alrededor de 100 opciones en lugar de 16.

## Requisitos de hardware

- Inferencia integra en un portatil Apple Silicon (Mac con M4 Pro medido en la model card); no se publican requisitos para otras plataformas.
- El gate (23M, 91 MB) corre en CPU con unos 3 ms por palabra; el modelo de accion (d1-2B mas LoRA de 16,5M) necesita GPU/Neural Engine y unos 265 ms por paso con 16 opciones.
- El repositorio pesa 0,2 GB, pero hay que descargar ademas la base LiquidAI/d1-2B (revision `8d1a2371`) y sentence-transformers/all-MiniLM-L6-v2.
- No se indica VRAM concreta ni cuantizaciones disponibles; no hay informacion sobre despliegue con vLLM, llama.cpp, Ollama o TGI.
- El despliegue previsto es la aplicacion OpenDive (desde codigo con `uv` y Python 3.12); los loaders estan en `fastcu/live/brain.py`.
- El modelo depende de macOS y de la API de Accesibilidad; no hay soporte documentado para Linux o Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la prueba de Kinglet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinglet | Gate 23M + LoRA 16,5M sobre d1-2B (1,9B) | No disponible | 86,8% comandos correctos; 52% de pasos antes de la pausa | lfm1.0 | Hugging Face, local |
| d1-2B sin adaptar | 1,9B | No disponible | 70,2% comandos correctos; 26% de pasos antes de la pausa | No disponible | Hugging Face (LiquidAI) |
| Jev (TypeSafe) | No disponible | No disponible | 86,0% comandos correctos; 37% de pasos antes de la pausa | No disponible | Nube |
| GPT-6.1 Sol | No disponible | No disponible | 88,8% comandos correctos; espera a que el usuario termine | No disponible | Nube |

## Limitaciones y advertencias

- Solo procesa texto de la API de Accesibilidad de macOS: no ve pixeles y no puede hacer clic arbitrario por coordenadas.
- Soporte exclusivo de macOS y de ingles; no hay version para otros sistemas ni otros idiomas.
- En tareas multi-paso abiertas el rendimiento cae notablemente (5 de 23), muy por debajo de un modelo de razonamiento grande con capturas; por eso OpenDive ofrece la delegacion ("hand off").
- Riesgo de falsos positivos del gate: se mitiga porque el modelo de accion puede responder "not yet", pero anade latencia cuando ocurre.
- Las acciones irreversibles requieren confirmacion en OpenDive, lo que implica que el modelo por si solo no es seguro para ejecutar acciones destructivas.
- La licencia `lfm1.0` (etiquetada como `other` en Hugging Face) impone condiciones que deben revisarse antes de uso comercial; no se detallan en la informacion disponible.
- El modelo se publico con 0 descargas y 0 likes y el repositorio se actualizo el 18 de diciembre de 2026; no hay datos de benchmarks independientes.
- El conjunto de evaluacion (356 comandos sobre 12 pantallas) es pequeno y fue etiquetado por el propio autor, por lo que los resultados deben tomarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/sahilmahendrakar/Kinglet-2B
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Modelo base del gate: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Articulo tecnico: https://www.sahilmahendrakar.com/writings/opendive
- Codigo: https://github.com/sahilmahendrakar/opendive
- Aplicacion: https://tryopendive.com
- Modelo de transcripcion asociado: https://huggingface.co/sahilmahendrakar/Earlybird-29M
