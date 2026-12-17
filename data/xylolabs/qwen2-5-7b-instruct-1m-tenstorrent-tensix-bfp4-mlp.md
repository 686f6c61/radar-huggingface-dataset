# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct-1M (7.000 millones de parametros, ventana de contexto de 1 millon de tokens) realizada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (NPUs Blackhole y Wormhole). El modelo emplea block floating point (BFP) en lugar de cuantizacion entera: el MLP se almacena en bfloat4_b, la atencion en bfloat8_b y el resto en bf16, con los pesos empaquetados en tiles Tensix propietarios de TT-NN.

La relevancia de esta ficha radica en que no es un checkpoint estandar de transformers: los pesos solo son consumibles mediante el runtime `tensix-runner` (commit `e4361257` o posterior) o descomprimibles a BF16 con `tensix-bfp-gptq`. El repo ocupa 13,2 GB e incluye dos variantes empaquetadas: BFP4 (6,269 GB, KL media de 0,03451 frente a BF16) y BFP8 (9,121 GB, KL media de 0,00154). La licencia es Apache 2.0, heredada del modelo base, y el proyecto es una iniciativa comunitaria independiente sin afiliacion con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado en block floating point para Tensix |
| Parametros totales | 7B (heredados del modelo base Qwen2.5-7B-Instruct-1M; recuento no verificado en este repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 tokens (segun el modelo base) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | Ingles (tag `language: en`); la evaluacion KL incluye texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); safetensors en el repo; descomprimible a BF16 |

Datos adicionales del repo: tamano de 13,2 GB, 112 descargas, 0 likes, libreria declarada `transformers`, creado el 2026-11-12 y actualizado el 2026-12-16.

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-7B-Instruct-1M, un transformer denso decoder-only de la familia Qwen2.5 con atencion de contexto extendido hasta 1M de tokens. Sobre ese checkpoint, Xylolabs aplica una cuantizacion de punto flotante por bloques (BFP) orientada al formato nativo de los tensores Tensix: cada bloque comparte un exponente y almacena mantisas de 4 u 8 bits (`bfloat4_b`, `bfloat8_b`). La variante BFP4 reduce el MLP a 4 bits y la atencion a 8 bits; la variante BFP8 mantiene atencion y MLP en 8 bits, con el resto de capas en bf16.

No se dispone de informacion sobre el proceso de cuantizacion (calibracion, dataset, algoritmo GPTQ concreto) mas alla de lo que sugiere el repositorio `tensix-bfp-gptq` y de las metricas de divergencia KL publicadas: 0,03451 para BFP4 y 0,00154 para BFP8, medidas sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). Tampoco se documenta en la model card si hubo ajuste fino posterior a la cuantizacion ni detalles de RLHF/DPO, que en cualquier caso corresponderian al modelo base y no a esta version.

## Capacidades

- Generacion de texto en ingles con ventana de contexto de hasta 1M de tokens (heredada del modelo base).
- Razonamiento, codigo y matematicas: capacidades del Qwen2.5-7B-Instruct-1M subyacente, sujetas a la degradacion introducida por la cuantizacion BFP (KL media de 0,03451 en BFP4).
- Instrucciones en formato chat: el checkpoint deriva de una variante Instruct, por lo que conserva el formato de conversacion del modelo base.
- Ejecucion sobre hardware Tenstorrent Tensix (Blackhole y Wormhole) mediante `tensix-runner`.
- Desempaquetado a BF16 para inspeccion o reutilizacion con `tensix-bfp-gptq`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia en NPUs Tenstorrent: despliegue de un modelo de 7B con contexto de 1M tokens sobre aceleradores Blackhole o Wormhole usando `tensix-runner`, aprovechando el formato nativo de tiles Tensix para evitar conversiones en tiempo de ejecucion.
- Procesamiento de documentos largos en ingles: analisis de contratos, informes o codebases completos en una sola pasada gracias a la ventana de 1M tokens del modelo base, con la advertencia de que la cuantizacion BFP4 introduce una divergencia KL media de 0,03451.
- Evaluacion de cuantizacion en hardware alternativo: uso del checkpoint como referencia para medir el impacto de BFP4 frente a BFP8 (KL 0,03451 vs 0,00154) en tareas reales sobre silicio Tenstorrent.
- Prototipado de pipelines de inferencia con `tensix-runner`: validacion de integraciones TT-NN y TT-Forge en entornos de investigacion antes de pasar a produccion.
- Desempaquetado y reutilizacion: extraccion a BF16 con `tensix-bfp-gptq` para comparar pesos cuantizados frente al original o para reentrenar capas concretas.
- Investigacion sobre formatos block floating point: analisis de la degradacion por capa (MLP en 4 bits, atencion en 8 bits) en modelos de 7B con contexto extendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es la divergencia KL frente a BF16:

