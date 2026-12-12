# sizumita/mitsume-v1-nano-mlx

## Resumen

mitsume-v1-nano-mlx es la edición pre-cuantizada para Apple Silicon (MLX) del modelo sizumita/mitsume-v1-nano, un modelo neuronal especializado en conversión kana-kanji para teclados de entrada japoneses (IME). Lo desarrolla sizumita y forma parte de la familia mitsume-v1, que cubre desde variantes de 10 millones de parámetros hasta una variante medium de 252 millones. Este nano-mlx concreto pesa 12,5 MB en INT8 frente a los 18,8 MB del FP16 original, y mantiene el 90,0 % de Acc@1 en AJIMEE Bench sin pérdida de precisión top-1.

El modelo no es un LLM generativo de propósito general: es un sistema de conversión de lectura a kanji compuesto por un pruner de 0,95 M de parámetros y un CharLM de 9,00 M de parámetros, con un total de 9,95 M según la model card (el recuento de safetensors del repo es de 4.840.515 tensores de parámetros, discrepancia que conviene verificar contra el bundle completo). Su relevancia actual está en que demuestra que la conversión kana-kanji de alta precisión puede ejecutarse en CPU y Metal GPU con un consumo de memoria mínimo, algo crítico para IME en tiempo real.

La licencia Apache 2.0 sobre los pesos facilita su integración en productos comerciales, aunque el lexicon.dict incluido arrastra licencias BSD-3-Clause (Mozc) y Apache 2.0 (SudachiDict) que deben respetarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pruner Transformer (2 capas + EdgeStack) + CharLM Forward-Only Decoupled Apex (6 capas, GQA compartida alterna, SwiGLU) |
| Parametros totales | 9,95 M (model card); 4.840.515 en safetensors del repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX Affine INT8 (bits=8, group_size=64) en proyecciones de atención y FFN; FP16 en Pruner, embeddings adaptativos y RMSNorm; INT8 hashed en word embeddings |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 (pesos); lexicon.dict con Mozc BSD-3-Clause y SudachiDict Apache 2.0 |
| Formato de pesos | safetensors (MLX affine-quantized) + config.json, vocab.json, lexicon.dict, english.dat |

## Arquitectura y entrenamiento

El modelo se compone de dos módulos. El Pruner (0,95 M parámetros) es un Transformer de 2 capas con d_model=96, 4 cabezas y self-conditioning en la capa 1, más un EdgeStack de 2 capas con ffn=192, una tabla hashed de superficies en INT8 (16.381 × 12) y embeddings de caracteres factorizados en dos bandas (cabeza 1.024 × 96, cola 6.435 × 16 → 96). El CharLM (9,00 M parámetros) es un Forward-Only Decoupled Apex CharLM de 6 capas con d_model=512, dos bloques de atención GQA compartida alternos con 8 cabezas Q y 2 KV, seis bloques SwiGLU FFN independientes con dimensiones únicas [640, 640, 576, 640, 640, 640] y embeddings tied adaptativos en dos bandas (emb_cutoff=3072, tail_dim=64).

La cuantización MLX Affine INT8 se aplica a las 22 matrices de proyección de atención y FFN (attns.{0,1}.{qkv,proj} y ffns.{0..5}.{fc_gate,fc_up,fc_down}), manteniendo en FP16 el Pruner, los embeddings adaptativos y los pesos RMSNorm. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; el autor publica un dataset específico (sizumita/mitsume-v1-dataset) para el entrenamiento de la familia. La innovación técnica destacable es la carga nativa de pesos MLX affine-quantized safetensors por parte de mitsume-ggml, que permite ejecutar el modelo tanto en CPU como en Metal GPU con resultados idénticos verificados.

## Capacidades

- Conversión kana-kanji (IME): transforma lecturas en hiragana/katakana a la superficie kanji correcta, con 90,0 % de Acc@1 en AJIMEE Bench.
- Corrección de errores de conversión: CER del 1,26 % en la misma prueba de 200 frases con coincidencia exacta.
- Pruning de candidatos: el módulo Pruner filtra candidatos de conversión antes del CharLM, reduciendo el espacio de búsqueda.
- Lexicón integrado: incluye lexicon.dict (Mozc + SudachiDict) y english.dat para entrada romaji de términos ingleses.
- Ejecución en CPU y Metal GPU: verificado con resultados idénticos en ambos backends.
- No soporta tool calling, function calling, agentes, visión, audio ni modo thinking; es un modelo especializado, no un LLM conversacional.
- Capacidades multilingües limitadas al japonés, con apoyo de romaji para inglés mediante english.dat.

## Casos de uso

