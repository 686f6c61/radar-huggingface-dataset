# Xylolabs/ETA0-27B-MLX-6bit

## Resumen

Xylolabs/ETA0-27B-MLX-6bit es una cuantización en 6 bits (formato MLX) del modelo multimodal OpenMOSS-Team/ETA0-27B, un modelo de 27B parámetros desarrollado por el equipo OpenETA del Shanghai Innovation Institute y derivado mediante fine-tuning de Qwen3.8-27B. El modelo original está orientado a agentes encarnados (embodied agents): procesa múltiples vistas de cámara junto con el estado del robot, razona sobre el siguiente paso y emite llamadas estructuradas a herramientas que un entorno de ejecución (OpenETA) ejecuta para devolver observaciones y cerrar el bucle de control.

La versión que nos ocupa es una conversión a MLX con cuantización de 6 bits de los pesos del transformador (con `group_size=64` mediante OBS), manteniendo en BF16 los pesos de visión (`model.visual.*`), embeddings, normas y `lm_head`. El repositorio ocupa 23,4 GB y está pensado para su uso con `mlx-lm` y `mlx-vlm` en hardware de Apple Silicon. Su relevancia actual radica en que permite ejecutar un modelo de agentes de 27B parámetros en equipos con memoria unificada de gama alta sin renunciar a una fidelidad alta respecto al checkpoint BF16 (KL medio de 0,018 sobre WikiText-2, chat y texto retenido).

