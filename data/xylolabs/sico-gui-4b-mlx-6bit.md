# Xylolabs/Sico-GUI-4B-MLX-6bit

## Resumen

Sico-GUI-4B-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo multimodal microsoft/Sico-GUI-4B, un agente de interfaz grafica (GUI) para Android desarrollado por Microsoft Research dentro del proyecto Sico. El modelo observa la pantalla del dispositivo mediante capturas de imagen y ejecuta acciones estructuradas (tap, escribir, desplazar, navegar, responder) para completar tareas de extremo a extremo en nombre del usuario. Esta variante ha sido convertida y cuantizada por Xylolabs para su uso con las librerias mlx-lm y mlx-vlm sobre hardware de Apple.

El modelo base parte de Qwen3.5-4B, con arquitectura multimodal decoder-only de 4.000 millones de parametros y una ventana de contexto de 262.144 tokens, y se ha afinado mediante siete rondas de co-evolucion datos-modelo (Data-Model Co-Evolution). Esta ficha se centra en la version cuantizada MLX 6-bit, que reduce el peso total a unos 4,08 GB manteniendo el codificador de vision en BF16.

Su relevancia actual reside en dos frentes: por un lado, la ventana de contexto de 262.144 tokens permite mantener historiales de interaccion muy largos en tareas de automatizacion movil; por otro, la cuantizacion a 6 bits con tecnicas OBS facilita ejecutar un agente GUI completo en equipos locales con Apple Silicon, sin necesidad de servidores dedicados con GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal decoder-only (imagen + texto a texto), derivada de Qwen3.5-4B |
| Parametros totales | 4B (modelo base); conteo sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits MLX con cuantizacion OBS; el codificador de vision permanece en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-4B es un LM multimodal decoder-only de tipo imagen + texto a texto, afinado a partir de Qwen3.5-4B. Acepta como entradas la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y emite como salida un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. La ventana de contexto es de 262.144 tokens.

El entrenamiento se ha realizado entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,4 dias en total repartidos en 7 rondas. El proceso de co-evolucion datos-modelo alterna, en cada ronda, la ejecucion de tareas por un modelo mas fuerte que genera trayectorias, la extraccion de ejemplos de entrenamiento y el ajuste fino sobre los datos acumulados, con la actualizacion del grafo de maquinas de estados (SMG) por aplicacion a partir de esas trayectorias y la generacion de tareas de correccion y cobertura. El modelo se publico el 4 de diciembre de 2026.

La version Xylolabs aqui descrita es una conversion cuantizada a 6 bits en MLX del modelo base (commit `4761338ce00b`). El codificador de vision se mantiene en BF16, lo que preserva la calidad de la lectura de capturas mientras reduce el coste del backbone de lenguaje.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre capturas de pantalla.
- Interpretacion de interfaz grafica: identificacion de botones, campos de texto, listas y elementos navegables.
- Emision de acciones estructuradas de GUI: tap, type, scroll, navigate y answer, con salida JSON etiquetada en XML.
- Modo de razonamiento explicito mediante etiquetas think en la salida del modelo base.
- Llamada a herramientas (tool calling) integrada: cada paso genera un unico bloque de tool-call ejecutable.
- Razonamiento multi-paso: recibe resumenes de pasos anteriores y mantiene el contexto de la tarea hasta 262.144 tokens.
- Ejecucion autonoma de tareas end-to-end en Android (AndroidWorld).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas funcionales en Android: el modelo recibe la captura de pantalla y emite las acciones necesarias para recorrer flujos de aplicacion, lo que permite construir suites de pruebas E2E sobre scripts generados y revisados.
- Asistentes personalizados de dispositivo movil: un agente capaz de completar tareas como configurar ajustes, navegar por menus o rellenar formularios a partir de instrucciones en lenguaje natural, ejecutado localmente en Apple Silicon gracias a la cuantizacion 6-bit.
- Automatizacion de tareas repetitivas en aplicaciones: rellenar campos, realizar pedidos o consultar informacion en pantallas concretas, con un historial de interacciones largo de hasta 262.144 tokens.
- Investigacion en agentes GUI: reproducir y comparar trayectorias de un modelo de 4B en entornos controlados sobre macOS con MLX, facilmente integrable con entornos de evaluacion.
- Generacion de datasets sinteticos de interacciones: usar las trayectorias emitidas por el modelo (razonamiento, resumen y accion) para extraer ejemplos de entrenamiento y alimentar procesos de mejora iterativa.
- Asistencia accesible: manejar la interfaz del telefono en nombre de usuarios con dificultades motoras o visuales, siempre que se supervise el bloque de razonamiento y la accion antes de su ejecucion.
- Prototipado rapido de agentes en local: demos y validaciones con `mlx_lm.generate --model Xylolabs/Sico-GUI-4B-MLX-6bit --prompt "Hello"` sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Los benchmarks publicados por el convertidor son metricas de fidelidad de cuantizacion medidas en NVIDIA H200 frente al modelo BF16 (decuantizando los pesos MLX a PyTorch), sobre WikiText-2, chat en texto plano sin plantilla de chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Plain-text chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 8-bit | 5,14 GB | 0,001266 | 98,14 % | 0,001242 | 0,001087 | 98,24 % |
| **Xylolabs 6-bit** | **4,08 GB** | **0,004768** | **96,45 %** | **0,005332** | **0,004465** | **96,33 %** |
| Xylolabs 4-bit | 3,25 GB | 0,040179 | 90,58 % | 0,050589 | 0,036278 | 91,25 % |
| Xylolabs 3-bit | 2,93 GB | 0,114312 | 84,54 % | 0,137352 | 0,104636 | 85,06 % |

