# sizumita/mitsume-v1-medium-mlx

## Resumen

mitsume-v1-medium-mlx es la edición cuantizada en formato MLX de mitsume-v1-medium, un modelo especializado en conversión kana-kanji para sistemas de entrada japoneses (IME). Lo desarrolla el autor sizumita y está pensado para ejecutarse en Apple Silicon mediante el framework MLX, con pesos en safetensors cuantizados a INT4 con cuantización afín (bits=4, group_size=64).

No es un modelo generativo de propósito general: es un sistema híbrido compuesto por un Pruner de 3 capas y dos CharLM (forward y reverse) de 12 capas cada uno, que trabaja junto a un léxico morfológico (Mozc + SudachiDict) para convertir lecturas en kana a texto kanji con alta precisión. El modelo base declara 252,5 millones de parámetros totales, aunque los metadatos del Hub informan de 109.134.781 parámetros en los pesos completos.

Su relevancia radica en que ofrece una precisión del 95,0% de Acc@1 en AJIMEE Bench con un peso de solo 189,6 MB (frente a 422,5 MB en FP16), lo que lo hace viable para despliegue local en portátiles Apple Silicon sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Pruner (Transformer de 3 capas + EdgeStack de 2 capas) + dos CharLM (forward y reverse) de 12 capas, d_model=768, 12 cabezas, ffn=3072 |
| Parámetros totales | 252,5M (según model card); 109.134.781 en metadatos del Hub |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MLX Affine INT4 (bits=4, group_size=64) en capas lineales del CharLM; Pruner en FP16 sin pérdida + embeddings de palabras con hash INT8 |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo combina un componente de selección de candidatos (Pruner) con dos modelos de lenguaje a nivel de carácter (CharLM), uno directo y otro inverso. El Pruner consta de un Transformer de 3 capas con d_model=256, 4 cabezas y autocondicionamiento en la capa 2, más un EdgeStack de 2 capas con ffn=512 y embeddings de palabras con hash INT8 de dimensión 1.000.003 × 64. Los CharLM tienen 12 capas cada uno con d_model=768, 12 cabezas y ffn=3072, y son los únicos componentes cuantizados a INT4.

La cuantización se aplica exclusivamente a las capas lineales del CharLM mediante cuantización afín de MLX (bits=4, group_size=64), mientras que el Pruner se mantiene en FP16 sin pérdida y los embeddings de palabras con hash en INT8. Según la model card, esta configuración retiene el 95,0% de Acc@1 en AJIMEE Bench respecto al modelo base FP16 (95,5%). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Conversión kana-kanji para sistemas de entrada japoneses (IME), con precisión del 95,0% de Acc@1 y 0,52% de CER en AJIMEE Bench.
- Selección de candidatos mediante el Pruner con embeddings de palabras con hash y EdgeStack.
- Modelado bidireccional del texto japonés a nivel de carácter mediante los CharLM forward y reverse.
- Integración con léxico morfológico Mozc + SudachiDict en formato de lattice binario mapeado en memoria (lexicon.dict).
- Soporte de léxico de inglés escrito en romaji (english.dat).
- Compatibilidad con backends MLX de Apple Silicon y con mitsume-engine (mitsume-ggml carga de forma nativa pesos safetensors cuantizados con MLX affine).
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Conversión kana-kanji en escritorio Apple Silicon: el modelo puede integrarse en un IME local que convierta lecturas en kana a kanji en tiempo real, aprovechando su tamaño de 189,6 MB y la compatibilidad nativa con MLX para ejecutarse sin GPU dedicada.
- Teclado japonés en aplicaciones web o Electron: al ser un bundle compacto con léxico mapeado en memoria, puede embeberse en el proceso de la aplicación para ofrecer conversión sin latencia de red.
- Corrección de errores de conversión en pipelines de texto japonés: los CharLM forward y reverse permiten puntuar candidatos y detectar conversiones incorrectas en textos ya producidos, con un CER de 0,52%.
- Sistemas de búsqueda y normalización de texto japonés: el Pruner y el léxico morfológico permiten normalizar lecturas y generar formas kanji canónicas para indexación.
- Evaluación y benchmarking local de IME: el bundle incluye el script mitsume-ggml-eval y el formato de AJIMEE Bench, lo que permite reproducir métricas en CPU o Apple Silicon sin infraestructura externa.
- Prototipado de IME en entornos de investigación: al ser Apache 2.0 y con pesos abiertos, se puede modificar el léxico (lexicon.dict) o el vocabulario (vocab.json) para dominios específicos como nombres propios o terminología técnica.
- Despliegue en dispositivos con recursos limitados: con 189,6 MB en INT4 frente a 422,5 MB en FP16, es adecuado para portátiles y equipos con poca memoria unificada.

