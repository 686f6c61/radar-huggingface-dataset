# Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4

## Resumen
Qwen3-1.7B-Tenstorrent-Tensix-BFP4 es una conversión cuantizada del modelo base Qwen/Qwen3-1.7B, publicada por el proyecto independiente Xylolabs con el objetivo de ejecutar el modelo sobre aceleradores de Tenstorrent (tiles Tensix, bfloat4_b y bfloat8_b). No es un modelo entrenado desde cero: es un checkpoint derivado del Qwen3-1.7B original, cuantizado en formato de coma flotante por bloques (block floating point) y almacenado como tiles Tensix para flujos de inferencia con tt-metal/ttnn y el runner propietario tensix-runner.

La relevancia principal está en la portabilidad de un LLM generalista de 1.7B a hardware de Tenstorrent, con dos carpetas de cuantización (BFP4 y BFP8) que permiten elegir entre una reducción de memoria/tiempo de decodificación (0.4 GB menos y 7–14 % más rápido en un chip) y una menor degradación de calidad medida en divergencia KL respecto a BF16. El repo ocupa 3.9 GB en Hugging Face y el modelo conserva el contexto de 32.768 tokens del Qwen3-1.7B original.

Los datos de rendimiento publicados por el autor corresponden a Blackhole (TT-QuietBox 2), con decodificación trazada, batch 1 y MTP desactivado. No hay descargas ni likes registrados en el repositorio, y el propio autor indica que se trata de un proyecto comunitario no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3-1.7B): 28 capas, GQA con 16 cabezas Q y 8 KV |
| Parametros totales | 1.7B (1.4B sin embeddings, segun la ficha del base model) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BFP4 (bfloat4_b en gate/up del MLP, bfloat8_b en attention y MLP down, resto BF16) y BFP8 (bfloat8_b en attention y MLP, resto BF16); almacenado como tiles Tensix |
| Idiomas soportados | en, ko (segun tags del repo); el base model declara soporte de mas de 100 idiomas y dialectos |
| Licencia | Apache 2.0 (heredada del base model; cambios en `NOTICE`) |
| Formato de pesos | safetensors empaquetado en carpetas `bfp4-packed/` y `bfp8-packed/` (tiles Tensix); se puede desempaquetar a BF16 con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento del Qwen3-1.7B: transformer causal denso de 28 capas, atencion con Grouped Query Attention (16 cabezas de query y 8 de key/value) y ventana de 32.768 tokens. El checkpoint lo almacena en formato block floating point: las matrices de proyeccion del MLP y de atencion se cuantizan a `bfloat4_b` o `bfloat8_b`, manteniendo los tensores restantes en BF16. La carpeta BFP4 usa `bfloat4_b` en gate y up del MLP y `bfloat8_b` en attention y down del MLP; la carpeta BFP8 usa `bfloat8_b` en todas las matrices de attention y MLP.

El autor reporta una divergencia KL media respecto a BF16 de 0.04263 para `bfp4-packed/` y de 0.0016 para `bfp8-packed/`, medida sobre 16.240 posiciones de texto en ingles y coreano. El proceso de cuantizacion parece basado en GPTQ segun el nombre del repositorio asociado (`tensix-bfp-gptq`), aunque la model card no describe en detalle el algoritmo ni los datos de calibracion. No se documenta ningun entrenamiento adicional ni ajuste fino realizado por Xylolabs; las innovaciones del modelo base (modos thinking y non-thinking con etiquetas think, entrenamiento con RLHF) provienen de Quantum/Nan y del Qwen3 original.