| Variante | Tamano empaquetado (GB) | KL media vs BF16 | Posiciones evaluadas |
|---|---|---|---|
| BFP4 (MLP bfloat4_b, atencion bfloat8_b) | 6,269 | 0,03451 | 16.184 (WikiText-2 test + Wikipedia coreano) |
| BFP8 (atencion y MLP bfloat8_b) | 9,121 | 0,00154 | 16.184 (WikiText-2 test + Wikipedia coreano) |

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole y Wormhole). No esta pensado para GPU convencionales en su formato empaquetado.
- VRAM estimada en GPU: no disponible en la informacion proporcionada. Como referencia, el repo pesa 13,2 GB y la variante BFP4 empaquetada ocupa 6,269 GB; el modelo base Qwen2.5-7B-Instruct-1M en BF16 requeriria del orden de 14-16 GB de memoria, pero no se confirma en la model card.
- GPU recomendadas: no disponible. El checkpoint no es directamente ejecutable con vLLM, llama.cpp, Ollama ni TGI en su formato Tensix.
- Opciones de despliegue: `tensix-runner` (commit `e4361257` o posterior) para ejecucion en NPU; `tensix-bfp-gptq` para desempaquetar a BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia |
|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-1M Tensix BFP4 (este) | 7B | 1M | Tiles Tensix BFP4, NPU Tenstorrent | Apache 2.0 |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7B | 1M | Safetensors BF16, GPU/CPU | Apache 2.0 |
| Qwen/Qwen2.5-7B-Instruct | 7B | 128K | Safetensors BF16, GPU/CPU | Apache 2.0 |
| Cuantizaciones GGUF/AWQ de Qwen2.5-7B-Instruct | 7B | 128K-1M | GGUF / INT4, GPU/CPU | Apache 2.0 |

La diferencia clave frente a las alternativas es el backend: este checkpoint solo es nativo en NPUs Tenstorrent, mientras que el modelo base y sus cuantizaciones GGUF/AWQ se ejecutan en GPU y CPU con ecosistemas estandar (llama.cpp, vLLM, transformers).

## Limitaciones y advertencias

- Los pesos estan empaquetados en tiles Tensix y no son cargables directamente con `transformers`, pese a que la libreria aparezca declarada en el repo; se requiere `tensix-runner` `e4361257`+ o desempaquetado previo.
- Dependencia de hardware propietario: sin NPU Tenstorrent no hay ejecucion nativa; el desempaquetado a BF16 anula la ventaja de tamano.
- La variante BFP4 introduce una divergencia KL media de 0,03451 frente a BF16, aproximadamente 22 veces mayor que BFP8 (0,00154); puede degradar tareas sensibles a precision.
- El tag de idioma declara solo ingles, aunque la evaluacion KL incluye coreano; el soporte multilingue real no esta documentado.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-7B-Instruct-1M, no cuantificado en esta ficha.
- El proyecto es comunitario e independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 con cambios documentados en `NOTICE`; no se detallan restricciones adicionales, pero conviene revisar `LICENSE` y `NOTICE` antes de uso comercial.
- No se publican benchmarks de tareas ni datos de latencia/throughput, lo que impide estimar rendimiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Runtime de ejecucion: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: `BENCHMARKS.md` dentro del repositorio
