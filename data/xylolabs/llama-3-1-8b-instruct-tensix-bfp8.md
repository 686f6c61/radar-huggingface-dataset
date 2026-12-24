# Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8

## Resumen

Llama-3.1-8B-Instruct-Tensix-BFP8 es una exportacion cuantizada en bloque (block floating point) del modelo meta-llama/Llama-3.1-8B-Instruct, preparada por Xylolabs para ejecutarse en NPUs Tenstorrent Tensix (Blackhole y Wormhole). El objetivo no es mejorar el modelo base, sino empaquetar sus pesos en formatos `bfloat8_b` y `bfloat4_b` con disposicion de tiles compatible con `tt-metal`/`ttnn`, de modo que un transformer de 8B parametros pueda correr de forma eficiente sobre aceleradores Tenstorrent en lugar de GPUs convencionales.

El repositorio ofrece dos variantes: `bfp8-packed/` (atencion y MLP en `bfloat8_b`, resto en `bf16`, unos 9,5 GB) y `bfp4-packed/` (MLP gate/up en `bfloat4_b`, atencion, MLP down y LM head en `bfloat8_b`, resto en `bf16`, unos 7,2 GB). Ambas conservan la interfaz de chat instruct del modelo base de Meta y su licencia Llama 3.1.

Es relevante ahora porque muestra una via practica de servir un modelo instructivo de 8B parametros sobre hardware no-GPU (TT-QuietBox 2 con Blackhole p300c), con benchmarks publicados de precarga y decodificacion, y porque permite volver a desempaquetar a `bf16` para usarlo en Transformers, sin quedar atado al ecosistema Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Llama 3.1 8B (pesos empaquetados por tiles en block-floating-point) |
| Parametros totales | 8B (modelo base); recuento de parametros sin verificar en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | block floating point: `bfloat8_b` y `bfloat4_b` segun capa (ver carpetas); mezcla con `bf16` |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors empaquetados por tiles en `bfp8-packed/` y `bfp4-packed/`; desempaquetables a `bf16` |
| Tamano del repositorio | 15,6 GB |
| Tamano de cada variante | `bfp4-packed/` 7,163 GB; `bfp8-packed/` 9,535 GB |
| Libreria | transformers (tras desempaquetar a bf16); `tensix-runner` v0.2.0 o superior para ejecucion nativa |

## Arquitectura y entrenamiento

La ficha cubre los pesos del modelo base meta-llama/Llama-3.1-8B-Instruct. Segun la model card del propio autor, esta es una **exportacion cuantizada** (etiqueta `base_model_relation: quantized`) y funciona como un **modelo derivado** de aquel: no hay un reentrenamiento documentado en la informacion disponible. El proceso de cuantizacion se lleva a cabo con la herramienta `tensix-bfp-gptq` (del repositorio github.com/XylolabsInc/tensix-bfp-gptq) y produce pesos en block-floating-point empaquetados en tiles compatibles con `tt-metal`/`ttnn` y `tt-forge`; la conversión parece ser de tipo GPTQ/block-floating-point, sin que se detallen en la informacion disponible los hiperparametros exactos, el número de tokens de calibración ni la composición del dataset de calibración.

Respecto a las innovaciones tecnicas, el punto diferencial es el formato `bfloat8_b` (8 bits con exponente compartido por bloque) y `bfloat4_b` (4 bits con exponente compartido por bloque), y una asignacion selectiva de precision por capa: en `bfp4-packed/` solo las capas MLP gate y up usan 4 bits, mientras atencion, MLP down y LM head se mantienen en `bfloat8_b`, y el resto en `bf16`. Se reporta una degradacion media de KL de 0,02282 para `bfp4-packed/` y 0,00085 para `bfp8-packed/`, medida sobre 16.056 posiciones en ingles y coreano (WikiText-2 y Wikipedia en coreano). La documentacion menciona la ejecucion con `--kernels` trazados en ttnn 0.83.0 y paralelismo tensor (TP2 / TP4) sobre chips Blackhole p300c.

## Capacidades

