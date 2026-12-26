# zouyee/gemma-4-31B-it-DSpine

## Resumen

`zouyee/gemma-4-31B-it-DSpine` es un modelo borrador (draft model) de decodificacion especulativa de tipo bloque paralelo adyacente-causal, destilado a partir de `google/gemma-4-31B-it`. Lo publica el usuario zouyee y esta pensado para el runtime `dmlx`, con soporte nativo Metal (`is_dspine=1`), y mantiene compatibilidad con el contrato de checkpoint DSpine de Tencent (`dspine_mlx` / `sglang_dspine`).

El modelo no es un asistente generalista: se usa como borrador para acelerar la inferencia del modelo objetivo Gemma 4 de 31B mediante decodificacion especulativa. La idea es proponer bloques de tokens en paralelo y validarlos contra el modelo objetivo, reduciendo el coste por token generado en hardware Apple Silicon. El backbone borrador tiene 5 capas causales GQA con dimension oculta 5376 y 2.851.080.192 parametros segun metadatos del Hub.

Su relevancia actual es practica: permite aprovechar Gemma 4 31B en Mac con GPU integrada, un escenario donde la decodificacion autoregresiva es el cuello de botella. El repo ocupa 5.7 GB en formato safetensors/MLX y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal GQA (modelo borrador de decodificacion especulativa por bloque paralelo adyacente-causal) |
| Parametros totales | 2.851.080.192 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors para MLX; no se detallan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

Especificaciones adicionales de la arquitectura del borrador:

| Parametro | Valor |
|---|---|
| Modelo objetivo | `google/gemma-4-31B-it` |
| Capas objetivo (`target_layer_ids`) | `[1, 17, 29, 47, 59]` |
| Capas del borrador | 5 capas causales GQA |
| Dimension oculta (`H`) | 5376 |
| Dimension intermedia (`I`) | 21504 |
| Cabezas de atencion (`nh`) / KV (`nkv`) | 32 / 16 |
| Dimension de cabeza (`hd`) | 256 |
| Puente de codigo (`code_size`, `rank`, `head_topk`, `block_size`) | 1024, 512, 16, 8 |

## Arquitectura y entrenamiento

El borrador emplea un backbone de 5 capas causales GQA con atencion agrupada por consultas (32 cabezas de consulta, 16 de clave-valor, dimension de cabeza 256 y dimension oculta 5376). Sobre ese backbone se anade un puente de codigo (`code_size=1024`, `rank=512`, `head_topk=16`, `block_size=8`) que conecta el modelo objetivo con el borrador para la decodificacion especulativa por bloque paralelo adyacente-causal: el borrador propone bloques de hasta 8 tokens que se validan contra el modelo Gemma 4 31B.

