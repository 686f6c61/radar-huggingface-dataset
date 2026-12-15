# OpensourceWTF/Qwen4-35B-A3B-HINT4L

## Resumen

Qwen4-35B-A3B-HINT4L es un pack cuantizado del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen y publicado por el usuario OpensourceWTF. El pack aplica formatos de cuantizacion propios denominados HINT4L (4 bits con tabla de busqueda para los expertos enrutados) y HINT8 (8 bits con rotacion de Hadamard para el tronco y la cabeza MTP), generados con la herramienta TurboNAX y seleccionados mediante GPTQ a partir de las Hessianas del modelo en BF16 sobre texto de RedPajama.

El objetivo es reducir el peso en disco hasta 22,82 GB (sin la tabla n-gram) manteniendo una fidelidad alta respecto al modelo BF16 de referencia: KLD media de 0,0402 y coincidencia del token mas probable en el 92,15 % de las posiciones. El pack esta pensado para ejecutarse en Apple silicon mediante el servidor mlx-serve con el plugin CommunityServe `qwen4_hint8`, que aprovecha los aceleradores neuronales (NAX) de los chips Apple M5.

Es relevante porque ilustra una via de cuantizacion agresiva (4,375 bits por peso en expertos enrutados, 4,709 bits sobre el total de pesos lineales) para modelos MoE de gran tamano, con metricas de degradacion publicadas y verificables, y con un ecosistema de despliegue especifico para hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) Qwen4; cuantizacion HINT4L en expertos enrutados y HINT8 en tronco y cabeza MTP |
| Parametros totales | No disponible (el nombre indica 35B en el modelo base, dato no verificado en la informacion proporcionada) |
| Parametros activos | No disponible (el nombre indica A3B, dato no verificado en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HINT4L (4 bits, tabla de busqueda de 16x16 por grupo de 16 pesos, escala f32 por bloque de 256), HINT8 (int8 con rotacion de Hadamard, escala f32 por bloque de 256) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; cuantizacion GPTQ; ejecutable con mlx-serve |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura de mezcla de expertos del equipo Qwen. El pack cuantizado mantiene la estructura MoE: los expertos enrutados se almacenan en formato HINT4L, que aplica una rotacion de Hadamard de 256 puntos a cada bloque de 256 pesos, guarda un codigo de 4 bits por peso y una escala f32 por bloque, y ademas un selector de 4 bits por cada grupo de 16 pesos que elige una de las 16 filas de una tabla int8 fija (las tablas residen en los kernels TurboNAX, no en el pack). El tronco y la cabeza MTP usan HINT8, con rotacion de Hadamard, codigo int8 por peso y escala f32 por bloque calculada como `s = max(a / 127, 1e-20)`.

La seleccion de codigos se realizo con GPTQ usando las Hessianas del modelo BF16 sobre texto de RedPajama. El modelo base incorpora una tabla de busqueda n-gram por capa de embedding de 20,48 mil millones de valores; desde el 13 de diciembre de 2026 esa tabla ya no se incluye en este repositorio y se distribuye aparte en formato HINT4XL (12,16 GB frente a 40,96 GB en BF16). El pack incluye una cabeza MTP (multi-token prediction) actualizada el 12 de diciembre de 2026. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el proceso de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base Qwen4-35B-A3B.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no detalladas en la informacion proporcionada.
- Cabeza MTP (multi-token prediction) incluida en el pack, util para decodificacion especulativa.
- Tabla n-gram de embedding por capa (distribuida en repositorio separado) para el modelo base.
- Ejecucion en Apple silicon mediante mlx-serve y el plugin `qwen4_hint8`, con kernels int8 en los aceleradores neuronales NAX de chips Apple M5.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple silicon de alta gama: el pack esta disenado para ejecutarse en mlx-serve con el plugin `qwen4_hint8` sobre chips Apple M5, aprovechando los kernels int8 en los aceleradores neuronales NAX para servir un MoE de gran tamano con 22,82 GB en disco.
- Despliegue con presupuesto de memoria reducido: la cuantizacion a 4,375 bits por peso en expertos enrutados y 4,709 bits sobre el total de pesos lineales permite cargar el modelo en equipos donde la version BF16 no cabria.
- Evaluacion de tecnicas de cuantizacion: las metricas de KLD, coincidencia top-1 y ratio de perplejidad frente al BF16 permiten comparar formatos HINT4L/HINT8 con otras alternativas (GPTQ, AWQ, etc.) en tareas de investigacion.
- Servicio de generacion de texto en produccion con requisitos de fidelidad medibles: el pack documenta una KLD media de 0,0402 y un 92,15 % de coincidencia top-1, lo que facilita fijar umbrales de calidad aceptables antes de desplegar.
- Decodificacion especulativa: la cabeza MTP incluida en el pack puede usarse para acelerar la generacion en servidores compatibles con multi-token prediction.
- Experimentacion con tablas n-gram de embedding: al separar la tabla en el repositorio Qwen4-35B-A3B-NGRAM-HINT4XL (12,16 GB en HINT4XL frente a 40,96 GB en BF16), se puede evaluar el impacto de la tabla en la calidad (KLD 0,0402 con tabla de 4 bits frente a 0,0392 con tabla BF16).

## Benchmarks y rendimiento

| Metrica | HINT4L con tabla n-gram de 4 bits | HINT4L con tabla n-gram BF16 |
|---|---:|---:|
| KLD media ± EE | 0,040220 ± 0,000880 | 0,039183 ± 0,000824 |
| Coincidencia top-1 ± EE | 92,15 ± 0,12 % | 92,21 ± 0,12 % |
| Ratio de perplejidad ± EE | 1,000668 ± 0,000664 | 1,000051 ± 0,000710 |
| KLD p99 | 0,4427 | 0,4358 |
| KLD max | 9,697 | 8,693 |

Medicion sobre el conjunto de test de Wikitext-2 preparado como en OPTQ (GPTQ), en 36 ventanas de 8.192 tokens, puntuando 294.876 posiciones sobre el vocabulario completo. La referencia es el release BF16 de Qwen4-35B-A3B ejecutado en oMLX 0.8.5. Los valores ± son errores estandar sobre las 36 ventanas. La velocidad no se midio en este pack; se midio en una build anterior del repositorio (dato no incluido en la informacion proporcionada).

## Requisitos de hardware

- Tamano en disco: 22,82 GB sin la tabla n-gram; la tabla n-gram HINT4XL anade 12,16 GB en su propio repositorio.
- VRAM/RAM estimada para inferencia: no disponible de forma explicita; el pack esta orientado a memoria unificada de Apple silicon.
- GPU recomendadas: chips Apple M5-family con aceleradores neuronales NAX, segun el plugin `qwen4_hint8` de CommunityServe.
- Compatibilidad con GPU consumer (NVIDIA, AMD): no disponible en la informacion proporcionada.
- Opciones de despliegue: mlx-serve con el plugin CommunityServe `qwen4_hint8` (build desde CommunityServe main en el commit `a17e8340` o posterior). vLLM, llama.cpp, Ollama o TGI no se mencionan como soportados.
- Latencia y throughput: no disponibles para este pack.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16, base) | 35B (A3B, no verificado) | No disponible | BF16 | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-HINT4L (este pack) | 35B (A3B, no verificado) | No disponible | HINT4L + HINT8, 22,82 GB | Apache 2.0 | Hugging Face (OpensourceWTF) |
| Qwen4-35B-A3B-NGRAM-HINT4XL (tabla n-gram) | No aplica (tabla de 20,48 mil millones de valores) | No disponible | HINT4XL, 12,16 GB | Apache 2.0 | Hugging Face (OpensourceWTF) |

