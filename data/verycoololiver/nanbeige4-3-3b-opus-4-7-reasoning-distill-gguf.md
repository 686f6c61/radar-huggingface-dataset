# verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-GGUF

## Resumen

Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-GGUF es un ajuste fino por destilación del modelo base Nanbeige/Nanbeige4.3-3B, un transformer de ~3B de parámetros con arquitectura de bucle (num_loops=2) y soporte nativo de etiquetas think. Lo publica el usuario verycoololiver en formato GGUF cuantizado, orientado a llama.cpp, Ollama y LM Studio. El objetivo es transferir trazas de razonamiento en cadena de pensamiento del modelo propietario Claude Opus 4.6 y 4.7 Max a un modelo abierto pequeño con licencia Apache-2.0.

La relevancia del modelo radica en que permite ejecutar razonamiento explícito en GPUs de consumo (incluso 4-8 GB de VRAM con cuantización 4-bit) y en bolsillo con cuantizaciones IQ4_XS. Se publica respaldado por métricas de antes/después en GSM8K y en la tasa de cierre correcto de etiquetas think, con archivos GGUF desde 2,24 GiB hasta 4,13 GiB, además de un LoRA adaptador separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped 3B, num_loops=2) |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles, chino (en la model card; metadatos del Hub solo "en") |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); LoRA PEFT en repo separado |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucle donde 22 capas se ejecutan dos veces (num_loops=2), lo que genera 44 posiciones de KV por token. Sobre esa base se realizó una destilación de razonamiento usando trazas completas y no truncadas de Claude Opus 4.6 y 4.7 Max (<= 2048 tokens) sobre tres datasets de Hugging Face: lordx64/reasoning-distill-claude-opus-4-7-max, angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k y nohurry/Opus-4.6-Reasoning-3000x-filtered. El entrenamiento se realizó sobre 1.350 trazas balanceadas con LoRA (r=16, alpha=32, lr=2e-5, 1 epoch, 173,6 minutos en una Tesla T4), se fusionó en FP16 y se cuantizó con llama.cpp (commit 1f48d0c2dfbd). No hay mención a RLHF ni DPO; el entrenamiento es de destilación supervisada.

## Capacidades

- Generación de texto conversacional y razonamiento paso a paso mediante etiquetas think.
- Razonamiento matemático de nivel escolar: resolución de problemas GSM8K con cierre limpio de etiquetas think.
- Distilación de estilo de razonamiento de Claude Opus 4.6/4.7: compresión del enunciado y aritmética directa frente a la recapitulación literal del prompt.
- Soporte multilingüe declarado en ingls y chino en la model card (metadatos del Hub solo listan inglés).
- Compatible con tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como característica específica; el razonamiento chain-of-thought cubre múltiples pasos internos.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Resolución de problemas matemáticos en local: el modelo destilado eleva la precisión exact-match en GSM8K del 70% al 80% en un subconjunto retenido, útil para entornos educativos sin conexión.
- Asistentes de razonamiento en móvil: las cuantizaciones IQ4_XS (2,24 GB) permiten ejecutar el modelo en teléfonos y dispositivos con poca memoria (PocketPal y similares), con cadenas de pensamiento visibles.
- Prototipado rápido de agentes con chain-of-thought en CPU o GPU doméstica: compatible con Ollama y LM Studio para pruebas de prompts con etiquetas think.
- Extracción y análisis de problemas verbales: la mejora en la tasa de cierre correcto de etiquetas think (65% → 70%) reduce respuestas truncadas en pipelines automatizados de resolución de problemas.
- Aplicaciones de tutoría en inglés: el modelo está preparado para explicar pasos intermedios en inglés, con soporte adicional declarado de chino.
- Investigación en destilación de razonamiento: el LoRA adaptador separado (r=16) y el modelo fusionado permiten reproducir o continuar el ajuste con datos nuevos.
- Despliegue en entornos de bajo presupuesto: con la cuantización Q4_K_M (2,40 GB) se obtiene el mejor balance entre velocidad (28,85 tok/s de decodificación en Tesla T4) y calidad.

## Benchmarks y rendimiento

Evaluación medida por el autor (antes vs. después):

