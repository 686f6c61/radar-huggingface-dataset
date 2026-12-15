# sizumita/mitsume-v1-xsmall-mlx

## Resumen

`mitsume-v1-xsmall-mlx` es la edicion pre-cuantizada en MLX Affine INT8 de `sizumita/mitsume-v1-xsmall`, un modelo especializado en conversion kana-kanji para motores de entrada japoneses (IME). Lo desarrolla el autor independiente sizumita y no es un modelo de lenguaje generativo al uso, sino un sistema compuesto por un Pruner (transformer de 2 capas con un EdgeStack y embeddings de palabras con hash) y un CharLM bidireccional compartido de 6 capas, disenado para desambiguar y convertir lecturas en kana a texto kanji dentro de un IME.

El modelo base declara 27,6 M de parametros totales en FP16 (50,9 MB), y esta version cuantizada a INT8 con `bits=8, group_size=64` reduce el fichero `model.safetensors` a 34,0 MB, reteniendo un 89,0% de precision Acc@1 en AJIMEE Bench. La cuantizacion se aplica a las capas lineales del CharLM, mientras que el Pruner se mantiene en FP16 sin perdida y los embeddings de palabras con hash se almacenan en INT8.

Su relevancia radica en que permite ejecutar conversion kana-kanji de alta precision en Apple Silicon via MLX, con un bundle de 0,5 GB que incluye lexico Mozc/Sudachi mapeado en memoria y un lexico de ingles romanizado. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pruner (transformer de 2 capas, d_model=160, 4 cabezas, self-conditioned en capa 1) + EdgeStack de 2 capas (ffn=320) + CharLM bidireccional compartido de 6 capas (d_model=512, 8 cabezas, ffn=2048) |
| Parametros totales | 27,6 M (modelo base xsmall); el Hub reporta 14.008.905 parametros en los pesos del repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX Affine INT8 (`bits=8, group_size=64`) en capas lineales del CharLM; Pruner en FP16 sin perdida; embeddings de palabras con hash en INT8 (`131.071 x 16`) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 (pesos, config y vocab); `lexicon.dict` derivado de Mozc (BSD-3-Clause) y SudachiDict (Apache 2.0) |
| Formato de pesos | `safetensors` (MLX), bundle con `config.json`, `vocab.json`, `lexicon.dict` y `english.dat` |

## Arquitectura y entrenamiento

El modelo combina dos componentes. El Pruner es un transformer de 2 capas con `d_model=160` y 4 cabezas de atencion, con self-conditioning en la capa 1, acompanado de un EdgeStack de 2 capas con `ffn=320` y embeddings de palabras con hash de dimension `131.071 x 16` cuantizados a INT8. El CharLM es un modelo bidireccional compartido de 6 capas con `d_model=512`, 8 cabezas y `ffn=2048`, cuyas capas lineales se cuantizan a MLX Affine INT8 con `group_size=64`.

El bundle incluye ademas `lexicon.dict`, un binario de lattice de diccionario Mozc + Sudachi mapeado en memoria, y `english.dat`, un lexico de ingles escrito en romaji. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es la cuantizacion selectiva: el Pruner permanece en FP16 para no degradar la precision mientras el CharLM se cuantiza a INT8, logrando una reduccion del 33% en tamano con una perdida de 1,0 punto porcentual en Acc@1 (90,0% en FP16 frente a 89,0% en INT8).

## Capacidades

- Conversion kana-kanji para IME japones con desambiguacion contextual.
- Evaluacion de precision mediante AJIMEE Bench (coincidencia exacta de frase sobre 200 items).
- Carga nativa de pesos MLX affine-cuantizados en `safetensors` mediante `mitsume-ggml`.
- Ejecucion en Apple Silicon via MLX y en CPU mediante el binario `mitsume-ggml-eval` de `mitsume-engine`.
- Soporte de lexico Mozc + Sudachi para lattice de conversion y lexico de ingles romanizado.
- No dispone de generacion de texto libre, tool calling, razonamiento multi-paso, agentes, vision ni audio.

## Casos de uso

- Motor de entrada japones en macOS: integrar el modelo en un IME nativo de Apple Silicon usando MLX para convertir lecturas kana a kanji con 89,0% de Acc@1 y 1,48% de CER, aprovechando el bundle de 34 MB que cabe en memoria sin penalizacion.
- IME en escritorio Linux o Windows con CPU: usar `mitsume-ggml-eval` con `--device cpu` para ejecutar la conversion con el mismo bundle MLX, ya que `mitsume-ggml` carga de forma nativa pesos affine-cuantizados.
- Aplicaciones web de transcripcion o edicion japonesa: desplegar el modelo como servicio de conversion de kana a kanji con latencia baja gracias al tamano reducido (27,6 M de parametros, 34 MB en disco).
- Procesamiento por lotes de texto japones: normalizar y convertir grandes volumenes de lecturas kana a kanji en pipelines offline usando el binario de evaluacion como referencia de precision.
- Investigacion en IME y NLP japones: utilizar el modelo como baseline reproducible en AJIMEE Bench para comparar tecnicas de cuantizacion o arquitecturas de Pruner y CharLM.
- Integracion en editores y herramientas de productividad: incorporar la conversion kana-kanji en editores de codigo o documentos con soporte japones, donde el bajo consumo de memoria permite ejecucion local sin GPU.
- Soporte de entrada mixta japones-ingles: aprovechar `english.dat` para convertir palabras inglesas escritas en romaji dentro de la misma sesion de IME.