No se dispone de datos de benchmarks frente a modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KLD media de 0,0402 y KLD max de 9,697 frente al BF16, con un 7,85 % de posiciones donde el token top-1 difiere.
- El pack depende de un plugin especifico de CommunityServe (`qwen4_hint8`) y de kernels TurboNAX; no es un formato estandar compatible con vLLM, llama.cpp u Ollama segun la informacion disponible.
- Requiere hardware Apple M5-family para aprovechar los aceleradores NAX; el rendimiento en otro hardware no esta documentado.
- La tabla n-gram ya no esta incluida en el repositorio y debe descargarse aparte (12,16 GB adicionales); sin ella, el comportamiento del modelo puede diferir del documentado.
- La medicion de KLD se realizo con los ajustes internos del plugin (incluye rutas int8 en runtime, como el indexador de atencion y el router), por lo que mide el pack tal como lo sirve el plugin, no solo los pesos.
- No se midio la KLD en el commit `a17e8340` de CommunityServe main, solo en commits previos de la rama del pull request 106.
- La velocidad no se midio en este pack.
- Idiomas soportados no disponibles; sesgos conocidos y riesgo de alucinacion no documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir su propia licencia (enlazada en la model card).
- El alcance del recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir del nombre del modelo.

## Enlaces

- Pack HINT4L: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4L
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio de la tabla n-gram: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL
- Servidor mlx-serve: https://github.com/ddalcu/mlx-serve
