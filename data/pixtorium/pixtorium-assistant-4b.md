# pixtorium/pixtorium-assistant-4b

## Resumen

Pixtorium Assistant 4B es un modelo de lenguaje y vision (image-text-to-text) afinado por pixtorium a partir de Qwen/Qwen3.5-4B mediante LoRA fusionado. Su proposito es actuar como asistente integrado y local del editor de imagenes Pixtorium, un producto de Yovico, Inc.: interpreta ordenes en lenguaje natural ("esta foto esta demasiado oscura?", "arreglalo", "ponle el vestido rojo") y las traduce en llamadas a las herramientas de edicion del propio editor, todo en la maquina del usuario, sin cuenta ni nube.

El modelo combina un decodificador de 4.205.751.296 parametros con el proyector visual del modelo base (sin modificar), empaquetado en formato GGUF para llama.cpp. Se distribuye en una cuantizacion Q4_K_M de 2,7 GB mas un mmproj de 0,37 GB, y esta pensado para ejecutarse en una GPU de 8 GB, en Apple Silicon o incluso en CPU con cuatro hilos.

Es relevante porque demuestra un caso de uso muy concreto de modelos pequenos en dispositivo: en lugar de razonar sobre la imagen por si mismo, el editor mide la foto y le pasa al modelo un diagnostico estructurado; el modelo decide la accion (tool calling), la ejecuta y explica el resultado, corrigiendose ante instrucciones como "un poco mas" o "no eso". Su licencia Apache 2.0 y su soporte de nueve idiomas lo hacen reutilizable fuera de Pixtorium, aunque con matices importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de Qwen3.5-4B + proyector visual del modelo base) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens en el ejemplo de ejecucion (`-c 16384`); contexto nativo del base no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | en, es, ru, fr, de, it, ar, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`pixtorium-assistant-4b-Q4_K_M.gguf` 2,7 GB + `mmproj-pixtorium-assistant-4b.gguf` 0,37 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de unos 4.200 millones de parametros, y se afina con LoRA que posteriormente se fusiona en los pesos. El ajuste se realizo sobre aproximadamente 15.000 dialogos de edicion en nueve idiomas, orientados a tres comportamientos: responder preguntas sobre la imagen sin modificarla, emitir la llamada de herramienta que el editor indica cuando se pide corregir, y ejecutar cambios concretos cuando se pide modificar algo. El proyector visual es el del modelo base, sin cambios, y se distribuye como archivo mmproj independiente.

La innovacion principal no es arquitectonica sino de diseno del sistema: el modelo no juzga la imagen por si mismo. El editor analiza la foto en cada peticion y le entrega un diagnostico textual estructurado (por ejemplo, "encontrado: demasiado oscura; luz {exposure:0.9}; no encontrado: dominante de color, sobreexposicion, grano"). Tras cada cambio, el editor vuelve a medir y reporta que se ha corregido o roto, de modo que el modelo informa de lo que realmente ocurrio. El prompt de sistema espera `enable_thinking: false` (etiquetas think desactivadas) en la plantilla de chat de llama.cpp con `--jinja`.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas sobre la imagen (consejo sin modificar la foto).
- Razonamiento guiado por diagnostico: interpreta el informe del editor y decide la accion adecuada.
- Tool calling / function calling para invocar las herramientas de edicion de Pixtorium (exposicion, color, generacion de elementos, capas de texto).
- Edicion de imagen por lenguaje natural: corregir problemas, anadir o reemplazar elementos, poner texto sobre la imagen.
- Correccion iterativa ante "mas", "menos" o "no eso", apoyada en la re-medicion posterior del editor.
- Capacidades multilingues en nueve idiomas: en, es, ru, fr, de, it, ar, zh, ja.
- Comprension de imagen mediante el proyector visual heredado de Qwen3.5-4B.
- Ejecucion en dispositivo (on-device), sin cuenta ni conexion a la nube.

## Casos de uso

- Asistente integrado en editor de imagenes: el modelo recibe el diagnostico del editor y traduce ordenes como "arreglalo" en llamadas concretas a herramientas, explicando despues que cambio; es su caso de uso nativo y el unico para el que esta afinado.
- Correccion fotografica guiada por conversacion: ante una foto subexpuesta, el editor reporta "demasiado oscura" y el modelo emite `light {"exposure":0.9}`; tras la re-medicion, confirma el resultado y ofrece ajustar mas o menos.
- Edicion de contenido ("ponle el vestido rojo"): el modelo selecciona la region, lanza la generacion y, si se rechaza, explica el motivo, gracias al ajuste de diciembre de 2026.
- Anadido de capas de texto sobre la imagen: el modelo coloca palabras como capa de texto, capacidad que paso de 4/15 a 15/15 en el benchmark interno de 40 casos.
- Procesado por lotes en local para estudios o flujos de retoque: al correr en CPU con cuatro hilos o en GPU de 8 GB, permite automatizar diagnosticos y correcciones sin enviar imagenes a la nube, util por privacidad.
- Prototipado de agentes de edicion de imagen: su soporte de tool calling y su formato GGUF permiten integrarlo en pipelines propios con llama.cpp, aunque el prompt y las herramientas esperadas son las de Pixtorium.
- Asistente multilingue de soporte al usuario dentro de la app: responde en nueve idiomas a preguntas del tipo "esta foto esta demasiado oscura?" sin modificar la imagen.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 327 tareas de edicion no vistas (imagenes y enunciados no presentes en el ajuste), tres ejecuciones cada una, en nueve idiomas:

