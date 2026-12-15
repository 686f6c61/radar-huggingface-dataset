# sizumita/mitsume-v1-medium

## Resumen

`mitsume-v1-medium` es un modelo neuronal de conversion kana-kanji para japones, desarrollado por el usuario sizumita como parte de la familia `mitsume-v1` de modelos de conversion para IME (Input Method Editor) disenados para ejecutarse en local. Con 252,5 millones de parametros totales y un peso en disco de 422,5 MB en FP16, es la variante de mayor precision de la familia y esta pensada para su uso en CPU de escritorio y en Apple Silicon.

El modelo resuelve un problema muy concreto: convertir texto en kana (silabario japones) en la representacion correcta en kanji y kana mixto, una tarea que tradicionalmente se ha abordado con diccionarios y reglas, pero que requiere modelos neuronales para resolver ambiguedades de segmentacion y contexto. La propuesta combina un pruner basado en CRF semi-Markov con dos CharLMs bidireccionales sobre una lattice unificada de diccionarios Mozc y Sudachi.

Su relevancia actual radica en que ofrece una precision del 95,5% en AJIMEE Bench (Acc@1) con una latencia de 33,5 ms en CPU M4 y 41,3 ms en CPU Intel, lo que lo hace viable para su integracion en IME de escritorio sin depender de la nube. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Pruner (Transformer de 3 capas + EdgeStack de 2 capas) con Self-Conditioned Semi-Markov CRF y 3-Tier Bidirectional CharLM Fusion (Forward + Reverse CharLM) |
| Parametros totales | 252,5 M (252.462.013 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 120 caracteres de contexto izquierdo maximo; 32 caracteres de contexto inverso |
| Tipos de cuantizacion | FP16 (pesos), INT8 (hashed word embeddings); existe edicion pre-cuantizada INT4 en `mitsume-v1-medium-mlx` (189,6 MB) |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache 2.0 (pesos y configuracion); el lexico incluido `lexicon.dict` deriva de Mozc (BSD-3-Clause) y SudachiDict (Apache-2.0) |
| Formato de pesos | `safetensors` (model.safetensors, 422,5 MB) |

## Arquitectura y entrenamiento

`mitsume-v1-medium` combina dos componentes principales. El primero es un **Pruner** con Self-Conditioned Semi-Markov CRF que opera sobre una lattice unificada construida a partir de los diccionarios Mozc y Sudachi. El Pruner consta de un Transformer de 3 capas con `d_model=256`, 4 cabezas de atencion y self-conditioning en la capa 2, acompanado de un EdgeStack de 2 capas (`ffn=512`) y embeddings de palabras hasheados en INT8 (`1.000.003 × 64`). Este componente suma 5,9 M de parametros neuronales mas 65,0 M de embeddings hasheados.

El segundo componente es un **CharLM** con dos modelos separados, Forward y Reverse, de 12 capas cada uno, `d_model=768`, 12 cabezas y `ffn=3072`. El CharLM forward procesa hasta 120 caracteres de contexto izquierdo y el reverse hasta 32 caracteres de contexto inverso, sumando 181,6 M de parametros (90,8 M por direccion). La fusion de tres niveles (3-Tier) entre el Pruner y los CharLM es la innovacion tecnica central del modelo.

La model card no proporciona detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se emplearon tecnicas de RLHF o DPO. Esta informacion no esta disponible en la documentacion publicada.

## Capacidades

- Conversion neuronal kana-kanji para japones con alta precision (95,5% Acc@1 en AJIMEE Bench).
- Segmentacion y desambiguacion sobre lattice de diccionarios (Mozc + Sudachi).
- Personalizacion mediante 4 ejes de preferencia de estilo de escritura: numerales, ancho alfanumerico, ancho de simbolos y contadores nativos.
- Historial de entradas recientes de 7 columnas para mejorar la coherencia contextual.
- Soporte de lexico personalizado del usuario.
- Soporte de diccionarios extra `.mdict` con copia cero (zero-copy).
- Reconocimiento de palabras en ingles escritas en romaji mediante el archivo `english.dat`.
- No es un modelo generativo de texto general: no soporta tool calling, agentes, razonamiento multi-paso ni vision.

## Casos de uso

- **IME de escritorio en macOS, Linux y Windows**: el modelo se integra con `mitsume-engine` para ofrecer conversion kana-kanji local con latencias de 33,5 ms (CPU M4) y 41,3 ms (CPU Intel), sin depender de servicios en la nube.
- **Procesamiento de texto japones en pipelines de busqueda**: la conversion precisa de consultas en kana a kanji permite normalizar entradas de usuario antes de indexar o buscar en motores de recuperacion.
- **Transcripcion y subtitulado**: en flujos donde el reconocimiento de voz produce kana o romaji, el modelo puede convertir la salida a texto japones con kanji correctos para subtitulos o documentos.
- **Aplicaciones de escritura asistida**: editores de texto y herramientas de productividad pueden usar el modelo para autocompletar o corregir conversiones en tiempo real aprovechando el historial de entradas recientes.
- **Sistemas de atencion al cliente en japones**: en formularios y chats donde el usuario escribe en kana, el modelo normaliza la entrada para su posterior procesamiento por otros componentes del sistema.
- **Diccionarios y glosarios personalizados**: el soporte de lexico personalizado y diccionarios `.mdict` permite adaptar la conversion a terminologia especifica de dominios como medicina, derecho o tecnologia.
- **Evaluacion y benchmarking de IME**: el modelo sirve como referencia para comparar sistemas de conversion kana-kanji mediante AJIMEE Bench en entornos de investigacion.

## Benchmarks y rendimiento

Resultados en AJIMEE Bench (200 items, `JWTD_v2/v1`, coincidencia exacta a nivel de frase Top-1):

| Modelo | Familia | Parametros totales | AJIMEE Bench (Acc@1) |
|---|---|---:|---:|
| **mitsume-v1-medium** | mitsume-v1 | 252,5 M | **95,5%** |
| mitsume-v1-small | mitsume-v1 | 47,7 M | 91,0% |
| mitsume-v1-nano | mitsume-v1 | 9,95 M | 90,0% |
| mitsume-v1-xsmall | mitsume-v1 | 27,6 M | 90,0% |
| sweet-zenz-v1.2-small | sweet-zenz | 90,5 M | 89,0% |
| zenz-v2.5-medium | zenz | 309,5 M | 88,5% |
| zenz-v3.1-small | zenz | 90,5 M | 87,0% |
| nagamochi-v1 (stage2) | nagamochi | 99,6 M | 86,5% |
| zenz-v3.2-small | zenz | 90,5 M | 85,0% |
| zenz-v2.5-small | zenz | 90,5 M | 84,5% |
| kanakanji-edge-33m | kanakanji-edge | 33,5 M | 80,5% |
| jinen-v2-small | jinen | 109,5 M | 80,5% |
| shuntelligence-M5 | shuntelligence | 15,8 M | 77,5% |
| jinen-v2-xsmall | jinen | 35,7 M | 73,5% |
| sweet-zenz-v1.2-xsmall | sweet-zenz | 22,5 M | 72,5% |
| zenz-v3.2-xsmall | zenz | 22,5 M | 71,5% |
| zenz-v3.1-xsmall | zenz | 22,5 M | 69,5% |

Metricas adicionales del modelo: CER de 0,49%, latencia p50 de 33,5 ms en CPU M4 y 41,3 ms en CPU Intel con F16C. La edicion MLX INT4 alcanza 95,0% en AJIMEE Bench con 189,6 MB.

## Requisitos de hardware

- **VRAM estimada**: el modelo no esta pensado para GPU como requisito principal; en FP16 ocupa 422,5 MB de pesos y en la edicion MLX INT4 ocupa 189,6 MB.
- **GPU recomendadas**: no aplica como requisito; el modelo esta disenado para CPU de escritorio y Apple Silicon. La edicion MLX esta orientada a Apple Silicon.
- **Consumer GPU**: cabe en cualquier GPU consumer moderna por su reducido tamano, aunque el caso de uso principal es CPU.
- **Opciones de despliegue**: `mitsume-engine` (Rust, con binario `mitsume-ggml-eval` y backend `mitsume-ggml`), y la edicion `mitsume-v1-medium-mlx` para Apple Silicon con MLX.
- **Latencia y throughput**: 33,5 ms p50 en CPU M4 y 41,3 ms p50 en CPU Intel con F16C. No se proporcionan datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | AJIMEE Bench (Acc@1) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| **mitsume-v1-medium** | 252,5 M | 95,5% | Apache 2.0 | Hugging Face |
| zenz-v2.5-medium | 309,5 M | 88,5% | No disponible en la informacion | Hugging Face |
| sweet-zenz-v1.2-small | 90,5 M | 89,0% | No disponible en la informacion | Hugging Face |
| nagamochi-v1 (stage2) | 99,6 M | 86,5% | No disponible en la informacion | Hugging Face |
| jinen-v2-small | 109,5 M | 80,5% | No disponible en la informacion | Hugging Face |

`mitsume-v1-medium` supera a todos los modelos comparables en AJIMEE Bench pese a tener menos parametros que `zenz-v2.5-medium` (252,5 M frente a 309,5 M). La licencia Apache 2.0 es una ventaja frente a los modelos comparables, cuyas licencias no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- **Idioma unico**: solo soporta japones; no es un modelo multilingue ni generativo de texto general.
- **Tarea especifica**: esta disenado exclusivamente para conversion kana-kanji; no sirve para generacion de texto, codigo, matematicas ni razonamiento general.
- **Contexto limitado**: 120 caracteres de contexto izquierdo y 32 de contexto inverso, insuficiente para documentos largos.
- **Riesgo de alucinacion**: no aplica en el sentido generativo, pero el modelo puede producir conversiones incorrectas en entradas ambiguas o fuera de dominio.
- **Dependencia del lexico**: el rendimiento depende del lexico Mozc + Sudachi incluido; terminos especializados requieren lexico personalizado o diccionarios `.mdict`.
- **Licencia del lexico**: aunque los pesos son Apache 2.0, `lexicon.dict` incorpora componentes de Mozc (BSD-3-Clause) y SudachiDict (Apache-2.0), por lo que hay que respetar ambas licencias en redistribuciones.
- **Documentacion incompleta**: no se publican datos de entrenamiento, composicion del dataset ni detalles de RLHF/DPO.
- **Ecosistema de despliegue reducido**: requiere `mitsume-engine` o la edicion MLX; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sizumita/mitsume-v1-medium
- Edicion MLX INT4: https://huggingface.co/sizumita/mitsume-v1-medium-mlx
- Familia mitsume-v1 (nano): https://huggingface.co/sizumita/mitsume-v1-nano
- Familia mitsume-v1 (xsmall): https://huggingface.co/sizumita/mitsume-v1-xsmall
- Familia mitsume-v1 (small): https://huggingface.co/sizumita/mitsume-v1-small
- Motor de inferencia: https://github.com/sizumita/mitsume-engine
- Benchmark AJIMEE: https://github.com/azooKey/AJIMEE-Bench
- Diccionario Mozc: https://github.com/google/mozc
- Diccionario Sudachi: https://github.com/WorksApplications/SudachiDict