## Capacidades
- Generacion de texto autoregresiva con ventana de 32.768 tokens.
- Razonamiento en dos modos (thinking y non-thinking) segun la ficha del modelo base Qwen3; en modo thinking el modelo emite etiquetas think que deben gestionarse en el pipeline.
- Capacidades de razonamiento matemático y generacion de codigo heredadas del base model.
- Soporte de agentes y llamada a herramientas segun las capacidades declaradas de Qwen3 (la model card del modelo cuantizado no documenta una prueba específica de tool calling en Tenstorrent).
- Multilingue segun el base model (mas de 100 idiomas), aunque los tags de este repo solo listan `en` y `ko`.
- Rendimiento optimizado sobre aceleradores Tensix: se reporta tc/decodificacion trazada y modo MTP disponible (desactivado en las mediciones).
- Compatibilidad con `tensix-runner` (v0.4.0+) y `oTensix` (nombre corto `qwen3:1.7b`).

## Casos de uso
- Prototipado de LLM sobre hardware Tenstorrent: evaluar Qwen3-1.7B en una Blackhole o un TT-QuietBox 2 usando `tensix-runner` con kernels precompilados, para medir velocidad y consumo energetico con un modelo realista.
- Asistentes conversacionales en el borde: el modelo ocupa solo 2.4–2.7 GB en las carpetas cuantizadas y maneja 32.768 tokens de contexto, lo que permite desplegar chats multi-turno con historial largo en una sola placa de bajo TDP (68 W medidos en 1 chip, TDP 180 W).
- Generacion de codigo y razonamiento asistido: al conservar el modo thinking del Qwen3, puede usarse para tareas de completado de codigo o explicacion de fragmentos en entornos de desarrollo integrados con hardware local.
- Evaluacion comparativa de cuantizacion BFP4 vs BFP8: usar las dos carpetas como referencia para medir el compromiso calidad/rendimiento (KL 0.04263 frente a 0.0016, y 178 frente a 158 tok/s en tg128 d=0).
- Traduccion y procesamiento de texto multilingue en ingles y coreano: es el par de idiomas con mediciones explicitas de calidad del cuantizado; util para pipelines de traduccion o resumen en entornos con latencias controladas.
- Despliegue en centros de datos con requisitos de eficiencia energetica: las mediciones de consumo (0.346 J/tok en BFP4 con 1 chip) permiten planificar cargas de inferencia de bajo coste energetico frente a GPUs de clase similar.
- Experimentacion academica con block floating point: el modelo y las herramientas asociadas (`tensix-bfp-gptq`, `tensix-kernels`) sirven como banco de pruebas para estudiar la degradacion de calidad de formatos como `bfloat4_b`.

## Benchmarks y rendimiento
El autor publica datos de inferencia en Blackhole `p300c` (batch 1, decodificacion trazada, MTP off, `ttnn 0.83.0`, TP2/TP4 `FABRIC_1D_RING`). Las columnas pp512, tg128 d=0 y tg128 d=4096 corresponden a throughput; la decodificacion sostenida y el consumo completan la tabla.

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 10.049,47 | 178,04 | 140,94 | 197,30 | 68,3 | 0,346 |
| `bfp4-packed/` | 2 | 10.015,56 | 230,64 | 187,95 | 254,79 | 110,5 | 0,433 |
| `bfp4-packed/` | 4 | 7.752,57 | 206,49 | 170,13 | 223,03 | 184,7 | 0,828 |
| `bfp8-packed/` | 1 | 6.411,89 | 158,44 | 131,13 | 172,67 | 69,6 | 0,403 |
| `bfp8-packed/` | 2 | 10.051,21 | 217,54 | 177,83 | 237,90 | 119,7 | 0,503 |
| `bfp8-packed/` | 4 | 9.880,00 | 192,74 | 166,15 | 227,79 | 194,1 | 0,852 |

El autor indica que la decodificacion greedily coincide con la de Transformers en 32/32 posiciones para las filas de 2 y 4 chips y para `bfp4` de 1 chip, y en 31+1/32 para `bfp8` de 1 chip. La divergencia KL media respecto a BF16 es 0.04263 para `bfp4-packed` y 0.0016 para `bfp8-packed` (16.240 posiciones en ingles y coreano).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para esta conversion en la informacion disponible.

