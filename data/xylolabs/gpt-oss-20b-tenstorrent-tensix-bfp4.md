# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4` es una cuantizacion de `openai/gpt-oss-20b` realizada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole), usando formatos de bloque flotante (BFP4 y BFP8) almacenados como tiles Tensix y consumidos a traves de TT-NN y `tensix-runner`. El modelo base es un modelo MoE de OpenAI con 21B parametros totales y 3,6B activos, disenado para razonamiento, tareas agenticas y despliegue local con baja latencia.

La relevancia de esta variante es de infraestructura: no cambia el modelo, cambia el formato de pesos para que pueda ejecutarse en NPUs de Tenstorrent en lugar de GPUs NVIDIA o AMD. El repo incluye dos carpetas empaquetadas: `bfp4-packed/` (expertos enrutados en `bfloat4_b`, atencion y LM head en `bfloat8_b`, resto en bf16, 13,246 GB empaquetados, KL media frente a BF16 de 0,0636) y `bfp8-packed/` (22,802 GB, KL media de 0,0488). El repo completo ocupa 34,2 GB y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base `openai/gpt-oss-20b` |
| Parametros totales | 21B (modelo base; recuento no verificado en este repo) |
| Parametros activos | 3,6B (modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en expertos enrutados, `bfloat8_b` en atencion y LM head, resto bf16) y BFP8 (`bfloat8_b` en atencion, expertos enrutados y LM head, resto bf16); tiles Tensix empaquetados |
| Idiomas soportados | no disponible (la evaluacion KL cubre texto en ingles y coreano) |
| Licencia | Apache 2.0, con la politica de uso del modelo base (`USAGE_POLICY`) |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); convertible a BF16 mediante `tensix-bfp-gptq`; safetensors como formato de almacenamiento del repo |

## Arquitectura y entrenamiento

El modelo base `gpt-oss-20b` es un transformer MoE de 21B parametros totales con 3,6B activos, entrenado por OpenAI y publicado bajo Apache 2.0. Segun la model card upstream, fue post-entrenado con cuantizacion MXFP4 de los pesos de los expertos, lo que permite ejecutarlo en menos de 16 GB de memoria. Se entreno con el formato de respuesta harmony de OpenAI y debe usarse con ese formato; de lo contrario no funciona correctamente. La model card upstream menciona ajuste de esfuerzo de razonamiento (low, medium, high) y acceso completo a la cadena de pensamiento (etiquetas think), no destinada a mostrarse al usuario final.

Esta variante de Xylolabs no reentrena el modelo: aplica cuantizacion de bloque flotante (block floating point) especifica para Tensix, con expertos enrutados en `bfloat4_b` y atencion/LM head en `bfloat8_b` en la variante BFP4, o todo en `bfloat8_b` en la variante BFP8. Los pesos se almacenan como tiles Tensix empaquetados y se cargan con `tensix-runner` (requiere el commit `e4361257` o posterior) o se desempaquetan a BF16 con `tensix-bfp-gptq`. La evaluacion de degradacion (KL media frente a BF16) se hizo sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, medium, high).
- Cadena de pensamiento completa accesible (etiquetas think), util para depuracion; no pensada para mostrarse al usuario final.
- Capacidades agenticas nativas: function calling, navegacion web y ejecucion de codigo Python, segun la model card upstream.
- Salidas estructuradas (Structured Outputs) mediante el formato harmony.
- Ajuste fino permitido por licencia y por diseno del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada; la evaluacion KL cubre ingles y coreano.
- Ejecucion en NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante TT-NN y `tensix-runner`.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar `gpt-oss-20b` en Wormhole o Blackhole sin GPU NVIDIA/AMD, usando `tensix-runner` con la carpeta `bfp4-packed/` (13,246 GB) o `bfp8-packed/` (22,802 GB) segun el presupuesto de memoria y la tolerancia a degradacion.
- Razonamiento local con baja latencia: el modelo base tiene 3,6B parametros activos, lo que reduce el coste por token frente a modelos densos de tamano similar; adecuado para entornos con recursos limitados.
- Agentes con tool calling: integracion en flujos que requieren function calling y salidas estructuradas, aprovechando el formato harmony y las capacidades agenticas del modelo base.
- Ejecucion de codigo y analisis automatizado: el modelo base soporta ejecucion de Python y navegacion web, util para pipelines de analisis de datos o automatizacion de tareas.
- Evaluacion de cuantizacion en produccion: comparar BFP4 (KL 0,0636) frente a BFP8 (KL 0,0488) para decidir el equilibrio entre memoria y fidelidad en un despliegue concreto.
- Investigacion en formatos de bloque flotante: usar el repo y las herramientas `tensix-bfp-gptq` y `tensix-runner` para estudiar el impacto de BFP4/BFP8 en modelos MoE.
- Prototipado de inferencia en NPU: validar flujos TT-NN/TT-Forge antes de portar modelos propios a Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion:

