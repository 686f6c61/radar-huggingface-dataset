# Xylolabs/Sico-GUI-2B-MLX-8bit

## Resumen

Sico-GUI-2B-MLX-8bit es una cuantización en 8 bits para MLX de Sico-GUI-2B, un agente multimodal de interfaz gráfica (GUI) para Android desarrollado por Microsoft Sico y convertido por Xylolabs. El modelo observa el teléfono a través de capturas de pantalla y actúa en nombre del usuario emitiendo acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. La versión original se obtiene mediante ajuste fino de Qwen3.5-2B a lo largo de siete rondas de "co-evolución datos-modelo", una metodología cerrada en la que las interacciones del modelo alimentan la siguiente ronda de datos de entrenamiento.

Con 2.000 millones de parámetros y una ventana de contexto de 262.144 tokens, el modelo combina entrada de imagen y texto para producir un bloque de razonamiento, un resumen de paso y una llamada a herramienta con una acción JSON etiquetada en XML. Esta ficha se centra en la variante MLX 8-bit (2,66 GB en disco, codificador de visión en BF16), pensada para ejecutarse con `mlx-lm` y `mlx-vlm` en Apple Silicon, con una divergencia KL muy baja respecto al BF16 original (0,001369 en WikiText-2, 97,77 % de acuerdo top-1).

Es relevante ahora porque demuestra que un modelo de 2B puede actuar como agente GUI móvil completo con contexto muy largo y licencia MIT, lo que facilita su integración en pipelines de automatización de dispositivos y prototipos de agentes de teléfono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal decoder-only (image + text → text), base Qwen3.5-2B |
| Parametros totales | 2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8-bit MLX (codificador de vision en BF16); el autor publica tambien variantes MLX de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 2,7 GB, 2,66 GB de pesos cuantizados) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal derivado de Qwen3.5-2B. Recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos; produce un bloque de razonamiento, un resumen de paso y una llamada a herramienta con una acción JSON etiquetada en XML. El contexto de 262.144 tokens permite mantener historiales largos de interacción sobre la pantalla sin truncar.

El entrenamiento original se realizó en siete rondas de co-evolución datos-modelo sobre 8 GPU NVIDIA H20, con un total de 3,2 días de cómputo, entre octubre y diciembre de 2026. En cada ronda, las interacciones generadas por el modelo se incorporan al conjunto de datos para refinar la siguiente iteración. Esta versión de Xylolabs cuantiza esos pesos a 8 bits con un método basado en OBS (Xylolabs tensix-bfp-gptq), dejando el codificador de visión en BF16; la cuantización se midió después de de-cuantizar los pesos MLX al modelo PyTorch y compararlos contra BF16 en NVIDIA H200.

## Capacidades

- Generación de acciones GUI estructuradas para Android: tap, type, scroll, navigate y answer.
- Razonamiento multimodal paso a paso con bloque de razonamiento y resumen de paso antes de cada acción.
- Uso de imágenes (capturas de pantalla) combinadas con texto en una única ventana de contexto.
- Llamadas a herramientas (tool calling) mediante acciones JSON etiquetadas en XML.
- Ejecución de tareas de extremo a extremo en modo agente con memoria de pasos previos.
- Contexto multiturno de hasta 262.144 tokens, adecuado para secuencias largas de interacción.
- Capacidades multilingües: no disponible.
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede interpretar la captura de pantalla y emitir la secuencia de acciones necesaria para recorrer flujos de la aplicación, reduciendo la escritura manual de scripts de prueba.
- Agentes de asistencia al usuario en el dispositivo: con el contexto de 262.144 tokens puede recordar el estado de pasos anteriores y ejecutar tareas como «buscar un contacto y enviarle un mensaje» desde el texto del usuario.
- Prototipos de agentes GUI en Apple Silicon: al ser una variante MLX 8-bit, se puede ejecutar localmente con `mlx-lm` o `mlx-vlm` en un Mac para investigar agentes de teléfono sin infraestructura de GPU dedicada.
- Análisis de accesibilidad e interacción: el modelo puede generar descripciones de pasos y resúmenes de acción para revisar flujos de navegación en aplicaciones.
- Automatización de tareas administrativas en el móvil: rellenar formularios, navegar entre pantallas y responder a notificaciones siguiendo instrucciones en texto natural.
- Evaluación y depuración de políticas de agentes GUI: el bloque de razonamiento y el resumen de paso permiten inspeccionar por qué el agente eligió una acción concreta en cada paso.

## Benchmarks y rendimiento

Los datos de la model card miden el rendimiento de la cuantización frente al modelo BF16, no el rendimiento de tareas GUI. La evaluación se realizó en NVIDIA H200 de-cuantizando los pesos MLX al modelo PyTorch.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat texto plano KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (esta ficha) | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |
| MLX 6-bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| MLX 4-bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| MLX 3-bit | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |

No se han publicado resultados de benchmarks de tareas GUI (por ejemplo, tasas de éxito en Android) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia de la variante MLX 8-bit: 2,66 GB de pesos más el codificador de visión en BF16; el consumo completo exacto no está detallado en la información disponible.
- Tamaño del repositorio: 2,7 GB.
- GPU recomendadas: al ser MLX, está orientada a Apple Silicon (Mac con chip M); no se especifican modelos de GPU NVIDIA para ejecución MLX. El autor evaluó la precisión de la cuantización en NVIDIA H200.
- Cabe en Mac con Apple Silicon gracias al tamaño de 2,66 GB; para GPUs de consumo no hay datos publicados.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm`; el autor incluye indicaciones de inicio rápido para agentes de programación mediante `pip install -U mlx-lm` y `mlx_lm.generate`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Sico-GUI-2B-MLX-8bit (esta ficha) | 2B | 262.144 tokens | MIT | Hugging Face (335 descargas) |
| Sico-GUI-2B (BF16, Microsoft) | 2B | 262.144 tokens | MIT | Hugging Face |
| Sico-GUI-0.8B (Microsoft) | 0,8B | no disponible | MIT | Hugging Face |
| Sico-GUI-4B (Microsoft) | 4B | no disponible | MIT | Hugging Face |
| Sico-GUI-9B (Microsoft) | 9B | no disponible | MIT | Hugging Face |

No se dispone de resultados comparativos de rendimiento entre los modelos de la familia más allá de los datos de cuantización presentados.

## Limitaciones y advertencias

- El modelo está especializado en GUI de Android; su uso fuera de ese dominio (por ejemplo, agentes de escritorio o tareas de texto puro) no está validado.
- Sesgos conocidos: no disponibles; el modelo hereda el comportamiento de su base Qwen3.5-2B y de los datos de interacción usados en el entrenamiento.
- Riesgo de alucinación: no hay mediciones específicas para tareas de acción; como agente GUI, las acciones erróneas pueden tener efectos reales en el dispositivo.
- Idiomas soportados: no disponible, lo que impide garantizar calidad multilingüe.
- Restricción de licencia: MIT, permite uso comercial con atribución; los pesos derivan de microsoft/Sico-GUI-2B.
- Nota de versión: el 22 de diciembre de 2026 se corrigieron los nombres de los tensores de visión en `model-00001-of-00001.safetensors`; si se descargó antes de esa fecha, hay que volver a descargar el modelo.
- La cuantización 8-bit tiene una divergencia numérica mínima frente a BF16, pero el uso en dispositivos con menos memoria exige evaluar las variantes de 4 y 6 bits, donde la pérdida de precisión es mayor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Guía del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/sico-gui-2b-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Código del harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
