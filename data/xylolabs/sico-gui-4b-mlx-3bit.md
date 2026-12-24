# Xylolabs/Sico-GUI-4B-MLX-3bit

## Resumen

Sico-GUI-4B-MLX-3bit es una cuantizacion en 3 bits en formato MLX del modelo multimodal Sico-GUI-4B de Microsoft, un agente GUI para Android que observa la pantalla mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. El modelo base deriva de Qwen3.5-4B y se ha afinado a lo largo de siete rondas de un bucle de coevolucion datos-modelo, con una ventana de contexto de 262.144 tokens.

Esta variante concreta la publica Xylolabs y esta pensada para ejecutarse con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon. Aplica cuantizacion 3-bit mediante OBS (optimization-based quantization) manteniendo el codificador visual en BF16, lo que reduce el repositorio a 2,9 GB frente a los 5,14 GB de la variante de 8 bits. Es relevante porque permite desplegar un agente GUI multimodal de 4B en equipos con memoria unificada limitada, a costa de una perdida medible de fidelidad respecto al modelo en BF16.

La ficha describe el modelo base y la cuantizacion; los datos de entrenamiento, arquitectura interna y benchmarks de tareas Android provienen de la model card de Microsoft, mientras que las metricas de degradacion por cuantizacion provienen de Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto), base Qwen3.5-4B |
| Parametros totales | 4B (modelo base); recuento de parametros de la variante cuantizada sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3-bit MLX con OBS; codificador visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), libreria `mlx` |
| Tamano del repositorio | 2,9 GB |
| Modelo base | microsoft/Sico-GUI-4B (commit `4761338ce00b`) |
| Entradas | Tarea del usuario (texto), captura actual, resumenes de pasos previos |
| Salidas | Bloque de razonamiento y resumen de paso, seguido de un bloque de tool-call con accion JSON etiquetada en XML |
| Fecha de publicacion del base | 4 de diciembre de 2026 |
| Fecha de creacion de esta variante | 5 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base es un LM multimodal decoder-only que combina un codificador visual con un backbone de lenguaje Qwen3.5-4B. Recibe como entrada la tarea en texto, la captura de pantalla actual y los resumenes de los pasos anteriores, y produce un bloque de razonamiento seguido de una unica llamada a herramienta con la accion JSON etiquetada en XML. La ventana de contexto es de 262.144 tokens, lo que permite mantener historiales largos de interaccion con la interfaz.

El entrenamiento se realizo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,4 dias en total, repartidos en siete rondas de coevolucion datos-modelo. En cada ronda, un modelo mas fuerte explora el entorno y genera trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion; esas trayectorias se convierten en ejemplos de entrenamiento y en tareas de correccion y cobertura para la ronda siguiente. No se detalla en la informacion disponible si hubo RLHF, DPO u otras etapas de alineamiento.

La cuantizacion de esta variante la realiza Xylolabs con OBS sobre los pesos MLX, dejando el codificador visual en BF16. Las metricas de fidelidad se midieron en una NVIDIA H200 des-cuantizando los pesos MLX al modelo PyTorch y comparando contra BF16.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de capturas de pantalla.
- Control de interfaz Android mediante acciones estructuradas: tap, type, scroll, navigate y answer.
- Emision de llamadas a herramienta (tool calling) en formato JSON etiquetado en XML, con un bloque de razonamiento previo.
- Ejecucion de tareas GUI de extremo a extremo con planificacion multi-paso y resumen de pasos previos.
- Comprension de imagen y texto conjuntamente (pipeline `image-text-to-text`).
- Contexto muy largo (262.144 tokens) para mantener el historial de la tarea.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito: la model card describe un bloque de razonamiento y resumen de paso antes de la accion; no se mencionan etiquetas think literales.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede recorrer flujos de la app emitiendo acciones tap/type/scroll sobre capturas reales, util para generar pruebas end-to-end sin scripts manuales.
- Asistentes de accesibilidad en movil: dado un objetivo en lenguaje natural, el agente observa la pantalla y ejecuta la secuencia de acciones necesaria para completarlo en nombre del usuario.
- Rellenado de formularios y flujos administrativos: con la ventana de 262.144 tokens puede conservar el estado de un formulario largo y decidir el siguiente campo a completar.
- Automatizacion de tareas repetitivas en apps de terceros: navegacion entre pantallas, busqueda y seleccion de elementos mediante acciones estructuradas.
- Investigacion en agentes GUI: el modelo sirve como politica base para experimentos de coevolucion datos-modelo y para evaluacion en AndroidWorld.
- Prototipado en Apple Silicon: la variante 3-bit MLX permite ejecutar y depurar el agente en un Mac con memoria unificada, sin GPU dedicada, antes de desplegar en produccion.
- Generacion de datos sinteticos de interaccion: el agente puede explorar apps y producir trayectorias que alimenten un SMG o un dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (por ejemplo AndroidWorld) en la informacion disponible. La model card del base menciona la evaluacion en AndroidWorld (116 tareas) por tasa de exito, pero no incluye la tabla de resultados en el texto proporcionado.

