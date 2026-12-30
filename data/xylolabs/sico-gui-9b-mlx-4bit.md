# Xylolabs/Sico-GUI-9B-MLX-4bit

## Resumen

Sico-GUI-9B-MLX-4bit es una cuantización en 4 bits para MLX de Sico-GUI-9B, un modelo multimodal de Microsoft orientado a actuar como agente de interfaz gráfica en Android. El modelo original observa la pantalla mediante capturas y emite acciones estructuradas (tap, escribir, desplazar, navegar, responder) para completar tareas de extremo a extremo. Esta versión, publicada por Xylolabs, reduce el peso del modelo para que pueda ejecutarse en hardware Apple con `mlx-lm` y `mlx-vlm`, manteniendo el codificador de visión en BF16.

La relevancia de esta ficha reside en que permite ejecutar localmente un agente GUI de 9B parámetros con una ventana de contexto de 262.144 tokens, algo útil para prototipado de automatización móvil en equipos con memoria unificada. La cuantización se ha realizado con OBS (no con GPTQ ni AWQ), y el autor publica métricas de divergencia KL frente al original en BF16 para justificar la pérdida de precisión.

Sico-GUI-9B se entrenó sobre Qwen3.5-9B mediante siete rondas de "co-evolución de datos y modelo", un enfoque en el que las trayectorias generadas por el modelo alimentan la siguiente ronda de entrenamiento. La versión MLX 4-bit ocupa 6,57 GB en disco y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto -> texto), familia Qwen3.5 |
| Parametros totales | 9B (nominal del modelo base; no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits (MLX, OBS); codificador de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 2 archivos (`model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal de 9B parámetros derivado de Qwen3.5-9B, con capacidad de entrada imagen + texto y salida de texto. El contexto alcanza 262.144 tokens. El entrenamiento del modelo original se llevó a cabo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 4,5 días repartidos en siete rondas. El método es una co-evolución de datos y modelo: en cada ronda, un modelo más fuerte explora trayectorias adicionales que enriquecen el grafo de máquina de estados (SMG) de cada aplicación, y esas trayectorias se usan para refinar el modelo en la ronda siguiente.

La cuantización de esta variante la realiza Xylolabs con MLX usando OBS, dejando el codificador de visión en BF16 para evitar degradación en la percepción de la pantalla. No se dispone de información sobre el número de tokens de entrenamiento totales, la composición del dataset ni si se aplicó RLHF o DPO en la etapa de alineamiento del modelo base.

## Capacidades

- Comprensión de capturas de pantalla de Android y emisión de acciones GUI estructuradas: tap, escribir, desplazar, navegar y responder.
- Formato de salida específico: bloque de razonamiento, resumen del paso y una llamada a herramienta con acción JSON etiquetada en XML.
- Razonamiento multi-paso con estado persistente, dado que la entrada incluye resúmenes de pasos previos.
- Contexto muy largo (262.144 tokens) para trayectorias de agente extensas.
- Capacidad multimodal de tipo image-text-to-text.
- Soporte bilingüe o multilingüe: no disponible.
- Modos especiales adicionales (visión, audio, thinking): no disponibles en la información proporcionada.

## Casos de uso

- Automatización de pruebas end-to-end en Android: el modelo recibe la captura de pantalla y la tarea de test, y emite acciones concretas para recorrer flujos de la app, integrándose en pipelines de CI con emuladores.
- Asistencia a usuarios con movilidad reducida: un agente que opera la interfaz mediante comandos de voz o texto y ejecuta los pasos necesarios (configurar Wi-Fi, abrir ajustes, etc.).
- Prototipado de agentes GUI en Mac: gracias a la cuantización MLX 4-bit y a `mlx-lm`/`mlx-vlm`, se puede validar una política de agente en Apple Silicon antes de desplegarla en infraestructura mayor.
- Recopilación de trayectorias para entrenamiento adicional: al ejecutar el modelo sobre apps propias se generan trazas que alimentan rondas de co-evolución de datos, replicando el enfoque de Microsoft.
- Documentación automática de flujos de app: el agente recorre pantallas y genera resúmenes paso a paso que se pueden usar para redactar guías de usuario.
- Evaluación de robustez GUI: comparación sistemática de su precisión frente a la versión 3-bit o 8-bit usando las métricas de KL y top-1 publicadas.
- Automatización de tareas repetitivas en dispositivos corporativos, como rellenar formularios o descargar informes, aprovechando la acción estructurada en JSON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Lo único publicado son métricas de fidelidad de la cuantización frente al BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,89 GB | 0,0848 | 0,0991 | 0,0812 | 87,45% |
| Xylolabs MLX 4-bit | 6,57 GB | 0,0282 | 0,0361 | 0,0276 | 92,51% |
| Xylolabs MLX 6-bit | 8,19 GB | 0,0043 | 0,0041 | 0,0035 | 97,10% |
| Xylolabs MLX 8-bit | 10,43 GB | 0,0003 | 0,0003 | 0,0002 | 99,19% |

En la model card se indica que la variante 3-bit confundió el interruptor de Wi-Fi en una captura de Android, mientras que las otras tres lo interpretaron correctamente. La versión 4-bit presenta una pérdida KL media de 0,0276–0,0361 y un top-1 del 92,51% frente al modelo original en BF16.

## Requisitos de hardware

- VRAM/memoria: 6,57 GB en disco para los pesos; en la práctica, con caché KV y contexto por pasos, esperar entre 8 y 10 GB de memoria unificada para prompt corto. Para contexto de 262.144 tokens la demanda crece de forma significativa y no está cuantificada.
- GPU recomendadas: Apple Silicon (M2/M3/M4 con 16 GB o más); el modelo está en formato MLX, por lo que no está pensado para NVIDIA/A100/H100 en esta versión.
- Cabe en consumidor: sí, en Mac con memoria unificada de 16 GB o superior (con margen suficiente para 8 bits y 6 bits). No cabe en Mac de 8 GB si se requiere contexto largo.
- Despliegue: `mlx-lm` y `mlx-vlm` (ver quickstart). No disponible para vLLM, llama.cpp, Ollama ni TGI en formato MLX; para esos habría que convertir a GGUF u otro formato, tarea no documentada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-9B-MLX-4bit | 9B | 262.144 | MIT | MLX safetensors | Disponible |
| Xylolabs/Sico-GUI-9B-MLX-3bit | 9B | 262.144 | MIT | MLX safetensors | Disponible |
| Xylolabs/Sico-GUI-9B-MLX-6bit | 9B | 262.144 | MIT | MLX safetensors | Disponible |
| Xylolabs/Sico-GUI-9B-MLX-8bit | 9B | 262.144 | MIT | MLX safetensors | Disponible |
| microsoft/Sico-GUI-9B (original BF16) | 9B | 262.144 | MIT | safetensors | Disponible |

No se dispone de modelos de agentes GUI comparables de otros autores en la información proporcionada; la comparativa se limita a las variantes de cuantización del mismo modelo y al original BF16.

## Limitaciones y advertencias

- El propio autor documenta un fallo de percepción: la cuantización 3-bit confundió un interruptor de Wi-Fi en una captura de Android. La 4-bit supera esa prueba, pero persiste una pérdida de fidelidad del 7,5% en top-1 frente al BF16.
- La salida está especializada en agentes GUI para Android; se desconoce su comportamiento en otras plataformas o dominios.
- La ventana de 262.144 tokens es nominal del modelo base; los requisitos reales de memoria para contexto largo no están cuantificados en la documentación de la cuantización.
- Las versiones 2026-12-22 corrigen errores en los nombres de tensores de visión en `model-00002-of-00002.safetensors`; descargas anteriores a esa fecha deben repetirse.
- Licencia MIT, sin restricciones conocidas para uso comercial.
- Riesgo de alucinación en acciones GUI no documentado; al ser un agente que actúa sobre la interfaz real, debe supervisarse en producción.
- Idiomas soportados no disponibles: no se confirma si el agente maneja interfaces o instrucciones en castellano.

## Enlaces

- Hugging Face de esta cuantización: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variantes 3-bit, 6-bit y 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit · https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit · https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Run guide en Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-9b-mlx-4bit/
- Repositorio mlx-vlm (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness sico-gui: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Publicación Microsoft Research sobre agentic evolution: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- BENCHMARKS.md de la cuantización: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit/blob/main/BENCHMARKS.md
