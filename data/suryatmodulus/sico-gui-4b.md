# suryatmodulus/Sico-GUI-4B

## Resumen

Sico-GUI-4B es un agente GUI multimodal especializado en Android, desarrollado por Microsoft Sico Research. Parte del modelo base Qwen3.5-4B y se ha afinado mediante un proceso de "co-evolucion datos-modelo" a lo largo de siete rondas: el modelo explora tareas en dispositivos reales, esas trayectorias alimentan un grafo de maquina de estados (SMG) por aplicacion y generan nuevos datos de entrenamiento para la siguiente ronda. El resultado es un modelo de 4.539 millones de parametros que observa la pantalla del telefono, razona sobre el estado de la interfaz y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo.

Es relevante porque demuestra que la experiencia de interaccion de un agente puede convertirse en datos de entrenamiento propios y mejorables de forma iterativa, sin depender exclusivamente de anotacion humana. Con 54,3% de exito en AndroidWorld (116 tareas) frente al 37,4% de su base Qwen3.5-4B, el modelo mejora sustancialmente a su punto de partida manteniendo un tamano contenido (4B) y una ventana de contexto de 262.144 tokens.

La licencia MIT y su compatibilidad con endpoints OpenAI a traves de vLLM lo hacen desplegable en infraestructura propia. Es, por tanto, una opcion practica para automatizacion de moviles y para investigacion en agentes computer-use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto) |
| Parametros totales | 4.539.265.536 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (64K recomendados en despliegue) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; safetensors) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Entradas | Tarea de usuario (texto), captura de pantalla actual, resumenes de pasos previos |
| Salidas | Bloque de razonamiento, resumen de paso y bloque de llamada a herramienta con accion JSON (etiquetado XML) |
| Fecha de publicacion | 4 de diciembre de 2026 |
| Tamano del repositorio | 9,1 GB |

## Arquitectura y entrenamiento

Sico-GUI-4B es un transformer decoder-only multimodal que procesa imagenes (capturas de pantalla) y texto (tarea, historial resumido) para generar texto estructurado. La salida sigue un formato fijo: primero un bloque de razonamiento y un resumen de paso, despues una unica llamada a herramienta con la accion en JSON envuelta en etiquetas XML. El entrenamiento parte de Qwen3.5-4B y se ejecuta en siete rondas de co-evolucion datos-modelo entre octubre y noviembre de 2026, con un coste total de 3,4 dias en 8 GPUs NVIDIA H20.

La innovacion central es el bucle cerrado de co-evolucion: en cada ronda, un modelo mas fuerte explora nuevas trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion; a partir de ese grafo se generan tareas de correccion y cobertura, y se sintetizan datos de capacidad para la siguiente ronda. El modelo se afina sobre los datos acumulados, de modo que datos y modelo mejoran conjuntamente. El autor no detalla el volumen exacto de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento paso a paso orientado a la resolucion de tareas en interfaces moviles.
- Comprension de imagenes: interpreta capturas de pantalla de Android para localizar elementos de UI y su estado.
- Emision de acciones estructuradas: tap (con coordenadas), type, scroll, navigate y answer.
- Soporte de tool calling / function calling mediante bloques de llamada a herramienta con JSON.
- Razonamiento multi-paso: mantiene un historial resumido de pasos previos para decidir la siguiente accion.
- Modo thinking activable mediante el parametro de plantilla de chat (`enable_thinking`).
- Capacidades de agente autonomo para completar tareas de extremo a extremo en el telefono.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Automatizacion de tareas en Android: el modelo recibe la captura de pantalla y ejecuta acciones para completar flujos como activar Wi-Fi, configurar ajustes o navegar por menus, gracias a su salida estructurada de acciones.
- Testing automatizado de aplicaciones moviles: puede recorrerse una app emitiendo taps y scrolls sobre una instancia emulada, generando trayectorias que sirven como pruebas de regresion de UI.
- Asistentes de accesibilidad: un usuario con movilidad reducida puede delegar interacciones concretas (rellenar un formulario, abrir una app) describiendo la tarea en lenguaje natural.
- Investigacion en agentes computer-use: su bucle de co-evolucion y su formato de salida documentado lo hacen util como banco de pruebas para estudiar mejora iterativa de agentes.
- Extraccion de informacion desde interfaces: el modelo puede navegar hasta una pantalla y responder ("answer") con el dato solicitado, integrable en pipelines de scraping estructurado sobre apps.
- Prototipado de automatizaciones empresariales en moviles: con licencia MIT y endpoint compatible con OpenAI via vLLM, se puede desplegar en infraestructura propia para pilotos internos de RPA movil.
- Generacion de datos sinteticos de interaccion: sus trayectorias pueden alimentar el SMG de nuevas apps y servir para entrenar variantes del propio modelo.

