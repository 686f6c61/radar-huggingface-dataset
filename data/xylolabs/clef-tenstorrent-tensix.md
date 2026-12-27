# Xylolabs/clef-Tenstorrent-Tensix

## Resumen

Clef for Tenstorrent Tensix es una cuantizacion del modelo Cloudflare/clef preparada por Xylolabs para ejecutarse en aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo base es un modelo de clasificacion de texto y toma de decisiones publicado por Cloudflare; esta variante se distribuye con pesos empaquetados en tiles Tensix y cuantizacion en block floating point (bfloat4_b y bfloat8_b), lo que reduce el peso del repositorio a 23,371 GB en formato empaquetado.

La relevancia de esta ficha radica en que permite ejecutar un modelo de clasificacion y decision en hardware alternativo a las GPU convencionales, con metricas de rendimiento y consumo energetico medidas sobre TT-QuietBox 2 con Blackhole p300c. Soporta ingles y coreano, se publica bajo licencia Apache 2.0 y requiere codigo personalizado (tensix-runner y tensix-kernels) para su despliegue.

No se dispone de datos sobre el numero de parametros del modelo base ni sobre la longitud de contexto maxima. La unica referencia a contexto aparece en la evaluacion de calidad: el calculo de divergencia KL se hace sobre 44 registros y 55 preguntas con longitudes entre 152 y 16.384 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cloudflare/clef; pesos empaquetados en tiles Tensix) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (evaluado hasta 16.384 tokens en la comparativa KL) |
| Tipos de cuantizacion | block floating point: bfloat4_b (MLP) y bfloat8_b (attention y DeltaNet); resto en bf16 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpeta bfp4-packed/); desempaquetado a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Cloudflare/clef, un modelo de clasificacion de texto (pipeline text-classification) orientado a decision. La model card menciona modulos de attention y DeltaNet en la politica de cuantizacion, aunque no detalla la arquitectura completa del modelo base. El proceso de cuantizacion emplea block floating point en dos precisiones: bfloat4_b para las capas MLP y bfloat8_b para attention y DeltaNet, manteniendo el resto de tensores en bf16.

La calidad de la cuantizacion se mide mediante divergencia KL media frente a BF16 sobre las distribuciones de opciones permitidas, con un valor de 0,00939 sobre 44 registros (55 preguntas, entre 152 y 16.384 tokens). En hardware Blackhole, la generacion greedy-32 coincide con transformers en 32 de 32 casos y el PCC por capa es igual o superior a 0,999992 en configuraciones de 1, 2 y 4 chips. No se proporcionan datos de entrenamiento, tokens vistos ni uso de RLHF o DPO para el modelo base.

## Capacidades

- Clasificacion de texto y toma de decisiones sobre opciones permitidas (decision-model).
- Generacion de texto en modo greedy validada contra la implementacion de transformers (32/32 coincidencias).
- Procesamiento multilingue limitado a ingles y coreano.
- Ejecucion nativa en NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante tensix-runner y tensix-kernels.
- Cuantizacion y desempaquetado de pesos a BF16 mediante la herramienta tensix-bfp-gptq.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Clasificacion de texto en produccion sobre hardware Tenstorrent: el modelo se ejecuta como pipeline text-classification en NPU Blackhole o Wormhole, evitando el uso de GPU y aprovechando el consumo medido de 77,6 W a 1 chip.
- Enrutamiento de decisiones con opciones permitidas: dado que la evaluacion mide distribuciones sobre opciones permitidas, encaja en tareas de seleccion entre alternativas discretas, como etiquetado de categorias o filtrado de contenido.
- Inferencia de bajo consumo energetico en despliegues locales: los datos reportan 4,116 J/token con 1 chip y 4,819 J/token con 2 chips, adecuado para entornos con restricciones termicas o electricas.
- Evaluacion de cuantizacion en entornos de investigacion: el repositorio incluye BENCHMARKS.md con KL frente a BF16, util para estudiar el impacto de bfloat4_b y bfloat8_b en modelos de clasificacion.
- Despliegue escalado en TT-QuietBox 2: la configuracion de 4 chips alcanza 2.094,75 tok/s en prefill pp512 y 48,42 tok/s sostenidos en decode, para cargas de clasificacion con mayor concurrencia.
- Atencion en ingles y coreano: el soporte bilingue permite tareas de clasificacion en ambos idiomas sin modelos separados.
- Integracion en pipelines con agentes de codigo: la model card incluye un prompt de inicio rapido para que un agente de codigo ejecute el modelo en tensix-runner.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos medidos son de calidad de cuantizacion y rendimiento en hardware:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 (44 registros, 55 preguntas, 152-16.384 tokens) | 0,00939 |
| Coincidencia greedy-32 frente a transformers | 32/32 |
| PCC por capa (1c/2c/4c) | >= 0,999992 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decode trazado simple, MTP desactivado):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1 | 972,41 | 18,39 | 18,03 | 18,86 | 77,6 | 4,116 |
| bfp4-packed/ | 2 | 1.426,32 | 28,48 | 28,06 | 29,81 | 143,6 | 4,819 |
| bfp4-packed/ | 4 | 2.094,75 | 45,60 | 44,98 | 48,42 | 271,3 | 5,602 |

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole); no se indica soporte para GPU convencionales.
- Tamano de pesos empaquetados: 23,371 GB en bfp4-packed/.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c en TT-QuietBox 2, con limite de placa de 180 W.
- Software: tensix-runner (fuente del 15-12-2026 para 1c y del 17-12-2026 para 2c/4c), tensix-kernels (fuente del 14-12-2026) y TT-NN 0.83.0.
- Despliegue: descarga con hf download incluyendo bfp4-packed/*; ejecucion con tensix-runner run; desempaquetado a BF16 con python -m tensix_bfp.packed unpack.
- Rendimiento: de 18,39 a 48,42 tok/s en decode segun numero de chips; prefill de 972,41 a 2.094,75 tok/s en pp512.
- No se proporcionan datos de VRAM ni de ejecucion en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-Tenstorrent-Tensix | no disponible | no disponible | Tenstorrent Tensix (Wormhole, Blackhole) | apache-2.0 | Hugging Face |
| Cloudflare/clef (modelo base) | no disponible | no disponible | GPU/CPU segun formato original | apache-2.0 | Hugging Face |
| Otras cuantizaciones de Cloudflare/clef | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone del modelo base Cloudflare/clef como referencia directa; no se han encontrado en la informacion proporcionada otros modelos comparables de la misma categoria o tamano.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia KL media de 0,00939 frente a BF16; puede afectar a la precision en tareas de clasificacion sensibles.
- Requiere hardware Tenstorrent Tensix y codigo personalizado (tensix-runner, tensix-kernels); no es ejecutable en flujos estandar de transformers, vLLM, llama.cpp ni Ollama.
- Idiomas limitados a ingles y coreano.
- No se documentan parametros, contexto maximo ni datos de entrenamiento del modelo base, lo que dificulta estimar su calidad fuera de la evaluacion KL proporcionada.
- El modelo base es de clasificacion y decision; no se documentan capacidades generativas generales, tool calling ni razonamiento multi-paso.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las mediciones de rendimiento corresponden a versiones concretas de software (TT-NN 0.83.0 y commits de diciembre de 2026), por lo que pueden variar con actualizaciones.
- Licencia Apache 2.0: permite uso comercial, pero las modificaciones se documentan en NOTICE y los scripts auxiliares estan bajo CODE_LICENSE.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/clef-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks: ./BENCHMARKS.md (en el repositorio del modelo)
