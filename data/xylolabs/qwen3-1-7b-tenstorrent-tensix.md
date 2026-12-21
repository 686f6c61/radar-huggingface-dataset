# Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix

## Resumen

Qwen3-1.7B-Tenstorrent-Tensix es una cuantizacion del modelo Qwen/Qwen3-1.7B preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole), usando formatos de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`) almacenados como tiles nativos de Tensix. El modelo base Qwen3-1.7B es un transformer causal denso de 1,7 mil millones de parametros (1,4 mil millones sin embeddings), 28 capas, atencion con GQA (16 cabezas Q, 8 KV) y una ventana de contexto de 32.768 tokens.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue alternativo: permite ejecutar Qwen3-1.7B en hardware Tenstorrent con cuantizacion de bloque (block floating point) manteniendo una divergencia KL baja respecto a BF16 (0,04263 en la variante `bfp4` y 0,0016 en `bfp8`). El repositorio ocupa 3,9 GB e incluye dos carpetas empaquetadas (`bfp4-packed/` de 2,402 GB y `bfp8-packed/` de 2,758 GB), con decodificacion greedy que coincide con Transformers en 32/32 posiciones en la mayoria de configuraciones.

Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc., distribuido bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 1,7B (1,4B sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point, tiles Tensix); resto de tensores en BF16 |
| Idiomas soportados | 100+ idiomas y dialectos segun el modelo base Qwen3 |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); no GGUF ni formato estandar de Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer causal denso con 28 capas, atencion con Grouped Query Attention (16 cabezas de query y 8 de key/value) y 32.768 tokens de contexto. Fue entrenado por Alibaba Qwen en dos fases (pretraining y post-training), con soporte nativo de modo "thinking" y "non-thinking" conmutables dentro del mismo modelo, y capacidades de agentes y tool calling. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento ni de la composicion exacta del dataset.

La innovacion de este artefacto concreto es la cuantizacion a tiles Tensix con formatos de bloque en coma flotante: en `bfp4-packed/` se cuantizan las proyecciones gate y up del MLP a `bfloat4_b`, mientras que la atencion y la proyeccion down del MLP usan `bfloat8_b`, dejando el resto de tensores en BF16; en `bfp8-packed/` toda la atencion y el MLP usan `bfloat8_b`. Los pesos se almacenan empaquetados como tiles y se cargan con `tensix-runner` o se descomprimen a BF16 con `tensix_bfp.packed unpack`.

## Capacidades

- Generacion de texto, razonamiento, matematicas y generacion de codigo (heredadas de Qwen3-1.7B).
- Conmutacion entre modo thinking (razonamiento complejo) y modo non-thinking (dialogo general) dentro del mismo modelo.
- Soporte de tool calling y function calling en ambos modos.
- Capacidades de agente y razonamiento multi-paso.
- Multilingue: 100+ idiomas y dialectos con instrucciones y traduccion.
- Alineacion de preferencias humanas para escritura creativa, role-playing y dialogos multi-turno.
- Inferencia de baja precision en hardware Tenstorrent Tensix mediante tiles `bfloat4_b`/`bfloat8_b`.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Blackhole (TT-QuietBox 2): el modelo esta empaquetado en tiles nativos y se ejecuta con `tensix-runner`, alcanzando hasta 254,79 tok/s en decodificacion sostenida con 2 chips en `bfp4-packed/` a 110,5 W.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto de 32.768 tokens, con modo non-thinking para respuestas rapidas y modo thinking para consultas complejas.
- Generacion de codigo asistida: soporte de tool calling y modo thinking para tareas de programacion y depuracion, integrable en pipelines locales sobre hardware Tensix.
- Razonamiento matematico y logico: el modo thinking mejora el rendimiento en matematicas y logica respecto a modelos instruct previos de la familia Qwen2.5.
- Procesamiento multilingue y traduccion: cobertura de 100+ idiomas y dialectos con instrucciones multilingues.
- Agentes con herramientas externas: integracion precisa con herramientas en ambos modos, orientado a tareas de agente complejas.
- Prototipado en entornos de bajo consumo: la variante `bfp4-packed/` en un chip consume 68,3 W y 0,346 J/token, adecuada para despliegues con restricciones energeticas.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 10.049,47 | 178,04 | 140,94 | 197,30 | 68,3 | 0,346 |
| `bfp4-packed/` | 2 | 10.015,56 | 230,64 | 187,95 | 254,79 | 110,5 | 0,433 |
| `bfp4-packed/` | 4 | 7.752,57 | 206,49 | 170,13 | 223,03 | 184,7 | 0,828 |
| `bfp8-packed/` | 1 | 6.411,89 | 158,44 | 131,13 | 172,67 | 69,6 | 0,403 |
| `bfp8-packed/` | 2 | 10.051,21 | 217,54 | 177,83 | 237,90 | 119,7 | 0,503 |
| `bfp8-packed/` | 4 | 9.880,00 | 192,74 | 166,15 | 227,79 | 194,1 | 0,852 |

Calidad de cuantizacion frente a BF16:

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 2,402 | 0,04263 (16.240 posiciones en ingles y coreano) |
| `bfp8-packed/` | 2,758 | 0,0016 |

La decodificacion greedy coincide con Transformers en 32/32 posiciones en todas las filas 2c/4c y `bfp4` 1c, y en 31+1/32 en `bfp8` 1c (PCC minima por capa >= 0,999947). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo se ejecuta en memoria de aceleradores Tenstorrent, no en GPU. El repositorio ocupa 3,9 GB y las variantes empaquetadas 2,402 GB (`bfp4`) y 2,758 GB (`bfp8`).
- GPU recomendadas: no aplica; el artefacto esta destinado a Tenstorrent Tensix (Blackhole `p300c`, TT-QuietBox 2). No es ejecutable directamente en GPU NVIDIA/AMD sin descomprimir a BF16.
- Cabe en consumer GPU: no en su formato empaquetado; tras descomprimir a BF16 (`tensix_bfp.packed unpack`) el modelo base de 1,7B cabria en GPUs consumer de 8-16 GB, pero no es el proposito del artefacto.
- Opciones de despliegue: `tensix-runner` (commit `ce67aea` o posterior), `ttnn 0.83.0`, `tensix-bfp-gptq` para desempaquetar. No soporta vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: ver tabla de benchmarks; maximo 254,79 tok/s de decode sostenido con 2 chips en `bfp4-packed/` y 10.049 tok/s de prefill (pp512) con 1 chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| Qwen3-1.7B-Tenstorrent-Tensix (este) | 1,7B | 32.768 | Apache 2.0 | HF, requiere Tenstorrent | Cuantizado a tiles Tensix `bfloat4_b`/`bfloat8_b` |
| Qwen/Qwen3-1.7B | 1,7B | 32.768 | Apache 2.0 | HF, GPU/CPU | Modelo base en BF16, ejecutable con Transformers/vLLM |
| Qwen3-1.7B cuantizado a GGUF (comunidad) | 1,7B | 32.768 | Apache 2.0 | HF | Ejecutable en llama.cpp/Ollama, no disponible en la informacion proporcionada como comparativa directa |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y formato de despliegue.

## Limitaciones y advertencias

- El artefacto solo es ejecutable en hardware Tenstorrent Tensix con `tensix-runner` y `ttnn`; no es portable a GPU/CPU sin desempaquetar a BF16.
- La variante `bfp4-packed/` introduce una divergencia KL media de 0,04263 frente a BF16, mayor que `bfp8-packed/` (0,0016); puede degradar tareas sensibles a precision.
- Riesgo de alucinacion inherente al modelo base Qwen3-1.7B, agravado por el tamano reducido (1,7B) en tareas de razonamiento complejo.
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- La model card advierte de posibles repeticiones infinitas si no se usan los parametros de muestreo recomendados (seccion Best Practices del README upstream, no incluida en la informacion).
- Proyecto comunitario independiente; no afiliado ni respaldado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Licencia Apache 2.0 permite uso comercial, pero se deben respetar los avisos de `LICENSE` y `NOTICE` del repositorio.
- El soporte de 100+ idiomas proviene del modelo base; no se ha validado especificamente tras la cuantizacion a tiles Tensix (la KL se midio solo en ingles y coreano).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-1.7b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Paper Qwen3: https://arxiv.org/abs/2505.09388
