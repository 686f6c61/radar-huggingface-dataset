# Xylolabs/Qwen3.5-4B-Base-MLX-6bit

## Resumen

Qwen3.5-4B-Base-MLX-6bit es una cuantización de 6 bits en formato MLX de Qwen3.5-4B-Base, el modelo base de la familia Qwen3.5 desarrollada por Alibaba Qwen. La conversión y cuantización la firma Xylolabs mediante una técnica OBS/GPTQ, y el resultado está pensado para ejecutarse de forma nativa en Apple Silicon a través de la librería `mlx-lm`. El modelo original es un transformer causal híbrido de 4.000 millones de parámetros con arquitectura que combina Gated DeltaNet (atención lineal) y atención con compuertas, además de una torre de visión, lo que lo convierte en un modelo multimodal de fusión temprana.

La relevancia de esta ficha concreta está en la cuantización: reduce el peso del repositorio a 3,4 GB manteniendo una divergencia KL de 0,0027 frente a la referencia BF16 en WikiText-2, con un 96,88 % de coincidencia top-1. Eso lo hace viable en portátiles y equipos de sobremesa con memoria unificada, sin renunciar prácticamente a nada de la calidad del modelo original. El contexto nativo del modelo base es de 262.144 tokens, extensible hasta aproximadamente 1.010.000.

Al ser un modelo base (pre-entrenado, no instruido), su uso previsto es el ajuste fino, el aprendizaje en contexto y la experimentación en investigación, no la interacción directa con usuarios finales. La licencia Apache 2.0 facilita su uso comercial y su integración en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (Gated DeltaNet + atención con compuertas) con codificador de visión |
| Parametros totales | 4B (recuento no verificado por el autor de la ficha) |
| Parametros activos | no disponible (la model card menciona MoE disperso en la familia, pero no se confirma para esta variante de 4B) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | 6 bits afín, group_size=64 (OBS/GPTQ); existen variantes 8-bit y 4-bit del mismo autor |
| Idiomas soportados | no disponible en la ficha (la familia Qwen3.5 declara 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida con un layout de 8 bloques compuestos por 3 capas de Gated DeltaNet seguidas de 1 capa de atención con compuertas. La dimensión oculta es 2560, con 32 capas totales, embedding de tokens de 248.320 entradas (con padding) atado a la salida LM, y una FFN de dimensión intermedia 9216. La Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128; la atención con compuertas usa 16 cabezas para Q y 4 para KV con dimensión 256 y RoPE de 64 dimensiones. Incluye además un codificador de visión, lo que la convierte en una base multimodal de fusión temprana. El modelo fue entrenado con multi-token prediction (MTP) en varios pasos.

El entrenamiento del modelo original combina pre-entrenamiento y post-entrenamiento, con aprendizaje por refuerzo escalado en entornos multiagente y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto al entrenamiento solo de texto. La cuantización de Xylolabs aplica OBS/GPTQ sobre los pesos BF16 del checkpoint `1001bb4d826a`, manteniendo en BF16/FP32 las normas y los parámetros específicos de Gated DeltaNet (`A_log`, `dt_bias`, `conv1d`). El resultado son pesos de 6 bits afines con group_size=64 en embeddings, proyecciones de atención, proyecciones de atención lineal y proyecciones MLP.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Qwen3.5.
- Comprensión visual: al conservar el codificador de visión del modelo original, la base soporta entrada multimodal (imagen + texto).
- Capacidades de código y matemáticas propias de la familia Qwen3.5, según los benchmarks declarados por el autor del modelo base.
- Soporte multilingüe amplio según la familia (201 idiomas y dialectos declarados), aunque la ficha de esta cuantización no detalla el subconjunto efectivo.
- Tokens de control de chat (`im_start`/`im_end`) entrenados para permitir PEFT tipo LoRA sin reentrenar embeddings.
- Multi-token prediction (MTP) entrenado en varios pasos, útil para decodificación especulativa y generación acelerada.
- Al ser un modelo base, no incorpora por defecto modo de razonamiento explícito ni etiquetas think; el modo conversacional requiere ajuste fino o uso de la plantilla de chat oficial.

## Casos de uso

- Ajuste fino con LoRA en Apple Silicon: la cuantización de 6 bits y los tokens de control ya entrenados permiten adaptar el modelo a dominios concretos con PEFT sin reentrenar los embeddings, algo relevante dado el vocabulario de 248.320 entradas.
- Experimentación en investigación sobre arquitecturas híbridas: sirve para reproducir y estudiar el comportamiento de Gated DeltaNet frente a atención clásica en contextos largos, con la ventaja de que cabe en un portátil.
- Prototipado de asistentes multimodales en local: el codificador de visión permite probar flujos imagen-texto en un equipo de sobremesa con memoria unificada, sin depender de la nube.
- Generación de código en pipelines de desarrollo: el modelo base puede afinarse sobre repositorios propios y desplegarse con `mlx-lm` para autocompletado o generación de tests en entornos macOS.
- Aprendizaje en contexto con documentos extensos: los 262.144 tokens de contexto nativo permiten ingerir manuales o bases de conocimiento completas en una sola pasada para tareas de extracción y resumen.
- Evaluación de cuantizaciones: la propia ficha incluye métricas KL y top-1 frente a BF16, por lo que el modelo sirve como referencia para comparar técnicas de cuantización en MLX (4-bit, 6-bit, 8-bit) sobre la misma arquitectura.
- Despliegue en estaciones de trabajo sin GPU dedicada: con 3,4 GB de pesos, encaja en Mac con 8 GB o más de memoria unificada para tareas de generación por lotes y evaluación offline.

## Benchmarks y rendimiento

| Metrica | MLX 6-bit | MLX 8-bit | MLX 4-bit |
|---|---:|---:|---:|
| Tamano (GB) | 3,418 | 4,470 | 2,367 |
| WikiText-2 KL | 0,002718 | 0,000744 | 0,033138 |
| WikiText-2 top-1 | 96,88 % | 97,96 % | 89,56 % |
| Held-out KL | 0,002808 | 0,000733 | 0,035189 |
| Held-out top-1 | 96,92 % | 98,17 % | 89,90 % |
| Answer check | 7/7 | no disponible | 7/7 |

Las métricas se midieron frente a la referencia PyTorch BF16 (8-bit evaluado en `fp16`) sobre WikiText-2 (80×512) y prosa reservada (40×512), con decodificación greedy en `mlx-lm`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 3,4 GB; con overhead de activaciones y caché KV conviene reservar entre 5 y 6 GB para contextos moderados.
- Cabe en GPU de consumo: sí, en cualquier Mac con memoria unificada de 8 GB o más (M1/M2/M3/M4 en sus variantes base). En GPUs NVIDIA no es el formato nativo; requeriría conversión a otro formato.
- GPU recomendadas: Apple Silicon M-series con 16 GB o más para contextos largos; A100/H100 no aplican directamente por el formato MLX.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), integración con MLX en Python; para otros entornos habría que reconvertir los pesos a GGUF o safetensors estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-4B-Base MLX 6-bit | 4B | 262.144 | Apache 2.0 | MLX safetensors | Hugging Face |
| Xylolabs Qwen3.5-4B-Base MLX 8-bit | 4B | 262.144 | Apache 2.0 | MLX safetensors | Hugging Face |
| Xylolabs Qwen3.5-4B-Base MLX 4-bit | 4B | 262.144 | Apache 2.0 | MLX safetensors | Hugging Face |
| Qwen/Qwen3.5-4B-Base (original) | 4B | 262.144 | Apache 2.0 | safetensors Transformers | Hugging Face |

