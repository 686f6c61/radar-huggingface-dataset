# Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix es una distribucion de pesos cuantizados de Qwen2.5-14B-Instruct preparada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo no introduce una arquitectura nueva: reempaqueta los pesos del transformer de Qwen en tiles Tensix con formatos de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`) y los organiza en carpetas con una precision por carpeta, de modo que el hardware pueda ejecutar inferencia sin conversiones en tiempo de ejecucion.

El proyecto lo mantiene Xylolabs como iniciativa comunitaria independiente, sin afiliacion con Tenstorrent Inc. Su relevancia actual es practica: permite ejecutar un modelo de 14.000 millones de parametros en aceleradores Tensix con un consumo de 70-78 W y un rendimiento de decodificacion de 22-28 tok/s por chip, algo que no era posible con los pesos BF16 originales dado el limite de memoria y ancho de banda de esas placas. Se ofrecen dos variantes: BFP4 (13,764 GB empaquetados, KL media de 0,10044 frente a BF16) y BFP8 (17,161 GB, KL media de 0,00248).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-14B-Instruct), con pesos reempaquetados en tiles Tensix |
| Parametros totales | 14B (modelo base Qwen2.5-14B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Bloque en coma flotante: `bfloat4_b` y `bfloat8_b` (BFP4 y BFP8), con capas residuales en `bf16` |
| Idiomas soportados | Ingles (etiqueta `en` del repo); la evaluacion KL incluye texto en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-14B-Instruct, un transformer decoder-only denso de 14.000 millones de parametros desarrollado por Alibaba Qwen. Sobre esa base, Xylolabs aplica cuantizacion de bloque en coma flotante (block floating point) orientada a la unidad matricial de Tensix: en la variante BFP4 las proyecciones gate/up del MLP usan `bfloat4_b`, mientras que la atencion y la proyeccion down del MLP usan `bfloat8_b`, dejando el resto en `bf16`; en la variante BFP8 la atencion y todo el MLP usan `bfloat8_b` y el resto queda en `bf16`. Los pesos se empaquetan en el layout nativo de tiles Tensix para evitar reorganizaciones en inferencia.

No se documenta en la informacion disponible el proceso de cuantizacion (calibracion, algoritmo GPTQ concreto, numero de muestras) ni datos de entrenamiento del modelo base, mas alla de la referencia a Qwen2.5. La validacion de fidelidad se hace mediante divergencia KL sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con los valores ya citados de 0,10044 (BFP4) y 0,00248 (BFP8) respecto a BF16. En Blackhole, la decodificacion greedy de 32 tokens coincide con `transformers` (32/32) y la PCC por capa es >= 0,999974.

## Capacidades

- Generacion de texto en ingles, heredada de Qwen2.5-14B-Instruct.
- Razonamiento, matematicas y generacion de codigo propias del modelo base (no se detallan evaluaciones especificas en la informacion disponible).
- Soporte de instrucciones y conversacion multi-turno (variante Instruct del base).
- Ejecucion en NPU Tensix (Wormhole y Blackhole) mediante `tensix-runner` y los kernels `tensix-kernels` sobre TT-NN 0.83.0.
- Desempaquetado a BF16 para uso en GPU/CPU con `tensix-bfp-gptq`.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Inferencia en placas Tenstorrent Blackhole (TT-QuietBox 2): el modelo esta empaquetado en tiles nativos y corre con `tensix-runner` a 22-28 tok/s de decodificacion con 70-78 W, lo que lo hace adecuado para despliegues en borde o en entornos con restricciones de consumo.
- Servicio de generacion de texto en ingles con presupuesto energetico ajustado: la variante BFP4 consume 2,809 J/tok frente a 2,996 J/tok de BFP8, util cuando la eficiencia energetica prima sobre la fidelidad.
- Prototipado de pipelines de IA sobre hardware no-GPU: permite validar aplicaciones de lenguaje sobre Wormhole/Blackhole sin reescribir el modelo, usando los kernels publicados.
- Evaluacion de cuantizacion BFP: el repo sirve como referencia para medir el impacto de `bfloat4_b`/`bfloat8_b` frente a BF16 con la metrica KL proporcionada.
- Despliegue hibrido: desempaquetar a BF16 y servir con `transformers` o vLLM cuando se necesita maxima fidelidad y no hay NPU disponible.
- Investigacion en eficiencia de aceleradores: los datos de prefill (2.176 tok/s en BFP4, 1.881 tok/s en BFP8) y decodificacion permiten comparar configuraciones de una y varias chips.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (limite de placa 180 W, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.176,35 | 28,08 | 25,81 | 27,89 | 78,3 | 2,809 |
| `bfp8-packed/` | 1 | 1.881,53 | 22,55 | 21,73 | 23,46 | 70,3 | 2,996 |

Fidelidad frente a BF16:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| Xylolabs BFP4 | MLP gate/up `bfloat4_b`; atencion y MLP down `bfloat8_b`; resto `bf16` | 13,764 | 0,10044 |
| Xylolabs BFP8 | Atencion y MLP `bfloat8_b`; resto `bf16` | 17,161 | 0,00248 |

La KL se calcula sobre 16.104 posiciones en ingles y coreano. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 13,764 GB (BFP4) y 17,161 GB (BFP8) empaquetados; el repo completo ocupa 27,8 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole; las mediciones publicadas son en Blackhole p300c con limite de 180 W.
- No cabe en GPU de consumo en formato Tensix; tras desempaquetar a BF16, un modelo de 14B requiere aproximadamente 28 GB de VRAM, lo que exige GPUs de 40 GB o mas (A100 40/80 GB, H100) o cuantizacion adicional.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0 para Tensix; `transformers` para la version BF16 desempaquetada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill 2.176 tok/s (BFP4) y 1.881 tok/s (BFP8) en pp512; decodificacion 28,08 y 22,55 tok/s en tg128; sostenido 27,89 y 23,46 tok/s; energia 2,809 y 2,996 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-14B-Instruct-Tenstorrent-Tensix (BFP8) | 14B | no disponible | 22,55 tok/s decode en Blackhole, KL 0,00248 | Apache 2.0 | Hugging Face (93 descargas) |
| Qwen/Qwen2.5-14B-Instruct (BF16) | 14B | no disponible en esta ficha | Referencia de fidelidad; sin datos Tensix | Apache 2.0 | Hugging Face |
| Xylolabs Qwen2.5-14B-Instruct-Tenstorrent-Tensix (BFP4) | 14B | no disponible | 28,08 tok/s decode en Blackhole, KL 0,10044 | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con otras distribuciones cuantizadas (GGUF, AWQ, GPTQ) ni con modelos de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,10044 frente a BF16, muy superior a la de BFP8 (0,00248); para tareas sensibles a la fidelidad conviene BFP8 o BF16.
- El repo declara solo ingles como idioma soportado, aunque la evaluacion KL incluya coreano; el multilingue no esta garantizado.
- Los pesos estan empaquetados en formato Tensix y no son cargables directamente por `transformers`, vLLM o llama.cpp sin desempaquetar a BF16.
- El rendimiento publicado corresponde a una configuracion concreta (Blackhole p300c, batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0, commits especificos); otros entornos pueden diferir.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen2.5-14B-Instruct; no se documentan mitigaciones adicionales.
- No se documentan capacidades de tool calling, agentes ni contexto extendido en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- BENCHMARKS.md: incluido en el repositorio del modelo (ruta relativa `./BENCHMARKS.md`)
