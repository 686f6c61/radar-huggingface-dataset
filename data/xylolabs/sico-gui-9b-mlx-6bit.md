# Xylolabs/Sico-GUI-9B-MLX-6bit

## Resumen

Sico-GUI-9B-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo multimodal microsoft/Sico-GUI-9B, un agente de interfaz grafica para Android desarrollado por Microsoft dentro del proyecto Sico. El modelo original observa la pantalla del movil mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo, combinando un bloque de razonamiento con una llamada a herramienta en JSON etiquetada en XML.

El modelo base tiene 9B parametros, una ventana de contexto de 262.144 tokens y deriva de Qwen/Qwen3.5-9B tras siete rondas de co-evolucion datos-modelo. Esta variante de Xylolabs aplica cuantizacion de 6 bits con OBS manteniendo el codificador de vision en BF16, lo que reduce el repositorio a 8,19 GB frente a los 10,43 GB de la version de 8 bits, con una divergencia KL media muy baja (0,0035 en held-out) y un 97,10 % de coincidencia top-1 frente al original BF16.

Es relevante para desarrolladores que quieran ejecutar un agente GUI multimodal localmente en hardware Apple Silicon sin renunciar apenas a fidelidad numerica respecto al modelo original, ya que la perdida de precision es marginal en comparacion con las variantes de 3 y 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto), familia Qwen3.5 |
| Parametros totales | 9B (segun model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (MLX, cuantizacion OBS); codificador de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), dos ficheros: model-00001-of-00002.safetensors y model-00002-of-00002.safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal decoder-only de 9B parametros derivado de Qwen/Qwen3.5-9B, con un codificador de vision acoplado que procesa capturas de pantalla junto con texto. La entrada combina la tarea del usuario, la captura actual y resumenes de pasos previos; la salida consiste en un bloque de razonamiento y resumen de paso seguido de una unica llamada a herramienta con un JSON accionable etiquetado en XML. El entrenamiento del modelo original se realizo entre octubre y noviembre de 2026 sobre 8 x NVIDIA H20 durante 4,5 dias repartidos en siete rondas de co-evolucion datos-modelo, un bucle cerrado en el que las trayectorias generadas alimentan grafos de maquina de estados por aplicacion y generan nuevas tareas para la siguiente ronda.

La cuantizacion de esta version concreta es una conversion a 6 bits para la libreria mlx (compatible con mlx-lm y mlx-vlm) mediante OBS, manteniendo el codificador de vision en BF16. La model card documenta divergencia KL frente al BF16 original: 0,0043 en WikiText-2, 0,0041 en chat y 0,0035 en held-out, con un 97,10 % de coincidencia top-1 y 6/7 aciertos en una bateria de siete preguntas cortas (incluida la lectura del interruptor de Wi-Fi en una captura de Android). Hubo una correccion de nombres de tensores de vision en model-00002-of-00002.safetensors el 22 de diciembre de 2026, por lo que conviene redescargar si se obtuvo el repositorio antes de esa fecha.

## Capacidades

- Comprension de capturas de pantalla de Android y generacion de acciones GUI estructuradas: tap, type, scroll, navigate y answer.
- Emision de un bloque de razonamiento previo a la accion, en formato etiquetado.
- Generacion de llamadas a herramienta con argumentos en JSON etiquetado en XML, apto para orquestacion por un harness externo.
- Planificacion multietapa con resumenes de pasos previos como entrada contextuada.
- Ventana de contexto de 262.144 tokens, suficiente para mantener historial largo de interacciones y capturas.
- Capacidad multimodal imagen-texto a texto (pipeline image-text-to-text).
- Soporte nativo en mlx-lm y mlx-vlm para Apple Silicon.

## Casos de uso

- Automatizacion de pruebas de aceptacion en Android: el modelo recibe la captura actual y la tarea descrita en texto y emite acciones tap/type/scroll, de modo que un harness puede recorrer flujos de usuario sin escribir selectores manuales; su contexto de 262.144 tokens permite mantener toda la sesion de prueba en una sola ventana.
- Ejecucion local de agentes GUI en Mac: al estar en formato MLX 6-bit ocupa 8,19 GB, lo que permite correrlo integramente en Apple Silicon sin depender de la nube, algo util para entornos con requisitos de confidencialidad.
- Asistente de accesibilidad sobre dispositivo: lectura de pantallas complejas y generacion de respuestas o acciones guiadas (navigate/answer) a partir de capturas, con un KL casi identico al BF16 original (0,0035 en held-out).
- Generacion de datos sinteticos de interaccion para entrenamiento de otros agentes: el modelo puede recorrer aplicaciones y registrar trayectorias etiquetadas, que luego se usan como corpus supervisado.
- Recuperacion asistida en atencion al usuario: extraer el estado de una aplicacion a partir de una captura y proponer la siguiente accion, apoyandose en el bloque de razonamiento para justificar la decision.
- Orquestacion multiagente: al emitir llamadas a herramienta en JSON etiquetado, puede integrarse en un entorno agentico mayor donde un planificador externo delega la interaccion con el telefono en este modelo.
- Prototipado rapido de flujos de automatizacion en movil con un modelo de peso ligero (repo de 8,2 GB) frente a la variante de 8 bits (10,43 GB), con perdida de precision documentada y marginal.