La ficha describe tanto la cuantización MLX como las características del modelo base, ya que el README proporcionado incluye la model card íntegra de ETA0-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal imagen-texto, derivado de Qwen3.8-27B) |
| Parametros totales | 27B (denominación del modelo base; recuento de parámetros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (máximo en configuración; uso real limitado por el runtime y la memoria disponible) |
| Tipos de cuantizacion | 6 bits MLX con `group_size=64` (OBS); pesos de visión, embeddings, normas y `lm_head` en BF16. Existen variantes del mismo autor en 3, 4 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); el checkpoint base usa 18 shards numerados más `model-mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base ETA0-27B utiliza la arquitectura `Qwen3_5ForConditionalGeneration` y es un derivado fine-tuneado de Qwen3.8-27B, orientado a control encarnado. Además de los pesos del transformador, el checkpoint oficial incluye un fichero `model-mtp.safetensors` con pesos entrenados de multi-token prediction, lo que permite decodificación especulativa (el equipo evaluó inferencia con DFlash2, K=7). El modelo consume múltiples vistas de cámara y estado del robot, y emite tool calls estructuradas en bucle con el entorno OpenETA. El checkpoint publicado corresponde al paso JSON 2279 en BF16.

La versión de Xylolabs no modifica ni reentrena el modelo: cuantiza los pesos del transformador a 6 bits con cuantización OBS (`group_size=64`), dejando en BF16 los módulos visuales, embeddings, normas y `lm_head`. El repositorio de cuantizaciones del autor incluye una tabla de fidelidad medida en NVIDIA H200 con MLX CUDA frente al BF16 original: para esta variante de 6 bits (23,42 GB), WikiText-2 KL 0,001730 (top-1 97,81 %), Chat KL 0,050398 (top-1 97,08 %) y texto retenido KL 0,002776 (top-1 98,05 %), con un KL medio de 0,018302.

## Capacidades

- Procesamiento multimodal imagen-texto: acepta múltiples vistas de cámara junto con texto y estado del robot.
- Razonamiento sobre el siguiente paso en agentes encarnados y emisión de llamadas estructuradas a herramientas (tool calling) para un bucle control-ejecución-observación.
- Soporte de agentes multi-paso: el runtime OpenETA ejecuta las tool calls, devuelve observaciones y el modelo ajusta la siguiente acción.
- Contexto largo de hasta 262.144 tokens (sujeto a runtime y memoria).
- Decodificación especulativa mediante los pesos de multi-token prediction incluidos en el checkpoint (`model-mtp.safetensors`), con evaluación DFlash2 K=7.
- Generación de texto conversacional en modo multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Capacidades multilingües: no disponible (no se documentan idiomas soportados).

## Casos de uso

- Control de brazos robóticos en simulación: usar el modelo en el bucle de OpenETA para leer vistas de cámara y estado articular y emitir comandos de acción; su diseño específico para manipulación multimodal lo hace adecuado para entornos como LIBERO y RoboCasa.
- Planificación de manipulación de horizonte corto y medio: tareas como alcanzar, agarrar y colocar objetos en simulación, donde el modelo razona el siguiente paso y valida la observación resultante antes de actuar.
- Evaluación académica de agentes encarnados: reproducir los resultados del checkpoint BF16 sobre LIBERO, LIBERO-Pro y RoboCasa Cosmos en entornos controlados.
- Prototipado de políticas sobre Apple Silicon: con MLX y 23,4 GB de pesos en 6 bits, es viable ejecutar el modelo en Macs con memoria unificada alta para desarrollo e iteración de agentes sin depender de GPUs NVIDIA.
- Asistentes multimodales para robótica industrial: como componente de razonamiento de alto nivel que genera llamadas a herramientas cuando las cámaras y el estado se traducen a texto/estructura.
- Investigación en decodificación especulativa: aprovechar los pesos MTP del checkpoint para medir ganancias de latencia con draft weights DFlash2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. Los únicos datos de rendimiento publicados son los del modelo base en simulación:

| Benchmark | Episodios éxito / válidos | Tasa de éxito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75 % | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38 % | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30 % | 19 min 20 s |
| Global | 1.307 / 1.638 | 79,79 % | — |

Desglose de LIBERO: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10. Evaluación con simulación en CPU e inferencia TP2 con DFlash2 (K=7); los timeouts cuentan como fallos.

Fidelidad de la cuantización MLX 6-bit frente a BF16 (medida en NVIDIA H200 con MLX CUDA):

| Conjunto | WikiText-2 | Chat | Held-out |
|---|---:|---:|---:|
| KL divergencia | 0,001730 | 0,050398 | 0,002776 |
| Top-1 agreement | 97,81 % | 97,08 % | 98,05 % |

KL medio de 0,018302. Para comparar, la variante de 8 bits (29,704 GB) obtiene un KL medio de 0,011014 y la de 4 bits (17,382 GB), 0,072102.

## Requisitos de hardware

- Tamaño del repositorio: 23,4 GB, lo que supone el grueso del requisito de memoria para los pesos; hay que añadir la KV cache (contexto de hasta 262.144 tokens, escalable con la longitud usada) y activaciones.
- Pensado para hardware Apple Silicon con MLX (`mlx-lm` / `mlx-vlm`); no cabe en GPUs de consumo con 16 GB ni 24 GB en solitario si se quiere un contexto razonable; sí es viable en equipos con memoria unificada de 32 GB o superior con precaución en el contexto, y cómodo en 48-64 GB.
- El autor reporta mediciones en NVIDIA H200 con MLX CUDA para validar fidelidad, lo que indica que la ejecución en GPU también es posible mediante MLX CUDA, aunque el objetivo principal es Apple Silicon.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y `mlx-vlm` para el pipeline imagen-texto; el bucle de agente requiere el repositorio OpenETA. No se documentan formatos GGUF ni vLLM para esta variante.
- Latencia y throughput: no disponible para esta cuantización; el modelo base se evaluó con DFlash2 (K=7) y TP2, sin cifras de tokens/s publicadas.

## Comparativa con modelos similares

La información disponible no documenta modelos comparables de la misma categoría (agentes encarnados multimodales de 27B). Como referencia solo podemos listar variantes del mismo modelo:

| Variante | Tamaño | KL medio | Top-1 WikiText-2 | Notas |
|---|---:|---:|---:|---|
| Xylolabs MLX 3-bit | 14,573 GB | 0,168206 | 89,20 % | Por debajo de 4,5 bpw; para entornos limitados de memoria |
| Xylolabs MLX 4-bit | 17,382 GB | 0,072102 | 94,48 % | — |
| Xylolabs MLX 6-bit (esta) | 23,42 GB | 0,018302 | 97,81 % | Pesos de visión en BF16 |
| Xylolabs MLX 8-bit | 29,704 GB | 0,011014 | 98,39 % | — |
| OpenMOSS-Team/ETA0-27B (BF16) | no disponible | referencia | — | Checkpoint oficial, paso JSON 2279 |

## Limitaciones y advertencias

- La manipulación de horizonte largo sigue siendo difícil, en especial en LIBERO-10 (65/100 episodios exitosos), según el propio autor.
- Los resultados de simulación no establecen tasas de éxito en robots físicos ni en variantes cuantizadas; hay que validar las tool calls en simulación antes de usar hardware y mantener límites de movimiento independientes y supervisión humana en pruebas físicas.
- Al ser un modelo basado en Qwen3.8-27B fine-tuneado, la información de sesgos, riesgo de alucinación y comportamiento multilingüe no está documentada en la ficha.
- El recuento de parámetros es el indicado por la denominación del modelo; no está verificado.
- El contexto máximo de 262.144 tokens depende del runtime y de la memoria disponible; en Apple Silicon con 6 bits habrá que limitar el contexto.
- Licencia apache-2.0, sin restricciones comerciales adicionales documentadas, pero el modelo base ha sido modificado por training y el uso del bucle de control requiere el código y el entorno de OpenETA.
- El repositorio de cuantización declara 174 descargas y 0 likes en el momento de la consulta; no se documenta validación independiente de la cuantización más allá de las métricas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Variante 3-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/eta0-27b-mlx-6bit/
- Repositorio mlx-vlm de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Proyecto y demos OpenETA: https://openmoss.ai/OpenETA/
- Código OpenETA: https://github.com/OpenMOSS/OpenETA
- Colección OpenETA en Hugging Face: https://huggingface.co/collections/OpenMOSS-Team/openeta