La comparativa natural es con las otras cuantizaciones del mismo autor y con el checkpoint original. Frente al 8-bit, el 6-bit pierde aproximadamente 1 punto de coincidencia top-1 y multiplica por 3,6 la KL, pero ahorra 1,05 GB. Frente al 4-bit, gana unos 7 puntos de top-1 con solo 1,05 GB adicionales, lo que lo sitúa como el punto de equilibrio de la familia. No se dispone de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no está alineado para conversación directa y puede producir salidas incoherentes o inseguras sin ajuste fino previo.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización a 6 bits añade una divergencia KL de 0,0027 respecto a BF16 que puede acumularse en generaciones largas.
- La cuantización está calibrada y validada en `mlx-lm`; el comportamiento en otros runtimes (vLLM, SGLang, llama.cpp) no está garantizado sin reconversión.
- El recuento de parámetros no está verificado por el autor de la ficha; no debe inferirse el tamaño real de los pesos ni el consumo de VRAM a partir de él.
- La lista de idiomas efectivamente soportados por esta cuantización no está documentada.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base y de los datos de entrenamiento originales antes de un despliegue comercial.
- El contexto extensible hasta 1.010.000 tokens no está validado en esta cuantización y requiere configuraciones específicas de RoPE.
- El repositorio tiene muy pocas descargas (54) y cero likes, por lo que no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de la técnica de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