El entrenamiento se realiza por destilacion en dos pasadas: una primera pasada de entropia cruzada causal paralela y una segunda pasada de refinamiento con ultima escritura exacta y teacher forcing (`exact-sender teacher-forced last-write refinement CE`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre etapas de RLHF o DPO. El autor atribuye el pipeline de destilacion y el runtime de inferencia Metal al repositorio `zouyee/dmlx`, y la arquitectura DSpine al articulo arXiv:2609.36173.

## Capacidades

- No genera respuestas de usuario por si mismo: es un borrador para decodificacion especulativa del modelo objetivo `google/gemma-4-31B-it`.
- Propuesta de bloques de tokens en paralelo (`block_size=8`) para acelerar la decodificacion del modelo objetivo.
- Integracion nativa con Metal en Apple Silicon mediante `dmlx` (`is_dspine=1`).
- Compatibilidad de checkpoint con los runtimes de Tencent DSpine (`dspine_mlx` y `sglang_dspine`).
- Hereda conceptualmente las capacidades del modelo objetivo Gemma 4 31B (generacion de texto, codigo, razonamiento, tool calling), pero no se listan capacidades propias verificadas en la informacion disponible.
- Soporte multilingue: no disponible en la informacion del borrador (depende del modelo objetivo).

## Casos de uso

- Aceleracion de Gemma 4 31B en Mac con Apple Silicon: desplegar el borrador junto al modelo objetivo en `dmlx` con Metal para reducir la latencia por token en generacion autoregresiva, aprovechando los bloques paralelos de 8 tokens.
- Servidores de inferencia con SGLang: reutilizar el contrato de checkpoint DSpine (`sglang_dspine`) para integrar el borrador en un servidor de inferencia que sirva `google/gemma-4-31B-it` con decodificacion especulativa.
- Asistentes de codigo locales en portatiles Mac: mantener el modelo objetivo de 31B para tareas de generacion de codigo y usar el borrador para reducir el tiempo de respuesta percibido en entornos sin GPU dedicada.
- Investigacion sobre decodificacion especulativa: servir como implementacion de referencia de un borrador destilado con backbone de 5 capas GQA para experimentar con `target_layer_ids`, `block_size` y el esquema de destilacion en dos pasadas.
- Evaluacion comparativa de runtimes: medir ganancias de throughput entre decodificacion autoregresiva estandar y decodificacion especulativa con bloque paralelo en `dmlx` frente a otros backends compatibles.
- Generacion de texto de largo recorrido en local: tareas como resumen de documentos o traduccion en lotes donde la latencia acumulada domina, aprovechando que el borrador no anade carga de memoria significativa en relacion con el modelo objetivo de 31B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de precisión de aceptación, speedup, MMLU, HumanEval ni GSM8K en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- El borrador esta disenado para Apple Silicon con Metal mediante `dmlx`; no se detalla soporte CUDA en la informacion disponible.
- Repo de 5.7 GB en safetensors; los pesos ponderados ocupan 2.851.080.192 parametros. El consumo de memoria real dependeria del modelo objetivo Gemma 4 31B, que se ejecuta en paralelo durante la decodificacion especulativa.
- VRAM/unified memory estimada para el borrador: no disponible. Para el modelo objetivo de 31B conviene disponer de memoria unificada suficiente para cargar el modelo (los pesos completos en precision alta rondarian decenas de GB; no se confirma en la informacion).
- GPU recomendadas: no disponible. Por diseno, Apple Silicon (familia M) con soporte Metal; no se indican modelos concretos como A100, H100, RTX 4090 u otros.
- Opciones de despliegue: `dmlx` (Metal nativo, `is_dspine=1`), `dspine_mlx` y `sglang_dspine`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. No se publican cifras de speedup ni de tasa de aceptacion.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zouyee/gemma-4-31B-it-DSpine | Borrador especulativo para Gemma 4 31B | 2.851.080.192 | No disponible | Apache 2.0 | Hugging Face, MLX/Metal, SGLang DSpine |
| google/gemma-4-31B-it | Modelo objetivo asistente | No disponible en la ficha | No disponible | No disponible | Hugging Face (modelo base referenciado) |
| Borradores EAGLE/Medusa para Gemma | Borrador especulativo alternativo | No disponible | No disponible | No disponible | No disponible |
| Alternativas DSpine de Tencent | Borradores con contrato `dspine_mlx` | No disponible | No disponible | No disponible | Repositorio y runtimes de Tencent (referidos en la model card) |

No hay datos de rendimiento comparativo publicados en la informacion disponible; la comparativa se limita a rol, licencia y disponibilidad de despliegue.

## Limitaciones y advertencias

- No es un modelo autonomo: solo tiene sentido emparejado con `google/gemma-4-31B-it` y con un runtime que implemente decodificacion especulativa DSpine.
- La informacion sobre contexto, idiomas, cuantizaciones y uso comercial del modelo base no esta disponible; la licencia Apache 2.0 del repo debe verificarse frente a las condiciones del modelo objetivo Gemma.
- Al ser un modelo recien creado (26 de diciembre de 2026), con 0 descargas y 0 likes, no hay evidencia comunitaria de estabilidad, tasa de aceptacion ni calidad en produccion.
- El repo ocupa 5.7 GB; no se describen variantes cuantizadas que reduzcan el pie de memoria.
- Dependencia de hardware: el soporte declarado es Metal/Apple Silicon via `dmlx`; no se garantiza funcionamiento en CUDA u otros backends.
- Riesgo de degradacion de calidad si el modelo objetivo o los `target_layer_ids` configurados difieren de `[1, 17, 29, 47, 59]`.
- Riesgo de alucinacion y sesgos: no evaluables a partir de la informacion disponible del borrador, ya que hereda el comportamiento del modelo objetivo.
- Los metadatos incluyen la etiqueta `qwen3`, que no coincide con el modelo base declarado `google/gemma-4-31B-it`; conviene comprobar la procedencia de esa etiqueta antes de reutilizar el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zouyee/gemma-4-31B-it-DSpine
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Runtime y pipeline de destilacion: https://github.com/zouyee/dmlx
- Articulo DSpine: https://arxiv.org/abs/2609.36173
