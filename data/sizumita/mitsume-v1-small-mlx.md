# sizumita/mitsume-v1-small-mlx

## Resumen

mitsume-v1-small-mlx es la edición cuantizada en MLX Affine INT8 del modelo sizumita/mitsume-v1-small, un sistema especializado en conversión kana-kanji para motores de entrada de japonés (IME). Lo desarrolla el autor independiente sizumita y está pensado para ejecutarse en Apple Silicon mediante el backend MLX, así como en el motor propio mitsume-engine. El modelo resuelve una tarea muy concreta: transformar texto en kana o romaji en la conversión correcta a kanji, incluyendo la desambiguación de lecturas y el reconocimiento de palabras escritas en romaji en inglés.

Con 47,7 millones de parámetros en el modelo base (25.104.149 parámetros reportados en los metadatos del Hub para esta variante cuantizada) y un tamaño de repositorio de 0,5 GB, es un modelo extremadamente ligero, diseñado para inferencia local en CPU o Apple Silicon con latencia baja. La cuantización INT8 con group_size=64 reduce el peso a 55,4 MB frente a los 83,5 MB en FP16, manteniendo el 90,5 % de precisión Acc@1 en AJIMEE Bench (frente al 91,0 % del modelo base FP16). Es relevante porque demuestra que un modelo de menos de 50 millones de parámetros puede alcanzar tasas de acierto superiores al 90 % en una tarea lingüística japonesa específica, con un CER del 1,16 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Pruner de 3 capas (d_model=192, 4 cabezas, self-conditioned en capa 2) + EdgeStack de 2 capas (ffn=384) + CharLM bidireccional compartido de 10 capas (d_model=512, 8 cabezas, ffn=2048) |
| Parametros totales | 47,7 M (modelo base); 25.104.149 según metadatos del Hub para esta variante |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX Affine INT8 (bits=8, group_size=64) en las capas lineales del CharLM; Pruner en FP16 sin pérdida; embeddings de palabras con hash INT8 |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX affine-quantized) |

## Arquitectura y entrenamiento

El modelo combina dos componentes principales. Por un lado, un Pruner de 3 capas Transformer con d_model=192 y 4 cabezas de atención, con self-conditioning en la capa 2, acompañado de un EdgeStack de 2 capas con ffn=384 y embeddings de palabras con hash cuantizados en INT8 (262.139 × 32). Por otro, un CharLM bidireccional compartido de 10 capas con d_model=512, 8 cabezas y ffn=2048, que es la parte cuantizada en MLX Affine INT8. El conjunto está orientado a la conversión kana-kanji y al procesamiento de lattice de diccionarios.

El bundle incluye además un lexicon.dict en formato binario memory-mapped construido a partir de Mozc (BSD-3-Clause) y SudachiDict (Apache-2.0), y un english.dat con un léxico de palabras inglesas escritas en romaji. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Conversión kana-kanji para motores de entrada de japonés (IME), con desambiguación de lecturas.
- Procesamiento de texto en japonés con un CharLM bidireccional compartido.
- Reconocimiento de palabras inglesas escritas en romaji mediante el léxico english.dat.
- Integración con lattice de diccionarios (Mozc + Sudachi) para segmentación y candidatos de conversión.
- Ejecución en Apple Silicon mediante MLX y en CPU mediante mitsume-ggml.
- Evaluación reproducible sobre AJIMEE Bench (200 ítems de coincidencia exacta de frase).
- No dispone de soporte documentado de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Motor de entrada de japonés en macOS y Apple Silicon: el modelo se integra como backend de conversión kana-kanji en un IME local, aprovechando la cuantización INT8 para mantener un peso de 55,4 MB y latencia baja en chips de la serie M.
- Corrección y desambiguación de lecturas en editores de texto: el CharLM bidireccional permite reevaluar candidatos de conversión según el contexto de la frase, reduciendo errores en homófonos kanji frecuentes.
- Procesamiento de texto japonés en dispositivos con recursos limitados: al caber en CPU y en memoria de sistemas embebidos, es adecuado para aplicaciones de escritorio o servidores ligeros que necesiten conversión kana-kanji sin GPU.
- Transcripción asistida de romaji a japonés: el léxico english.dat permite detectar palabras inglesas introducidas en romaji y evitar conversiones incorrectas a kana o kanji.
- Segmentación y generación de candidatos en pipelines de búsqueda o indexación japonesa: el lattice de diccionarios Mozc y Sudachi permite producir candidatos de segmentación para motores de búsqueda o análisis morfológico.
- Evaluación y benchmarking de motores IME: el modelo sirve como referencia reproducible en AJIMEE Bench para comparar implementaciones de motores de conversión (mitsume-engine, mitsume-ggml) en CPU y Apple Silicon.
- Aplicaciones de accesibilidad o teclados personalizados: al ser un modelo pequeño y de licencia Apache 2.0, puede incrustarse en utilidades de escritura japonesa sin dependencias de servicios en la nube.

