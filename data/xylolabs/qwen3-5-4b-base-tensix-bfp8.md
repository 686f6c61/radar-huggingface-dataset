# Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8

## Resumen

Qwen3.5-4B-Base-Tensix-BFP8 es una version cuantizada del modelo base Qwen/Qwen3.5-4B-Base, preparada por Xylolabs para ejecutarse sobre hardware Tenstorrent Tensix (arquitectura Blackhole, entre otras). El modelo conserva la arquitectura hibrida del Qwen3.5 base —redes DeltaNet con compuertas combinadas con mezcla dispersa de expertos (MoE)— y empaqueta los pesos en formatos de coma flotante por bloques propietarios de Tensix (`bfloat8_b` y `bfloat4_b`), lo que reduce el espacio en disco y se adapta a las unidades de computo matricial del acelerador.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B con capacidades de vision-lenguaje sobre aceleradores Tenstorrent, una alternativa a GPU NVIDIA para inferencia de bajo consumo. El repositorio ofrece dos carpetas: `bfp8-packed/` (7,258 GB empaquetados, KL media de 0,00072 frente a BF16) y `bfp4-packed/` (5,476 GB, KL media de 0,03398 sobre 8.188 posiciones de texto en ingles y coreano), con metricas de rendimiento en Blackhole p300c.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated Delta Networks (DeltaNet) + mezcla dispersa de expertos (MoE) sobre transformer |
| Parametros totales | No disponible (el ID indica 4B, sin verificar; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) en bloques Tensix; resto de tensores en BF16/FP32 |
| Idiomas soportados | El modelo base declara 201 idiomas y dialectos; la model card de la cuantizacion no detalla el subconjunto evaluado (KL medida en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; requieren `tensix-runner` (v0.4.0 o superior) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-4B-Base, que segun la model card upstream combina Gated Delta Networks con mezcla dispersa de expertos para obtener inferencia de alto rendimiento con baja latencia, y fue entrenado con fusion temprana de tokens multimodales (vision-lenguaje unificada). El entrenamiento del base incluye RL a escala en entornos con millones de agentes y cubre 201 idiomas y dialectos. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset.

Sobre esa base, Xylolabs aplica cuantizacion de coma flotante por bloques orientada a las celdas Tensix: en la carpeta BFP8, los tensores de atencion, DeltaNet y MLP se almacenan como `bfloat8_b` y el resto en BF16/FP32; en la carpeta BFP4, atencion, MLP y DeltaNet (excepto los parametros `a`/`b` de DeltaNet, que permanecen en `bfloat8_b`) se cuantizan a `bfloat4_b`. La fidelidad se mide con divergencia KL frente a BF16: 0,00072 (BFP8) y 0,03398 (BFP4) sobre 8.188 posiciones de texto en ingles y coreano.

## Capacidades

- Generacion de texto y razonamiento en modo base (pre-entrenado), orientado a fine-tuning, aprendizaje en contexto e investigacion.
- Capacidades de vision-lenguaje por herencia del base (pipeline `image-text-to-text`), con fusion temprana multimodal.
- Codigo, matematicas y agentes segun los benchmarks declarados del Qwen3.5 base.
- Soporte de tool calling y razonamiento multi-paso heredado del base; no detallado en la model card de la cuantizacion.
- Multilingue: 201 idiomas y dialectos declarados por el modelo base.
- Tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados para permitir LoRA/PEFT eficiente con la plantilla de chat oficial.
- Ejecucion sobre Tenstorrent Blackhole (TT-QuietBox 2, p300c) con `tensix-runner`, incluyendo trazado de decodificacion de texto y paralelismo tensor TP2/TP4 sobre `FABRIC_1D_RING`.

## Casos de uso

- Inferencia de bajo consumo en aceleradores Tenstorrent: desplegar el modelo en Blackhole p300c (180 W TDP) para generar texto con un consumo medido de 72,5 W a 1 chip y 212,4 W a 4 chips en BFP4, adecuado para entornos con restricciones energeticas.
- Servicio de texto a gran escala economico: con 95,10 tok/s en regimen estable a 1 chip (BFP4) y 177,85 tok/s a 4 chips, el modelo sirve cargas de generacion moderadas sin GPU NVIDIA.
- Fine-tuning ligero (LoRA) sobre la base: los tokens de control y la plantilla de chat permiten PEFT sin reentrenar embeddings, util para adaptar el modelo a dominios especificos antes de cuantizar de nuevo.
- Procesamiento de imagenes y texto: el pipeline `image-text-to-text` permite tareas de descripcion, extraccion de informacion y respuesta visual en aplicaciones de inspeccion o documentacion.
- Asistentes multilingues: los 201 idiomas del base permiten atencion y generacion en mercados diversos; la KL medida en ingles y coreano valida la fidelidad en al menos esos dos idiomas.
- Experimentacion en investigacion sobre cuantizacion BFP: comparar BFP4 y BFP8 con KL frente a BF16 (0,03398 y 0,00072) para estudiar el compromiso tamano-fidelidad en hardware Tensix.
- Integracion en pipelines con agentes y herramientas: el soporte de tokens de control y las capacidades base de tool calling habilitan flujos automatizados de extraccion y clasificacion en produccion.
- Evaluacion de arquitecturas hibridas DeltaNet+MoE: usar el modelo como referencia para estudios sobre eficiencia de inferencia y latencia en hardware especializado.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, batch 1, decodificacion de texto trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner` del 14 al 18 de diciembre de 2026, TP2/TP4 con `FABRIC_1D_RING`). La coincidencia de decodificacion greedy con Transformers es de 32/32 en TP2/TP4 y 1 chip BFP4, y de 31+1/32 en 1 chip BFP8.

| Carpeta | Chips | pp512 tok/s | tg128 tok/s | d4096 tok/s | Estable tok/s | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.666,29 | 70,47 | 87,13 | 95,10 | 72,5 | 0,764 |
| `bfp4-packed/` | 2 | 3.908,79 | 116,80 | 115,53 | 127,38 | 117,2 | 0,920 |
| `bfp4-packed/` | 4 | 5.439,18 | 159,89 | 155,81 | 177,85 | 212,4 | 1,194 |
| `bfp8-packed/` | 1 | 3.022,34 | 69,03 | 67,80 | 69,34 | 73,2 | 1,056 |
| `bfp8-packed/` | 2 | 4.787,49 | 100,29 | 98,40 | 109,26 | 128,1 | 1,173 |
| `bfp8-packed/` | 4 | 4.614,22 | 139,96 | 135,85 | 153,21 | 227,9 | 1,488 |

Fidelidad de cuantizacion (KL media frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| Xylolabs BFP4 (`bfp4-packed/`) | 5,476 | 0,03398 |
| Xylolabs BFP8 (`bfp8-packed/`) | 7,258 | 0,00072 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible para esta version cuantizada.

## Requisitos de hardware

- Hardware de destino: aceleradores Tenstorrent Blackhole p300c (180 W TDP); la model card no confirma soporte en Wormhole ni en GPU convencionales.
- VRAM: no aplica a la arquitectura objetivo (Tenstorrent usa memoria propia del chip); los tamanos empaquetados son 5,476 GB (BFP4) y 7,258 GB (BFP8).
- Configuraciones medidas: 1 chip, TP2 y TP4 con `FABRIC_1D_RING`.
- Despliegue: `tensix-runner` v0.4.0 o superior, kernels `tensix-kernels` (rama v0.4.0) y nombre corto `qwen3.5-base:4b` en oTensix.
- Desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.
- Consumo y eficiencia: 72,5 W (1 chip BFP4) con 0,764 J/tok; 212,4 W (4 chips BFP4) con 1,194 J/tok; 73,2 W (1 chip BFP8) con 1,056 J/tok.
- Latencia y throughput: ver tabla de benchmarks; en BFP4, 1 chip alcanza 95,10 tok/s estables y 4 chips 177,85 tok/s.
- La primera ejecucion compila los kernels y tarda mas.
- Opciones de despliegue en GPU/CPU (vLLM, llama.cpp, Ollama, TGI): no disponibles para estos pesos Tenstix; el base sin cuantizar si es compatible con Transformers, vLLM y SGLang segun la model card upstream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Base-Tensix-BFP8 (este) | 4B (según ID, no verificada) | No disponible | KL 0,00072 (BFP8) / 0,03398 (BFP4) frente a BF16; 95 tok/s estable en 1 chip BFP4 | Apache 2.0 | Hugging Face, 14 descargas, 0 likes |
| Qwen/Qwen3.5-4B-Base | 4B (según ID) | No disponible | Base sin cuantizar; referencia BF16 | Apache 2.0 | Hugging Face upstream |
| Qwen3-VL (modelos comparables del propietario) | No disponible | No disponible | La model card declara paridad generacional con Qwen3 y superioridad en benchmarks frente a Qwen3-VL | No disponible | No disponible |
| Qwen3 (generación anterior) | No disponible | No disponible | Referencia de comparación declarada por el autor | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo base pre-entrenado: la model card upstream indica que no esta destinado a interaccion directa, sino a fine-tuning, aprendizaje en contexto e investigacion.
- La KL de BFP4 (0,03398) es notablemente mayor que la de BFP8 (0,00072); BFP4 puede degradar la calidad en tareas sensibles.
- La evaluacion de fidelidad cubre solo 8.188 posiciones de texto en ingles y coreano; otros idiomas no estan verificados.
- Datos no verificados: el recuento de parametros no esta confirmado; no se infiere del tamano de pesos.
- Requiere hardware Tenstorrent Blackhole y `tensix-runner` v0.4.0+; no es directamente ejecutable con vLLM, llama.cpp u Ollama sobre GPU convencional.
- La primera ejecucion compila kernels (latencia inicial alta).
- Riesgo de alucinacion: inherente a modelos base sin ajuste; no hay evaluaciones de alucinacion publicadas para esta cuantizacion.
- Proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Sesgos: no se documentan sesgos especificos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio para cambios respecto al upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels (rama v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- README upstream con ficha del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Qwen Chat: https://chat.qwen.ai
