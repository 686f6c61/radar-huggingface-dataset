# Xylolabs/Sico-GUI-2B-MLX-8bit

## Resumen

Sico-GUI-2B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo multimodal microsoft/Sico-GUI-2B, publicada por Xylolabs. El modelo original es un agente de interfaz grafica (GUI agent) para Android desarrollado por Microsoft Research dentro del proyecto Sico, que explora la coevolucion datos-modelo: las interacciones del agente generan nuevos datos de entrenamiento que refinan el modelo en rondas sucesivas. Esta version cuantizada reduce el peso del repositorio a 2,66 GB manteniendo una fidelidad muy alta respecto a la referencia BF16 en GPU.

El modelo base parte de Qwen3.5-2B y se ha afinado a lo largo de siete rondas de coevolucion, con un contexto declarado de 262.144 tokens. Observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) en bloques JSON con etiquetas XML, precedidas de un bloque de razonamiento. La relevancia de esta ficha concreta radica en que permite ejecutar un agente GUI multimodal de 2B parametros en hardware Apple Silicon con perdida de calidad minima (KL de 0,001369 en WikiText-2 y 97,77 % de acuerdo top-1 frente al BF16 de referencia).

La cuantizacion emplea un esquema de 8 bits con codificador de vision en BF16 y refit de dos pasadas (full-H OBS y Gauss-Seidel), segun la model card. La licencia es MIT tanto para el modelo base como para esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto), basado en Qwen3.5-2B |
| Parametros totales | 2.213.241.664 (2,2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), cuantizacion de 8 bits, codificador de vision en BF16 |
| Tamano del repositorio | 2,7 GB (fichero cuantizado de 2,66 GB) |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | microsoft/Sico-GUI-2B (commit 35e4b1941e5b) |
| Fecha de publicacion | 5 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que combina un codificador de vision con un LM de texto. Recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y produce un bloque de razonamiento y resumen del paso seguido de un unico bloque de llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento del modelo original se realizo en siete rondas de coevolucion datos-modelo sobre 8 GPU NVIDIA H20 durante 3,2 dias en total, entre octubre y diciembre de 2026. Cada ronda combina la exploracion del modelo (que genera trayectorias y ejemplos de entrenamiento) con la actualizacion del State Machine Graph de cada aplicacion, del que se derivan tareas de correccion y cobertura y datos sinteticos de capacidad.

Esta version concreta es una cuantizacion post-entrenamiento para MLX con cuantizacion de 8 bits y codificador de vision mantenido en BF16. El autor aplica un refit de dos pasadas con OBS full-H y Gauss-Seidel, y reporta metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en GPU completa, con un control de auto-KL de 0,000000. No se detalla en la informacion disponible la composicion exacta del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Percepcion visual de capturas de pantalla de Android y comprension de la jerarquia de la interfaz.
- Generacion de acciones estructuradas en JSON (tap, type, scroll, navigate, answer) dentro de un bloque de llamada a herramienta con etiquetas XML.
- Razonamiento multi-paso: emite un bloque de razonamiento y un resumen de cada paso antes de la accion.
- Ejecucion de tareas de extremo a extremo en aplicaciones Android a partir de una instruccion en lenguaje natural.
- Soporte de tool calling mediante el esquema de accion JSON estructurado.
- Capacidad de agente con memoria de pasos previos resumida en el contexto.
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interaccion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede recorrer flujos de la app emitiendo taps y entradas de texto, y usarse como generador de casos de prueba end-to-end sobre el emulador o dispositivo real.
- Agente de accesibilidad: interpretar la pantalla y ejecutar acciones en nombre de usuarios con dificultades motoras, aprovechando la salida estructurada de acciones.
- RPA movil en produccion: sustituir scripts fragiles por un agente que razona sobre la captura actual y el historial resumido, con contexto de 262.144 tokens para tareas largas.
- Asistente de soporte que navega la app del cliente: el modelo puede leer la pantalla y completar pasos de configuracion o diagnostico guiando al usuario o actuando directamente.
- Generacion de datos de entrenamiento para agentes GUI: ejecutar el modelo sobre apps y registrar trayectorias para alimentar el ciclo de coevolucion datos-modelo descrito por Microsoft.
- Prototipado en local sobre Apple Silicon: gracias a la cuantizacion de 8 bits y MLX, permite experimentar con un agente GUI multimodal en un Mac sin GPU dedicada, con una fidelidad de 97,77 % top-1 frente al BF16.
- Evaluacion comparativa de estrategias de agente: usar las variantes de 3, 4, 6 y 8 bits para medir el impacto de la cuantizacion en la tasa de exito de tareas.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion reportadas por el autor frente a la referencia BF16 en GPU completa (control de auto-KL 0,000000):

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 8bit | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |
| Xylolabs MLX 6-bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| Xylolabs MLX 4-bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| Xylolabs MLX 3-bit | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |

El modelo base se evalua en AndroidWorld (116 tareas) mediante tasa de exito; la model card indica que las puntuaciones de Sico-GUI son la media de tres ejecuciones, pero el valor numerico concreto no aparece en la informacion disponible. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K para esta variante.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: aproximadamente 2,7-3 GB para los pesos en 8 bits, mas el coste de activaciones y cache KV; con contexto de 262.144 tokens la cache KV puede crecer de forma significativa y requerir varios GB adicionales.
- Hardware objetivo: Apple Silicon con MLX (serie M1, M2, M3, M4 y superiores); el modelo esta empaquetado especificamente para el framework MLX.
- GPU NVIDIA: no es el objetivo de esta conversion; para CUDA conviene usar los pesos originales de microsoft/Sico-GUI-2B en BF16 o cuantizaciones GGUF/AWQ si estuvieran disponibles (no confirmadas en la informacion proporcionada).
- Cabe en GPU de consumo: si, en cualquier Mac con al menos 8 GB de memoria unificada para contexto corto; para contexto largo se recomienda 16 GB o mas.
- Opciones de despliegue: runtime MLX (mlx-lm / mlx-vlm) con version que soporte microsoft/Sico-GUI-2B; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-2B-MLX-8bit | 2,2B | 262.144 | MLX 8 bits | MIT | Hugging Face |
| microsoft/Sico-GUI-2B (base) | 2B | 262.144 | BF16 | MIT | Hugging Face |
| Xylolabs/Sico-GUI-2B-MLX-4bit | 2,2B | 262.144 | MLX 4 bits | MIT | Hugging Face |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible | BF16 | MIT | Hugging Face |
| microsoft/Sico-GUI-4B | 4B | no disponible | BF16 | MIT | Hugging Face |

La comparativa se limita a la propia familia Sico-GUI y a sus variantes cuantizadas, ya que en la informacion disponible no se aportan datos de otros agentes GUI multimodales comparables (por ejemplo, de otros fabricantes) con los que contrastar parametros y rendimiento.

## Limitaciones y advertencias

- El modelo esta especializado en GUI de Android; su uso fuera de ese dominio (escritorio, web, otras plataformas) no esta validado en la informacion disponible.
- Riesgo de alucinacion en la identificacion de elementos de la pantalla y en la generacion de acciones: una accion mal dirigida puede tener efectos reales en el dispositivo.
- La salida depende de la calidad y resolucion de la captura de pantalla; cambios de tema, idioma o layout de la app pueden degradar el rendimiento.
- Idiomas soportados no declarados: no se puede garantizar un comportamiento correcto en castellano ni en otras lenguas distintas del ingles sin evaluacion previa.
- La cuantizacion de 8 bits introduce una divergencia pequena pero no nula (KL 0,001369; 97,77 % top-1); para tareas criticas conviene validar contra el BF16 original.
- El contexto de 262.144 tokens implica un coste de memoria KV considerable; en Macs con poca memoria unificada puede provocar swapping y latencia alta.
- Esta conversion es solo para MLX; no es directamente portable a CUDA, vLLM o llama.cpp.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los terminos del modelo base microsoft/Sico-GUI-2B y de Qwen3.5-2B, de los que hereda cualquier restriccion adicional.
- El repositorio tiene un numero muy bajo de descargas (64) y cero likes en el momento de la consulta; se trata de una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Variante 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Repositorio Sico en GitHub: https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Codigo del harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research sobre evolucion agentica: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld (benchmark): https://github.com/google-research/android_world
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