## Benchmarks y rendimiento

| Modelo | Params totales | Cuantización | Tamaño safetensors | AJIMEE Bench Acc@1 | CER |
|---|---:|---|---:|---:|---:|
| mitsume-v1-nano-mlx | 9,95 M | INT8 | 12,5 MB | 90,0 % | 1,26 % |
| mitsume-v1-xsmall-mlx | 27,6 M | INT8 | 34,0 MB | 89,0 % | 1,48 % |
| mitsume-v1-small-mlx (este modelo) | 47,7 M | INT8 | 55,4 MB | 90,5 % | 1,16 % |
| mitsume-v1-medium-mlx | 252,5 M | INT4 | 189,6 MB | 95,0 % | 0,52 % |

El modelo base FP16 (mitsume-v1-small) alcanza un 91,0 % de Acc@1; la versión MLX INT8 retiene el 90,5 %, una pérdida de 0,5 puntos porcentuales. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en INT8 (peso de 55,4 MB más buffers del lexicon.dict y del CharLM); el bundle completo ocupa 0,5 GB en disco.
- GPU recomendadas: no requiere GPU; está diseñado para CPU y Apple Silicon (MLX). En Apple Silicon se ejecuta mediante el backend MLX; en CPU mediante mitsume-ggml.
- Cabe en cualquier GPU de consumo y en CPU convencional; no se documentan requisitos mínimos de VRAM específicos.
- Opciones de despliegue: mitsume-engine (Rust, binario mitsume-ggml-eval) y backends MLX en Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card incluye gráficas de latencia en CPU Intel (assets/ajimee_bench_latency_intel.png) y de precisión frente a tamaño (assets/ajimee_bench_pareto.png), pero no se proporcionan cifras numéricas concretas de latencia o throughput en el texto disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | AJIMEE Bench Acc@1 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| mitsume-v1-nano-mlx | 9,95 M | No disponible | 90,0 % | Apache 2.0 | Hugging Face |
| mitsume-v1-xsmall-mlx | 27,6 M | No disponible | 89,0 % | Apache 2.0 | Hugging Face |
| mitsume-v1-small-mlx | 47,7 M | No disponible | 90,5 % | Apache 2.0 | Hugging Face |
| mitsume-v1-medium-mlx | 252,5 M | No disponible | 95,0 % | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de otras familias para la tarea de conversión kana-kanji en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japonés y en conversión kana-kanji; no es un modelo de propósito general y no debe usarse para generación de texto libre, código o razonamiento.
- No se documenta la longitud de contexto soportada, lo que limita el diseño de aplicaciones que dependan de ventanas largas.
- Riesgo de alucinación en conversiones fuera del dominio del lexicon.dict y del english.dat; el rendimiento depende de la cobertura de los diccionarios Mozc y Sudachi incluidos.
- La licencia Apache 2.0 cubre los pesos (model.safetensors, config.json, vocab.json), pero el lexicon.dict incorpora componentes de Mozc (BSD-3-Clause) y SudachiDict (Apache-2.0), cuyas condiciones deben respetarse por separado.
- El modelo está orientado a Apple Silicon MLX y al motor mitsume-engine; no se documenta compatibilidad con otros runtimes, lo que puede requerir trabajo adicional de integración en producción.
- La cuantización INT8 introduce una pérdida de 0,5 puntos porcentuales en AJIMEE Bench Acc@1 respecto al modelo base FP16 (90,5 % frente a 91,0 %).
- No se han publicado datos sobre sesgos, comportamiento fuera de dominio ni evaluación en entornos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/sizumita/mitsume-v1-small-mlx
- Modelo base: https://huggingface.co/sizumita/mitsume-v1-small
- Repositorio mitsume-engine: https://github.com/sizumita/mitsume-engine
- Mozc: https://github.com/google/mozc
- SudachiDict: https://github.com/WorksApplications/SudachiDict
- Variantes de la familia: https://huggingface.co/sizumita/mitsume-v1-nano-mlx, https://huggingface.co/sizumita/mitsume-v1-xsmall-mlx, https://huggingface.co/sizumita/mitsume-v1-medium-mlx
- Licencia Apache 2.0: https://huggingface.co/sizumita/mitsume-v1-small-mlx/blob/main/LICENSE