## Benchmarks y rendimiento

Tasa de exito (%) en AndroidWorld (116 tareas). Media de tres ejecuciones del checkpoint final.

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

La model card incluye ademas una grafica del exito de Sico-GUI-4B a lo largo de las siete rondas de entrenamiento (checkpoint seleccionado de cada ronda), aunque los valores numericos por ronda no se detallan en el texto disponible. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9-10 GB solo para pesos; con cache KV y procesamiento de imagenes, se recomienda 16-24 GB para contexto moderado.
- GPU recomendadas: NVIDIA H20 (usada en entrenamiento), A100, H100 para despliegues con contexto largo; RTX 4090 (24 GB) viable para bf16 con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090 o superiores con bf16; en GPUs de 12-16 GB requeriria cuantizacion, no documentada oficialmente.
- Opciones de despliegue: vLLM 0.24.0 con Transformers 5.12.1 (configuracion de referencia); endpoint compatible con OpenAI en `http://localhost:8000/v1`. No se documentan llama.cpp, Ollama ni TGI.
- Parametros de servicio sugeridos: `--max-model-len 65536`, `--limit-mm-per-prompt '{"image": 5, "video": 1}'`, `--default-chat-template-kwargs '{"enable_thinking": true}'`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (exito) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Sico-GUI-4B | ~4B | 262.144 | 54,3% | MIT | Hugging Face |
| Sico-GUI-9B | ~9B | no disponible | 61,5% | MIT | Hugging Face |
| Sico-GUI-2B | ~2B | no disponible | 41,1% | MIT | Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | 37,4% | no disponible | Hugging Face |

La comparativa se limita a la propia familia Sico-GUI y al modelo base, ya que la informacion proporcionada no incluye datos de otros agentes GUI comparables (por ejemplo, de otros laboratorios) con resultados en AndroidWorld.

## Limitaciones y advertencias

- Entrenado exclusivamente para Android e idioma ingles; su uso en otras plataformas o idiomas no esta validado.
- Depende de un system prompt especifico del harness de Sico (con `scale_factor=1000`); usarlo con otro prompt puede degradar el rendimiento.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla y en la eleccion de coordenadas, especialmente en interfaces no vistas durante el entrenamiento.
- Tasa de exito del 54,3% en AndroidWorld: aproximadamente la mitad de las tareas fallan, por lo que requiere supervision o mecanismos de recuperacion en produccion.
- No se documentan sesgos especificos, pero al derivar de Qwen3.5-4B puede heredar los sesgos del modelo base.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar los terminos del modelo base Qwen3.5-4B si se redistribuye.
- El proceso de entrenamiento (co-evolucion con SMG) no es reproducible con la informacion publicada; solo se liberan los pesos.
- No hay datos publicados sobre cuantizaciones, latencia ni throughput, lo que complica la planificacion de capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suryatmodulus/Sico-GUI-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub de Sico: https://github.com/microsoft/Sico
- Harness de Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Plantilla de system prompt: https://github.com/microsoft/Sico/blob/main/evolution/model-evolver/sico-gui/prompts/system.j2
- Publicacion de Microsoft Research sobre agentic evolution: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
