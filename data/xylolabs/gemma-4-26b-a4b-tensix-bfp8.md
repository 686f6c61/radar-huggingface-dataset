# Xylolabs/gemma-4-26B-A4B-Tensix-BFP8

## Resumen

`Xylolabs/gemma-4-26B-A4B-Tensix-BFP8` es una cuantizacion de los pesos de `google/gemma-4-26B-A4B` realizada por Xylolabs para acelerar la inferencia en las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo emplea formatos de bloque en coma flotante propietarios del hardware (`bfloat8_b` y `bfloat4_b`) sobre los pesos de atencion, MLP y expertos enrutados, manteniendo el resto en `bf16`, y almacena los tensores como tiles Tensix empaquetados para su carga directa con `tensix-runner`.

La relevancia de esta publicacion radica en que demuestra que un modelo MoE multimodal de 26B parametros totales y 4B activos puede ejecutarse en hardware especializado no-GPU con una perdida de calidad muy baja: la variante BFP8 reporta una KL media de 0.00268 frente a BF16 sobre 8.184 posiciones de texto en ingles y coreano, y la variante BFP4 de 0.04541. El repositorio ocupa 44,0 GB e incluye dos carpetas independientes (`bfp8-packed/` y `bfp4-packed/`), con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base MoE multimodal segun el identificador 26B-A4B) |
| Parametros totales | no disponible de forma verificada (el recuento de parametros de Hugging Face figura como no verificado) |
| Parametros activos | no disponible de forma verificada |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) para atencion, MLP y expertos enrutados; resto en `bf16` |
| Idiomas soportados | no disponibles (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); no son safetensors estandar pese a la etiqueta del repo |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B` es un modelo MoE multimodal de la familia Gemma 4, con 26B parametros totales y 4B activos segun la nomenclatura del identificador. Xylolabs no reentrena el modelo: aplica una cuantizacion de bloque en coma flotante (BFP) disenada para las unidades Tensix de Tenstorrent, donde los pesos se organizan en tiles de 32x32 con un exponente compartido por bloque y mantisa de 8 o 4 bits. La cuantizacion se aplica a los pesos de atencion, MLP y expertos enrutados, mientras que el resto de tensores permanece en `bf16`.

Los pesos resultantes se empaquetan en formato nativo de TT-NN y se cargan mediante `tensix-runner` (requiere el commit `e4361257` o posterior) sobre TT-NN 0.83.0. Tambien es posible desempaquetarlos a BF16 con la herramienta `tensix-bfp-gptq` para inspeccion o conversion. La validacion de calidad se realiza midiendo la divergencia KL respecto a BF16 sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano, con un limite de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto y razonamiento en el modelo base (capacidades heredadas de Gemma 4, no verificadas en esta cuantizacion).
- Procesamiento de imagen y texto segun el pipeline declarado (`image-text-to-text`), aunque la torre de vision no se ejecuta todavia en el dispositivo Tensix.
- Ejecucion en NPU Tensix (Wormhole y Blackhole) con decodificacion eager y sin MTP en las mediciones publicadas.
- Soporte de cuantizacion BFP8 y BFP4 con perdida de calidad medida frente a BF16.
- Compatibilidad con `tensix-runner` y desempaquetado a BF16 mediante `tensix-bfp-gptq`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking ni audio.

## Casos de uso

- Inferencia de texto en NPU Tenstorrent: despliegue del modelo en placas Wormhole o Blackhole (por ejemplo TT-QuietBox 2) usando `tensix-runner` con la carpeta `bfp8-packed/`, aprovechando el bajo consumo medido (45,6 W en decodificacion con BFP4) frente a GPUs equivalentes.
- Servicio de chat de baja latencia en hardware de bajo consumo: con un prefill de 1.719 tok/s (pp512) y 19,0 tok/s de decodificacion en Blackhole con BFP4, es adecuado para asistentes interactivos en entornos donde la potencia electrica es una restriccion.
- Evaluacion de cuantizacion en produccion: la carpeta BFP8, con KL media de 0.00268, permite validar pipelines de cuantizacion BFP frente a BF16 antes de adoptar BFP4 en despliegues reales.
- Investigacion en hardware especializado: sirve como referencia reproducible para estudiar el impacto de formatos block-floating-point en modelos MoE multimodales sobre silicio Tensix.
- Prototipado de aplicaciones multimodal en texto: aunque la torre de vision no corre en el dispositivo, el pipeline `image-text-to-text` permite preparar flujos que se completaran cuando se habilite la vision en Tensix.
- Desempaquetado y reutilizacion de pesos: mediante `tensix-bfp-gptq` se pueden recuperar los pesos en BF16 para fine-tuning, analisis o conversion a otros formatos de despliegue.
- Benchmarking de infraestructura: las mediciones publicadas (pp512, tg128, profundidad 4096) permiten comparar el rendimiento de TT-QuietBox 2 frente a alternativas GPU en cargas de decodificacion autoregresiva.

## Benchmarks y rendimiento

Calidad de cuantizacion (KL media frente a BF16 sobre 8.184 posiciones de ingles y coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | atencion, MLP y expertos enrutados en `bfloat4_b`; resto `bf16` | 17,926 | 0,04541 |
| `bfp8-packed/` | atencion, MLP y expertos enrutados en `bfloat8_b`; resto `bf16` | 30,168 | 0,00268 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decodificacion eager sin MTP, relojes de fabrica, media de 3 ejecuciones):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1.719 | 297,9 | 19,0 | 17,7 | 45,6 |

No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole); no esta pensado para ejecucion directa en GPU.
- Almacenamiento: 44,0 GB para el repositorio completo; 17,926 GB para `bfp4-packed/` y 30,168 GB para `bfp8-packed/`.
- Memoria del dispositivo: no se especifica el requisito exacto de memoria de la NPU; las mediciones se realizaron en un unico chip Blackhole de una placa p300c.
- GPU consumer: no aplica; los pesos estan en formato de tiles Tensix y requieren `tensix-runner` o desempaquetado previo a BF16.
- Software: `tensix-runner` commit `e4361257` o posterior, TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0.
- Latencia y throughput medidos: primer token en 297,9 ms con prompt de 512 tokens; 19,0 tok/s de decodificacion a batch 1 y 17,7 tok/s a profundidad 4096 (BFP4 en Blackhole).
- Consumo: 45,6 W en decodificacion con BFP4.
- Opciones de despliegue: `tensix-runner` para ejecucion en dispositivo; `tensix-bfp-gptq` para desempaquetar a BF16 y usar con otros runtimes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-26B-A4B-Tensix-BFP8` | no verificado (base 26B-A4B) | no disponible | KL 0,00268 (BFP8) / 0,04541 (BFP4) | Apache 2.0 | Hugging Face, 185 descargas, 1 like |
| `Xylolabs/gemma-4-26B-A4B-Tensix-BFP4` (carpeta `bfp4-packed/`) | no verificado | no disponible | KL 0,04541 | Apache 2.0 | Incluida en el mismo repositorio |
| `google/gemma-4-26B-A4B` (modelo base) | 26B totales / 4B activos segun identificador | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar ni de comparativas con otros modelos cuantizados para Tensix en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no son safetensors estandar: estan empaquetados como tiles Tensix y requieren `tensix-runner` o desempaquetado previo con `tensix-bfp-gptq`.
- La torre de vision no se ejecuta todavia en el dispositivo Tensix; las mediciones publicadas son solo con prompts de texto.
- El recuento de parametros de Hugging Face figura como no verificado; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir de el.
- La evaluacion de calidad KL se limita a 8.184 posiciones de ingles y coreano; no hay datos para otros idiomas ni para tareas de razonamiento o codigo.
- La cuantizacion BFP4 introduce una divergencia KL de 0,04541 frente a BF16, aproximadamente 17 veces mayor que BFP8; conviene validar la tarea concreta antes de usarla en produccion.
- El modelo se distribuye bajo Apache 2.0 segun la model card, pero los cambios respecto al modelo base se documentan en `NOTICE`; es responsabilidad del usuario revisar las condiciones del modelo base de Google.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: `BENCHMARKS.md` (en el propio repositorio de Hugging Face)