## Requisitos de hardware
- VRAM: el modelo no esta orientado a GPU. Las carpetas cuantizadas ocupan 2.402 GB (`bfp4-packed/`) y 2.758 GB (`bfp8-packed/`) empaquetadas; el repo completo ocupa 3.9 GB.
- Hardware objetivo: aceleradores Tenstorrent Tensix, con datos publicados sobre Blackhole `p300c` (180 W TDP), en configuraciones de 1, 2 y 4 chips.
- No cabe en GPU consumer como formato ejecutable directo; requiere el runtime `tensix-runner` (v0.4.0 o superior) y `tensix-kernels`.
- Para usarlo con Transformers primero hay que desempaquetar a BF16 con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`; en ese punto la huella pasaria a ser similar a la del Qwen3-1.7B original (no se especifica la cifra exacta en la informacion disponible).
- Despliegue: `tensix-runner run <carpeta> <prompt> --trace --kernels tensix-kernels`, y tambien en `oTensix` con el nombre `qwen3:1.7b`.
- Latencia y throughput: segun la tabla anterior, con 197,30 tok/s de decodificacion sostenida en un chip BFP4 y 254,79 tok/s en dos chips; la primera ejecucion compila kernels y tarda mas.
- Es necesario clonar `tensix-kernels` en la rama `v0.4.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Qwen3-1.7B-Tenstorrent-Tensix-BFP4 | 1.7B | 32.768 | Tenstorrent Tensix / Blackhole | BFP4 y BFP8 (block floating point) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B (original) | 1.7B | 32.768 | GPU y CPU (Transformers, vLLM, llama.cpp) | BF16, FP8, GGUF (cuantizaciones comunitarias) | Apache 2.0 | Modelo oficial, ampliamente usado |
| Xylolabs Qwen3-1.7B-Tenstorrent-Tensix (carpeta BFP8) | 1.7B | no disponible | Tenstorrent Tensix / Blackhole | BFP8 | Apache 2.0 | Incluido en el mismo repo |
| Otros modelos de 1.7B cuantizados para hardware no GPU | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Calidad reducida en BFP4: la KL media frente a BF16 sube de 0.0016 a 0.04263, con 16.240 posiciones evaluadas; conviene validar cualquier tarea sensible antes de usar `bfp4-packed`.
- Verificacion de coincidencia greedy limitada: 32/32 en la mayoria de configuraciones y 31+1/32 en `bfp8` de un chip, lo que implica que hay al menos una divergencia respecto a Transformers en ese caso.
- Soporte de idiomas declarado de forma contradictoria: los tags del repo listan `en` y `ko`, mientras que el base model declara mas de 100 idiomas; las mediciones de KL solo cubren ingles y coreano.
- Requiere infraestructura especifica (tt-metal/ttnn, tensix-runner, kernels compilados); no es un checkpoint ejecutable en GPU o CPU sin desempaquetar a BF16.
- La primera ejecucion implica compilacion de kernels y mayores tiempos de espera.
- Es un proyecto comunitario independiente no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) publicados en la informacion disponible, lo que dificulta comparar su rendimiento con el modelo base o con otras cuantizaciones.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de uso en produccion.
- La licencia Apache 2.0 heredada permite uso comercial, pero el autor declara cambios en `NOTICE` respecto al modelo base.

## Enlaces
- [Hugging Face: Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4](https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4)
- [Modelo base: Qwen/Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B)
- [Guía del Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/qwen3-1.7b-tenstorrent-tensix/)
- [Repositorio tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Repositorio tensix-kernels (rama v0.4.0)](https://github.com/XylolabsInc/tensix-kernels)
- [Repositorio oTensix](https://github.com/XylolabsInc/oTensix)
- [Blog de Qwen3](https://qwenlm.github.io/blog/qwen3/)
- [Paper de Qwen3 (arXiv:2505.09388)](https://arxiv.org/abs/2505.09388)
- [BENCHMARKS.md del repositorio](https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md)
