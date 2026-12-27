# smolnikov/Ameli-35B-A3B-LoRA

## Resumen

Ameli-35B-A3B-LoRA es un adaptador LoRA (concretamente rsLoRA) publicado por Smolnikov Research (Kirill Smolnikov) que reproduce en un único paso el checkpoint `Ameli-35B-A3B v0.9`, un ajuste fino orientado a agentes y uso de herramientas sobre el modelo base `Qwen/Qwen3.6-35B-A3B`. El adaptador tiene rango `r=32`, `alpha=64`, `use_rslora=True` y un tamaño de 153,4 MB, y se distribuye en formato PEFT/safetensors en un repositorio de 0,2 GB.

Su relevancia radica en que permite reconstruir el checkpoint completo en BF16 (`safetensors`) para su uso con vLLM, SGLang, MLX, FP8 o NVFP4, así como generar cuantizaciones GGUF personalizadas o continuar el ajuste fino. El resultado acumula una cadena de entrenamiento SFT, Accuracy GSPO, Length-Aware GSPO y Safety GSPO, con una similitud coseno superior a 0,9994 entre checkpoints consecutivos.

El modelo está orientado a tareas de agente, tool calling y razonamiento multilingüe (ruso e inglés), e incluye capacidades multimodales y de predicción multi-token nativa (MTP) heredadas del modelo base, cuyos 20 tensores permanecen sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (adaptador LoRA/rsLoRA sobre Qwen/Qwen3.6-35B-A3B) |
| Parametros totales | 35B en el modelo base; adaptador de 153,4 MB |
| Parametros activos | No disponible (el modelo base es MoE con denominación A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No incluidos en el adaptador; se pueden generar GGUF (`Q5_K_M`, `Q6_K`, imatrix personalizada), FP8, NVFP4 |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT/safetensors (adaptador); salida BF16 safetensors tras el merge |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.6-35B-A3B`, un modelo MoE con capacidades de visión y predicción multi-token nativa (MTP). El adaptador LoRA emplea `use_rslora=True` con factor de escala 11,3137, rango 32 y alpha 64. Los 20 tensores correspondientes a visión y MTP del modelo base se conservan sin tocar. No se dispone de detalle sobre el número de tokens de entrenamiento ni la composición del dataset.

El entrenamiento sigue una cadena de cuatro fases: SFT, Accuracy GSPO, Length-Aware GSPO y Safety GSPO, consolidadas en un único adaptador acumulativo. La similitud coseno entre checkpoints consecutivos se sitúa por encima de 0,9994, lo que indica una deriva paramétrica muy controlada. El autor reporta métricas de la versión GGUF derivada: Agent80 con 76/80 (95,0%), Identity 20/20, Vision 5/5 y un rendimiento de 371,13 tok/s con MTP nativo.

## Capacidades

- Generación de texto en ruso e inglés.
- Razonamiento de múltiples pasos orientado a agentes.
- Tool calling y function calling.
- Capacidades multimodales (visión) heredadas del modelo base, con 20 tensores preservados.
- Predicción multi-token nativa (MTP) para aceleración de generación.
- Razonamiento matemático y resolución de problemas (según métricas GSM8K del release GGUF).
- Generación de código (métricas MBPP/M+ y HumanEval-style del release GGUF).
- Ajuste de instrucciones y cumplimiento de formato (IFEval, IFBench).
- Alineación de seguridad mediante fase Safety GSPO.

## Casos de uso

- Atención al cliente automatizada en ruso: el modelo puede gestionar conversaciones multi-turno en ruso e inglés con soporte de tool calling para consultas a sistemas internos, gracias al ajuste específico en agentes y seguridad.
- Orquestación de agentes con herramientas: su entrenamiento en GSPO orientado a agentes y la preservación de MTP permiten integrarlo en pipelines de agentes con múltiples llamadas encadenadas.
- Generación de código asistida en producción: soporta tool calling y puede integrarse en flujos de edición de código con verificación posterior; las métricas MBPP/M+ (89,4%/74,6%) del release GGUF indican rendimiento competitivo en tareas de programación.
- Procesamiento de documentos con visión: al conservar los tensores de visión del modelo base, puede extraer información estructurada de imágenes o capturas dentro de flujos empresariales en ruso.
- Resolución de problemas matemáticos y razonamiento estructurado: la métrica GSM8K del 93,10% en el release GGUF lo hace adecuado para tutores o asistentes de cálculo con validación humana.
- Cumplimiento de instrucciones y generación con formato estricto: con IFEval 75,05%/80,70% e IFBench 42,67%/43,31% en el GGUF, es utilizable en tareas de extracción estructurada y formateo controlado.
- Personalización continua: al ser un adaptador LoRA abierto, investigadores pueden continuar el fine-tuning con datos propios sin partir de cero, manteniendo intactos los tensores de visión y MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para el adaptador LoRA en sí. El autor referencia métricas del release GGUF derivado:

| Benchmark | Resultado (según autor, release GGUF) |
|---|---|
| Agent80 | 76/80 = 95,0% |
| Identity | 20/20 |
| Vision | 5/5 |
| GSM8K | 93,10% |
| MBPP / MBPP+ | 89,4% / 74,6% |
| IFEval | 75,05% / 80,70% |
| IFBench | 42,67% / 43,31% |
| Throughput con MTP nativo | 371,13 tok/s |

No se han proporcionado comparativas directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador en sí ocupa 153,4 MB y el checkpoint fusionado en BF16 de un modelo de 35B con arquitectura MoE requiere aproximadamente 70 GB en BF16 y cifras menores en cuantizaciones GGUF (Q5_K_M, Q6_K) o FP8/NVFP4.
- GPU recomendadas: no especificadas por el autor; por tamaño del modelo base, GPUs de 80 GB (A100/H100) para BF16 en una sola tarjeta, o configuraciones multi-GPU en GPUs de 24 GB con cuantización.
- Consumer GPU: viable solo con cuantizaciones GGUF de baja precisión o descarga en memoria; no hay guía oficial en la información disponible.
- Opciones de despliegue mencionadas: vLLM, SGLang, MLX, FP8 y NVFP4 tras reconstruir BF16; cuantizaciones GGUF mediante llama.cpp o similares (no confirmado explícitamente en la model card).
- Latencia/throughput: el autor reporta 371,13 tok/s con MTP nativo en el release GGUF; no se especifica el hardware de medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ameli-35B-A3B-LoRA (adaptador) | 35B base MoE | No disponible | Métricas del release GGUF (Agent80 95%, GSM8K 93,10%) | Apache-2.0 | Hugging Face (smolnikov) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B MoE | No disponible | No disponible en la información | Apache-2.0 | Hugging Face |
| Ameli-35B-A3B-GGUF (release cuantizado) | 35B base MoE | No disponible | Agent80 76/80, GSM8K 93,10% | Apache-2.0 | Hugging Face |
| Ameli-Qwen4-35B-A3B-GGUF (flagship v1.1/v1.4-soup) | 35B MoE | No disponible | No disponible en la información | Apache-2.0 | Hugging Face |

No se dispone de comparativas con modelos de terceros fuera de la familia Ameli.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el ajuste de seguridad (Safety GSPO) se menciona, pero no se detallan sesgos residuales.
- Riesgo de alucinación: no cuantificado en la model card; el uso en producción debe combinarse con verificación externa, especialmente en tool calling.
- Idioma: soporte declarado únicamente para ruso e inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Longitud de contexto: no especificada en la información disponible; no se recomienda asumirla sin consultar la model card del base.
- Licencia: Apache-2.0, sin restricciones comerciales adicionales indicadas, pero conviene revisar la licencia del modelo base Qwen al redistribuir.
- El adaptador no incluye pesos cuantizados; el usuario debe ejecutar el script `merge_to_bf16.py` o reproducir la cuantización con criterios propios.
- Las métricas citadas corresponden al release GGUF derivado y no directamente al adaptador; pueden variar según la cuantización y el backend de inferencia.
- Estado del modelo: versión `v0.9` y repositorio con 0 descargas y 1 like en el momento de la ficha; comunidad muy incipiente.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/smolnikov/Ameli-35B-A3B-LoRA
- Release GGUF recomendado: https://huggingface.co/smolnikov/Ameli-35B-A3B-GGUF
- Familia Ameli (hub): https://huggingface.co/smolnikov/ameli
- Repositorio GitHub: https://github.com/smolnikov-k/ameli
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Flagship Ameli-Qwen4-35B-A3B-GGUF: https://huggingface.co/smolnikov/Ameli-Qwen4-35B-A3B-GGUF