Los resultados de tareas GUI sobre AndroidWorld (116 tareas) no se incluyen en la informacion proporcionada; la model card solo enuncia el benchmark sin cifras por tamano. El resto de resultados detallados estan en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- Tamano de pesos: 4,08 GB para el checkpoint de 6 bits (el codificador de vision se almacena en BF16).
- VRAM/unified memory estimada para inferencia: no disponible de forma oficial; como orientacion practica, el checkpoint requiere al menos 4,1 GB para los pesos mas el overhead de KV cache, activaciones y el codificador de vision.
- GPU recomendadas: el formato MLX solo es compatible con Apple Silicon (serie M). No es ejecutable directamente sobre NVIDIA o AMD sin decuantizar a PyTorch.
- Cabe en consumer: si, en Mac con Apple Silicon dentro de un presupuesto de memoria unificada razonablemente superior al tamano del checkpoint; dichos minimos no estan publicados.
- Opciones de despliegue: mlx-lm y mlx-vlm (comando de ejemplo en la model card). No se publican instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---:|---:|---|---|---|
| Xylolabs/Sico-GUI-4B-MLX-6bit | 4B | 262.144 | MLX 6-bit | MIT | Publicado, 263 descargas |
| Xylolabs/Sico-GUI-4B-MLX-8bit | 4B | 262.144 | MLX 8-bit | MIT | Publicado, 5,14 GB |
| Xylolabs/Sico-GUI-4B-MLX-4bit | 4B | 262.144 | MLX 4-bit | MIT | Publicado, 3,25 GB |
| microsoft/Sico-GUI-4B | 4B | 262.144 | safetensors BF16 (base) | MIT | Publicado |

El rendimiento de tareas GUI de estos modelos frente a alternativas de otros desarrolladores (por ejemplo, modelos de agentes Android de tamano comparable) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 6-bit introduce divergencia respecto al modelo BF16 por encima de la variante 8-bit (KL de 0,004768 frente a 0,001266 en WikiText-2; top-1 de 96,45 % frente a 98,14 %). Para tareas sensibles a la exactitud, puede convenir 8-bit.
- El formato MLX limita la portabilidad: no se ejecuta en vLLM, TGI ni llama.cpp; requiere macOS y Apple Silicon. Para servidores NVIDIA debe usarse el checkpoint original microsoft/Sico-GUI-4B.
- El modelo base es especifico de Android: menu de acciones, formato de salida XML/JSON y entorno de evaluacion (AndroidWorld) estan disenados para ese sistema. No se ha verificado su rendimiento en interacciones de escritorio.
- Riesgo de alucinacion de acciones: un agente GUI puede pulsar elementos incorrectos o interpretar mal una captura; conviene supervisar el bloque de razonamiento antes de ejecutar la accion en entornos reales.
- Los idiomas soportados no estan documentados en la informacion disponible; no se puede asumir cobertura multilingue fuera del ingles.
- El recuento de parametros no ha sido verificado por el autor de este analisis; no deben extraerse inferences de VRAM o tamano de pesos exclusivamente de este dato.
- El modelo puede emitir etiquetas think en su salida; los parsers deben contemplarlas.
- Licencia MIT: permite uso comercial, redistribucion y modificacion con atribucion, sin clausulas de uso aceptable publicadas por Microsoft en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-4b-mlx-6bit/
- Repositorio mlx-vlm (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Variantes cuantizadas: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit · https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit · https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Coleccion Hugging Face Microsoft Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Harness de entrenamiento: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Sico: https://github.com/microsoft/Sico
- AndroidWorld: https://github.com/google-research/android_world
- Benchmark de fidelidad: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit/blob/main/BENCHMARKS.md