## Benchmarks y rendimiento

| Modelo | Parámetros | Cuantización | Tamaño safetensors | AJIMEE Bench Acc@1 | CER |
|---|---:|---|---:|---:|---:|
| mitsume-v1-nano-mlx | 9,95M | INT8 | 12,5 MB | 90,0% | 1,26% |
| mitsume-v1-xsmall-mlx | 27,6M | INT8 | 34,0 MB | 89,0% | 1,48% |
| mitsume-v1-small-mlx | 47,7M | INT8 | 55,4 MB | 90,5% | 1,16% |
| mitsume-v1-medium-mlx | 252,5M | INT4 | 189,6 MB | 95,0% | 0,52% |
| mitsume-v1-medium (FP16) | 252,5M | FP16 | 422,5 MB | 95,5% | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 189,6 MB de pesos en INT4; el bundle completo ocupa 0,7 GB en disco, incluyendo léxico y vocabulario.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; también ejecutable en CPU con mitsume-ggml.
- Cabe en GPU de consumo: sí, en cualquier Apple Silicon y en CPU convencional; no requiere GPU dedicada NVIDIA.
- Opciones de despliegue: MLX (backend nativo Apple Silicon), mitsume-engine (mitsume-ggml, compilado con Cargo/Rust), y carga nativa de safetensors cuantizados con MLX affine.
- Latencia y throughput: la model card incluye gráficas de latencia en CPU Intel (assets/ajimee_bench_latency_intel.png), pero no se proporcionan cifras numéricas en el texto disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AJIMEE Bench Acc@1 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| mitsume-v1-medium-mlx | 252,5M | No disponible | 95,0% | Apache 2.0 | Hugging Face (MLX) |
| mitsume-v1-small-mlx | 47,7M | No disponible | 90,5% | Apache 2.0 | Hugging Face (MLX) |
| mitsume-v1-xsmall-mlx | 27,6M | No disponible | 89,0% | Apache 2.0 | Hugging Face (MLX) |
| mitsume-v1-nano-mlx | 9,95M | No disponible | 90,0% | Apache 2.0 | Hugging Face (MLX) |

No se dispone de información sobre modelos comparables de otros autores en la misma categoría (conversión kana-kanji para IME) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en conversión kana-kanji para japonés; no es un modelo de propósito general y no debe usarse para generación de texto, razonamiento o tareas fuera de su dominio.
- La longitud de contexto no está documentada, lo que limita su uso en entradas muy largas sin validación previa.
- El léxico incluido (lexicon.dict) está construido a partir de Mozc (BSD-3-Clause) y SudachiDict (Apache 2.0); su uso comercial debe respetar ambas licencias además de la Apache 2.0 de los pesos.
- Los CharLM están cuantizados a INT4, lo que introduce una pérdida de 0,5 puntos porcentuales de Acc@1 respecto al modelo FP16 (95,0% frente a 95,5%).
- No se documentan sesgos conocidos ni tasas de alucinación, aunque al tratarse de un sistema de conversión con léxico cerrado el riesgo de alucinación es estructuralmente bajo.
- La ejecución está orientada a Apple Silicon (MLX) o a CPU mediante mitsume-ggml; no se documenta soporte para GPU NVIDIA ni para frameworks como vLLM, TGI o llama.cpp.
- El número de parámetros difiere entre la model card (252,5M) y los metadatos del Hub (109.134.781), lo que conviene verificar antes de planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sizumita/mitsume-v1-medium-mlx
- Modelo base: https://huggingface.co/sizumita/mitsume-v1-medium
- Repositorio mitsume-engine: https://github.com/sizumita/mitsume-engine
- Modelos de la familia: https://huggingface.co/sizumita/mitsume-v1-nano-mlx, https://huggingface.co/sizumita/mitsume-v1-xsmall-mlx, https://huggingface.co/sizumita/mitsume-v1-small-mlx
- Mozc: https://github.com/google/mozc
- SudachiDict: https://github.com/WorksApplications/SudachiDict
