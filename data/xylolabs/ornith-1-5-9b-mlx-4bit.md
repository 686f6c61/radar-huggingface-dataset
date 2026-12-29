# Xylolabs/Ornith-1.5-9B-MLX-4bit

## Resumen

Ornith-1.5-9B-MLX-4bit es una cuantización en 4 bits de los pesos del modelo Ornith-1.5-9B (desarrollado por ornith-ai), publicada por Xylolabs para ejecutarse con mlx-lm sobre Apple Silicon. El modelo base es un transformador de arquitectura qwen3_5 con aproximadamente 9.000 millones de parámetros, orientado a generación de texto y conversación.

La ficha cubre el formato cuantizado, no el modelo original: los pesos ocupan 5,431 GB (alrededor de un 45 % menos que la versión de 8 bits) y permiten mantener una ventana de contexto de 32K en máquinas con 16 GB de memoria unificada. Es relevante ahora porque ofrece un equilibrio medido entre tamaño y fidelidad: frente a la versión de 3 bits reduce la divergencia KL media con BF16 de 0,1621 a 0,0417 y sube la coincidencia Top-1 del 83,0 % al 91,1 %.

La licencia es MIT, lo que facilita su uso comercial y su integración en aplicaciones locales de macOS. El autor incluye además instrucciones de arranque con mlx-lm y soporte de decodificación especulativa MTP en oMLX a partir de la versión 0.8.6rc1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, segun tags del repo) |
| Parametros totales | ~9B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la model card) |
| Tipos de cuantizacion | 4 bits (menos de 4,5 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), cuantizacion de 4 bits |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia qwen3_5, segun las etiquetas del repositorio, y se distribuye como un transformer denso de unos 9B de parametros. La versión publicada por Xylolabs es una cuantización post-entrenamiento en 4 bits (menos de 4,5 bits por peso) generada con su método Tensix BFP-GPTQ, empaquetada en safetensors para mlx-lm.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens utilizados ni si hubo fases de RLHF o DPO. La model card de la cuantización sí documenta la metodología de evaluación: la divergencia KL respecto a BF16 medida sobre WikiText-2, datos de chat y prosa retenida, con un KL medio de 0,0417 y una coincidencia Top-1 del 91,1 %. La versión también admite decodificación especulativa MTP en oMLX 0.8.6rc1 o superior.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, etiqueta conversational).
- Ventana de contexto de 32K tokens, adecuada para documentos largos y conversaciones extendidas.
- Ejecución local en Apple Silicon mediante mlx-lm y oMLX.
- Decodificación especulativa MTP en oMLX >= 0.8.6rc1 para acelerar la generación.
- Cuantización en safetensors de 4 bits con fidelidad medida frente a BF16.
- No se documenta soporte de tool calling, visión, audio ni razonamiento agéntico en la información disponible.

## Casos de uso

- Asistentes conversacionales locales en macOS: gracias a los 32K de contexto y a la licencia MIT, se puede integrar en aplicaciones de escritorio para Apple Silicon sin enviar datos a la nube.
- Resumen de documentos largos: la ventana de 32K permite procesar informes o artículos completos en una sola pasada en equipos con 16 GB de memoria unificada.
- Generación de texto creativo en local: el modelo base está orientado a texto y prosa (la evaluación KL incluida cubre prosa retenida), lo que lo hace apto para borradores y redacción asistida.
- Chatbots de soporte autoalojados: la licencia MIT y el formato mlx-lm simplifican el despliegue en estaciones Mac para entornos con requisitos de privacidad.
- Prototipado rápido de aplicaciones NLP: el tutorial con mlx_lm.generate permite lanzar el modelo con un comando para probar ideas.
- Evaluación de cuantizaciones en pipelines de investigación: los datos KL y Top-1 publicados sirven para comparar fidelidad frente a BF16 y frente a las versiones de 3, 6 y 8 bits.
- Despliegue con oMLX: el servidor omlx serve permite exponer el modelo localmente y activar decodificación especulativa MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor sí publica métricas de fidelidad de la cuantización frente a BF16:

| Archivo | Tamano (GB) | Mean KL | WikiText-2 KL | Chat KL | Held-out KL | Mean Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4.126 | 0.1621 | 0.1716 | 0.1379 | 0.1769 | 83.0% |
| Xylolabs MLX 4-bit | 5.431 | 0.0417 | 0.0463 | 0.0328 | 0.0461 | 91.1% |
| ornith-ai MLX 6-bit | 7.276 | 0.0109 | 0.0135 | 0.0072 | 0.0119 | 95.6% |
| Xylolabs MLX 6-bit | 7.566 | 0.0045 | 0.0055 | 0.0032 | 0.0048 | 97.3% |
| Xylolabs MLX 8-bit | 9.805 | 0.0018 | 0.0027 | 0.0011 | 0.0015 | 98.0% |

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 5,431 GB; con 32K de contexto se necesita aproximadamente 16 GB de memoria unificada en Apple Silicon.
- GPU compatibles: chips Apple Silicon (requisito del runtime mlx); no se documenta soporte en CUDA ni en GPU de escritorio convencionales.
- En GPU de consumo: no aplica directamente porque MLX solo funciona en Apple Silicon; no hay versión GGUF publicada de esta ficha.
- Opciones de despliegue: mlx-lm (mlx_lm.generate), oMLX >= 0.8.6rc1 (omlx serve) con MTP opcional.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano (GB) | Mean KL | Mean Top-1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Xylolabs Ornith-1.5-9B MLX 3-bit | 3 bits | 4.126 | 0.1621 | 83.0% | MIT | HF (Xylolabs) |
| Xylolabs Ornith-1.5-9B MLX 4-bit | 4 bits | 5.431 | 0.0417 | 91.1% | MIT | HF (Xylolabs) |
| ornith-ai Ornith-1.5-9B MLX 6-bit | 6 bits | 7.276 | 0.0109 | 95.6% | no disponible en esta ficha | HF (ornith-ai) |
| Xylolabs Ornith-1.5-9B MLX 6-bit | 6 bits | 7.566 | 0.0045 | 97.3% | MIT | HF (Xylolabs) |
| Xylolabs Ornith-1.5-9B MLX 8-bit | 8 bits | 9.805 | 0.0018 | 98.0% | MIT | HF (Xylolabs) |

No se dispone de datos de comparación frente a otros modelos de ~9B fuera de la familia Ornith.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon: depende de mlx y mlx-lm; no se puede ejecutar en GPU NVIDIA ni en Linux.
- Pérdida de precisión medible: frente a BF16 la coincidencia Top-1 es del 91,1 %, por debajo de las versiones de 6 y 8 bits (97,3 % y 98,0 %).
- Riesgo de alucinación: no se documentan mitigaciones específicas; como cualquier modelo de 9B, puede inventar contenido.
- Idiomas soportados no documentados, por lo que no se garantiza un rendimiento multilingüe.
- No se documenta soporte de tool calling ni de razonamiento agéntico.
- El recuento de parámetros (~9B) proviene del nombre del repositorio y no está verificado por el autor.
- Restricciones de licencia: MIT, sin restricciones comerciales conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Guía run del Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-mlx-4bit/
- Cuantización 3-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Cuantización 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Cuantización 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Repositorio del método: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit/blob/main/BENCHMARKS.md
