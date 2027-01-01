# Xylolabs/Spark-X2.6-4B-Tensix-BFP8

## Resumen
Spark-X2.6-4B-Tensix-BFP8 es una version cuantizada del modelo XHToken/Spark-X2.6-4B, publicada por Xylolabs, orientada especificamente a aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El repositorio distribuye pesos en formato block-floating-point (bfloat8_b y bfloat4_b) preparados para el stack software de Tenstorrent (tt-metal, ttnn, tt-forge) y para el runtime tensix-runner.

El modelo base es un modelo de generacion de texto de 4B de parametros (segun el nombre del repositorio; el recuento de parametros figura como no verificado en la informacion disponible) con soporte para ingles y chino. La variante BFP8 cuantiza las capas MLP y de atencion a bfloat8_b manteniendo el resto en bf16, con una divergencia media de 0,00091 de KL respecto al modelo BF16.

Su relevancia es practica: permite ejecutar un modelo de 4B en hardware NPU de Tenstorrent con un consumo medido de 63,2 W y un throughput de decodificacion de ~45-48 tok/s en un chip Blackhole p300c, abriendo la inferencia local sobre aceleradores que no son GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de la arquitectura del modelo base no disponibles) |
| Parametros totales | ~4B segun el nombre del modelo; recuento sin verificar en la informacion disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (BFP8) y bfloat4_b (BFP4), block-floating-point; el resto de capas en bf16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion block-floating-point para Tenstorrent Tensix) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento del base XHToken/Spark-X2.6-4B. En la variante BFP8, las capas MLP y de atencion se almacenan en bfloat8_b y el resto de los tensores permanece en bf16. El repositorio separa cada formato en su propia carpeta (bfp8/ y bfp4/), de modo que el usuario descarga solo la variante deseada.

Segun la model card, la cuantizacion BFP8 fue evaluada con una divergencia media de KL de 0,00091 frente al modelo BF16, calculada sobre 16.288 posiciones de texto en ingles y coreano (test de WikiText-2 y Wikipedia en coreano). La BFP4 presenta una divergencia de KL de 0,06221. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones arquitectonicas especificas del mismo.

## Capacidades
- Generacion de texto autoregresiva en ingles y chino.
- Cuantizacion optimizada para NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante el stack tt-metal, ttnn y tt-forge.
- Ejecucion mediante el runtime tensix-runner y el entorno oTensix (nombre corto `spark-x2.6:4b`).
- Decodificacion trazada (traced) con coincidencia exacta 32/32 en modo greedy entre eager y traced.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso
- Inferencia local en aceleradores Tenstorrent: desplegar el modelo en una placa Wormhole o Blackhole usando tensix-runner, aprovechando el formato BFP8 para reducir huella y consumo (63,2 W medidos en p300c).
- Generacion de texto en ingles y chino: usar el modelo como motor de completion o chat para aplicaciones bilingues en entornos con NPU en lugar de GPU.
- Servicio de bajo consumo energetico: con 1,307 J/tok medidos, es adecuado para despliegues sensibles al consumo en edge o servidores con restricciones termicas.
- Prototipado con oTensix: integracion del modelo (`spark-x2.6:4b`) en flujos de evaluacion y demos sobre hardware Tenstorrent.
- Investigacion en cuantizacion block-floating-point: comparar BFP8 y BFP4 en calidad (KL) y velocidad sobre el mismo modelo base.
- Pipelines de generacion de texto en produccion con contexto corto o medio: el modelo ofrece ~47 tok/s de decodificacion en chip unico, suficiente para completions interactivas.

## Benchmarks y rendimiento
La model card proporciona mediciones de velocidad y calidad de cuantizacion, no benchmarks de tareas (MMLU, HumanEval, GSM8K no disponibles).

| Metrica | BFP8 (`bfp8/`) | BFP4 (`bfp4/`) |
|---|---:|---:|
| Tamano empaquetado (GB) | 4,685 | 2,798 |
| KL media frente a BF16 | 0,00091 | 0,06221 |

Velocidad en un chip Tenstorrent Blackhole p300c (QuietBox 2, tensix-runner y tensix-kernels de 2026-12-21, decodificacion trazada de un usuario, mediana de 3 ejecuciones):

| Metrica | Valor |
|---|---:|
| pp512 (tok/s) | 4.096,63 |
| tg128 d0 (tok/s) | 47,06 |
| tg128 d4096 (tok/s) | 45,09 |
| tg512 (tok/s) | 48,33 |
| Consumo de placa | 63,2 W |
| Energia | 1,307 J/tok |

## Requisitos de hardware
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole). No es un despliegue orientado a GPU NVIDIA o AMD.
- Huella de pesos: 4,685 GB empaquetados en BFP8 y 2,798 GB en BFP4, segun la model card.
- VRAM estimada: no disponible (el modelo se ejecuta sobre NPU Tenstorrent, no sobre GPU).
- GPU recomendadas: no aplica; el repositorio esta cuantizado para Tensix.
- Despliegue: tensix-runner (rama/v0.4.0 de tensix-kernels), oTensix y el stack tt-metal/ttnn/tt-forge. La primera ejecucion compila los kernels y tarda mas.
- Latencia y throughput: 47,06 tok/s (tg128, d0) y 45,09 tok/s (d4096) en un chip Blackhole p300c con BFP8; la coincidencia eager-to-traced greedy es 32/32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Spark-X2.6-4B-Tensix-BFP8 | ~4B (sin verificar) | no disponible | Apache 2.0 | Tenstorrent Tensix |
| Spark-X2.6-4B-Tensix-BFP4 | ~4B (sin verificar) | no disponible | Apache 2.0 | Tenstorrent Tensix |
| XHToken/Spark-X2.6-4B (base) | ~4B (sin verificar) | no disponible | no disponible | GPU/generico |

No se dispone de modelos comparables de otros fabricantes con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias
- El recuento de parametros (4B) proviene del nombre del modelo y no esta verificado en la informacion disponible.
- La cuantizacion BFP4 introduce una divergencia de KL notablemente mayor (0,06221) que BFP8 (0,00091); para tareas sensibles a la calidad conviene usar BFP8.
- La evaluacion de KL cubre ingles y coreano; el modelo declara soporte para ingles y chino, por lo que la cobertura de evaluacion no coincide exactamente con los idiomas declarados.
- Requiere hardware Tenstorrent; no es directamente ejecutable en GPU convencional sin reconvertir los pesos.
- La primera ejecucion compila kernels y presenta mayor latencia inicial.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni longitud de contexto.
- Licencia Apache 2.0 permite uso comercial; los cambios respecto al modelo base se recogen en NOTICE.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tensix-BFP8
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Entorno oTensix: https://github.com/XylolabsInc/oTensix
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tensix-BFP8/blob/main/BENCHMARKS.md