## Benchmarks y rendimiento

| Modelo | Parametros | Cuantizacion | Tamano `model.safetensors` | AJIMEE Bench Acc@1 | CER |
|---|---:|---|---:|---:|---:|
| mitsume-v1-nano-mlx | 9,95 M | INT8 | 12,5 MB | 90,0% | 1,26% |
| **mitsume-v1-xsmall-mlx** | **27,6 M** | **INT8** | **34,0 MB** | **89,0%** | **1,48%** |
| mitsume-v1-small-mlx | 47,7 M | INT8 | 55,4 MB | 90,5% | 1,16% |
| mitsume-v1-medium-mlx | 252,5 M | INT4 | 189,6 MB | 95,0% | 0,52% |

El modelo base FP16 `mitsume-v1-xsmall` alcanza 90,0% de Acc@1, por lo que la cuantizacion INT8 supone una perdida de 1,0 punto porcentual. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; el bundle ocupa 0,5 GB en disco y el fichero de pesos 34,0 MB, por lo que la huella en memoria es del orden de decenas de MB mas el lexico mapeado.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; ejecucion en CPU x86 mediante `mitsume-ggml`.
- Cabe en cualquier GPU consumer y en CPU sin GPU dedicada.
- Opciones de despliegue: `mitsume-engine` (`mitsume-ggml` y binario `mitsume-ggml-eval`), backends MLX en Apple Silicon.
- Latencia y throughput: la model card incluye graficas de latencia en CPU Intel (`assets/ajimee_bench_latency_intel.png`), pero no se proporcionan cifras numericas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AJIMEE Bench Acc@1 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| mitsume-v1-nano-mlx | 9,95 M | No disponible | 90,0% | Apache 2.0 | Hugging Face |
| **mitsume-v1-xsmall-mlx** | **27,6 M** | **No disponible** | **89,0%** | **Apache 2.0** | **Hugging Face** |
| mitsume-v1-small-mlx | 47,7 M | No disponible | 90,5% | Apache 2.0 | Hugging Face |
| mitsume-v1-medium-mlx | 252,5 M | No disponible | 95,0% | Apache 2.0 | Hugging Face |

No se dispone de modelos comparables de otros autores en la informacion proporcionada. La comparativa se limita a la propia familia `mitsume-v1`; llama la atencion que `nano-mlx` supere ligeramente a `xsmall-mlx` en Acc@1 (90,0% frente a 89,0%) con menos de la mitad de parametros, lo que sugiere que el salto de calidad en esta familia se produce en `small` y especialmente en `medium`.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en conversion kana-kanji: no es un LLM generativo y no sirve para tareas de texto general.
- Solo soporta japones como idioma principal; el lexico de ingles romanizado es auxiliar y limitado.
- No se ha publicado informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones fuera de AJIMEE Bench.
- Riesgo de alucinacion en el sentido de conversiones incorrectas de kana a kanji en contextos ambiguos o fuera de dominio; el CER de 1,48% indica errores de caracter residuales.
- La licencia Apache 2.0 cubre los pesos, pero `lexicon.dict` esta sujeto a las licencias de Mozc (BSD-3-Clause) y SudachiDict (Apache 2.0); conviene revisar los terminos de atribucion al redistribuir el bundle.
- La cuantizacion INT8 introduce una perdida de 1,0 punto porcentual en Acc@1 respecto al FP16; para maximizar precision en produccion conviene evaluar `small-mlx` o `medium-mlx`.
- El modelo esta pensado para ejecutarse con `mitsume-engine` o MLX; no se garantiza compatibilidad con otros runtimes.
- El repositorio tiene 76 descargas y 0 likes, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sizumita/mitsume-v1-xsmall-mlx
- Modelo base FP16: https://huggingface.co/sizumita/mitsume-v1-xsmall
- Familia MLX: https://huggingface.co/sizumita/mitsume-v1-nano-mlx, https://huggingface.co/sizumita/mitsume-v1-small-mlx, https://huggingface.co/sizumita/mitsume-v1-medium-mlx
- Repositorio del motor: https://github.com/sizumita/mitsume-engine
- Mozc: https://github.com/google/mozc
- SudachiDict: https://github.com/WorksApplications/SudachiDict
