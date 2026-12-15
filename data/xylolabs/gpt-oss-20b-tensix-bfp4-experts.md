# Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts

## Resumen

`Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts` es una cuantizacion especifica para aceleradores Tenstorrent Tensix (Wormhole y Blackhole) del modelo `openai/gpt-oss-20b`, un transformer disperso (MoE) de 21.000 millones de parametros totales y 3.600 millones activos publicado por OpenAI bajo licencia Apache 2.0. El repositorio lo mantiene Xylolabs, un proyecto comunitario independiente sin afiliacion con Tenstorrent Inc., y empaqueta los pesos en tiles nativos TT-NN con formatos de coma flotante por bloques (BFP4 y BFP8) en lugar de safetensors convencionales.

El modelo resuelve el problema de ejecutar un MoE de 21B en hardware NPU de Tenstorrent con un presupuesto de memoria reducido: la variante `bfp4-packed/` ocupa 13,246 GB empaquetados (expertos enrutados en `bfloat4_b`, atencion y LM head en `bfloat8_b`, resto en bf16) con una divergencia media KL de 0,0636 frente a BF16; la variante `bfp8-packed/` ocupa 22,802 GB con KL de 0,0488. Es relevante porque permite desplegar el modelo base de OpenAI en Wormhole y Blackhole sin GPU NVIDIA, a cambio de depender de una pila de software muy concreta (`tensix-runner` y `tensix-bfp-gptq`).

El repositorio tiene 34,2 GB totales, 143 descargas y ningun like en el momento de la consulta, y su model card no declara idiomas soportados ni resultados de benchmarks de calidad de tarea (solo metricas de divergencia KL).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) del modelo base `openai/gpt-oss-20b`, con pesos empaquetados en tiles Tensix TT-NN |
| Parametros totales | 21B (segun la model card del modelo base; el recuento del repo no esta verificado) |
| Parametros activos | 3,6B |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en expertos enrutados, `bfloat8_b` en atencion y LM head, resto bf16) y BFP8 (`bfloat8_b` en atencion, expertos enrutados y LM head, resto bf16); el modelo base usa MXFP4 en los pesos MoE |
| Idiomas soportados | no disponible (la evaluacion KL cubre texto en ingles y coreano) |
| Licencia | Apache 2.0, con la politica de uso del modelo base (`USAGE_POLICY`) |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`), no safetensors estandar; se pueden desempaquetar a BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 21B de parametros totales y 3,6B activos por token, entrenado por OpenAI y post-entrenado con cuantizacion MXFP4 de los pesos MoE para que quepa en menos de 16 GB de memoria. OpenAI indica que el modelo se entreno con el formato de respuesta `harmony` y que debe usarse exclusivamente con ese formato, aplicado automaticamente por la plantilla de chat de Transformers. La model card del modelo base menciona ajuste por parametros (fine-tuning), esfuerzo de razonamiento configurable (bajo, medio, alto) y acceso completo a la cadena de pensamiento.

El trabajo de Xylolabs no reentrena el modelo: aplica cuantizacion de coma flotante por bloques (BFP) orientada a la arquitectura Tensix, con tiles de 32x32 propios de TT-NN, y publica dos configuraciones con distinto compromiso tamano/fidelidad. La divergencia se mide como KL media sobre 8.188 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), en texto plano. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (bajo, medio, alto) y cadena de pensamiento completa accesible, con etiquetas think.
- Capacidades agenticas nativas: function calling, navegacion web, ejecucion de codigo Python y salidas estructuradas (structured outputs).
- Formato de respuesta `harmony` obligatorio; fuera de el el modelo no funciona correctamente.
- Fine-tuning completo por parametros segun la model card del modelo base.
- Capacidades multilingues: no disponibles como dato declarado; la evaluacion KL cubre ingles y coreano.
- Vision y audio: no disponibles en la informacion proporcionada.
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner` (requiere el commit `e4361257` o posterior); en Blackhole (TT-QuietBox 2) no hay resultados destacados publicados todavia.

## Casos de uso

