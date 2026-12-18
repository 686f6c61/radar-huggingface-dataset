# Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8 es una cuantizacion del modelo Qwen/Qwen2.5-14B-Instruct preparada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo empaqueta los pesos en mosaicos Tensix con precision block-floating-point (bfloat8_b y bfloat4_b), de modo que la inferencia pueda ejecutarse directamente sobre las NPU de Tenstorrent mediante tt-metal, TT-NN y tt-forge, sin pasar por GPUs convencionales.

La relevancia de esta ficha radica en que cubre una alternativa de hardware abierta a las GPU: el repositorio ofrece dos variantes empaquetadas, bfp4-packed (13,764 GB) y bfp8-packed (17,161 GB), con metricas de divergencia KL frente a BF16 (0,10044 y 0,00248 respectivamente) y datos de rendimiento medidos en un TT-QuietBox 2 con un chip Blackhole. El modelo base es un transformer denso de 14.000 millones de parametros con ventana de contexto de 32.768 tokens, licencia Apache 2.0 y soporte multilingue amplio en el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-14B-Instruct) |
| Parametros totales | 14B (modelo base Qwen2.5-14B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | Block-floating-point: bfloat8_b (bfp8-packed) y mezcla bfloat4_b/bfloat8_b/bf16 (bfp4-packed) |
| Idiomas soportados | en (etiqueta del repo); el modelo base Qwen2.5-14B-Instruct soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en mosaicos Tensix (un directorio por precision) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del transformer denso Qwen2.5-14B-Instruct. Xylolabs aplica un esquema de cuantizacion block-floating-point orientado a los mosaicos Tensix de Tenstorrent: en bfp8-packed se cuantizan atencion y MLP a bfloat8_b dejando el resto en bf16; en bfp4-packed se cuantizan las proyecciones gate/up del MLP a bfloat4_b, atencion y down del MLP a bfloat8_b, y el resto permanece en bf16. Los pesos resultantes se empaquetan como mosaicos Tensix listos para tt-metal/TT-NN.

La evaluacion de la cuantizacion se realiza midiendo la divergencia KL frente a BF16 sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). El resultado es 0,00248 para bfp8-packed y 0,10044 para bfp4-packed. En Blackhole, la coincidencia greedy-32 con transformers es de 32/32 y la PCC por capa es >= 0,999974. No se dispone de informacion sobre los datos de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas heredados del modelo base Qwen2.5-14B-Instruct.
- Razonamiento, codigo y matematicas propias del modelo base (no se detallan capacidades adicionales en la model card).
- Inferencia nativa sobre NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal, TT-NN y tt-forge.
- Ejecucion con tensix-runner y tensix-kernels; soporte de decodificacion trazada (plain traced decode) con MTP desactivado en las mediciones publicadas.
- Desempaquetado a BF16 con tensix-bfp-gptq para reutilizar los pesos en otros entornos.
- No se mencionan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de Qwen2.5-14B-Instruct sobre TT-QuietBox 2 o tarjetas Blackhole/Wormhole usando bfp8-packed (17,161 GB) o bfp4-packed (13,764 GB) con tensix-runner, evitando dependencias de GPU NVIDIA.
- Servicio de generacion de texto en ingles con contexto de 32.768 tokens: el modelo base permite conversaciones multi-turno y resumen de documentos largos, y la variante bfp8 mantiene una divergencia KL de 0,00248 frente a BF16.
- Evaluacion de cuantizacion block-floating-point: util para investigadores que comparan bfp4 frente a bfp8 en NPU Tensix usando las metricas KL y los datos de rendimiento publicados.
- Prototipado en entornos de bajo consumo: en Blackhole p300c con limite de 180 W, bfp4-packed alcanza 27,89 tok/s sostenidos con 2,809 J/tok, adecuado para despliegues con restricciones energeticas.
- Flujos de investigacion en hardware abierto: el empaquetado en mosaicos Tensix y el codigo de tensix-bfp-gptq permiten reproducir y extender el pipeline de cuantizacion para otros modelos.
- Desempaquetado a BF16 para reutilizacion: mediante tensix-bfp-gptq se pueden recuperar los pesos en BF16 y emplearlos en pipelines de transformers fuera de Tenstorrent.
- Benchmarking de kernels Tensix: el repositorio publica cifras de prefill (pp512) y decode (tg128, d4096) que sirven como referencia para optimizar tensix-kernels.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de 180 W, batch 1, decodificacion trazada simple (MTP desactivado), tensix-runner ce67aea, tensix-kernels 02d7470 y TT-NN 0.83.0:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 2.176,35 | 28,08 | 25,81 | 27,89 | 78,3 | 2,809 |
| bfp8-packed | 1 | 1.881,53 | 22,55 | 21,73 | 23,46 | 70,3 | 2,996 |

Calidad de cuantizacion:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| bfp4-packed | MLP gate/up bfloat4_b; atencion y MLP down bfloat8_b; resto bf16 | 13,764 | 0,10044 |
| bfp8-packed | Atencion y MLP bfloat8_b; resto bf16 | 17,161 | 0,00248 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/VRAM equivalente: no aplica GPU; el modelo se ejecuta en NPU Tenstorrent Tensix. El tamano empaquetado es de 13,764 GB (bfp4) y 17,161 GB (bfp8) por copia de pesos.
- GPU recomendadas: no aplica; el formato esta pensado para Tenstorrent Wormhole y Blackhole.
- Cabe en consumer GPU: no disponible; el repositorio no documenta ejecucion en GPU consumer y el formato de mosaicos Tensix no es directamente compatible con CUDA.
- Opciones de despliegue: tensix-runner con tensix-kernels sobre TT-NN 0.83.0 (Blackhole p300c); descarga via `hf download`; desempaquetado a BF16 con tensix-bfp-gptq para transformers.
- Latencia y throughput: en Blackhole p300c con 1 chip, bfp4-packed alcanza 2.176,35 tok/s de prefill (pp512), 28,08 tok/s de decode tg128 y 27,89 tok/s sostenidos, con 2,809 J/tok; bfp8-packed obtiene 1.881,53 tok/s de prefill, 22,55 tok/s en tg128 y 23,46 tok/s sostenidos, con 2,996 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8 | 14B | 32.768 | safetensors Tensix (bfp8/bfp4), NPU Tenstorrent | Apache 2.0 | Hugging Face, 93 descargas |
| Qwen/Qwen2.5-14B-Instruct | 14B | 32.768 | safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face (modelo base) |
| Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP4 (misma familia) | 14B | 32.768 | safetensors Tensix bfp4, NPU Tenstorrent | Apache 2.0 | Incluido en el mismo repositorio |

La comparativa con otras cuantizaciones (GGUF, AWQ, GPTQ) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia frente a BF16: KL media de 0,00248 en bfp8 y 0,10044 en bfp4; la variante bfp4 es notablemente mas agresiva.
- El repositorio etiqueta el idioma como `en`, aunque la evaluacion KL incluye coreano; el soporte multilingue del modelo base no esta verificado en esta cuantizacion.
- Hardware muy especifico: requiere NPU Tenstorrent Tensix (Wormhole/Blackhole) y el stack tt-metal/TT-NN; no es ejecutable directamente en GPU NVIDIA o AMD.
- Las cifras de rendimiento publicadas corresponden a un Blackhole p300c con limite de 180 W y batch 1; no hay datos para otros chips o configuraciones.
- El proyecto es independiente y no esta afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son los heredados del modelo base Qwen2.5-14B-Instruct.
- Licencia Apache 2.0: permite uso comercial, con la obligacion de conservar avisos y NOTICE de modificaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
