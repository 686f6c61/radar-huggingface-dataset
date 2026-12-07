# QUASAR-QAT/gemma-4-E4B-it-QUASAR-W4A16-G64

## Resumen

Gemma 4 E4B it QUASAR W4A16 G64 es un checkpoint cuantizado a 4 bits del modelo multimodal Gemma 4 E4B it de Google, producido por QUASAR-QAT mediante entrenamiento consciente de la cuantizacion (QAT, quantization-aware training). El modelo base pertenece a la familia Gemma 4, con arquitectura transformer multimodal que acepta texto e imagen como entrada y genera texto, con una ventana de contexto de 131.072 tokens. Los pesos INT4 provienen directamente del entrenamiento, no de una recuantizacion posterior, lo que reduce la degradacion respecto al modelo BF16 original.

La relevancia de este checkpoint es practica: frente a la version oficial W4A16 QAT de Google, el autor reporta una divergencia KL de 0,022 frente a 0,064 respecto a BF16, una tasa de acuerdo top-1 del 95,5 % frente al 92,6 %, y un rendimiento superior en los ocho benchmarks downstream evaluados. Ademas, el uso de group size 64 permite despachar al kernel Machete en vLLM, con un throughput de 4.225 frente a 3.111 tokens de salida por segundo en una H100.

El modelo pesa 7.941.106.250 parametros y ocupa 10,2 GB en el repositorio. Esta pensado para despliegue en produccion con vLLM y clientes compatibles con la API de OpenAI, y dispone de un gemelo en formato GGUF para llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen), modelo base Gemma 4 E4B it |
| Parametros totales | 7.941.106.250 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | W4A16, INT4 simetrico, group size 64, escalas fp16, compressed-tensors pack-quantized |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors); GGUF disponible en checkpoint gemelo |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Gemma 4 que procesa texto e imagen. En este checkpoint se cuantizan 258 capas lineales del decodificador (q, k, v, o, gate, up, down) a INT4 simetrico con group size 64 y escalas en fp16, mientras que las embeddings, las normas, las tablas de entrada por capa y las torres de vision y audio permanecen en bf16. El resultado es un checkpoint de 10,2 GB con pesos INT4 nativos.

El entrenamiento QAT, denominado QUASAR, es una cuantizacion consciente de la perdida que mejora la reconstruccion en baja precision durante el entrenamiento y exporta a formatos de despliegue estandar sin sobrecoste en inferencia. El checkpoint se entreno con pesos maestros en fp32 e INT4 group-64 durante 626 millones de tokens: una epoca sobre aproximadamente 398.000 prompts auto-destilados del modelo BF16 Gemma 4 E4B it con el modo thinking activado. El archivo export_receipt.json verifica la exportacion tensor a tensor, y el gemelo GGUF incluye un script de verificacion cruzada entre ambos ficheros.

## Capacidades

- Generacion de texto conversacional y razonamiento, incluido modo thinking (etiquetas think).
- Procesamiento de imagen como entrada (modelo vision-language) y salida de texto.
- Razonamiento matematico y resolucion de problemas, con resultados en GSM8K, MATH-hard, AIME 2025 y HMMT 2026.
- Generacion de codigo, evaluada en OJBench Python.
- Function calling y tool calling, orientado a flujos agenticos.
- Razonamiento multi-paso y uso en agentes.
- Contexto largo de 131.072 tokens, con rendimiento medido en MRCR, LongProc-2k y LongBench-v2.
- Soporte multilingue (etiqueta multilingual, con ingles como idioma principal declarado).
- Capacidad any-to-any segun el pipeline declarado, aunque la model card solo detalla entrada de texto e imagen.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con un contexto de 131.072 tokens, suficiente para arrastrar historial extenso y documentacion de producto sin truncar.
- Generacion de codigo en produccion: con soporte de tool calling puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests o consulta de APIs mediante function calling.
- Analisis de documentos con imagenes: al aceptar entrada de imagen, sirve para extraer y razonar sobre capturas, diagramas o formularios escaneados en flujos documentales.
- Asistentes agenticos multi-paso: su combinacion de razonamiento con modo thinking, tool calling y contexto largo permite orquestar tareas que requieren varias llamadas a herramientas y mantener el estado.
- Razonamiento matematico y tutorizacion: los resultados en GSM8K (82,0), MATH-hard (60,7) y AIME 2025 (37,5) lo hacen util para resolucion guiada de problemas y generacion de explicaciones paso a paso.
- Despliegue de bajo coste en produccion: al ocupar 10,2 GB en INT4 y despachar al kernel Machete en vLLM, reduce los requisitos de memoria y aumenta el throughput frente a alternativas group-32, lo que abarata el servicio a gran escala.
- Analisis de contexto largo: con 131.072 tokens y resultados medidos en MRCR hasta 64K, es adecuado para resumir o consultar corpus extensos, contratos o bases de codigo.

## Benchmarks y rendimiento

Resultados reportados por el autor frente al checkpoint oficial W4A16 QAT de Google, con el mismo harness y backend:

| Benchmark | QUASAR | Google QAT |
|---|---:|---:|
| TriviaQA | 23,8 | 20,1 |
| NQ-open | 4,7 | 2,4 |
| TruthfulQA | 58,2 | 55,4 |
| ARC-Easy | 79,8 | 78,3 |
| ARC-Challenge | 56,2 | 56,0 |
| GSM8K | 82,0 | 81,5 |
| IFEval | 82,6 | 81,9 |
| MATH-hard | 60,7 | 59,4 |
| Media | 56,0 | 54,4 |

| Benchmark | QUASAR | Google QAT |
|---|---:|---:|
| HMMT 2026 (avg@32) | 29,0 | 28,6 |
| AIME 2025 (avg@32) | 37,5 | 33,3 |
| SuperGPQA | 40,5 | 39,7 |
| OJBench Python | 18,1 | 17,7 |
| MRCR | 24,4 | 21,0 |
| MRCR >=64K | 12,0 | 8,0 |
| MRCR 8-needle | 12,7 | 11,5 |
| LongProc-2k | 53,6 | 51,1 |
| LongBench-v2 | 40,4 | 39,8 |

Metricas de fidelidad respecto a BF16 (512 prompts reservados):

| Metrica | QUASAR (g64) | Google QAT (g32) |
|---|---:|---:|
| KL a BF16 | 0,022 | 0,064 |
| Acuerdo top-1 | 95,5 % | 92,6 % |
| Top-1 en tokens dificiles | 86,9 % | 78,9 % |
| Bits por peso cuantizado | 4,25 | 4,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 10,2 GB; con cache KV para contexto largo la huella crece de forma proporcional al numero de tokens en vuelo.
- GPU recomendadas: H100 para produccion de alto throughput (medicion del autor: 4.225 tokens de salida por segundo); A100 como alternativa de centro de datos.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12-16 GB de VRAM para contexto moderado; no se especifican modelos concretos en la informacion disponible.
- Opciones de despliegue: vLLM 0.28.0 y 0.29.0 con `--dtype float16` (recomendado por el autor para mantener las escalas fp16 exactas); llama.cpp, Ollama y LM Studio mediante el checkpoint GGUF gemelo.
- Latencia y throughput: 4.225 frente a 3.111 tokens de salida por segundo en una H100 con vLLM 0.28, al mismo batch; la latencia por peticion individual esta a la par con la alternativa de Google.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| QUASAR W4A16 G64 (este) | 7,94 B | 131.072 | safetensors INT4, GGUF | Apache 2.0 | KL 0,022; 4.225 tok/s en H100 |
| Google Gemma 4 E4B it QAT W4A16 | no disponible | no disponible | compressed-tensors | Apache 2.0 | KL 0,064; 3.111 tok/s en H100 |
| QUASAR Gemma 4 12B W4A16 | no disponible | no disponible | safetensors, GGUF | Apache 2.0 | Misma receta, mayor tamano |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: los resultados en NQ-open (4,7) y TriviaQA (23,8) son bajos en terminos absolutos, lo que indica una fiabilidad limitada en recuperacion de conocimiento factual.
- Contexto largo: el rendimiento en MRCR decae con la longitud (12,0 en MRCR >=64K frente a 24,4 global), por lo que la ventana de 131.072 tokens no garantiza recuperacion fiable en todo su rango.
- Idiomas: la model card declara ingles y multilingue, pero no detalla la cobertura por idioma; el rendimiento en castellano no esta verificado.
- Cuantizacion: aunque la perdida es baja, sigue existiendo divergencia respecto a BF16 (KL 0,022, acuerdo top-1 del 95,5 %); para tareas de alta sensibilidad conviene validar contra el modelo completo.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base remite a los terminos de Google Gemma 4, que deben revisarse.
- Despliegue: requiere vLLM con soporte de compressed-tensors y `--dtype float16` para preservar las escalas; otros backends deben usar el GGUF gemelo.
- Datos de benchmarks: todos los resultados proceden del autor del checkpoint; no se han verificado de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QUASAR-QAT/gemma-4-E4B-it-QUASAR-W4A16-G64
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Checkpoint oficial QAT de Google: https://huggingface.co/google/gemma-4-E4B-it-qat-w4a16-ct
- Gemelo GGUF: https://huggingface.co/QUASAR-QAT/gemma-4-E4B-it-QUASAR-Q4_0-GGUF
- Gemma 4 12B QUASAR W4A16: https://huggingface.co/QUASAR-QAT/gemma-4-12B-it-QUASAR-W4A16-G64
- Gemma 4 12B QUASAR GGUF: https://huggingface.co/QUASAR-QAT/gemma-4-12B-it-QUASAR-Q4_0-GGUF
- Coleccion QUASAR: https://huggingface.co/collections/QUASAR-QAT/quasar-native-4-bit-gemma-4-6aa3561770e6e4001271bf1e
- Paper QUASAR: https://arxiv.org/abs/2608.13966
- Pagina del proyecto: https://quasar-qat.github.io/
- Codigo: https://github.com/vincentcounathe/quasar-qat
- Resultados de evaluacion: https://huggingface.co/QUASAR-QAT/gemma-4-E4B-it-QUASAR-W4A16-G64/blob/main/EVAL.md
- Recibo de exportacion: https://huggingface.co/QUASAR-QAT/gemma-4-E4B-it-QUASAR-W4A16-G64/blob/main/export_receipt.json