- Generacion de texto y conversacion instructiva: hereda del modelo base las capacidades de chat de Llama-3.1-8B-Instruct, con formato de roles y etiquetas think si el base las incluye.
- Razonamiento y matematicas basicas al nivel propio de un modelo de 8B, sin garantia de rendimiento igual al original tras la cuantizacion a 4/8 bits.
- Generacion de codigo y respuesta a prompts tecnicos, condicionada por la precision de pesos (ver limitaciones de calidad).
- Multilingue limitado: la model card declara en, de, fr, it, pt, hi, es, th; el modelo base de Llama 3.1 tambien esta preparado para esos idiomas.
- Integracion con herramientas (tool calling/function calling): no se documenta explicitamente en la ficha, aunque es una capacidad del modelo base; se puede usar si se cumple el formato de chat original.
- Razonamiento multi-paso y comportamiento de agente: no documentado; depende de las capacidades del modelo base.
- Inferencia sobre NPUs Tenstorrent via `tensix-runner` (v0.2.0+) y ejecucion en Transformers tras desempaquetar a `bf16`.

## Casos de uso

- Despliegue en hardware Tensix/Blackhole: servir un modelo instructivo de 8B sobre TT-QuietBox 2 o tarjetas Blackhole p300c sin depender de GPUs NVIDIA; la model card aporta cifras de throughput (hasta 114,31 tokens/s en `bfp4-packed` con 4 chips y d4096=102,41) para dimensionar el servicio.
- Experimentacion de investigacion en cuantizacion block-floating-point: usar `bfp8-packed` y `bfp4-packed` como casos controlados (primeras capas en 8 bits, MLP gate/up en 4 bits) para comparar degradacion KL y throughput.
- Evaluacion y perfilado de rendimiento en NPUs: reproducir los benchmarks de la model card (pp512, tg128, d4096, J/tok) con `tensix-runner` y comparar TP1/TP2/TP4 para decidir topologias de despliegue.
- Inferencia de texto en entornos con restricciones de consumo: la model card reporta 91,2 W a 60,67 tok/s en `bfp4-packed` con 1 chip, lo que permite integrar asistentes de 8B en cajas de bajo consumo.
- Prototipado de chatbots y asistentes multilingues en ingles/espanol/aleman/frances, usando el modelo desempaquetado a `bf16` con Transformers y cuantizando luego para despliegue en la plataforma objetivo.
- Evaluacion de calidad de cuantizacion en produccion: comparar `bfp8-packed` (KL 0,00085) frente a `bfp4-packed` (KL 0,02282) segun tolerancia a degradacion, para flujos de resumen, generacion de codigo o RAG simple.
- Generacion de texto batch en entornos de investigacion: con la opcion de volver a `bf16` (`python -m tensix_bfp.packed unpack`) se puede usar el mismo modelo en pipelines estandar de Hugging Face transformers y luego cuantizar para el hardware destino.

## Benchmarks y rendimiento

Rendimiento publicado en la model card sobre Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode plano, `--kernels` trazados, ttnn 0.83.0):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.689 | 60,67 | 57,86 | 91,2 | 1,325 |
| `bfp4-packed/` | 2 (TP2) | 3.630 | 83,80 | 80,26 | 148,3 | 1,420 |
| `bfp4-packed/` | 4 (TP4) | 8.335 | 114,31 | 102,41 | 245,8 | 2,019 |
| `bfp8-packed/` | 1 | 3.153 | 49,35 | 49,31 | 88,7 | 1,568 |
| `bfp8-packed/` | 2 (TP2) | 3.848 | 77,30 | 66,96 | 150,6 | 1,710 |
| `bfp8-packed/` | 4 (TP4) | 7.035 | 104,48 | 94,34 | 246,9 | 2,242 |

Calidad de cuantizacion (KL media sobre 16.056 posiciones en ingles y coreano, WikiText-2 y Wikipedia en coreano):

