# Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-2B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen/Qwen3.5-2B, publicada por Xylolabs, disenada especificamente para ejecutarse sobre aceleradores Tenstorrent Tensix (familia Blackhole). En lugar de distribuir pesos en safetensors convencionales para GPU, el repositorio empaqueta los tensores en tiles nativos de Tensix con cuantizacion de bloque en punto flotante de 4 bits (`bfloat4_b`), lo que permite cargar el modelo directamente con el runtime `tensix-runner` sobre hardware Tenstorrent.

El modelo base, Qwen3.5-2B, es un modelo de 2.000 millones de parametros con capacidad de entrada imagen-texto (pipeline `image-text-to-text`), orientado a tareas de generacion de texto, razonamiento, codigo y comprension visual. Esta variante cuantizada reduce el espacio ocupado a 2,600 GB empaquetados y mantiene una divergencia media de KL de 0,0577 respecto a la version BF16 del modelo base, un dato relevante para evaluar la perdida de calidad introducida por la cuantizacion.

Su relevancia es de nicho pero clara: es una de las pocas publicaciones que ofrece un modelo Qwen de ultima generacion listo para ejecutarse en silicio Tenstorrent, con metricas de rendimiento medidas en Blackhole p300c (hasta 276,49 tok/s en decodificacion sostenida con 4 chips y 0,677 J/token). Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y DeltaNet (segun carpetas descritas: DeltaNet, attention y MLP cuantizados); arquitectura detallada del modelo base no disponible en la informacion proporcionada |
| Parametros totales | 2B (segun nombre del modelo base Qwen3.5-2B; recuento de parametros sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point `bfloat4_b` (4 bits) en DeltaNet, atencion y MLP; tensores restantes en BF16/FP32; almacenados como tiles Tensix |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`), no safetensors convencionales; desempaquetables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La informacion proporcionada indica que los pesos provienen de Qwen/Qwen3.5-2B y que la cuantizacion se aplica sobre las capas DeltaNet, de atencion y MLP, convirtiendolas a tiles `bfloat4_b` de 4 bits, mientras que el resto de tensores permanece en BF16 o FP32. El resultado se almacena como tiles nativos de Tensix, lo que implica que el modelo no se carga con `transformers` estandar ni con `llama.cpp`, sino con el runtime `tensix-runner` de Xylolabs o tras desempaquetar a BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detallan innovaciones tecnicas del modelo base (como decodificacion especulativa o atencion lineal) mas alla de la mencion a DeltaNet en la descripcion de las carpetas cuantizadas. Lo que si se documenta es el proceso de cuantizacion: la divergencia media de KL respecto a BF16 es de 0,0577, y las capas 0, 12 y 23 alcanzan un PCC (coeficiente de correlacion de Pearson) de al menos 0,999892, con coincidencia de decodificacion greedy frente a Transformers en 32 de 32 tokens en configuraciones de 1, 2 y 4 chips.

## Capacidades

- Generacion de texto en ingles y coreano.
- Procesamiento de entrada imagen-texto (pipeline `image-text-to-text`), segun los metadatos del repositorio.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-2B, aunque no se detallan en la informacion proporcionada.
- Ejecucion en hardware Tenstorrent Tensix mediante `tensix-runner`, con soporte de decodificacion trazada (traced decode) y MTP (multi-token prediction) desactivado en las mediciones.
- Soporte multi-chip: validado en configuraciones de 1, 2 y 4 chips Blackhole con coincidencia de salida frente a Transformers.
- No se documenta soporte de tool calling, function calling, modo pensamiento (etiquetas think) ni capacidades de audio en la informacion disponible.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: el caso principal es desplegar Qwen3.5-2B sobre tarjetas Blackhole (por ejemplo TT-QuietBox 2) usando `tensix-runner`, aprovechando la eficiencia energetica medida (0,323 J/token con 1 chip y 59,3 W).
- Servicio de generacion de texto de baja latencia en entornos de borde: con 183,68 tok/s sostenidos en un solo chip a 59,3 W, el modelo es adecuado para asistentes conversacionales locales con presupuesto termico limitado.
- Procesamiento de imagenes y texto en coreano e ingles: el pipeline `image-text-to-text` permite tareas de descripcion de imagenes o respuesta a preguntas visuales en esos dos idiomas.
- Evaluacion de cuantizacion en produccion: investigadores pueden comparar la salida del modelo cuantizado frente a BF16 (KL 0,0577) para decidir si la perdida de calidad es aceptable en su aplicacion.
- Prototipado de pipelines multi-chip: las mediciones con 2 y 4 chips (hasta 276,49 tok/s) permiten disenar arquitecturas de servicio escaladas horizontalmente sobre Tenstorrent.
- Investigacion en formatos de bloque de punto flotante: el repositorio sirve como referencia para estudiar la cuantizacion `bfloat4_b` y su desempeno en tiles Tensix.
- Despliegue en entornos sin GPU: al no requerir CUDA, el modelo ofrece una alternativa para equipos basados en silicio Tenstorrent.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.417,97 | 158,64 | 159,07 | 183,68 | 59,3 | 0,323 |
| `bfp4-packed/` | 2 | 7.868,39 | 186,36 | 182,89 | 208,11 | 105,1 | 0,505 |
| `bfp4-packed/` | 4 | 6.923,02 | 243,90 | 235,61 | 276,49 | 187,2 | 0,677 |

Metricas de calidad de la cuantizacion: divergencia media de KL a BF16 de 0,0577; PCC de al menos 0,999892 en las capas 0, 12 y 23; coincidencia de decodificacion greedy con Transformers en 32/32 tokens en 1, 2 y 4 chips.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2). No se documenta ejecucion en GPU NVIDIA/AMD.
- Tamano empaquetado: 2,600 GB para `bfp4-packed/`, lo que cabe en la memoria de un solo chip Blackhole.
- Configuraciones validadas: 1, 2 y 4 chips, con rendimiento creciente en decodificacion sostenida (183,68 / 208,11 / 276,49 tok/s) y consumo de 59,3 / 105,1 / 187,2 W.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) con `--kernels 02d7470`/`2dae43e`; tambien es posible desempaquetar los tiles a BF16 con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Descarga: `hf download Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix --include "bfp4-packed/*"`.
- No se dispone de estimaciones de VRAM para GPU ni de soporte en vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4 | 2B (sin verificar) | No disponible | Tiles Tensix `bfloat4_b` | Apache 2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Safetensors (BF16) | Apache 2.0 | GPU/CPU genericos |
| Otras cuantizaciones de Qwen3.5-2B (GGUF, AWQ, etc.) | 2B | No disponible | GGUF / safetensors | Apache 2.0 | GPU/CPU |

La comparativa con modelos de la misma categoria (2B, multimodal) no puede completarse con datos de la informacion proporcionada; las alternativas citadas son el modelo base y cuantizaciones genericas, pero no se dispone de sus metricas de rendimiento para comparar.

## Limitaciones y advertencias

- Dependencia de hardware propietario: el modelo solo se ejecuta en Tenstorrent Tensix mediante `tensix-runner`; no es portable a GPU sin desempaquetar a BF16.
- Perdida de calidad por cuantizacion: la divergencia media de KL de 0,0577 respecto a BF16 implica diferencias medibles en la distribucion de salida, que pueden afectar a tareas sensibles.
- Cobertura idiomatica limitada: solo se declaran ingles y coreano; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificar el limite real del modelo base.
- Sin datos de benchmarks estandar: no hay resultados de MMLU, HumanEval o GSM8K para evaluar capacidades de razonamiento y codigo.
- Proyecto comunitario: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinacion: no documentado en la informacion proporcionada, pero inherente a modelos de 2B parametros.
- Uso comercial: permitido bajo Apache 2.0, con la obligacion de conservar avisos de licencia y citar Qwen/Qwen3.5-2B.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-2b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face