## Benchmarks y rendimiento

La model card del repositorio Xylolabs incluye datos de fidelidad frente al modelo BF16 original (divergencia KL, coincidencia top-1 y siete preguntas cortas), pero no resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks estándar en la informacion disponible.

Fidelidad comparada de las cuantizaciones MLX:

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Top-1 medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,89 GB | 0,0848 | 0,0991 | 0,0812 | 87,45 % | 6/7 |
| Xylolabs MLX 4-bit | 6,57 GB | 0,0282 | 0,0361 | 0,0276 | 92,51 % | 6/7 |
| Xylolabs MLX 6-bit | 8,19 GB | 0,0043 | 0,0041 | 0,0035 | 97,10 % | 6/7 |
| Xylolabs MLX 8-bit | 10,43 GB | 0,0003 | 0,0003 | 0,0002 | 99,19 % | 6/7 |

## Requisitos de hardware

- Tamano en disco del repositorio: 8,2 GB (pesos MLX 6-bit, vision en BF16). La VRAM o memoria unificada necesaria es al menos este tamano mas el overhead de activaciones, no disponible de forma precisa.
- Diseñado para Apple Silicon mediante la libreria mlx. No hay datos oficiales sobre GPU NVIDIA para esta variante; el modelo base se entreno con 8 x NVIDIA H20.
- En Mac con memoria unificada de 16 GB en adelante cabe holgadamente; en 8 GB el margen es muy estrecho y no se recomienda para contexto largo.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Sico-GUI-9B-MLX-6bit --prompt "Hello"`) y mlx-vlm (repositorio Neywa-Labs/mlx-vlm). El modelo original Sico-GUI-9B puede ejecutarse en otros frameworks, pero esta cuantizacion concreta es MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-9B-MLX-6bit | 9B | 262.144 | MLX safetensors 6-bit | MIT | Cuantizacion OBS, vision BF16, 8,19 GB |
| microsoft/Sico-GUI-9B (original) | 9B | 262.144 | safetensors BF16 | MIT | Referencia de fidelidad; mayor tamano en disco |
| Xylolabs/Sico-GUI-9B-MLX-4bit | 9B | 262.144 | MLX 4-bit | MIT | 6,57 GB, KL held-out 0,0276 (7,9x mayor que 6-bit) |
| Xylolabs/Sico-GUI-9B-MLX-8bit | 9B | 262.144 | MLX 8-bit | MIT | 10,43 GB, KL held-out 0,0002 |

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda todas las limitaciones del base microsoft/Sico-GUI-9B, incluida la restriccion al dominio GUI de Android; no se ha verificado su uso para otras plataformas.
- La fidelidad numerica, aunque alta, no es perfecta: KL held-out 0,0035 y 97,10 % de coincidencia top-1, con 6/7 en una bateria muy corta; la variante 3-bit falla al leer el interruptor de Wi-Fi en una captura de Android, y la 6-bit acierta en ese caso, pero no hay evaluacion exhaustiva.
- Los benchmarks publicados son de fidelidad respecto al BF16, no de rendimiento de tareas (no hay MMLU, HumanEval, tasas de exito en tareas Android, etc.).
- Idiomas soportados: no disponible; implica incertidumbre sobre el comportamiento multilingue mas alla del modelo base.
- Riesgo de alucinacion no evaluado en la model card; en tareas GUI la salida estructurada reduce pero no elimina el riesgo de acciones erroneas.
- Licencia MIT permite uso comercial sin restricciones declaradas, pero conviene revisar LICENSE del repositorio por si hay avisos adicionales.
- Se corrigieron nombres de tensores de vision en model-00002-of-00002.safetensors el 22 de diciembre de 2026; si se descargo antes, hay que volver a bajarlo.
- El recuento de parametros no esta verificado mas alla de la model card original: no se deben inferir tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-9b-mlx-6bit/
- mlx-vlm (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio Sico (Microsoft): https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Harness de evaluacion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Variantes 3-bit, 4-bit y 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit, https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit, https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