| Modelo | Tareas superadas | Ediciones | Preguntas de ayuda | Consejo (responder sin cambiar) |
|---|---|---|---|---|
| Pixtorium Assistant 4B (en dispositivo) | 90,7 % | 87,5 % | 92,0 % | 100 % |
| DeepSeek (frontera, nube, razonamiento activado) | 90,6 % | 87,5 % | 95,8 % | 93,2 % |
| Qwen3.5-4B sin ajustar, mismo prompt | 67,6 % (sobre 186 tareas compartidas) | no disponible | no disponible | no disponible |

Notas del autor: en las 186 tareas que ambas ejecuciones comparten, el modelo ajustado obtiene 87,5 %. En fotos realistas con problemas introducidos artificialmente: preguntas respondidas correctamente 87 %, imagen sin modificar en todas las preguntas y problemas corregidos 77 %. Benchmark interno de 40 casos ejecutado 15 veces: 544 a 560 de 600 (texto sobre la imagen 4 a 15 de 15); tareas reservadas 92,5 % a 91,6 % (cambio no significativo).

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,1 GB para los pesos en Q4_K_M (2,7 GB del modelo + 0,37 GB del proyector), mas overhead de contexto; el autor indica que funciona en una GPU de 8 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (el autor cita 8 GB como minimo); no se especifican modelos concretos como RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, con 8 GB de VRAM; tambien en Apple Silicon (Metal) y en CPU sola (el ejemplo de conversacion se ejecuto en CPU con cuatro hilos).
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--mmproj`, `--jinja`, `--chat-template-kwargs '{"enable_thinking":false}'` y `-c 16384`; integracion nativa en la aplicacion Pixtorium, que descarga el modelo en el primer uso. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; solo se documenta que la conversacion de ejemplo se ejecuto en CPU con cuatro hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de edicion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pixtorium Assistant 4B | 4.205.751.296 | 16.384 (configuracion de ejemplo) | 90,7 % en 327 tareas reservadas | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base sin ajustar) | ~4B (no disponible con exactitud) | no disponible | 67,6 % en las 186 tareas compartidas | no disponible en la informacion | Hugging Face (Qwen/Qwen3.5-4B) |
| DeepSeek (modelo de frontera, nube, razonamiento activado) | no disponible | no disponible | 90,6 % en las mismas 327 tareas | no disponible | servicio en nube |

La comparacion con DeepSeek es la que aporta el autor: un modelo de frontera en nube iguala en tareas superadas (90,6 % frente a 90,7 %) pero queda por debajo en consejo sin modificar (93,2 % frente a 100 %). No se dispone de comparaciones con otros modelos pequenos de edicion de imagen en la informacion proporcionada.

## Limitaciones y advertencias

- Inclinacion: el editor aun no comprueba la rectitud, por lo que el modelo adivina y se equivoca a menudo con horizontes torcidos.
- Esta afinado para las herramientas y el prompt de Pixtorium; fuera de ese entorno se comporta como un modelo pequeno corriente y su ventaja desaparece.
- Los problemas de los tests son artificiales (fotos oscurecidas, tintadas o con ruido); las fotos naturales estan pendientes de evaluacion.
- Riesgo de alucinacion en la descripcion de la imagen si se usa sin el diagnostico del editor, ya que el modelo no mide la foto por si mismo.
- Dependencia del diagnostico del editor: sin ese informe estructurado, la calidad de las decisiones de edicion no esta garantizada.
- El contexto de 16.384 tokens es la configuracion de ejemplo; no se documenta el contexto nativo ni el comportamiento con conversaciones muy largas.
- Licencia Apache 2.0 permite uso comercial del modelo, pero Pixtorium es un producto propietario de Yovico, Inc.; el prompt de sistema y las herramientas son de Pixtorium (`pixtorium --assistant-prompt` los imprime).
- Cobertura multilingue declarada en nueve idiomas, pero los benchmarks no desglosan resultados por idioma.
- Solo se publica una cuantizacion (Q4_K_M); no hay variantes de mayor o menor precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pixtorium/pixtorium-assistant-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Producto Pixtorium: https://pixtorium.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
