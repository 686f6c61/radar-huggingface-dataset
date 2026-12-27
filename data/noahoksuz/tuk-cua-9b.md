# noahoksuz/tuk-cua-9B

## Resumen
tuk-cua-9B es un adaptador LoRA para el modelo Hcompany/Holo-3.1-9B, de 9.000 millones de parametros, orientado a computer-use y automatizacion de interfaces graficas. Lo desarrolla el usuario noahoksuz y toma como base el modelo multimodal Holo-3.1-9B, coincidiendo en el mismo recetario de datos y hiperparametros que el hermano tuk-cua-4B. La propuesta del modelo es un agente de interfaz grafica puramente visual: recibe una captura de pantalla y una tarea, y responde con acciones de raton y teclado, sin usar terminal, arbol de accesibilidad ni API.

Su relevancia actual viene del resultado de 59,91 puntos en OSWorld-Verified bajo un protocolo propio (360 tareas, GUI-only, 50 pasos), una banda estrecha de mejora frente a su hermano 4B (57,14) y todavía lejos del modelo profesor Holo4-27B (73,58), pero con un ratio de rechazo de tareas imposibles del 94,9%. Es un modelo pequeno dentro de su categoria, con ventana de contexto configurable hasta 65.536 tokens en la guia de despliegue, y con una licencia Apache-2.0 que facilita la experimentacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre base multimodal Holo-3.1-9B (los módulos adaptados incluyen q/k/v/o_proj, in_proj_qkv, in_proj_z, out_proj y gate/up/down_proj; torre de visión congelada) |
| Parametros totales | 9B (base); el adaptador LoRA no informa su tamaño propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens en la configuracion de vLLM indicada por el autor; la model card no fija un maximo nativo |
| Tipos de cuantizacion | Base cargada en 4-bit NF4 durante el entrenamiento (QLoRA); en inferencia el adaptador se aplica sobre la base BF16. No se listan formatos cuantizados preempaquetados |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | peft y safetensors (repositorio de 0,3 GB) |

## Arquitectura y entrenamiento
El modelo no es un modelo completo, sino un adaptador LoRA (r = 64, α = 128) montado sobre Hcompany/Holo-3.1-9B, un modelo multimodal que genera texto a partir de imagen y texto y que se usa como agente de function calling. El adaptador se entrena sobre un mix de 13.000 muestras compuesto por pasos generados por el profesor Holo4-27B, pasos verificados de estudiantes, replay de tareas de grounding y declaraciones de tareas imposibles y gemelas. Se usa una learning rate de 5e-5 con decaimiento cosinus, 1,5 épocas y un peso de 0,4 para los tokens de razonamiento.

El entrenamiento se realiza con QLoRA cargando la base en 4-bit NF4, mientras que en inferencia se aplica el adaptador sobre el peso BF16. La torre de visión queda congelada. El autor no proporciona nada de OSWorld en el entrenamiento: ni tareas, ni estados, ni trayectorias. Esta separacion refuerza la evaluacion pero limita la comparacion con otros modelos en la misma categoria.

## Capacidades
- Generacion de acciones de raton y teclado a partir de capturas de pantalla: clicks, escritura, scroll y arrastre en entorno de escritorio Ubuntu.
- Operacion de aplicaciones reales: Chrome, LibreOffice, GIMP, VS Code y Thunderbird.
- Funcionamiento GUI-only: sin terminal, sin arbol de accesibilidad y sin API, basado en pixeles.
- Function calling y agente multiturno con bucles de varios pasos, con coordenadas enteras en una rejilla de 0 a 1000 y tres capturas recientes como contexto.
- Herramienta de finalizacion (`answer` tool) para cerrar la tarea.
- Declaracion de tareas imposibles: 94,9% de tasa de rechazo correcto segun la evaluacion del autor.
- Soporte de razonamiento con etiquetas think (el parser de razonamiento usado en vLLM es `qwen3`).
- Contexto multimodal con hasta 5 imagenes por prompt en la configuracion de vLLM recomendada.
- Ingles como idioma de destino.

## Casos de uso
- Automatizacion de tareas de escritorio repetitivas: el agente puede completar flujos en Chrome o LibreOffice a partir de una captura y una instruccion, gracias a la rejilla de coordenadas y la capacidad de multi-paso con 50 iteraciones.
- Testing de aplicaciones de escritorio: el modelo puede servir como actor de pruebas de regresion en una VM aislada, ejecutando secuencias de clicks y escritura y reportando tras `answer` el resultado.
- Accesibilidad asistida: un usuario con movilidad reducida puede delegar en el modelo la seleccion de elementos visuales en pantalla, con la precaucion de operar en un entorno controlado.
- Formacion y demos de agentes de GUI: util como modelo pequeño y barato para drones de evaluacion o generacion de trayectorias sinteticas, al estar construido sobre una base de 9B y con 65.536 tokens de contexto.
- Automatizacion de escritorio en portatiles con una sola GPU: al usar LoRA sobre Holo-3.1-9B, se puede servir en una sola GPU, ideal para prototipado sin acceso a hardware grande.
- Tareas con rechazo explicito cuando la instruccion no es ejecutable: gracias a la deteccion de tareas imposibles (94,9%), encaja en pipelines que deben filtrar peticiones antes de enviarlas a un entorno real.
- Extraccion de datos de aplicaciones sin API: permite leer pantallas de aplicaciones legacy y devolver informacion estructurada mediante llamadas a herramientas, aunque sin acceso al arbol de accesibilidad.
- Integracion en un bucle de agente con vLLM y function calling: la configuracion de vLLM documentada por el autor permite desplegar el modelo con `--enable-lora --max-lora-rank 64` y parser `qwen3_coder`.

