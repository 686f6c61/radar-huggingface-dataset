# Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix

## Resumen

Qwen3.5-4B-Base-Tenstorrent-Tensix es una versión cuantizada del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs y optimizada específicamente para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole, núcleos Tensix). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos que aplica cuantización en bloque de coma flotante (block floating point, BFP) en formatos bfloat8_b y bfloat4_b, junto con utilidades de empaquetado (pack_tensix.py) y verificación (verify_grid.py) para el stack tt-metal/ttnn.

El modelo hereda las capacidades del Qwen3.5-4B-Base original: es un modelo preentrenado (no instruido) de aproximadamente 4.000 millones de parámetros, con una arquitectura que combina atención y capas DeltaNet, y que el autor del modelo base describe como multimodal (etiqueta image-text-to-text en el pipeline). Su finalidad principal es servir como base para fine-tuning, experimentos de aprendizaje en contexto y desarrollo sobre hardware Tenstorrent, no para interacción directa.

La relevancia actual reside en que permite desplegar un modelo de 4B en NPUs de Tenstorrent con un tamaño empaquetado de entre 3,28 GB (BFP4) y 5,07 GB (BFP8), manteniendo una divergencia KL respecto a BF16 de 0,03398 y 0,00072 respectivamente sobre 8.188 posiciones de texto en inglés y coreano. Esto abre la puerta a inferencia de bajo consumo en hardware alternativo a las GPU convencionales, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención y capas DeltaNet (según model card del modelo base), cuantización block floating point para Tensix |
| Parametros totales | Aproximadamente 4.000 millones (modelo base Qwen3.5-4B-Base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (BFP8) y bfloat4_b (BFP4) en atención, MLP y DeltaNet; resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json e índice de safetensors) |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del Qwen3.5-4B-Base, que según la model card upstream integra avances en aprendizaje multimodal, eficiencia arquitectónica y aprendizaje por refuerzo a escala. La arquitectura del modelo base combina mecanismos de atención con capas DeltaNet, y el repositorio incluye dos variantes de cuantización: BFP4 (atención, MLP y DeltaNet en bfloat4_b salvo las proyecciones a/b de DeltaNet en bfloat8_b, resto en bf16/float32) y BFP8 (atención, DeltaNet y MLP en bfloat8_b, resto en bf16/float32).

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO, ya que se trata de un modelo preentrenado. La innovación técnica destacable es el uso de cuantización block floating point (BFP) adaptada a los núcleos Tensix de Tenstorrent, con scripts de empaquetado y verificación que permiten validar la conversión bit a bit (round-trip) sobre el dispositivo.

## Capacidades

- Generación de texto y continuación de secuencias (modelo preentrenado, no instruido).
- Razonamiento y matemáticas heredados del modelo base (sin benchmarks publicados en esta ficha).
- Capacidades multimodales de imagen a texto según la etiqueta del pipeline (image-text-to-text), aunque no se detallan en la información disponible.
- Soporte de plantilla de chat del modelo base para fine-tuning con LoRA/PEFT, con tokens de control como im_start e im_end.
- Ejecución sobre NPUs Tenstorrent (Wormhole, Blackhole) mediante tt-metal/ttnn.
- No se confirma soporte de tool calling ni de agentes multi-paso en la información disponible.
- Capacidades multilingües: evaluación KL sobre inglés y coreano; lista completa de idiomas no disponible.

## Casos de uso

- Fine-tuning sobre hardware Tenstorrent: el modelo sirve como base preentrenada para ajuste supervisado o LoRA en entornos con NPUs Wormhole/Blackhole, aprovechando la plantilla de chat y los tokens de control ya entrenados.
- Experimentos de aprendizaje en contexto: al ser un modelo base, permite estudiar cómo el contexto largo afecta a la generación sin la capa de alineación de un modelo instruido.
- Investigación en cuantización BFP: los scripts pack_tensix.py y verify_grid.py permiten reproducir y validar la conversión bfloat8_b/bfloat4_b, útil para estudiar el impacto de la cuantización en la calidad.
- Despliegue de bajo consumo en edge con NPU: el formato BFP4 (3,28 GB empaquetados) reduce los requisitos de memoria frente a BF16, adecuado para entornos con limitaciones energéticas.
- Evaluación comparativa de hardware: permite medir latencia y throughput de un modelo de 4B en Tensix frente a GPU, con una referencia KL conocida (0,03398 en BFP4, 0,00072 en BFP8).
- Generación de texto en pipelines de investigación: continuación de texto y experimentos de prompting sobre el modelo base para estudiar sesgos y comportamiento lingüístico en inglés y coreano.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| Xylolabs BFP4 | 3,283 | 0,03398 |
| Xylolabs BFP8 | 5,065 | 0,00072 |

La evaluación KL cubre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de KL medio de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo está pensado para NPUs Tenstorrent, con tamaño empaquetado de 3,283 GB (BFP4) y 5,065 GB (BFP8).
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole con núcleos Tensix.
- Compatibilidad con GPU consumer: no confirmada; la model card menciona compatibilidad con Hugging Face Transformers, vLLM y SGLang para el modelo base, pero la cuantización BFP está orientada a Tensix.
- Opciones de despliegue: tt-metal/ttnn (con pack_tensix.py y verify_grid.py), y Transformers para carga en bfloat16 según el ejemplo de la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-4B-Base-Tenstorrent-Tensix | ~4B | no disponible | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen3.5-4B-Base | ~4B | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| Versiones BFP4/BFP8 previas (repos separados) | ~4B | no disponible | Apache 2.0 | Integradas ahora en este repo |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo preentrenado, no instruido: no debe usarse para interacción directa sin fine-tuning previo.
- La cuantización BFP4 introduce una divergencia KL media de 0,03398 frente a BF16, lo que puede degradar la calidad en tareas sensibles.
- No se detallan sesgos conocidos ni tasas de alucinación en la información disponible.
- La lista completa de idiomas soportados no está disponible; la evaluación se limita a inglés y coreano.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE por los cambios introducidos por Xylolabs.
- El modelo está optimizado para NPUs Tenstorrent; su ejecución en GPU u otros aceleradores no está validada en esta versión cuantizada.
- La longitud de contexto no está especificada, lo que limita la planificación de despliegues con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- README upstream: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- BENCHMARKS.md: incluido en el repositorio de Hugging Face (ruta ./BENCHMARKS.md)
- Qwen Chat: https://chat.qwen.ai
