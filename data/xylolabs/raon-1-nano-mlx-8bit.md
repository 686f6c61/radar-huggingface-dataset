# Xylolabs/Raon-1-nano-MLX-8bit

## Resumen

Raon-1-nano-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Raon-1-nano, desarrollado originalmente por KRAFTON y convertido por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo está orientado a generación de texto y conversación, con soporte para coreano e inglés, y se distribuye bajo licencia Apache 2.0.

La conversión a 8 bits reduce el tamaño del repositorio a 3,4 GB, lo que permite ejecutar el modelo en equipos con memoria unificada de Apple (Mac con chips M-series) sin necesidad de GPU dedicada. La model card reporta una divergencia KL frente a BF16 de 0,001343 en WikiText-2 y un 97,14 % de acuerdo top-1, lo que indica una pérdida de precisión muy baja respecto al modelo original.

El modelo incluye un modo de razonamiento activado por defecto (etiquetas think) que puede desactivarse mediante configuración de la plantilla de chat. La conversión elimina el bloque MTP (multi-token prediction) del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de KRAFTON/Raon-1-nano; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); existe variante 4-bit de Xylolabs |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8-bit) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base KRAFTON/Raon-1-nano, del que esta ficha no dispone de detalles técnicos (número de capas, dimensión de atención, composición del dataset de entrenamiento o uso de RLHF/DPO). La model card de esta conversión no documenta el proceso de entrenamiento del modelo original.

La innovación técnica de esta versión es la cuantización a 8 bits en formato MLX realizada por Xylolabs, que elimina el bloque MTP del modelo base y mantiene una fidelidad alta respecto a BF16 (KL de 0,001343 en WikiText-2 y 97,14 % de acuerdo top-1). El modelo conserva el modo de razonamiento por defecto del original, controlable mediante la plantilla de chat.

## Capacidades

- Generación de texto y conversación multi-turno en coreano e inglés.
- Modo de razonamiento (etiquetas think) activado por defecto, desactivable con `enable_thinking: false` en la configuración de la plantilla de chat.
- Ejecución nativa en Apple Silicon mediante `mlx-lm`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` en equipos Apple Silicon con memoria unificada suficiente (el repo ocupa 3,4 GB), lo que permite un asistente privado sin conexión a servicios externos.
- Generación de texto en coreano e inglés: adecuado para aplicaciones bilingües ko/en, como resúmenes, redacción o traducción asistida entre ambos idiomas.
- Prototipado rápido en investigación: la instalación con `pip install mlx mlx-lm transformers` y la ejecución con `mlx_lm.generate` permiten evaluar el modelo en minutos sin infraestructura de GPU.
- Razonamiento con modo think: para tareas que se benefician de cadenas de razonamiento explícitas, el modo por defecto genera etiquetas think; puede desactivarse para respuestas directas de baja latencia.
- Integración en pipelines de generación de texto en macOS: al ser compatible con `mlx-lm`, puede integrarse en scripts y flujos de trabajo locales de procesamiento de texto.
- Evaluación comparativa de cuantizaciones: la model card publica métricas KL y top-1 frente a BF16 y frente a la variante 4-bit, lo que permite usar esta versión como referencia de calidad en estudios de cuantización.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de la cuantización frente a BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,36 GB | 0,001343 | 97,14 % | 0,001630 | 97,75 % | 0,001125 | 97,43 % |
| Xylolabs MLX 4-bit | 2,175078 GB | 0,011911 | 93,529 % | 0,025136 | 92,882 % | 0,010451 | 94,059 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 3,4 GB; se requiere memoria unificada suficiente para los pesos más el contexto y los buffers de inferencia (no se especifica el overhead exacto).
- GPU recomendadas: hardware Apple Silicon (chips M-series), al ser un formato MLX; no aplica a GPU NVIDIA/AMD.
- Cabe en consumer: sí, en Mac con memoria unificada de al menos 8 GB (estimación conservadora; no confirmado en la información proporcionada).
- Opciones de despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`), con dependencias `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.2`; requiere `--trust-remote-code`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-MLX-8bit | no disponible | no disponible | 8-bit MLX | Apache 2.0 | Hugging Face (282 descargas) |
| Xylolabs/Raon-1-nano-MLX-4bit | no disponible | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face |
| KRAFTON/Raon-1-nano (base) | no disponible | no disponible | BF16 (original) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; como modelo de generación de texto, aplican los riesgos habituales.
- Limitaciones de idioma: solo coreano e inglés; no se documenta soporte para castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el archivo `raon_mlx_model.py` es de KRAFTON y las licencias y avisos están en `LICENSE`, `NOTICE` y `LICENSES/`.
- El modelo requiere `--trust-remote-code`, lo que implica ejecutar código remoto; conviene revisar el código antes de usarlo en producción.
- La conversión elimina el bloque MTP del modelo base, por lo que no se dispone de decodificación especulativa basada en MTP.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modo de razonamiento está activado por defecto, lo que aumenta la latencia si no se desactiva explícitamente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Variante 4-bit: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-4bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de conversión: https://github.com/XylolabsInc/tensix-bfp-gptq
