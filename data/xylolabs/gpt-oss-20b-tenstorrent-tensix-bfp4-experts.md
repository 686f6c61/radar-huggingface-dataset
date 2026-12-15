# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts

## Resumen

`Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts` es una cuantizacion de `openai/gpt-oss-20b` realizada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: es el mismo modelo base de OpenAI, con sus pesos reempaquetados en formatos de bloque de coma flotante (BFP) y almacenados como tiles de Tensix para ejecutarse sobre la pila de software TT-NN/tt-metal.

El modelo base `gpt-oss-20b` es un transformer disperso (MoE) de 21.000 millones de parametros totales y 3.600 millones activos, entrenado con el formato de respuesta harmony de OpenAI. Esta variante concreta cuantiza los expertos enrutados a `bfloat4_b`, la atencion y la cabeza LM a `bfloat8_b`, y deja el resto en `bf16`, reduciendo el peso empaquetado a 13,246 GB (frente a 22,802 GB de la variante BFP8 del mismo repositorio).

Su relevancia es de nicho pero clara: permite ejecutar un modelo MoE de 21B en hardware de Tenstorrent sin GPU NVIDIA, con una divergencia media de KL de 0,0636 frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `openai/gpt-oss-20b`), pesos reempaquetados como tiles Tensix |
| Parametros totales | 21B (segun model card del modelo base) |
| Parametros activos | 3,6B (segun model card del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en expertos enrutados, `bfloat8_b` en atencion y LM head, resto `bf16`); BFP8 (`bfloat8_b` en atencion, expertos y LM head, resto `bf16`) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 (con `USAGE_POLICY` del modelo base) |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`), no safetensors estandar pese al tag; despaquetables a BF16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del `gpt-oss-20b` de OpenAI: un transformer con mezcla de expertos (MoE) de 21B parametros totales y 3,6B activos por token, entrenado con el formato harmony y con cuantizacion MXFP4 aplicada a los pesos MoE durante el post-entrenamiento. OpenAI indica que el modelo base se distribuye con licencia Apache 2.0, razonamiento configurable (bajo, medio, alto), cadena de pensamiento completa accesible y capacidad de ajuste fino.

Lo que anade Xylolabs no es entrenamiento nuevo, sino una transformacion de pesos: cuantizacion de bloque de coma flotante (block floating point) orientada a la unidad Tensix, con empaquetado en tiles nativos de TT-NN. La variante BFP4 reduce los expertos enrutados a 4 bits con escala compartida por bloque, mientras que atencion y LM head quedan a 8 bits. La perdida de calidad se mide con KL frente a BF16 sobre WikiText-2 y Wikipedia en coreano (8.188 posiciones): 0,0636 para BFP4 y 0,0488 para BFP8.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (bajo, medio, alto), heredado del modelo base.
- Cadena de pensamiento completa accesible (etiquetas think), pensada para depuracion y no para mostrarse al usuario final.
- Soporte nativo de function calling, navegacion web, ejecucion de codigo Python y salidas estructuradas, segun la model card de OpenAI.
- Capacidades agenticas y razonamiento multi-paso.
- Capacidades multilingues: no detalladas; la evaluacion de cuantizacion cubre ingles y coreano.
- Ejecucion especifica sobre NPU Tenstorrent (Wormhole y Blackhole) mediante `tensix-runner` (commit `e4361257` o superior).
- Despaquetado a BF16 para inspeccion o ejecucion alternativa mediante `tensix-bfp-gptq`.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local en aceleradores Tenstorrent: despliegue de un MoE de 21B en Wormhole o Blackhole sin GPU NVIDIA, usando la variante BFP4 de 13,2 GB para maximizar la memoria libre en placa.
- Prototipado de pipelines agenticos en hardware alternativo: aprovechar el soporte nativo de function calling y ejecucion de Python del modelo base para validar agentes sobre TT-NN.
- Evaluacion de cuantizacion BFP: usar las dos variantes (BFP4 y BFP8) del repositorio para medir el compromiso entre tamano (13,2 GB frente a 22,8 GB) y divergencia KL (0,0636 frente a 0,0488) en tareas propias.
- Investigacion en formatos de bloque de coma flotante: despaquetar los tiles a BF16 con `tensix-bfp-gptq` para analizar el efecto de `bfloat4_b` y `bfloat8_b` en capas concretas.
- Generacion de texto con razonamiento controlado: ajustar el esfuerzo de razonamiento del modelo base para equilibrar latencia y calidad en tareas de analisis o resumen.
- Integracion en entornos de desarrollo con salidas estructuradas: emplear el formato harmony para obtener JSON validado en extraccion de datos o clasificacion.
- Benchmarking de hardware Tenstorrent: el repositorio incluye `BENCHMARKS.md` con resultados por formato y dispositivo, util para comparar Wormhole frente a Blackhole (TT-QuietBox 2) en cargas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos son de fidelidad de cuantizacion:

| Variante | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| BFP4 (`bfp4-packed/`) | 13,246 | 0,0636 |
| BFP8 (`bfp8-packed/`) | 22,802 | 0,0488 |

La KL se calcula sobre 8.188 posiciones de WikiText-2 (test) y Wikipedia en coreano. La model card indica que no hay resultados principales publicados para Blackhole (TT-QuietBox 2) en ningun directorio del repositorio.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole; no esta pensado para GPU NVIDIA ni CPU.
- Memoria: el peso empaquetado BFP4 ocupa 13,246 GB y el BFP8 22,802 GB; el repositorio completo mide 34,2 GB.
- No cabe en GPU de consumo en su formato nativo (tiles Tensix); para ejecutarlo en GPU habria que despaquetar a BF16, lo que aumenta el tamano muy por encima de los 13 GB.
- Software: `tensix-runner` commit `e4361257` o superior para ejecucion; `tensix-bfp-gptq` para despaquetado a BF16.
- Despliegue: no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; la ruta oficial es `tensix-runner`.
- Latencia y throughput: no disponibles en la informacion proporcionada; se remite a `BENCHMARKS.md` del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts` | 21B totales / 3,6B activos | no disponible | Tiles Tensix BFP4 | Apache 2.0 | Hugging Face, 143 descargas |
| `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix` (BFP8) | 21B / 3,6B | no disponible | Tiles Tensix BFP8 | Apache 2.0 | Mismo autor, 22,8 GB |
| `openai/gpt-oss-20b` | 21B / 3,6B | no disponible | Safetensors MXFP4 | Apache 2.0 | Hugging Face, modelo base |
| `openai/gpt-oss-120b` | 117B / 5,1B | no disponible | Safetensors MXFP4 | Apache 2.0 | Hugging Face, modelo mayor |