| Metrica | Base (Nanbeige4.3-3B) | Opus-4.7 Distill | Delta |
|---|---:|---:|---:|
| Exact-match GSM8K (subconjunto retenido de 20 problemas) | 70,0% (14/20) | 80,0% (16/20) | +10,0% |
| Tasa de cierre limpio de etiquetas think (max_new_tokens=1024) | 65,0% | 70,0% | +5,0% |
| Pérdida de evaluación retenida en razonamiento Opus 4.6/4.7 (81 filas) | 2,0170 | 1,4887 | -0,5283 |

Rendimiento de hardware medido con llama-bench en 1× NVIDIA Tesla T4 (16 GB VRAM, llama.cpp b13467, CUDA 12.8, -ngl 99 -fa 1 -r 3):

| Cuantizacion | Tamano | Prefill pp512 | Decode tg128 |
|---|---:|---:|---:|
| IQ4_XS | 2,24 GiB | 1.286,5 ± 7,7 tok/s | 40,64 ± 0,88 tok/s |
| Q4_K_M | 2,40 GiB | 1.158,2 ± 5,7 tok/s | 28,85 ± 1,03 tok/s |
| Q8_0 | 4,13 GiB | 1.180,6 ± 0,9 tok/s | 21,51 ± 0,96 tok/s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~2,2 GB (IQ4_XS) y ~4,2 GB (Q8_0) de pesos, más caché KV. Con num_loops=2 la caché KV es aproximadamente el doble de un transformer de 22 capas, por lo que se recomienda -fa on -ctk q8_0 -ctv q8_0 en GPUs de 4-8 GB para reducirla a la mitad.
- GPU recomendadas: Tesla T4 (16 GB) es la plataforma medida por el autor; otras GPUs con soporte CUDA (A100, H100, RTX 4090, RTX 3060/4060) son compatibles por el soporte de llama.cpp, aunque no hay mediciones publicadas para ellas.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB o más con cuantizaciones IQ4_XS o Q4_K_M; también en dispositivos móviles con 2,24 GB.
- Opciones de despliegue: llama.cpp (medido), Ollama, LM Studio; también mediante el LoRA adaptador en PEFT sobre el modelo base.
- Latencia y throughput: en Tesla T4, decodificación de 21,51 a 40,64 tok/s según cuantización; prefill de ~1.180 a ~1.286 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill (GGUF) | ~3B (metadatos: 4,17B) | No disponible | GSM8K 80% (subconjunto de 20), cierre think 70% | Apache-2.0 | Hugging Face (GGUF y LoRA) |
| Nanbeige/Nanbeige4.3-3B (base) | ~3B | No disponible | GSM8K 70% (subconjunto de 20), cierre think 65% | Apache-2.0 | Hugging Face |
| Otras alternativas de ~3B con soporte think | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay comparativas publicadas frente a otros modelos de tamaño similar en la información disponible.

## Limitaciones y advertencias

- El subconjunto de evaluación GSM8K tiene solo 20 problemas, por lo que la mejora de +10% debe interpretarse con cautela; no hay evaluación sobre el conjunto completo.
- La destilación proviene de trazas de modelos propietarios (Claude Opus 4.6/4.7 Max); conviene revisar las cláusulas de los datasets utilizados y la política de uso de datos derivados antes de un despliegue comercial.
- Sesgos conocidos: no se documentan en la model card; el entrenamiento se hizo solo con trazas en inglés/escolar, por lo que puede fallar en dominios fuera de GSM8K.
- Riesgo de alucinación: el modelo puede cerrar etiquetas think antes de terminar el razonamiento (30% de casos sin cierre limpio en la evaluación), generando respuestas incorrectas.
- Idiomas: la model card declara inglés y chino, pero los metadatos del Hub solo listan "en"; el soporte de chino no está verificado con benchmarks.
- Contexto: la longitud de contexto no está documentada; el coste KV es alto por la arquitectura de bucle (44 posiciones KV por token).
- Licencia Apache-2.0 en el repositorio; hay que confirmar los términos del modelo base Nanbeige4.3-3B y de los datasets de trazas propietarias.
- El LoRA adaptador y el modelo fusionado están en repos separados; no mezclar versiones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- LoRA PEFT: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA
- LoRA GGUF alternativo: https://huggingface.co/minicx/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-lora-GGUF
- Guía del autor: https://obstudio.org/models/nanbeige-4.3-3b-opus-reasoning/
- Otros modelos del autor: https://obstudio.org/models/
- Dataset lordx64: https://huggingface.co/datasets/lordx64/reasoning-distill-claude-opus-4-7-max
- Dataset angrygiraffe: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
- Dataset nohurry: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
