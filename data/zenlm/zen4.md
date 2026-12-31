# zenlm/zen4

## Resumen

Zen 4 (80B-A3B) es un modelo de lenguaje de tipo Mixture-of-Experts disperso publicado por zenlm (Hanzo AI, Inc. y Zoo Labs Foundation) como un fine-tune del modelo base Qwen/Qwen3-Next-80B-A3B-Instruct. Con 80.000 millones de parametros totales y solo 3.000 millones activos por token, el modelo sigue la arquitectura `Qwen3NextForCausalLM` de 48 capas y tamano oculto de 2.048, con una ventana de contexto de hasta 262.144 tokens.

La publicacion destaca por su empaquetado especifico para Apple Silicon mediante la libreria MLX: los pesos se distribuyen en 9 shards `.safetensors` con cuantizacion afín de 4 bits por defecto (`group_size=64`) y 8 bits en modulos seleccionados, ocupando 45,23 GB en disco. Esta orientacion a MLX lo hace relevante para desarrolladores que quieren ejecutar un MoE de gran tamano en hardware Apple con memoria unificada, en lugar de depender exclusivamente de GPUs NVIDIA.

El modelo se distribuye bajo licencia Apache 2.0, con atribucion al modelo base de Qwen, y declara soporte para ingles, chino y otros idiomas (multilingue). La ficha refleja unicamente la informacion publicada por el autor; no se han publicado datos de entrenamiento, benchmarks ni detalles del proceso de fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts disperso (`Qwen3NextForCausalLM`), 48 capas, hidden size 2.048 |
| Parametros totales | 80B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantizacion | MLX affine 4-bit por defecto (`group_size=64`) con 8-bit en modulos seleccionados (AFQ mixto) |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (9 shards, 45,23 GB), libreria MLX |

## Arquitectura y entrenamiento

Zen 4 deriva directamente de `Qwen/Qwen3-Next-80B-A3B-Instruct` y conserva su arquitectura: un transformer de tipo Mixture-of-Experts disperso con 48 capas y tamano oculto de 2.048, que activa aproximadamente 3B de los 80B parametros por token. El empaquetado para MLX aplica cuantizacion afín de 4 bits con `group_size=64` y mantiene 8 bits en determinados modulos, lo que reduce la huella a 45,23 GB repartidos en 9 shards `.safetensors`.

La model card no documenta el proceso de entrenamiento del fine-tune: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. Tampoco se describen innovaciones tecnicas propias mas alla del empaquetado MLX y la cuantizacion mixta 4-bit/8-bit. Toda la informacion arquitectonica disponible proviene del modelo base de Qwen.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-Next-80B-A3B-Instruct.
- Capacidad multilingue declarada: ingles, chino y otros idiomas.
- Ventana de contexto de hasta 262.144 tokens, adecuada para tareas de contexto largo.
- Inferencia optimizada para Apple Silicon mediante MLX (`mlx-lm` y `hanzo-engine`).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Ejecucion local en Mac con memoria unificada: el modelo se distribuye en formato MLX 4-bit (45,23 GB), pensado para correr con `mlx_lm.generate` o `hanzo-engine serve` en equipos Apple Silicon con suficiente RAM unificada, sin GPU NVIDIA.
- Analisis de documentos extensos: con hasta 262.144 tokens de contexto, permite procesar libros, informes o bases de codigo completos en una sola pasada sin troceado agresivo.
- Asistentes conversacionales multilingues: soporta ingles y chino de forma nativa, adecuado para productos con usuarios en ambos idiomas.
- Generacion y revision de codigo: al heredar las capacidades del modelo base Qwen3-Next, puede usarse en tareas de autocompletado, explicacion y refactorizacion de codigo.
- Prototipado de investigacion en MoE: su naturaleza dispersa (3B activos de 80B) permite estudiar enrutamiento y eficiencia computacional con menos coste por token que un modelo denso equivalente.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en Apple Silicon, los datos no salen del equipo, util en sectores regulados.
- Servicio de inferencia via `hanzo-engine serve`: expone el modelo como servidor para integrarlo en aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los pesos cuantizados ocupan 45,23 GB; se necesita memoria unificada o VRAM adicional para el contexto KV, que crece con la ventana usada (hasta 262.144 tokens).
- Hardware objetivo: Apple Silicon con MLX (la libreria declarada es `mlx`); no se documenta soporte para GPU NVIDIA en esta publicacion.
- Cabe en consumer GPU: no disponible; el empaquetado esta orientado a Apple Silicon, no a GPUs de consumo con CUDA.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y `hanzo-engine serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Zen 4 (zenlm/zen4) | 80B totales / 3B activos (MoE) | 262.144 tokens | Apache 2.0 | MLX 4-bit, `.safetensors` |
| Qwen/Qwen3-Next-80B-A3B-Instruct | 80B totales / 3B activos (MoE) | 262.144 tokens | Apache 2.0 | safetensors (formato original) |
| Modelos densos de ~70B (referencia generica) | ~70B densos | variable | variable | safetensors, GGUF, etc. |

La comparacion directa mas relevante es con el modelo base Qwen3-Next-80B-A3B-Instruct: Zen 4 comparte arquitectura, tamano y contexto, y anade el empaquetado MLX 4-bit/8-bit. No se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones del fine-tune, por lo que no hay evidencia publicada de mejora o degradacion respecto al modelo base.
- La cuantizacion 4-bit puede introducir perdida de precision frente a los pesos originales en tareas sensibles.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- La informacion de idiomas es declarativa (en, zh, multilingual); no se detalla el nivel de calidad en idiomas distintos del ingles y el chino.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribucion al modelo base Qwen y el aviso NOTICE incluido en el repositorio.
- El despliegue esta orientado a MLX/Apple Silicon; no se documenta compatibilidad con stacks CUDA (vLLM, TGI) en esta publicacion.
- Los recuentos de parametros no estan verificados segun la propia metadata de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Licencia: https://huggingface.co/zenlm/zen4/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen4/raw/main/NOTICE
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zen LM: https://zenlm.io
- Zoo Network: https://zoo.network
