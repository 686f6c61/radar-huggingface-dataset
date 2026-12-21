# Xylolabs/Sico-GUI-0.8B-MLX-8bit

## Resumen
Sico-GUI-0.8B-MLX-8bit es la version cuantizada a 8 bits en formato MLX del modelo multimodal Sico-GUI-0.8B, desarrollado por Microsoft Sico (proyecto de investigacion en co-evolucion datos-modelo) y convertido por Xylolabs. Se trata de un agente GUI para Android de 0,8B parametros que observa la pantalla mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. La arquitectura es un LM decoder-only multimodal derivado de Qwen3.5-0.8B, con una ventana de contexto de 262.144 tokens.

Su relevancia radica en que demuestra que un modelo de menos de mil millones de parametros, entrenado mediante siete rondas de co-evolucion datos-modelo, puede igualar o acercarse a modelos mucho mayores en tareas de agente GUI. La version MLX-8bit permite ejecutar el modelo en hardware Apple Silicon con `mlx-lm` y `mlx-vlm`, manteniendo el codificador de vision en BF16 y reduciendo el tamano del repositorio a 1,0 GB con una fidelidad muy alta respecto al modelo BF16 original.

La cuantizacion se realizo con OBS (Optimal Brain Surgeon) y la accuracy se midio en una NVIDIA H200 comparando con BF16: la divergencia KL en WikiText-2 es de 0,001632 y el top-1 de acuerdo es del 97,57%, lo que indica una degradacion minima frente al modelo original.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (imagen + texto → texto), derivado de Qwen3.5-0.8B |
| Parametros totales | 0,8B (segun model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8-bit (OBS), con codificador de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
Sico-GUI-0.8B es un modelo multimodal decoder-only que recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Esta finetuneado a partir de Qwen3.5-0.8B mediante siete rondas de co-evolucion datos-modelo (Data–Model Co-Evolution), un enfoque en el que las trayectorias generadas por el modelo alimentan un Grafo de Maquinas de Estados (SMG) por aplicacion que, a su vez, genera tareas de correccion y cobertura y datos sinteticos de capacidad para la siguiente ronda.

El entrenamiento se realizo entre septiembre y noviembre de 2026 con 8 GPU NVIDIA H20 durante 1,5 dias en total repartidos entre las siete rondas. La version MLX-8bit fue convertida y cuantizada por Xylolabs con OBS, manteniendo el codificador de vision en BF16; se comparo contra BF16 en WikiText-2, chat y texto held-out, con divergencias KL entre 0,0016 y 0,0019 y top-1 de acuerdo por encima del 97,4%.

## Capacidades
- Agente GUI para Android: interpreta capturas de pantalla y emite acciones estructuradas (tap, type, scroll, navigate, answer) como llamadas a herramienta en JSON etiquetado en XML.
- Razonamiento multimodal: genera un bloque de razonamiento y resumen de paso antes de cada accion.
- Soporte de tool calling / function calling mediante el bloque de accion JSON.
- Soporte de agentes multi-paso: procesa resumenes de pasos previos para mantener el estado de la tarea.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidad especial: modelo disenado especificamente para automatizacion de interfaz movil Android; no se documentan vision general, audio ni modo thinking explicito.

## Casos de uso
- Automatizacion de pruebas de aplicaciones Android: el modelo puede ejecutar tareas de extremo a extremo sobre la interfaz (navegar, rellenar formularios, pulsar botones) a partir de capturas de pantalla, lo que permite construir suites de pruebas E2E sin scripts fragiles basados en selectores.
- Asistentes de accesibilidad en movil: al traducir instrucciones en lenguaje natural en acciones concretas sobre la pantalla, puede servir de capa de automatizacion para usuarios con dificultades motoras o visuales.
- Agentes de automatizacion de tareas repetitivas en Android: tareas como configurar ajustes, gestionar notificaciones o completar flujos de compra pueden delegarse al modelo, que emite acciones paso a paso y consulta el estado actualizado de la pantalla.
- Generacion de datos sinteticos de interaccion GUI: al ejecutar tareas y registrar trayectorias, el modelo puede alimentar pipelines de entrenamiento de otros agentes GUI, aprovechando el enfoque de co-evolucion datos-modelo.
- Prototipado rapido de agentes GUI en Apple Silicon: la version MLX-8bit permite ejecutar el modelo localmente en Mac con `mlx-lm` y `mlx-vlm`, adecuado para desarrollo e iteracion sin depender de GPU en la nube.
- Investigacion en agentes multimodales de bajo coste: con 0,8B parametros y 1,0 GB de pesos, es un banco de pruebas accesible para estudiar tecnicas de razonamiento multi-paso y evaluacion en AndroidWorld (116 tareas).
- Despliegue en dispositivos con recursos limitados: el tamano reducido y la cuantizacion a 8 bits lo hacen viable en entornos con poca memoria, siempre que se disponga de soporte MLX.

## Benchmarks y rendimiento
La model card incluye una tabla de fidelidad de cuantizacion medida en NVIDIA H200 con `mlx-lm` frente a BF16. No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; la evaluacion de tareas en AndroidWorld se menciona pero los valores no aparecen en el extracto proporcionado.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs 8bit | 1,00 GB | 0,001632 | 97,57% | 0,001728 | 0,001879 | 97,46% | - |
| Xylolabs MLX 3-bit | 0,66 GB | 0,179535 | 78,05% | 0,247400 | 0,187169 | 78,07% | - |
| Xylolabs MLX 4-bit | 0,70 GB | 0,063494 | 86,38% | 0,086914 | 0,066821 | 86,71% | - |
| Xylolabs MLX 6-bit | 0,81 GB | 0,007760 | 94,52% | 0,009385 | 0,009140 | 94,66% | - |

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio pesa 1,0 GB en 8 bits; con overhead de ejecucion y KV cache para 262.144 tokens de contexto, el consumo real dependera de la longitud efectiva de contexto utilizada.
- GPU recomendadas: el modelo esta en formato MLX, orientado a Apple Silicon (chips M-series). La evaluacion de fidelidad se realizo en NVIDIA H200 con `mlx-lm`, por lo que tambien puede ejecutarse en GPU NVIDIA si se dispone de soporte MLX compatible.
- Cabe en consumer GPU: si, dado su tamano (1,0 GB en 8 bits); en Apple Silicon cabe en cualquier Mac con chip M-series con memoria unificada suficiente.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (segun la model card); no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para esta version MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos de rendimiento en tareas comparables para establecer una comparativa cuantitativa con alternativas. Como referencia de la misma familia se listan las otras cuantizaciones del mismo modelo:

| Modelo | Parametros | Contexto | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-MLX-8bit | 0,8B | 262.144 | 1,00 GB | MIT | Hugging Face |
| Xylolabs/Sico-GUI-0.8B-MLX-6bit | 0,8B | 262.144 | 0,81 GB | MIT | Hugging Face |
| Xylolabs/Sico-GUI-0.8B-MLX-4bit | 0,8B | 262.144 | 0,70 GB | MIT | Hugging Face |
| Xylolabs/Sico-GUI-0.8B-MLX-3bit | 0,8B | 262.144 | 0,66 GB | MIT | Hugging Face |

Alternativas de otros desarrolladores para agentes GUI: no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; al ser un agente que emite acciones sobre la GUI, las acciones incorrectas pueden tener efectos reales en el dispositivo.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto es de 262.144 tokens, pero el rendimiento con contextos muy largos no esta documentado.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion de incluir el aviso de copyright y la licencia.
- Caveats para produccion: la version esta en formato MLX, orientada a Apple Silicon; no se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI. El modelo esta disenado especificamente para Android y para tareas GUI; su uso fuera de ese dominio no esta validado. El alcance del recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- La evaluacion de tareas en AndroidWorld se menciona en la model card pero los valores no aparecen en el extracto disponible; no se deben asumir resultados concretos.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Sico: https://github.com/microsoft/Sico
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