La comparativa relevante es frente al modelo base y a la variante BFP8 del mismo autor: la BFP4 sacrifica algo de fidelidad (KL 0,0636 frente a 0,0488) a cambio de reducir el peso de 22,8 GB a 13,2 GB.

## Limitaciones y advertencias

- Solo ejecutable en hardware Tenstorrent Tensix con `tensix-runner` reciente; no es un checkpoint estandar de transformers pese al tag de libreria.
- La cuantizacion BFP4 introduce divergencia respecto a BF16 (KL 0,0636 sobre el conjunto evaluado); no hay evaluaciones de tareas que cuantifiquen el impacto en calidad final.
- La model card advierte de que el modelo base debe usarse con el formato harmony; fuera de el no funciona correctamente.
- La cadena de pensamiento completa no debe mostrarse a usuarios finales.
- No hay resultados publicados para Blackhole (TT-QuietBox 2) en este repositorio.
- La evaluacion de fidelidad solo cubre ingles y coreano; el comportamiento en otros idiomas no esta verificado.
- Licencia Apache 2.0 con la politica de uso (`USAGE_POLICY`) del modelo base; revisar restricciones de uso antes de produccion.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones adicionales en esta variante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo mayor de la familia: https://huggingface.co/openai/gpt-oss-120b
- Runner de ejecucion: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/despaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper del modelo base: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Guias: https://cookbook.openai.com/topic/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Sitio del modelo: https://gpt-oss.com
