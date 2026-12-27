# Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tensix-BFP4 es una exportacion cuantizada del modelo Qwen/Qwen3.6-35B-A3B preparada por Xylolabs para su ejecucion en aceleradores NPU Tensix de Tenstorrent (generaciones Wormhole y Blackhole). El modelo se distribuye con pesos empaquetados en formato de bloque `bfloat4_b` (block floating point de 4 bits) y requiere el runtime `tensix-runner` v0.2.0 o superior para la inferencia nativa sobre hardware Tensix, aunque puede descomprimirse a `bf16` para su uso convencional con Transformers.

El modelo subyacente es un transformer de tipo Mixture-of-Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token (segun la nomenclatura estandar de la familia Qwen3), lo que reduce de forma notable el coste computacional en decodificacion. La exportacion se plantea como una alternativa de despliegue de bajo consumo (54,8 W en un solo chip Blackhole p300c, mediante `tensix-runner` con trazas) frente a GPUs de datacenter.

La relevancia de esta ficha radica en que combina tres tendencias: cuantizacion a 4 bits con precision de bloque para hardware no NVIDIA, soporte multimodal image-text-to-text y ejecucion multi-chip (TP2 y TP4) con tasas de generacion de 90-117 tokens/s y una degradacion de calidad medida en 0,05013 de KL divergencia media sobre texto en ingles y coreano. El repo ocupa 23,6 GB en `safetensors` y se ofrece bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal image-text-to-text |
| Parametros totales | no disponible (nombre del modelo indica ~35B; el recuento no esta verificado) |
| Parametros activos | no disponible (nombre del modelo indica ~3B activos; no verificado) |
| Longitud de contexto | no disponible (los benchmarks citan posiciones hasta 4096 tokens con `d4096`) |
| Tipos de cuantizacion | block floating point `bfloat4_b` (4 bits) en atencion, DeltaNet y expertos enrutados/compartidos; resto en `bf16` |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano: WikiText-2 y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` en reparto empaquetado `bfp4-packed/`, con tiles Tensix; descomprimible a `bf16` para Transformers |

## Arquitectura y entrenamiento

El modelo base combina atencion clasica con capas DeltaNet (mecanismo de atencion lineal/recurrente) y una estructura MoE con expertos enrutados y compartidos, segun se desprende de la descripcion de la cuantizacion citada en la model card. La variante exportada mantiene los mismos modulos exactos y unicamente sustituye por `bfloat4_b` los tensores de atencion, DeltaNet y expertos (enrutados y compartidos), dejando el resto en `bf16`. Los pesos se empaquetan en tiles nativos de Tensix para evitar conversion en tiempo de ejecucion.

Los datos concretos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion proporcionada. La cuantizacion se aplica mediante el pipeline `tensix-bfp-gptq` de Xylolabs (repo `tensix-bfp-gptq`), que produce los ficheros `bfp4-packed/` con un tamaño de 23,586 GB. La divergencia KL media reportada sobre 8.188 posiciones de texto plano en ingles y coreano es de 0,05013, metrica que sirve como referencia de fidelidad frente al modelo original.

## Capacidades

- Generacion de texto autoregresiva de tipo instruccional, con razonamiento multi-paso.
- Procesamiento multimodal image-text-to-text (pipeline declarado en la model card: `image-text-to-text`).
- Capacidad multilingue, al menos en ingles y coreano segun la evaluacion de KL.
- Ejecucion sobre hardware Tensix de Tenstorrent (Wormhole y Blackhole) mediante `tensix-runner`, incluyendo multi-chip (TP2 y TP4).
- Decodificacion especulativa o Soporte de tool calling y function calling segun el modelo base Qwen3.6 (no disponibles como capacidades verificadas en esta ficha).
- Ejecucion con trazas (`--kernels`) y con entrada de imagen (`--image`) en Blackhole con `tensix-runner` v0.2.0 o superior.

## Casos de uso

- Despliegue de inferencia local en aceleradores Tenstorrent: el modelo esta disenado para ejecutarse en NPUs Tensix con un perfil de consumo de 54,8-183,9 W, lo que resulta util en escenarios de borde, laboratorio o centro de datos donde no se quiere depender de GPUs NVIDIA.
- Servicio de chat y asistencia en ingles y coreano: la evaluacion de calidad cubre ambos idiomas y la decodificacion sostenida alcanza 90-117 tokens/s en Blackhole p300c, suficiente para atencion al cliente y asistentes tecnicos interactivos.
- Procesamiento de documentos con imagenes: al soportar `image-text-to-text`, puede usarse para responder preguntas sobre capturas, diagramas o facturas en pipelines de extraccion.
- Experimentacion academica con cuantizacion de bajo rango: investigadores interesados en block floating point 4 bits pueden usar `bfp4-packed/` como caso de estudio reproducible con la metrica KL publicada (0,05013).
- Benchmarking de hardware y comparativas de consumo energetico: las cifras de pp512, tg128 y energia por token publicadas permiten usar el modelo como carga de referencia para medir eficiencia de aceleradores.
- Despliegue multi-chip en chasis TT-QuietBox 2: con TP4 se obtienen 2.906 tokens/s en prefill y 116,97 tokens/s en estado estacionario, util para servicios de generacion en un unico chasis de bajo consumo.
- Fine-tuning sobre el modelo base y posterior re-exportacion: la licencia Apache 2.0 y el repo `tensix-bfp-gptq` permiten partir de Qwen/Qwen3.6-35B-A3B, ajustar con Transformers y volver a empaquetar para Tensix.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode plano, `ttnn 0.83.0`, trazado `--kernels`):

| Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Steady (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 1.958 | 80,31 | 81,43 | 90,53 | 54,8 | 0,606 |
| 2 (TP2) | 2.521 | 97,85 | 95,80 | 108,28 | 103,1 | 0,952 |
| 4 (TP4) | 2.906 | 104,99 | 101,87 | 116,97 | 183,9 | 1,573 |

Calidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| KL media (8.188 posiciones, WikiText-2 + Wikipedia coreano) | 0,05013 |
| Tamano del reparto `bfp4-packed/` | 23,586 GB |
| Coincidencias eager vs. traced (1, 2 y 4 chips) | 32/32 |

No se han publicado en la informacion disponible resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) del modelo base ni de esta variante cuantizada.

## Requisitos de hardware

- Hardware objetivo: NPUs Tensix de Tenstorrent, en configuraciones de 1, 2 o 4 chips (Blackhole p300c verificado; se citan tambien Wormhole y Tensix en las etiquetas).
- VRAM: no aplica memoria de GPU; el modelo reside en la memoria de los chips Tensix. El reparto `bfp4-packed/` ocupa 23,586 GB y el repo completo 23,6 GB.
- GPUs consumer: no es el objetivo. Para ejecucion en GPU se puede descomprimir a `bf16` con `python -m tensix_bfp.packed unpack`, pero el tamaño resultante no se detalla en la informacion proporcionada.
- Consumo: 54,8 W en un chip, 103,1 W en TP2 y 183,9 W en TP4 en las mediciones de Blackhole p300c.
- Software: `tensix-runner` v0.2.0 o superior (la variante `--image` en Blackhole tambien requiere esta version), `ttnn 0.83.0` para los benchmarks citados, y el repositorio `tensix-bfp-gptq` para descomprimir.
- Latencia y throughput: 80-117 tokens/s en generacion segun numero de chips; 1.958-2.906 tokens/s en prefill pp512.
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para esta variante empaquetada; el uso nativo es con `tensix-runner`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Tensix-BFP4 | ~35B (no verificado), `bfloat4_b` | no disponible | 90,5-117 tok/s en Blackhole p300c | Apache 2.0 | HF, requiere `tensix-runner` |
| Qwen/Qwen3.6-35B-A3B | no disponible | no disponible | sirve como referencia frente a la que se mide KL 0,05013 | Apache 2.0 (segun la ficha) | HF |
| Otros modelos MoE de ~35B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de alternativas cuantizadas en `bfloat4_b` para Tensix con datos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia fuerte de hardware propietario: la inferencia nativa exige NPUs Tenstorrent y `tensix-runner` v0.2.0+, por lo que no es portable a GPU sin descompresion a `bf16`.
- Calidad: la cuantizacion a 4 bits introduce una divergencia media de 0,05013 en KL respecto al modelo original; puede degradar tareas sensibles (codigo, matematicas) mas alla de lo que mide la metrica de texto plano.
- Cobertura de idiomas: la evaluacion solo reporta ingles y coreano; no hay datos para castellano ni otros idiomas.
- Sesgos y alucinaciones: no hay informacion sobre sesgos en la ficha; al ser un modelo generativo de 35B activa 3B, el riesgo de alucinacion es el estandar de la familia Qwen3 y debe mitigarse con tecnicas de grounding.
- Etiqueteado: los nombres de carpeta en la model card (`Qwen3.6-35B-A3B-Tenstorrent-Tensix`) no coinciden exactamente con el ID del repositorio (`Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4`); conviene verificar la ruta al descargar.
- Estado del proyecto: autor independiente no afiliado a Tenstorrent; las marcas Wormhole, Blackhole y Tensix son de Tenstorrent Inc.
- Disponibilidad: 45 descargas y 1 like en la fecha de la informacion, lo que indica adopcion muy baja y ausencia de validacion comunitaria extensa.
- Repositorio de gran tamaño (23,6 GB) y actualizado recientemente (2026-12-24), lo que puede implicar cambios en el formato empaquetado entre versiones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Pipeline de cuantizacion GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4/blob/main/BENCHMARKS.md
