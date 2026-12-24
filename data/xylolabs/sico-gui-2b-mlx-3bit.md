# Xylolabs/Sico-GUI-2B-MLX-3bit

## Resumen
Sico-GUI-2B-MLX-3bit es una cuantizacion en 3 bits en formato MLX del modelo multimodal Sico-GUI-2B de Microsoft, un agente de interfaz grafica disenado para controlar dispositivos Android a partir de capturas de pantalla. El modelo original parte de Qwen3.5-2B y se ha afinado durante siete rondas de un proceso de coevolucion datos-modelo del proyecto Sico, que genera nuevas trayectorias de interaccion para ampliar el conjunto de entrenamiento de forma iterativa.

Con 2.000 millones de parametros y una ventana de contexto de 262.144 tokens, el modelo recibe la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y emite un bloque de razonamiento seguido de una llamada a herramienta con una accion JSON etiquetada en XML (tap, type, scroll, navigate o answer). Es relevante porque permite desplegar un agente GUI multimodal en hardware Apple Silicon con un peso de solo 1,75 GB, frente a los 2,66 GB de la variante de 8 bits, a cambio de una perdida medible de fidelidad respecto al modelo BF16.

Esta ficha cubre la variante cuantizada de Xylolabs; los datos de arquitectura, entrenamiento y licencia provienen de la model card del modelo base microsoft/Sico-GUI-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (imagen + texto -> texto); base Qwen3.5-2B |
| Parametros totales | 2B (segun model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits en MLX, cuantizado con OBS; el encoder de vision permanece en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (repo de 1,8 GB; archivo de cuantizacion de 1,75 GB) |

## Arquitectura y entrenamiento
El modelo base es un LM multimodal decoder-only de 2B parametros construido sobre Qwen3.5-2B que procesa imagen y texto para generar texto. En la inferencia, el modelo consume la tarea del usuario, la captura de pantalla actual y los resumenes de pasos anteriores, y produce un bloque de razonamiento y un resumen de paso seguidos de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento del modelo base se realizo entre octubre y diciembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,2 dias repartidos en 7 rondas, mediante el esquema de coevolucion datos-modelo del proyecto Sico: en cada ronda, un modelo mas fuerte genera trayectorias que alimentan el State Machine Graph (SMG) de cada aplicacion, del que se derivan tareas de correccion, tareas de cobertura y datos sinteticos de capacidad para la siguiente ronda. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La variante aqui descrita es una cuantizacion de 3 bits realizada por Xylolabs con cuantizacion OBS (Optimization-Based Scaling), manteniendo el encoder de vision en BF16. El proceso parte de los pesos de microsoft/Sico-GUI-2B (revision `35e4b1941e5b`) y genera pesos compatibles con `mlx-lm` y `mlx-vlm`.

## Capacidades
- Comprension de capturas de pantalla junto con instrucciones en texto (pipeline image-text-to-text).
- Generacion de acciones estructuradas de interfaz: tap, type, scroll, navigate y answer, en un JSON etiquetado en XML.
- Razonamiento paso a paso mediante un bloque de razonamiento previo a la accion y resumen de cada paso.
- Llamada a herramientas y ejecucion de tareas multi-paso con estado acumulado entre pasos.
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interaccion.
- Ejecucion local en Apple Silicon mediante MLX (`mlx_lm`, `mlx-vlm`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Automatizacion de pruebas de extremo a extremo en Android: el modelo recibe la instruccion de un caso de prueba y las capturas producidas por el emulador, y emite las acciones necesarias; su contexto de 262.144 tokens permite conservar el historial completo de pasos sin truncar.
- Agentes GUI sobre AndroidWorld: el modelo esta evaluado en este banco (116 tareas) y puede integrarse como politica de accion en un harness de evaluacion o en un bucle de investigacion de agentes GUI.
- Prototipado local en Mac con GPU integrada: el archivo de 1,75 GB permite ejecutar el agente en Apple Silicon con `mlx_lm.generate` o `mlx-vlm` sin depender de servidores externos, util para ciclos de depuracion cortos.
- Asistente de navegacion en aplicaciones Android: dado un objetivo en lenguaje natural y la pantalla actual, el modelo encadena tap, type y scroll hasta completarlo, emitiendo resumenes de paso que sirven como traza auditable.
- Generacion sintetica de datos de trayectorias: las acciones y resumenes producidos pueden alimentar SMG y tareas de correccion en el propio esquema de coevolucion del proyecto Sico.
- Despliegue en entornos con memoria limitada: cuando no es posible cargar la variante de 8 bits (2,66 GB), la de 3 bits reduce el peso un 34 % respecto a esta ultima; util en dispositivos con memoria unificada pequena o con varias instancias concurrentes.
- Base para estudios de cuantizacion: el autor publica KL y top-1 frente a BF16 para 3, 4, 6 y 8 bits, por lo que el modelo sirve como caso de analisis de la perdida de fidelidad en agentes multimodales.

## Benchmarks y rendimiento
No se han publicado resultados de tareas de AndroidWorld para esta cuantizacion en la informacion disponible. El autor publica metricas de fidelidad frente al modelo BF16 (medidas en NVIDIA H200 des-cuantizando los pesos MLX a PyTorch):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat texto plano KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 3-bit (este) | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |
| Xylolabs MLX 4-bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| Xylolabs MLX 6-bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| Xylolabs MLX 8-bit | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |

La columna Ans7 aparece vacia para todas las variantes. La cuantizacion de 3 bits pierde aproximadamente 7,3 puntos de top-1 frente a la de 4 bits y 16,6 puntos frente a la de 8 bits, por lo que su uso en produccion exige validar la tasa de exito real en AndroidWorld.

## Requisitos de hardware
- VRAM/memoria unificada: el archivo de pesos ocupa 1,75 GB; con overhead de runtime MLX (activaciones, cache por capas, KV cache para contexto largo) conviene reservar al menos 4 GB de memoria unificada para contextos cortos.
- El contexto de 262.144 tokens no es viable en memoria en consumer GPU; usese un limite practico de contexto segun la memoria disponible.
- GPU recomendadas: no disponibles para MLX (ruta orientada a Apple Silicon). Las metricas de fidelidad del autor se midieron en NVIDIA H200 tras des-cuantizar a PyTorch, no como ejecucion nativa.
- Apple Silicon: cabe en cualquier Mac con memoria unificada de 8 GB o superior; los modelos de 16 GB o mas permiten mantener mas contexto.
- Despliegue: `mlx_lm.generate --model Xylolabs/Sico-GUI-2B-MLX-3bit --prompt "..."` y `mlx-vlm` (repositorio Neywa-Labs/mlx-vlm); no es formato GGUF, por lo que no aplica llama.cpp/Ollama con ese formato, ni vLLM/TGI de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs Sico-GUI-2B-MLX-3bit | 2B | 262.144 | MLX 3-bit, 1,75 GB | MIT | top-1 81,45 % (WikiText-2) |
| Xylolabs Sico-GUI-2B-MLX-4bit | 2B | 262.144 | MLX 4-bit, 1,88 GB | MIT | top-1 88,77 %; +0,13 GB por +7,3 puntos |
| Xylolabs Sico-GUI-2B-MLX-6bit | 2B | 262.144 | MLX 6-bit, 2,19 GB | MIT | top-1 95,31 % |
| Xylolabs Sico-GUI-2B-MLX-8bit | 2B | 262.144 | MLX 8-bit, 2,66 GB | MIT | top-1 97,77 % |
| microsoft/Sico-GUI-2B | 2B | 262.144 | BF16 (referencia) | MIT | Modelo base sin cuantizar |
| microsoft/Sico-GUI-0.8B / 4B / 9B | 0,8B / 4B / 9B | no disponible | no disponible | MIT | Misma familia, otros tamanos; sin datos de cuantizacion MLX |

## Limitaciones y advertencias
- Perdida de fidelidad notable frente a BF16: KL de 0,135 en WikiText-2 y top-1 del 81,45 %, frente a 97,77 % de top-1 en 8 bits. Para tareas de agente con acciones discretas, un error en un paso puede invalidar la tarea completa.
- No hay evaluacion publicada de esta cuantizacion en AndroidWorld; la tasa de exito del modelo base con 3 bits es desconocida.
- Restriccion de plataforma: los pesos son MLX, de modo que la ejecucion nativa se limita a Apple Silicon; fuera de ese entorno requiere conversion.
- El encoder de vision permanece en BF16, por lo que la memoria real supera lo que sugiere el tamano del archivo cuantizado.
- Sesgos: la informacion disponible no documenta sesgos especificos; al estar entrenado sobre aplicaciones Android y trayectorias sinteticas, puede degradarse en interfaces, idiomas o apps no representadas.
- Riesgo de alucinacion en coordenadas y elementos de pantalla: el modelo emite acciones JSON que deben validarse contra el arbol de accesibilidad o la pantalla antes de ejecutarlas.
- Uso comercial: licencia MIT permite uso comercial y redistribucion, con la obligacion de conservar el aviso de copyright; no exime de validar legalmente el uso de datos derivados de aplicaciones de terceros.
- En produccion, acompanar de confirmacion humana para acciones irreversibles (pagos, envio de mensajes, cambios de ajustes).
- Especificacion de idiomas no disponible: no se garantiza un rendimiento uniforme fuera del idioma de entrenamiento, presumiblemente ingles.

## Enlaces
- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Variante 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/sico-gui-2b-mlx-3bit/
- Repositorio mlx-vlm de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Codigo del harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Sico: https://github.com/microsoft/Sico
- Familia Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Familia Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Familia Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo base de niveles inferiores (Qwen3.5-2B): https://huggingface.co/Qwen/Qwen3.5-2B
- AndroidWorld: https://github.com/google-research/android_world