Si se incluyen metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200:

| Variante | Tamano | WikiText-2 KL | Top-1 | Plain-text chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 3-bit | 2,93 GB | 0,114312 | 84,54 % | 0,137352 | 0,104636 | 85,06 % |
| Xylolabs MLX 4-bit | 3,25 GB | 0,040179 | 90,58 % | 0,050589 | 0,036278 | 91,25 % |
| Xylolabs MLX 6-bit | 4,08 GB | 0,004768 | 96,45 % | 0,005332 | 0,004465 | 96,33 % |
| Xylolabs MLX 8-bit | 5,14 GB | 0,001266 | 98,14 % | 0,001242 | 0,001087 | 98,24 % |

La variante 3-bit es la de menor tamano y la de mayor divergencia KL; la 8-bit se aproxima mas al BF16 con un coste de 5,14 GB.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio de pesos ocupa 2,9 GB; el modelo base es de 4B parametros y la variante 3-bit reduce el peso de los pesos de lenguaje manteniendo el codificador visual en BF16. No se proporciona una cifra de VRAM medida.
- GPU recomendadas: la cuantizacion esta pensada para Apple Silicon (MLX); las mediciones de fidelidad se hicieron en NVIDIA H200 des-cuantizando a PyTorch, no para inferencia MLX.
- Cabe en consumer GPU: en equipos Apple con memoria unificada de 8 GB o mas es plausible, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `mlx_lm.generate --model Xylolabs/Sico-GUI-4B-MLX-3bit --prompt "Hello"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sico-GUI-4B-MLX-3bit (esta ficha) | 4B | 262.144 | MLX 3-bit | MIT | 2,93 GB, top-1 84,54 % en WikiText-2 |
| Xylolabs Sico-GUI-4B-MLX-4bit | 4B | 262.144 | MLX 4-bit | MIT | 3,25 GB, top-1 90,58 % |
| Xylolabs Sico-GUI-4B-MLX-8bit | 4B | 262.144 | MLX 8-bit | MIT | 5,14 GB, top-1 98,14 % |
| microsoft/Sico-GUI-4B | 4B | 262.144 | safetensors (BF16) | MIT | Modelo base sin cuantizar |
| microsoft/Sico-GUI-2B / 9B | 2B / 9B | 262.144 | safetensors | MIT | Mismos datos y metodo, distinto tamano |

No se dispone de datos de otros agentes GUI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 3-bit introduce una degradacion notable: KL de 0,114 en WikiText-2 y top-1 de 84,54 %, frente a 0,0013 y 98,14 % en 8-bit. Para tareas sensibles a la precision conviene usar 4-bit o superior.
- El agente esta especializado en Android y en acciones GUI; no es un modelo de proposito general y puede degradarse fuera de ese dominio.
- Riesgo de alucinacion en la interpretacion de capturas y en la eleccion de acciones; no se documentan tasas de error por accion.
- No se especifican sesgos conocidos ni cobertura de idiomas.
- La licencia MIT del modelo base y de la cuantizacion permite uso comercial, pero conviene revisar los terminos del modelo base Qwen3.5-4B y de las apps objetivo.
- El recuento de parametros de la variante cuantizada no esta verificado; no debe inferirse VRAM a partir de el.
- El codificador visual permanece en BF16, por lo que el ahorro de memoria es menor de lo que sugiere el ratio 3-bit.
- No se han publicado resultados de AndroidWorld en la informacion disponible, por lo que el rendimiento real en tareas GUI no esta cuantificado aqui.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/sico-gui-4b-mlx-3bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio Sico: https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- AndroidWorld: https://github.com/google-research/android_world
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
