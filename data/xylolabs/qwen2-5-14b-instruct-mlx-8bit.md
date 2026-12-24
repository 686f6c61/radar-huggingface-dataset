# Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit

## Resumen

Qwen2.5-14B-Instruct-MLX-8bit es una cuantización en 8 bits del modelo Qwen2.5-14B-Instruct de Alibaba Qwen, publicada por Xylolabs y empaquetada en formato MLX para su ejecución nativa en Apple Silicon (frameworks ml-explore/mlx-lm). Se trata de una conversión cuantizada de un transformer denso de 14.000 millones de parámetros orientado a generación de texto conversacional, con un peso en disco de 15,7 GB en el repositorio.

La relevancia de esta variante radica en que permite ejecutar un modelo de 14B en Mac con memoria unificada de 24 GB o superior manteniendo una divergencia KL de 0,001753 frente a la referencia BF16 en WikiText-2 y un 97,45 % de acuerdo top-1 en la misma prueba, según los datos publicados por el autor. Es, por tanto, una opción práctica para desarrolladores que trabajan en entornos Apple y necesitan un modelo instructivo de calidad cercana al original sin depender de GPUs NVIDIA.

El modelo hereda la licencia Apache 2.0 del modelo base y se publica junto con una versión de 4 bits (Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit) con cuantización OBS, lo que facilita elegir entre precisión y huella de memoria. El repositorio acumula 274 descargas y no cuenta con likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5-Instruct) |
| Parametros totales | 14.000 millones (según el modelo base Qwen2.5-14B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens (hasta 8K con 24 GB de memoria unificada, según la guía de hardware del autor) |
| Tipos de cuantizacion | 8-bit affine con group size 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible en la ficha; el modelo base Qwen2.5 soporta múltiples idiomas, no detallados aquí |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (repo de 15,7 GB) |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna ni el proceso de entrenamiento del modelo base; hereda la del Qwen2.5-14B-Instruct original. Lo que sí se documenta es el método de cuantización: cuantización affine de 8 bits con tamaño de grupo 64, manteniendo en BF16 las normas, escalas y sesgos. Esta configuración se midió frente a la referencia en BF16 sobre WikiText-2 y un conjunto de prosa reservada, obteniendo una KL media de 0,001753 y un acuerdo top-1 del 97,45 % en WikiText-2, y 0,000887 y 98,16 % respectivamente en el conjunto reservado.

No se publican en la información disponible detalles sobre número de tokens de entrenamiento, composición del dataset ni si el modelo base utilizó RLHF o DPO. El autor remite a su archivo BENCHMARKS.md y a su Model Zoo para datos adicionales de fidelidad y comparaciones con otras cuantizaciones.

## Capacidades

- Generación de texto conversacional en modo instructivo, heredada del modelo base Qwen2.5-14B-Instruct.
- Razonamiento, código, matemáticas y capacidades multilingües según el modelo base (no detalladas en la ficha).
- Ejecución local en Apple Silicon mediante mlx-lm, con CLI `mlx_lm.generate`.
- Coexistencia con la variante de 4 bits del mismo autor para elegir entre precisión y consumo de memoria.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo pensamiento en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: ejecutar `mlx_lm.generate` sobre el modelo con 32K de contexto en equipos con 36 GB o más de memoria unificada, sin conexión a servicios externos y con licencia Apache 2.0.
- Generación de texto y resúmenes en producción en entornos Apple: la fidelidad de la cuantización (KL de 0,000887 en el conjunto reservado) permite usar el modelo como sustituto práctico del BF16 en tareas de redacción y resumen.
- Prototipado e investigación en MLX: el formato MLX y la integración con ml-lm facilitan experimentos rápidos en Apple Silicon sin necesidad de GPU dedicada.
- Procesamiento de documentos largos: el modelo admite hasta 32K tokens de contexto en configuraciones de 36 GB o más, útil para rastrear información en informes extensos.
- Evaluación comparativa de cuantizaciones: disponer de versiones de 4 y 8 bits del mismo modelo permite medir el impacto de la compresión en aplicaciones propias.
- Despliegue en infraestructura híbrida Mac/NVIDIA: usar la versión MLX en estaciones Apple y el base Qwen2.5-14B-Instruct en GPU, manteniendo coherencia funcional del modelo.

## Benchmarks y rendimiento

Los únicos datos publicados son los de fidelidad de la cuantización frente al BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 15,69 GB | 0,001753 | 97,45 % | 0,000887 | 98,16 % |
| Xylolabs MLX 4-bit (OBS) | 8,54 GB | 0,0700 | 90,07 % | 0,0206 | 94,17 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada requerida según la guía del autor: 24 GB para contexto de 8K; 36 GB, 48 GB, 64 GB, 128 GB y 256 GB admiten hasta 32K de contexto.
- Equipos compatibles: MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra.
- No está pensado para GPU NVIDIA; el formato es MLX y se ejecuta sobre Apple Silicon.
- Opciones de despliegue: ml-explore/mlx-lm (repositorio oficial) y la guía Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles en la información consultada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad a BF16 | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit | 14B (base) | 32K (hasta 8K con 24 GB) | KL 0,001753 / top-1 97,45 % (WikiText-2) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit (OBS) | 14B (base) | No disponible | KL 0,0700 / top-1 90,07 % | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen2.5-14B-Instruct (BF16 original) | 14B | 32K (según modelo base) | Referencia | Apache 2.0 | Hugging Face |

La comparativa con otros modelos de 14B o cuantizaciones MLX de terceros no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Cuantización específica para Apple Silicon (MLX); no puede ejecutarse directamente en vLLM, TGI ni llama.cpp sin conversión.
- La ficha no detalla sesgos, riesgos de alucinación ni idiomas soportados; debe consultarse la documentación del modelo base Qwen2.5-14B-Instruct.
- Con 24 GB de memoria unificada el contexto efectivo se reduce a 8K tokens.
- La versión de 8 bits ocupa 15,69 GB de disco, significativamente más que la de 4 bits (8,54 GB).
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales antes de un uso comercial.
- El repositorio tiene pocas descargas (274) y cero likes; la validación comunitaria es limitada.
- Los datos de benchmarks estándar y de rendimiento de inferencia no están publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Guía Model Zoo del autor: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-mlx-8bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks del autor (referenciado): BENCHMARKS.md en el repositorio de Hugging Face
