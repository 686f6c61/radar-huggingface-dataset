# Xylolabs/Qwen3-0.6B-NVFP4

## Resumen

Xylolabs/Qwen3-0.6B-NVFP4 es una versión cuantizada en formato NVFP4 del modelo Qwen3-0.6B de Alibaba Qwen. Lo desarrolla Xylolabs, un laboratorio centrado en técnicas de cuantización de precisión reducida, y su objetivo es ofrecer el modelo base de 0,6 mil millones de parámetros en un empaquetado de 4 bits con escalas FP8 E4M3, reduciendo el tamaño del checkpoint a 0,559 GB sin degradar de forma significativa la calidad respecto al modelo BF16 original.

El modelo conserva la arquitectura transformer decoder-only de Qwen3 con 28 capas y 596.049.920 parámetros totales, e incorpora las innovaciones del Qwen3 original: modo de razonamiento con etiquetas think, soporte multilingüe y tool calling. La cuantización se aplica a las 196 proyecciones lineales del decoder, manteniendo en BF16 bit-exacto los embeddings ligados (`embed_tokens`/`lm_head`) y las capas de normalización.

La relevancia de esta ficha reside en que demuestra una metodología de cuantización (Full-Hessian Block-OBS combinada con GPTQ intra-bloque) que logra una reducción del 75,42 % en el error cuadrático medio respecto a RTN del mismo tamaño, con un KL medio de 0,083738 en W4A16 sobre tres conjuntos de texto. Es un caso práctico de cómo llevar un modelo pequeño a un formato de 4 bits empaquetado para despliegue eficiente en hardware Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 28 capas |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-0.6B base) |
| Tipos de cuantizacion | NVFP4 (W4A16), escalas FP8 E4M3 y FP32 `weight_scale_2`; embeddings y normas en BF16 bit-exacto |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del Qwen3-0.6B base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4, 1 shard, 0,559 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B es un transformer decoder-only con 28 capas y 596 millones de parámetros, con embeddings de tokens y cabeza de salida ligados (`tied embed_tokens`/`lm_head`). Esta versión cuantizada mantiene la topología intacta y aplica cuantización de pesos a 4 bits (NVFP4) en las 196 proyecciones lineales del decoder, incluyendo `gate_proj` y `up_proj` con `weight_scale_2` unificada. Las normas y los embeddings ligados se preservan en BF16 bit-exacto para evitar degradación acumulada.

El proceso de cuantización combina Full-Hessian Block-OBS con GPTQ intra-bloque, refit de escalas E4M3 y descenso por coordenadas. Según la model card, esta combinación reduce el MSE completo un 75,42 % frente a RTN del mismo tamaño. La evaluación se realizó en una NVIDIA H200 (SM90) con PyTorch y `transformers 5.27.0`, usando pesos dequantizados en proceso (W4A16 con activaciones BF16) y comparando contra la referencia BF16 completa en GPU. No se declara ningún motor de serving externo; todas las métricas de precisión provienen del evaluador en proceso.

## Capacidades

- Generación de texto conversacional y continuaciones de prosa, heredadas del Qwen3-0.6B base.
- Razonamiento con modo thinking (etiquetas think) según el modelo base.
- Soporte multilingüe heredado del modelo original (no detallado en la información disponible).
- Tool calling y function calling según las capacidades del Qwen3 base.
- Razonamiento multi-paso y uso en agentes, limitado por el tamaño de 0,6 B.
- Capacidad de código y matemáticas básicas heredada del modelo base, sin métricas específicas publicadas para esta versión cuantizada.
- No se documentan capacidades de visión ni audio en esta versión.

## Casos de uso

- Despliegue en GPUs Blackwell con soporte nativo NVFP4: el checkpoint de 0,559 GB permite servir el modelo con tensor cores de 4 bits, reduciendo el uso de VRAM y aumentando el throughput frente a BF16 en el mismo hardware.
- Prototipado rápido de asistentes conversacionales: el tamaño reducido y la licencia Apache 2.0 permiten iterar en local sin costes de infraestructura, usando el modo thinking para tareas de razonamiento ligero.
- Evaluación de pipelines de cuantización: sirve como referencia reproducible para comparar la metodología Full-Hessian Block-OBS + GPTQ intra-bloque frente a RTN u otras técnicas, con métricas KL y top-1 ya publicadas.
- Generación de texto en entornos con memoria limitada: al ocupar 0,559 GB, cabe en GPUs de consumo con holgura y permite ejecutar varias instancias en paralelo para pruebas A/B.
- Filtrado y clasificación de texto a escala: con un modelo de 0,6 B cuantizado se pueden procesar grandes volúmenes de documentos en batch con latencia baja, siempre que la tarea no requiera razonamiento profundo.
- Educación e investigación en cuantización: el repositorio incluye BENCHMARKS.md, accuracy-by-size.csv y MANIFEST, lo que facilita reproducir los experimentos y estudiar el impacto de NVFP4 en modelos pequeños.
- Base para fine-tuning ligero: al mantener embeddings y normas en BF16, es un punto de partida razonable para adaptaciones con LoRA sobre el modelo cuantizado, aunque requiere verificar compatibilidad con el formato ModelOpt.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en una NVIDIA H200 (SM90) con PyTorch y `transformers 5.27.0`, W4A16 con activaciones BF16, frente a la referencia BF16 completa en GPU:

| Metrica | Xylolabs NVFP4 | Referencia BF16 |
|---|---:|---:|
| Tamano del checkpoint | 0,559 GB | no disponible |
| WikiText-2 KL | 0,075963 | 0,000000 (control) |
| WikiText-2 top-1 | 86,28 % | 100,00 % |
| Chat KL | 0,086962 | 0,000000 (control) |
| Chat top-1 | 87,39 % | 100,00 % |
| Held-out KL (multilingue/codigo/prosa) | 0,088289 | 0,000000 (control) |
| Held-out top-1 | 85,75 % | 100,00 % |
| KL medio 3-textos | 0,083738 | 0,000000 (control) |
| Answer check (greedy) | 25/40 | 26/40 |
| Reduccion de MSE vs RTN mismo tamano | 75,42 % | no aplica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta versión cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB para los pesos NVFP4, más overhead de activaciones y KV cache; en la práctica, menos de 2 GB en configuraciones típicas.
- GPU recomendadas: NVIDIA H200 (SM90) es la plataforma usada para las mediciones; el formato NVFP4 está pensado para GPUs Blackwell (SM100) con soporte nativo de tensor cores FP4.
- Compatibilidad con GPUs de consumo: cabe en cualquier GPU con más de 2 GB de VRAM, pero la aceleración NVFP4 requiere hardware Blackwell; en GPUs Ampere o Ada se necesitaría dequantización a BF16/FP16 en proceso.
- Opciones de despliegue: `transformers` con dequantización en proceso (el método usado en la evaluación); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de Hugging Face. No se declara soporte verificado en vLLM, llama.cpp u Ollama para este formato.
- Latencia y throughput: no disponibles en la información proporcionada; la model card no publica mediciones de serving.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3-0.6B-NVFP4 | 596 M | no disponible | NVFP4 (safetensors) | Apache 2.0 | Cuantizado W4A16, 0,559 GB, KL medio 0,0837 |
| Qwen/Qwen3-0.6B (base) | 596 M | no disponible en esta ficha | BF16 (safetensors) | Apache 2.0 | Referencia completa, mayor precisión y tamaño |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 596 M | no disponible | GPTQ/AWQ/GGUF | Apache 2.0 | No se dispone de métricas comparables en la información proporcionada |

No se dispone de datos de benchmarks estándar para comparar con alternativas de otros autores; la comparación se limita al modelo base y a la metodología de cuantización descrita.

## Limitaciones y advertencias

- Alucinación: como todo modelo de 0,6 B, la tasa de alucinación es alta en tareas de conocimiento factual; la cuantización añade una ligera degradación (top-1 de 86-87 % frente a 100 % del BF16).
- Pérdida de precisión: el KL medio de 0,0837 y la reducción de aciertos en el answer check (25/40 frente a 26/40) indican que no es equivalente bit a bit al modelo original; para tareas sensibles conviene validar contra el BF16.
- Sesgos: heredados del corpus de entrenamiento de Qwen3, no documentados específicamente en esta ficha.
- Idiomas: la información disponible no detalla la cobertura lingüística de esta versión; se asume la del Qwen3-0.6B base, sin garantías.
- Contexto: la longitud de contexto no se especifica en la información proporcionada; debe consultarse la model card del Qwen3-0.6B base.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar LICENSE y NOTICE del repositorio, así como la licencia del modelo base.
- Despliegue: el formato NVFP4 de ModelOpt no tiene soporte universal en todos los motores de inferencia; la model card solo garantiza resultados con el evaluador en proceso de PyTorch, no con motores de serving externos.
- Reproducibilidad: el checkpoint se generó a partir de la revisión `c1899de289a04d12100db370d81485cdf75e47ca` del modelo base; cambios en esa revisión pueden alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de la metodología (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4/blob/main/NOTICE