- IME de escritorio en macOS: integrar el modelo en un teclado japonés nativo aprovechando el backend MLX y el formato affine-quantized safetensors, con 12,5 MB de pesos que caben en memoria sin impacto perceptible.
- IME en dispositivos con recursos limitados: el tamaño INT8 y la ejecución en CPU permiten desplegar conversión kana-kanji en portátiles sin GPU dedicada o en entornos embebidos.
- Autocompletado y predicción de conversión en tiempo real: el CharLM forward-only de 6 capas y la baja latencia en Intel CPU (gráfico de latencia incluido en la model card) lo hacen adecuado para sugerencias mientras el usuario escribe.
- Corrección de texto japonés post-procesado: usar el modelo para revisar y corregir conversiones erróneas en pipelines de transcripción o dictado por voz.
- Investigación en IME neuronal: servir como baseline reproducible de 10 M de parámetros con benchmark AJIMEE y dataset público para comparar técnicas de cuantización o arquitecturas CharLM.
- Aplicaciones de accesibilidad: conversión asistida para usuarios con dificultades motoras que dependen de entrada por romaji o kana, con latencia baja en CPU.
- Pruebas de integración en mitsume-engine: validar pipelines de CI que compilen mitsume-ggml y ejecuten mitsume-ggml-eval contra el bundle MLX antes de desplegar variantes mayores.

## Benchmarks y rendimiento

| Modelo | Parametros | Cuantizacion | Tamano | AJIMEE Acc@1 | CER |
|---|---:|---|---:|---:|---:|
| mitsume-v1-nano-mlx | 9,95 M | INT8 | 12,5 MB | 90,0 % | 1,26 % |
| mitsume-v1-xsmall-mlx | 27,6 M | INT8 | 34,0 MB | 89,0 % | 1,48 % |
| mitsume-v1-small-mlx | 47,7 M | INT8 | 55,4 MB | 90,5 % | 1,16 % |
| mitsume-v1-medium-mlx | 252,5 M | INT4 | 189,6 MB | 95,0 % | 0,52 % |

Datos de AJIMEE Bench (200 frases con coincidencia exacta) según la model card. El resultado de 90,0 % Acc@1 coincide con el del base FP16 mitsume-v1-nano, lo que indica ausencia de pérdida top-1 por la cuantización INT8. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el bundle completo (12,5 MB de pesos más lexicón y buffers); en la práctica, unos pocos cientos de MB contando lexicon.dict mapeado en memoria.
- GPU recomendadas: cualquier Apple Silicon con backend MLX (M1 en adelante); en CPU, procesadores Intel y Apple sin requisitos especiales.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de memoria; también funciona en CPU pura.
- Opciones de despliegue: mitsume-engine (mitsume-ggml con soporte nativo de MLX affine-quantized safetensors); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: la model card incluye un gráfico de latencia en Intel CPU, pero no se proporcionan cifras numéricas en el texto; no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AJIMEE Acc@1 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| mitsume-v1-nano-mlx | 9,95 M | no disponible | 90,0 % | Apache 2.0 | Hugging Face |
| mitsume-v1-xsmall-mlx | 27,6 M | no disponible | 89,0 % | Apache 2.0 | Hugging Face |
| mitsume-v1-small-mlx | 47,7 M | no disponible | 90,5 % | Apache 2.0 | Hugging Face |
| mitsume-v1-medium-mlx | 252,5 M | no disponible | 95,0 % | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia familia mitsume-v1, ya que no se dispone de datos de modelos competidores de conversión kana-kanji en la información proporcionada. Dentro de la familia, el nano-mlx ofrece la mejor relación tamaño/precisión para despliegue en dispositivos, mientras que el medium-mlx justifica su mayor tamaño solo cuando se requiere precisión superior al 95 %.

## Limitaciones y advertencias

- Especialización estricta: no es un modelo generativo de propósito general; no responde preguntas, no genera código ni mantiene conversaciones.
- Idioma único: solo japonés; el soporte de inglés se limita a términos romanizados vía english.dat.
- Sesgos: no se documentan sesgos específicos, pero el lexicón derivado de Mozc y SudachiDict puede heredar sesgos de cobertura léxica de esas fuentes.
- Alucinación: en el contexto de IME, el riesgo se traduce en conversiones incorrectas de lecturas ambiguas; el CER del 1,26 % indica que persisten errores en una fracción de frases.
- Discrepancia de parámetros: la model card declara 9,95 M pero el safetensors del repo suma 4.840.515; conviene validar el bundle completo antes de asumir cifras de memoria.
- Licencia: los pesos son Apache 2.0, pero lexicon.dict incorpora material BSD-3-Clause (Mozc) y Apache 2.0 (SudachiDict) con obligaciones de atribución que deben mantenerse en producción.
- Dependencia de mitsume-engine: el flujo documentado requiere compilar mitsume-ggml desde Rust; no hay integración directa con frameworks Python estándar como transformers.
- Contexto no documentado: se desconoce la longitud máxima de secuencia soportada, lo que impide garantizar el comportamiento en entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sizumita/mitsume-v1-nano-mlx
- Modelo base: https://huggingface.co/sizumita/mitsume-v1-nano
- Variante small-mlx: https://huggingface.co/sizumita/mitsume-v1-small-mlx
- Dataset de la familia: https://huggingface.co/datasets/sizumita/mitsume-v1-dataset
- Motor de inferencia: https://github.com/sizumita/mitsume-engine
- Colección Mitsume v1: https://huggingface.co/collections/sizumita/mitsume-v1-6b1ca3bedfee51678d8102e6
- Anuncio del autor en X: https://x.com/sizumita/status/2131563336299106357
- Mozc: https://github.com/google/mozc
- SudachiDict: https://github.com/WorksApplications/SudachiDict