| Variante | Precision | Tamano (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | MLP gate/up `bfloat4_b`; atencion, MLP down y LM head `bfloat8_b`; resto `bf16` | 7,163 | 0,02282 |
| `bfp8-packed/` | atencion y MLP `bfloat8_b`; resto `bf16` | 9,535 | 0,00085 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/tamano en pesos: `bfp4-packed` ocupa 7,163 GB y `bfp8-packed` 9,535 GB en disco; el repo completo pesa 15,6 GB. La inferencia nativa requiere NPUs Tenstorrent Tensix (Blackhole p300c o Wormhole) con `tensix-runner` v0.2.0 o superior y `ttnn` 0.83.0.
- Configuracion de hardware evaluada: 1, 2 (TP2) y 4 (TP4) chips Blackhole p300c sobre TT-QuietBox 2.
- GPU convencionales: la ficha no documenta ejecucion en CUDA; solo es posible tras desempaquetar los pesos a `bf16` (requiere mas memoria: 8B en bf16, aprox. 16 GB o mas con overhead de KV cache y runtime) y ejecutar con Transformers u otro backend compatible, con una calidad ya degradada por la cuantizacion a bfp4/bfp8.
- Opciones de despliegue: `tensix-runner` (flujo oficial del autor) y `transformers` tras desempaquetar con `tensix_bfp.packed unpack`. No se documenta integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: en `bfp4-packed` con 1 chip, 60,67 tok/s en tg128 d0, 57,86 tok/s en d4096, 3.689 tok/s en pp512; en `bfp8-packed` con 4 chips, 104,48 tok/s en tg128 d0 y 94,34 en d4096. Consumo entre 88,7 W y 246,9 W segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8 (esta ficha) | 8B (base) | no disponible | llama3.1 | Hugging Face, cuantizado para NPUs Tenstorrent | Dos variantes bfp4/bfp8, enfocado a Blackhole/Wormhole |
| meta-llama/Llama-3.1-8B-Instruct | 8B | no disponible en la ficha | llama3.1 | Hugging Face, pesos bf16 | Modelo base oficial, sin cuantizzacion para Tensix |
| Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix (referenciado en la model card) | 8B (base) | no disponible | llama3.1 | Hugging Face | Nombre de exportacion alternativo citado en los comandos de descarga |
| Llama 3.1 8B en formatos GGUF/AWQ/GPTQ comunitarios | 8B (base) | variado | llama3.1 | Hugging Face | Ecosistema GPU/CPU, no destinados a NPUs Tenstorrent |

No se dispone de modelos equivalentes en el mismo ecosistema Tenstorrent con datos de benchmarks comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL media de 0,02282 en `bfp4-packed` frente a 0,00085 en `bfp8-packed`; la calidad de respuestas en tareas sensibles puede bajar.
- Requiere `tensix-runner` v0.2.0 o superior para el formato nativo; sin esa herramienta hay que desempaquetar a `bf16` y perder la ventaja de tamano.
- No hay resultados de MMLU, HumanEval o GSM8K en la informacion disponible; no se puede garantizar rendimiento de calidad equivalente al modelo base.
- El repositorio no documenta la longitud de contexto efectiva; para Llama 3.1 base se espera 128k en la documentacion del autor del modelo base, pero esta ficha no lo confirma y no se debe asumir sin verificar.
- La licencia Llama 3.1 community puede restringir el uso comercial segun el documento de licencia y la Acceptable Use Policy; revisar `LICENSE` y `USE_POLICY.md` antes de desplegar.
- El autor (Xylolabs) es un proyecto comunitario independiente; la model card indica que no esta afiliado, respaldado ni patrocinado por Tenstorrent.
- La model card declara 8 idiomas, pero el modelo no garantiza el mismo rendimiento fuera de ingles; la calibracion reportada usó textos en ingles y coreano.
- Riesgo de alucinacion propio de un modelo de 8B instructivo, especialmente en tareas de codigo o matemáticas cuando los pesos estan en `bfloat4_b`.
- La informacion sobre soporte de tool calling, agentes y contexto largo no está documentada en el repositorio; cualquier uso en produccion debe validarse empíricamente.
- No hay resultados publicados de latencia en GPUs convencionales; el hardware de referencia es exclusivamente Blackhole/Wormhole.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Guía de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks referenciado (BENCHMARKS.md): no disponible como URL directa en la informacion proporcionada
- Licencia y politicas (LICENSE, USE_POLICY.md, NOTICE): en el repositorio de Hugging Face