- Inferencia local en NPU Tenstorrent: desplegar un MoE de 21B en Wormhole o Blackhole usando `bfp4-packed/` (13,246 GB) cuando no se dispone de GPU NVIDIA y se quiere evitar la dependencia de CUDA.
- Evaluacion de cuantizacion BFP: usar las dos variantes (BFP4 con KL 0,0636 y BFP8 con KL 0,0488) para medir el impacto de la precision de bloque en tareas propias antes de fijar una configuracion de produccion.
- Agentes con tool calling: aprovechar el soporte nativo de function calling y salidas estructuradas del modelo base para construir flujos multi-paso de automatizacion, siempre que el runner exponga la plantilla `harmony`.
- Generacion de codigo asistida: el modelo base incluye ejecucion de codigo Python y salidas estructuradas, adecuado para asistentes de programacion en entornos con NPU Tenstorrent y presupuesto de memoria ajustado.
- Investigacion sobre formatos de peso alternativos: el repositorio sirve como referencia reproducible para estudiar tiles Tensix, `bfloat4_b`/`bfloat8_b` y el desempaquetado a BF16 con `tensix-bfp-gptq`.
- Prototipado de razonamiento configurable: ajustar el esfuerzo de razonamiento (bajo, medio, alto) para equilibrar latencia y calidad en cargas de trabajo locales de baja concurrencia.
- Fine-tuning sobre el modelo base: la licencia Apache 2.0 permite personalizar `openai/gpt-oss-20b` y volver a cuantizar los pesos resultantes con la misma pila de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas aportadas son de fidelidad de cuantizacion:

| Variante | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 (`bfp4-packed/`) | Expertos enrutados `bfloat4_b`; atencion y LM head `bfloat8_b`; resto bf16 | 13,246 | 0,0636 |
| Xylolabs BFP8 (`bfp8-packed/`) | Atencion, expertos enrutados y LM head `bfloat8_b`; resto bf16 | 22,802 | 0,0488 |

La KL se calcula sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano. No hay resultados destacados en Blackhole (TT-QuietBox 2).

## Requisitos de hardware

- VRAM o memoria equivalente: 13,246 GB para `bfp4-packed/` y 22,802 GB para `bfp8-packed/` en pesos empaquetados; el modelo base en MXFP4 cabe en menos de 16 GB.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (TT-QuietBox 2). No es un formato para GPU NVIDIA, AMD ni Apple Silicon.
- GPU consumer: no aplica; los pesos en tiles Tensix no se cargan con `llama.cpp`, Ollama, vLLM ni TGI.
- Despliegue: `tensix-runner` (commit `e4361257` o posterior) para ejecucion directa; `tensix-bfp-gptq` para desempaquetar a BF16 con `python -m tensix_bfp.packed unpack`.
- La libreria declarada en el repo es `transformers`, pero la carga real de los tiles empaquetados depende de la pila de Xylolabs.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts` | 21B totales / 3,6B activos | no disponible | Apache 2.0 | Hugging Face, requiere `tensix-runner` | Cuantizacion BFP para NPU Tensix; KL 0,0636 |
| `openai/gpt-oss-20b` | 21B totales / 3,6B activos | no disponible | Apache 2.0 | Hugging Face | Modelo base en MXFP4; cabe en menos de 16 GB; ecosistema Transformers |
| `openai/gpt-oss-120b` | 117B totales / 5,1B activos | no disponible | Apache 2.0 | Hugging Face | Version de produccion para una GPU de 80 GB (H100, MI300X) |
| `Xylolabs/gpt-oss-20b-Tensix-BFP8-Experts` (variante BFP8 del mismo repo) | 21B totales / 3,6B activos | no disponible | Apache 2.0 | Hugging Face | 22,802 GB empaquetados, KL 0,0488 |

No se dispone de datos de rendimiento de tarea para comparar calidad entre estas variantes; solo la divergencia KL frente a BF16.

## Limitaciones y advertencias

- Dependencia fuerte de la pila de Xylolabs: sin `tensix-runner` `e4361257` o posterior los pesos no se cargan; no hay soporte en vLLM, llama.cpp, Ollama ni TGI.
- El formato de pesos no es safetensors estandar: son tiles Tensix empaquetados con metadatos propios (`tensix_pack.json`, `quant4.json`).
- El modelo base solo funciona con el formato de respuesta `harmony`; usarlo fuera de ese formato produce resultados incorrectos.
- La cadena de pensamiento completa no esta pensada para mostrarse a usuarios finales.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,0636 frente a BF16, medida solo en ingles y coreano; el impacto en otros idiomas y tareas no esta documentado.
- No hay resultados de benchmarks de tarea ni de rendimiento en Blackhole (TT-QuietBox 2).
- La model card no declara sesgos conocidos ni tasas de alucinacion; el riesgo de alucinacion es el propio de un modelo de lenguaje de 21B.
- Licencia Apache 2.0 con la politica de uso del modelo base (`USAGE_POLICY`), que debe revisarse antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parametros del repositorio no esta verificado; los datos de tamano provienen de la model card del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base (version grande): https://huggingface.co/openai/gpt-oss-120b
- Model card del modelo base (arxiv): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Pagina del proyecto gpt-oss: https://gpt-oss.com
- Cookbook de OpenAI: https://cookbook.openai.com/topic/gpt-oss
- Repositorio de OpenAI gpt-oss: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts/blob/main/BENCHMARKS.md