## Benchmarks y rendimiento
| Modelo | OSWorld-Verified (GUI-only) | Feasible | Infeasible |
|---|---|---|---|
| Holo-3.1-4B (base de tuk-cua-4B) | 50,10 ± 1,18 | 51,2 | 35,9 |
| tuk-cua-4B | 57,14 ± 2,06 | 54,6 | 89,8 |
| tuk-cua-9B | 59,91 ± 1,00 | 57,2 | 94,9 |
| Holo4-27B (profesor, 1 ejecucion) | 73,58 | 71,8 | 96,2 |

Datos del autor bajo protocolo P (360 tareas, GUI-only, 50 pasos, media ± desviacion estandar de 3 ejecuciones). La comparacion emparejada por tarea frente a tuk-cua-4B da +2,76 puntos con intervalo de confianza al 95% de [-0,40, +5,91] y p = 0,08 en test de signos; el autor afirma que la ventaja no es estadisticamente significativa. No hay resultados publicados de MMLU, HumanEval o GSM8K. Los comparadores del grafico no fueron re-ejecutados en el arnes del autor y las ejecuciones no han sido verificadas por los mantenedores de OSWorld.

## Requisitos de hardware
- El adaptador se sirve junto a la base Holo-3.1-9B en BF16; el autor indica que entrenamiento se hizo con una sola RTX 5090 en 4-bit, pero en inferencia la base BF16 requiere aproximadamente entre 18 y 20 GB de VRAM solo por los pesos, mas memoria para cache KV.
- En GPUs de consumo: una RTX 4090 (24 GB) es el minimo practico para correr la base BF16 con adaptador; con cuantizacion adicional bajaria el requisito, pero el autor no publica receta.
- GPUs recomendadas: RTX 5090 o A100/H100 para despliegue en produccion con contexto largo (65.536 tokens) y varias imagenes por prompt.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64 --lora-modules tuk-cua-9B=...`, `--enable-prefix-caching`, `--chat-template-content-format openai`, `--enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser qwen3` y limite multimodal de 5 imagenes de 1920x1080. No hay recetas publicadas para llama.cpp u Ollama (no parecen soportar la base multimodal completa `image-text-to-text` ni adaptador LoRA en ese formato).
- Latencia y throughput: no disponibles. La model card no los reporta; los pasos de evaluacion limitan a 50 pasos por episodio.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | OSWorld-Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tuk-cua-9B | 9B (base) + LoRA | hasta 65.536 | 59,91 ± 1,00 | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| tuk-cua-4B | 4B (base) + LoRA | no disponible en esta fuente | 57,14 ± 2,06 | Apache-2.0 | Hugging Face |
| Holo-3.1-4B | 4B | no disponible | 50,10 ± 1,18 | no disponible (base del 4B) | Hugging Face |
| Holo4-27B (profesor) | 27B | no disponible | 73,58 | CC-BY-NC-4.0 | Hugging Face (autor Hcompany) |

Comparaciones adicionales con otros agentes de computer-use fuera del arnes del autor no estan disponibles en la fuente.

## Limitaciones y advertencias
- Sesgos conocidos: el modelo solo soporta ingles; para entornos en castellano no hay evaluacion.
- Riesgo de alucinacion: no se mide de forma independiente; el autor reporta que la base sin afinar casi nunca declaraba una tarea imposible (3% de recall interno) y hacia llamadas mal formadas en el 3% de los pasos, lo que el adaptador mitiga pero no elimina.
- Declaraciones excesivamente cautas de "infeasible" sobre tareas que si son factibles (alrededor de 15 por ejecucion), lo que reduce la tasa de exito real.
- Escasa recuperacion de errores propios: muchos episodios alcanzan el tope de 50 pasos.
- Evaluacion restringida a un solo benchmark (OSWorld-Verified) y un solo arnes; no hay resultados publicados en otras tareas.
- Debe ejecutarse siempre en una VM aislada: es un agente que actua sobre un escritorio real y no puede recibir acceso a recursos no sacrificables.
- Restricciones de licencia: el adaptador sigue la Apache-2.0 de Holo-3.1-9B, pero las trayectorias de entrenamiento fueron generadas con Holo4-27B, que esta bajo CC-BY-NC-4.0; el uso comercial debe revisarse con esas condiciones.
- La significacion estadistica de la mejora frente a tuk-cua-4B es marginal (test de signos p = 0,08); el autor recomienda el 4B como opcion por defecto.
- El numero de descargas y likes es nulo en el momento de la ficha, lo que indica que el modelo no ha sido todavia validado por la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/noahoksuz/tuk-cua-9B
- Codigo y configuraciones: https://github.com/NoahOksuz/tuk-cua
- Hermano 4B: https://huggingface.co/noahoksuz/tuk-cua-4B
- Base: https://huggingface.co/Hcompany/Holo-3.1-9B
- Carpeta del bucle del agente para OSWorld: https://github.com/NoahOksuz/tuk-cua/tree/main/eval/osworld/holo
- Paper (arXiv ID pendiente de asignacion segun el autor): no disponible
- Demo: no disponible
