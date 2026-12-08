# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4

## Resumen

Este repositorio contiene los pesos de `openai/gpt-oss-20b` cuantizados especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). Lo desarrolla Xylolabs, un estudio independiente que publica el pipeline de cuantizacion `tensix-bfp-gptq`. El problema que resuelve es la falta de pesos con formato nativo de bloque flotante (block floating point) para el hardware de Tenstorrent, que no ejecuta de forma eficiente los formatos de cuantizacion convencionales pensados para GPU.

El modelo base es un transformer disperso (MoE) de OpenAI con 20.914.757.184 parametros totales y 3.6B parametros activos por token, entrenado con el formato de respuesta harmony. Esta version ofrece dos carpetas: `bfp4/` (expertos enrutados en bfloat4_b, atencion y LM head en bfloat8_b) y `bfp8/` (atencion, expertos enrutados y LM head en bfloat8_b). La licencia es Apache 2.0, heredada del modelo base.

Es relevante ahora porque permite desplegar un MoE de 21B en aceleradores Tensix con una perdida de calidad medida y publicada (KL medio de 0,0636 para BFP4 y 0,0488 para BFP8 frente a BF16), algo que hasta la fecha requeria portar manualmente los pesos a `ttnn`. El repositorio ocupa 81,4 GB e incluye scripts de empaquetado y verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) del modelo base gpt-oss-20b, con pesos empaquetados para Tensix |
| Parametros totales | 20.914.757.184 |
| Parametros activos | 3.6B (segun model card del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (expertos enrutados bfloat4_b; atencion y LM head bfloat8_b; resto bf16) y BFP8 (atencion, expertos enrutados y LM head bfloat8_b; resto bf16) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con metadatos `quant4.json` / index de shards; formatos nativos `ttnn.bfloat4_b` y `ttnn.bfloat8_b` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con capas de mezcla de expertos (MoE) dispersa: 21B parametros totales con 3.6B activos por token. Esta version no reentrena el modelo, sino que aplica un proceso de cuantizacion post-entrenamiento (GPTQ con esquema de bloque flotante) para mapear los pesos a los formatos `bfloat4_b` y `bfloat8_b` que las NPU Tensix procesan de forma nativa. Los pesos se organizan en shards safetensors con un mapa de pesos (`model.safetensors.index.json`) y un fichero `quant4.json` que indica el formato por capa.

La innovacion tecnica principal es el empaquetado en bloque flotante compartiendo exponente por bloque, lo que reduce el ancho efectivo de los expertos enrutados a 4 bits sin degradar la atencion ni la cabeza de salida (que se mantienen en 8 bits). El autor publica la perdida de calidad como divergencia KL media sobre 8.188 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano). El modelo base fue entrenado por OpenAI con el formato harmony y dispone de articulo en arXiv (2508.10925). No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo original.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base gpt-oss-20b.
- Razonamiento multi-paso y tareas agenticas, segun la model card de OpenAI.
- Soporte del formato harmony para estructura de conversacion y canales de respuesta; el modelo base no funciona correctamente sin el.
- Capacidad de ejecucion en NPU Tensix mediante `ttnn` (Wormhole y Blackhole), con empaquetado y verificacion round-trip incluidas.
- Inferencia estandar via `transformers` con `dtype="bfloat16"` y `device_map="auto"`.
- Idiomas: no se declara un listado oficial; la evaluacion de calidad cubre ingles y coreano.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp4/` o `bfp8/` en una NPU Wormhole o Blackhole para servir generacion de texto sin depender de GPU NVIDIA, usando los scripts `pack_tensix.py` y `verify_grid.py` para validar el empaquetado.
- Servicio de razonamiento de baja latencia en el borde: al tener solo 3.6B parametros activos, el coste por token es bajo y encaja en entornos con presupuesto energetico limitado; la variante BFP4 reduce el peso empaquetado a 13,218 GB.
- Evaluacion de calidad de cuantizacion: usar la metrica KL publicada (0,0636 en BFP4, 0,0488 en BFP8) como referencia para decidir que formato usar segun tolerancia a degradacion.
- Prototipado de agentes con tool calling: el modelo base soporta razonamiento agentico y el formato harmony permite estructurar llamadas a herramientas en pipelines propios.
- Investigacion en hardware alternativo: comparar el rendimiento de un MoE de 21B en Tensix frente a GPU, aprovechando que los pesos ya estan en el formato nativo del acelerador.
- Generacion de codigo y asistencia tecnica en local: el modelo base esta orientado a tareas de desarrollador; la version cuantizada permite ejecutarlo en infraestructura Tensix on-premise.
- Validacion de pipelines de cuantizacion: el repositorio incluye verificacion de identidad bit a bit (`assert torch.equal(...)`) util para auditar el proceso GPTQ con bloque flotante.

## Benchmarks y rendimiento

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|---|
| BFP4 (`bfp4/`) | Expertos enrutados bfloat4_b; atencion y LM head bfloat8_b; resto bf16 | 13,218 | 0,0636 |
| BFP8 (`bfp8/`) | Atencion, expertos enrutados y LM head bfloat8_b; resto bf16 | 22,773 | 0,0488 |

La KL se mide sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta version cuantizada; el autor remite a `BENCHMARKS.md` para la comparacion completa con rivales, no incluida en el material proporcionado.

## Requisitos de hardware

- VRAM equivalente en NPU: la carpeta BFP4 ocupa 13,218 GB empaquetados y la BFP8 22,773 GB; el repo completo son 81,4 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole, via `tt-metal` y `ttnn`.
- Tambien ejecutable en GPU mediante `transformers` en bfloat16 con `device_map="auto"`; el peso en bf16 ronda los 42 GB, por lo que requiere GPU de 48 GB o mas (A100 80GB, H100, MI300X) o descarga por capas.
- Opciones de despliegue: `ttnn` para Tensix, `transformers` para GPU/CPU; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato/hardware |
|---|---|---|---|---|---|
| Xylolabs gpt-oss-20b Tensix BFP4 (este) | 20,9B | 3,6B | no disponible | Apache 2.0 | safetensors BFP4/BFP8, Tensix |
| openai/gpt-oss-20b | 21B | 3,6B | no disponible | Apache 2.0 | safetensors bf16, GPU |
| openai/gpt-oss-120b | 117B | 5,1B | no disponible | Apache 2.0 | safetensors bf16, GPU 80GB |

La diferencia principal frente al modelo base es el formato de pesos y el hardware objetivo; la calidad se degrada de forma medible (KL 0,0636 en BFP4). No se dispone de datos de rendimiento de tareas para comparar directamente con las alternativas.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: KL medio de 0,0636 (BFP4) y 0,0488 (BFP8) frente a BF16; en tareas sensibles puede ser apreciable.
- El modelo base solo funciona correctamente con el formato harmony; usarlo con otra plantilla de chat produce respuestas incorrectas.
- Riesgo de alucinacion inherente al modelo base; no se documenta mitigacion adicional en esta version.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; hereda los del modelo base de OpenAI.
- Idiomas: no hay listado oficial; la evaluacion de calidad solo cubre ingles y coreano, por lo que el comportamiento en castellano no esta verificado.
- Licencia Apache 2.0 con politica de uso (`USAGE_POLICY`) del modelo base; revisar las restricciones de uso antes de produccion.
- Los pesos estan pensados para Tensix; en GPU requieren conversion y no aprovechan el formato de bloque flotante.
- El repositorio es grande (81,4 GB) porque incluye ambas carpetas; descargar solo la necesaria con `--include`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo mayor: https://huggingface.co/openai/gpt-oss-120b
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Formato harmony: https://github.com/openai/harmony
- Articulo (arXiv 2508.10925): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Guias: https://cookbook.openai.com/topic/gpt-oss
- Demo: https://gpt-oss.com
- Politica de uso del modelo base: https://huggingface.co/openai/gpt-oss-20b/blob/6cee5e81ee83917806bbde320786a8fb61efebee/README.md