| Variante | Formatos | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|---|
| BFP4 (`bfp4-packed/`) | Expertos enrutados `bfloat4_b`; atencion y LM head `bfloat8_b`; resto bf16 | 13,246 | 0,0636 |
| BFP8 (`bfp8-packed/`) | Atencion, expertos enrutados y LM head `bfloat8_b`; resto bf16 | 22,802 | 0,0488 |

La KL se calculo sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No hay resultados destacados en Blackhole (TT-QuietBox 2) segun la model card.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole; no es un formato para GPU convencional.
- Memoria: la variante BFP4 empaquetada ocupa 13,246 GB y la BFP8 22,802 GB; el repo completo ocupa 34,2 GB. El modelo base en MXFP4 cabe en menos de 16 GB segun OpenAI.
- GPU consumer: no aplica; los pesos estan en tiles Tensix empaquetados y requieren `tensix-runner` o desempaquetado a BF16 con `tensix-bfp-gptq` para su uso en otras plataformas.
- Despliegue: `tensix-runner` (commit `e4361257` o posterior) para ejecucion directa; `tensix-bfp-gptq` para desempaquetar a BF16; el modelo base es compatible con Transformers y el formato harmony.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4` | 21B totales / 3,6B activos (base) | no disponible | Apache 2.0 | Hugging Face, 143 descargas | Cuantizado para Tensix, BFP4/BFP8 |
| `openai/gpt-oss-20b` | 21B / 3,6B activos | no disponible | Apache 2.0 | Hugging Face | Modelo base en MXFP4, cabe en <16 GB |
| `openai/gpt-oss-120b` | 117B / 5,1B activos | no disponible | Apache 2.0 | Hugging Face | Version mayor para produccion, cabe en una GPU de 80 GB |

No se dispone de datos de rendimiento de tareas para comparar; la unica comparacion cuantitativa disponible es la KL frente a BF16 entre las variantes BFP4 y BFP8 de este repo.

## Limitaciones y advertencias

- Requiere el formato de respuesta harmony; usarlo de otra forma produce resultados incorrectos segun la model card upstream.
- Los pesos estan empaquetados como tiles Tensix; no se pueden cargar directamente en Transformers sin desempaquetar a BF16 con `tensix-bfp-gptq`.
- Dependencia de una version concreta de `tensix-runner` (commit `e4361257` o posterior).
- La cuantizacion BFP4 introduce degradacion medible (KL media 0,0636 frente a BF16); BFP8 reduce la degradacion (0,0488) a costa de mas memoria.
- No hay resultados destacados en Blackhole (TT-QuietBox 2) segun la model card.
- La evaluacion de fidelidad cubre solo ingles y coreano; el soporte multilingue no esta documentado.
- La cadena de pensamiento (etiquetas think) no debe mostrarse a usuarios finales.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los del modelo base.
- Licencia Apache 2.0 con la politica de uso del modelo base (`USAGE_POLICY`); revisar antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base (120b): https://huggingface.co/openai/gpt-oss-120b
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper del modelo base: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Formato harmony: https://github.com/openai/harmony
- Guias: https://cookbook.openai.com/topic/gpt-oss
- Demo: https://gpt-oss.com
