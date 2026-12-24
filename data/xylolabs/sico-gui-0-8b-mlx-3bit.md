# Xylolabs/Sico-GUI-0.8B-MLX-3bit

## Resumen

Sico-GUI-0.8B-MLX-3bit es la version cuantizada a 3 bits en formato MLX del modelo multimodal Sico-GUI-0.8B de Microsoft Sico, un agente de interfaz grafica disenado especificamente para Android. El modelo observa la pantalla del telefono mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta variante ha sido convertida y cuantizada por Xylolabs para su uso con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon.

El modelo base se construye sobre Qwen3.5-0.8B (arquitectura decoder-only multimodal, 0.8B parametros, contexto de 262.144 tokens) y se ha afinado durante siete rondas de "co-evolucion datos-modelo", un bucle cerrado en el que las trayectorias del modelo alimentan la generacion de nuevos datos de entrenamiento. La version MLX-3bit ocupa 0.66 GB en disco, con el encoder de vision mantenido en BF16, lo que facilita el despliegue local en equipos Apple sin GPU dedicada.

Su relevancia actual radica en que demuestra que un agente GUI de 0.8B parametros puede ejecutarse en un Mac con cuantizacion agresiva, manteniendo un 78% de acuerdo top-1 con el modelo BF16 en WikiText-2 y sin necesidad de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), base Qwen3.5-0.8B |
| Parametros totales | 0.8B (segun model card del base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3-bit (OBS), encoder de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Sico-GUI-0.8B es un modelo multimodal decoder-only derivado de Qwen3.5-0.8B. Recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y genera un bloque de razonamiento seguido de una llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento se realizo entre septiembre y noviembre de 2026 sobre 8 x NVIDIA H20 durante 1,5 dias en total, repartidos en siete rondas.

La innovacion principal es el esquema de co-evolucion datos-modelo: en cada ronda, un modelo mas fuerte explora trayectorias adicionales que enriquecen el State Machine Graph (SMG) de cada aplicacion, generando nuevas tareas de cobertura y correccion que se incorporan al siguiente ciclo de ajuste fino. La cuantizacion a 3 bits de esta variante se realizo con OBS (Optimal Brain Surgeon) por Xylolabs, y la validacion de precision se midio en una NVIDIA H200 des-cuantizando los pesos MLX al modelo PyTorch y comparando frente a BF16 en WikiText-2, chat en texto plano y datos retenidos.

## Capacidades

- Generacion de texto multimodal: procesa capturas de pantalla y texto para producir respuestas y acciones.
- Razonamiento en modo agente: emite un bloque de razonamiento y un resumen de paso antes de cada accion.
- Tool calling / function calling: las acciones se generan como llamadas a herramienta con JSON etiquetado en XML.
- Soporte de agentes multi-paso: mantiene resumenes de pasos previos para tareas largas dentro de un contexto de 262.144 tokens.
- Acciones GUI especificas: tap, type, scroll, navigate y answer.
- Control de interfaz de Android: disenado para operar aplicaciones moviles mediante observacion visual.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de prueba end-to-end sobre capturas reales, sustituyendo scripts fragiles de coordenadas por decisiones basadas en vision.
- Asistentes personales en movil: un agente local que interpreta la pantalla del usuario y completa tareas (enviar mensajes, navegar por ajustes) sin enviar capturas a la nube, gracias a la ejecucion en Apple Silicon con MLX.
- Rellenado de formularios y extraccion de datos: el modelo emite acciones `type` y `tap` para completar formularios a partir de informacion estructurada, util en procesos de onboarding o registro.
- Investigacion academica sobre agentes GUI: al ser un modelo de 0.8B con pesos abiertos (MIT) y cuantizacion 3-bit, permite experimentar en una sola maquina con Mac con contexto largo de 262.144 tokens.
- Evaluacion de robustez de interfaces: el modelo puede recorrerse por pantallas de una app para detectar flujos rotos o elementos inaccesibles, generando trayectorias reproducibles.
- Prototipado rapido de agentes moviles: los desarrolladores pueden validar ideas de automatizacion en local antes de escalar a los modelos 2B, 4B o 9B de la misma familia.
- Clasificacion y respuesta a capturas: en modo conversacional, el modelo puede describir el estado de una pantalla y responder preguntas del usuario sobre elementos visibles.

## Benchmarks y rendimiento

La model card de la variante cuantizada reporta precision frente al modelo BF16 des-cuantizado, no benchmarks estandarizados de tareas. Los datos disponibles son:

| Variante | Tamano | WikiText-2 KL | Top-1 | Plain-text chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0.66 GB | 0.179535 | 78.05% | 0.247400 | 0.187169 | 78.07% |
| Xylolabs MLX 4-bit | 0.70 GB | 0.063494 | 86.38% | 0.086914 | 0.066821 | 86.71% |
| Xylolabs MLX 6-bit | 0.81 GB | 0.007760 | 94.52% | 0.009385 | 0.009140 | 94.66% |
| Xylolabs MLX 8-bit | 1.00 GB | 0.001632 | 97.57% | 0.001728 | 0.001879 | 97.46% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, AndroidWorld, etc.) en la informacion disponible para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0.7 GB; con overhead de contexto y KV cache, la huella en memoria es inferior a 1,5 GB para secuencias cortas.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), al estar en formato MLX.
- Cabe en equipos de consumo: si, en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (ver comando de ejemplo en la model card: `mlx_lm.generate --model Xylolabs/Sico-GUI-0.8B-MLX-3bit --prompt "Hello"`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-0.8B-MLX-3bit | 0.8B | 262.144 | MLX 3-bit | MIT | Hugging Face (Xylolabs) |
| Xylolabs MLX 4-bit | 0.8B | 262.144 | MLX 4-bit | MIT | Hugging Face (Xylolabs) |
| Xylolabs MLX 6-bit | 0.8B | 262.144 | MLX 6-bit | MIT | Hugging Face (Xylolabs) |
| Xylolabs MLX 8-bit | 0.8B | 262.144 | MLX 8-bit | MIT | Hugging Face (Xylolabs) |
| Sico-GUI-2B / 4B / 9B | 2B / 4B / 9B | no disponible | safetensors | MIT | Hugging Face (Microsoft) |

No se dispone de comparativas frente a otros agentes GUI de la misma categoria en la informacion suministrada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad respecto al BF16: el acuerdo top-1 cae al 78,05% en WikiText-2 y la divergencia KL es 0,1795 (frente a 0,0016 en 8-bit). Para tareas sensibles a la precision, valorar 4-bit o superior.
- El modelo esta especializado en GUI de Android; su comportamiento fuera de ese dominio (otras plataformas, web, escritorio) no esta descrito en la informacion disponible.
- Riesgo de alucinacion en la generacion de acciones: el modelo puede emitir `tap` o `type` sobre elementos inexistentes en la captura; se recomienda validacion externa de cada accion antes de ejecutarla.
- Idiomas soportados no disponibles en la model card, por lo que no se garantiza comportamiento multilingue.
- La licencia MIT es permisiva para uso comercial, pero el modelo base Qwen3.5-0.8B y el repositorio microsoft/Sico-GUI-0.8B tienen sus propias condiciones que conviene revisar.
- La execution de acciones GUI conlleva riesgos operativos (envio de mensajes, compras, cambios de configuracion); usar en entornos de prueba o con confirmacion humana.
- La model card indica que el recuento de parametros no esta verificado y no debe inferirse el tamano o VRAM a partir de ese dato.

## Enlaces

- Repositorio Hugging Face (variante 3-bit): https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.5-0.8B
- Familia Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Familia Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Familia Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-mlx-3bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de evolucion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
