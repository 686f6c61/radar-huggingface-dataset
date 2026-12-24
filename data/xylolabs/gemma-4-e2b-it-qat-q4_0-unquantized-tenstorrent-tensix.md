# Xylolabs/gemma-4-E2B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

Xylolabs/gemma-4-E2B-it-qat-q4_0-unquantized-Tenstorrent-Tensix es una distribucion cuantizada de google/gemma-4-E2B-it-qat-q4_0-unquantized, empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole) en formato de tiles Tensix con una precision por carpeta. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., con las herramientas tensix-runner y tensix-bfp-gptq. El pipeline declarado es "any-to-any", por lo que el modelo base cubre texto, imagen y audio.

El repositorio ocupa 10,6 GB e incluye dos variantes: `bfp4-mlp-packed/` (MLP en `bfloat4_b`, atencion en `bfloat8_b`, y cabeza, embeddings, audio y vision en `bf16`; 8,547 GB empaquetados) y `bfp8-packed/` (atencion y MLP en `bfloat8_b`; 9,326 GB). Esta cuantizacion reempaquetada permite ejecutar el modelo sobre aceleradores Tenstorrent con un consumo de 53-185 W segun el numero de chips, y ofrece una fidelidad de 98,23 % de top-1 en `bfp8` frente a 88,34 % en `bfp4-mlp` sobre 7.968 posiciones de chat en ingles y coreano.

La relevancia inmediata esta en el despliegue en hardware no-GPU: demuestra que un modelo multimodal del ecosistema Gemma 4 puede correr en TT-QuietBox 2 con decodificacion trazada (MTP desactivado) a mas de 100 tok/s en la variante bfp4, y sus pesos pueden descomprimirse a `bf16` para usarse con Transformers mediante la libreria `tensix_bfp.packed unpack`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion (heredada de google/gemma-4-E2B-it-qat-q4_0-unquantized; no se explicita en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (MLP), `bfloat8_b` (atencion), `bfloat16` (cabeza, embeddings, audio y vision); precisiones packed por carpeta (bfp4-mlp-packed, bfp8-packed) |
| Idiomas soportados | No disponible (los benchmarks KL/top-1 cubren ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (packed); descomprimibles a `bf16` para Transformers con `tensix_bfp.packed unpack` |
| Pipeline | any-to-any |
| Tamano del repo | 10,6 GB |
| Modelo base | google/gemma-4-E2B-it-qat-q4_0-unquantized (relacion: quantized) |
| Libreria | transformers |
| Hardware objetivo | Tenstorrent Wormhole y Blackhole (Tensix); probado en Blackhole p300c / TT-QuietBox 2 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni los datos de entrenamiento del modelo base; solo documenta el proceso de cuantizacion y reempaquetado. El modelo de origen es google/gemma-4-E2B-it-qat-q4_0-unquantized, que a su vez es una version "QAT q4_0 unquantized" (quantization-aware training, pesos sin cuantizar definitiva) de Gemma 4 E2B en variante instruct. Sobre ese checkpoint, Xylolabs aplica una cuantizacion de tipo block floating point (bfp) con dos esquemas: uno mas agresivo (`bfloat4_b` en bloque MLP) y otro conservador (`bfloat8_b` en atencion y MLP).

La innovacion tecnica principal del repositorio es el empaquetado de pesos en tiles Tensix compatibles con TT-NN (probado con TT-NN 0.83.0, tensix-runner v0.2.0 o posterior y tensix-kernels). Con greedy decoding de 32 tokens, el resultado coincide con Transformers (32/32) y las PCC por capa son >= 0,999969, segun la model card. El soporte de imagen y audio (`--image`, `--audio`) esta disponible en Blackhole con tensix-runner v0.2.0 o posterior.

## Capacidades

- Generacion de texto conversacional (variante instruct del modelo base).
- Capacidades multimodales any-to-any: procesamiento de imagen, audio y texto en Blackhole con tensix-runner v0.2.0 o posterior.
- Ejecucion sobre NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante tensix-runner.
- Desempaquetado a `bf16` para integracion con el ecosistema Transformers.
- Decodificacion trazada (plain traced decode) con coincidencia exacta (32/32) frente a Transformers en greedy-32.
- Soporte de dos nivel de fidelidad: `bfp8` (alta fidelidad, 98,23 % top-1) y `bfp4-mlp` (menor huella y mayor throughput, 88,34 % top-1).
- Tool calling, function calling, agentes o modo de razonamiento extendido: no documentados en la informacion disponible.

## Casos de uso

- Inferencia en servidores Tenstorrent: desplegar el modelo en TT-QuietBox 2 (Blackhole) con la carpeta `bfp4-mlp-packed/`, obteniendo 3.984 tok/s en prefill (pp512) y ~90-105 tok/s en decode con un solo chip y 53 W de consumo.
- Prototipado multimodal en hardware no-GPU: usar las capacidades `--image` y `--audio` de tensix-runner v0.2.0 para aplicaciones de descripcion de imagenes o transcripcion sobre Blackhole.
- Evaluacion de fidelidad de cuantizacion: comparar `bfp4-mlp-packed/` (KL 0,06007, top-1 88,34 %) y `bfp8-packed/` (KL 0,00154, top-1 98,23 %) sobre las 7.968 posiciones de chat de WikiText-2 y Wikipedia en coreano para decidir el tradeoff entre calidad y coste energetico (0,502 vs 0,647 J/tok con 1 chip).
- Flujo hibrido Tenstorrent + Python: descargar `bfp8-packed/`, descomprimir a `bf16` con `tensix_bfp.packed unpack` y ejecutar en Transformers para validacion offline frente al despliegue en la NPU.
- Benchmarking de kernels: usar el modelo como carga de referencia para probar tensix-kernels y TT-NN, comparando greedy-32 contra Transformers (32/32 y PCC >= 0,999969).
- Despliegue de bajo consumo energetico: el perfil de 1 chip Blackhole p300c (180 W de limite de placa, consumo medido de 53 W) permite integrar interrogacion conversacional en entornos con restricciones termicas, como robots o cajas de borde.

## Benchmarks y rendimiento

Fidelidad frente al modelo original (7.968 posiciones de chat en ingles y coreano: WikiText-2 y Wikipedia en coreano):

| Carpeta | Precision | Tamano empaquetado (GB) | Mean KL | Top-1 (%) |
| --- | --- | ---: | ---: | ---: |
| `bfp4-mlp-packed/` | MLP `bfloat4_b`; atencion `bfloat8_b`; resto `bf16` | 8,547 | 0,06007 | 88,34 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto `bf16` | 9,326 | 0,00154 | 98,23 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decode trazado sin MTP; tensix-runner de 2026-12-15 a 2026-12-18 y tensix-kernels de 2026-12-14 a 2026-12-17 sobre TT-NN 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `bfp4-mlp-packed/` | 1 | 3.984,31 | 90,61 | 89,79 | 105,68 | 53,0 | 0,502 |
| `bfp4-mlp-packed/` | 2 | 5.612,81 | 95,90 | 97,00 | 118,40 | 96,5 | 0,815 |
| `bfp4-mlp-packed/` | 4 | 5.337,40 | 104,87 | 100,74 | 121,03 | 178,2 | 1,472 |
| `bfp8-packed/` | 1 | 4.522,98 | 79,37 | 83,24 | 98,59 | 63,8 | 0,647 |
| `bfp8-packed/` | 2 | 3.525,96 | 96,60 | 82,79 | 109,60 | 101,3 | 0,924 |
| `bfp8-packed/` | 4 | 3.714,77 | 99,56 | 97,45 | 116,77 | 185,1 | 1,585 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) sobre el modelo base en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo principal: NPU Tenstorrent Tensix, familias Wormhole y Blackhole (probado en Blackhole p300c / TT-QuietBox 2).
- Memoria: la model card no especifica VRAM/RAM por chip; el repositorio pesa 10,6 GB y las carpetas empaquetadas 8,547 GB (`bfp4-mlp`) y 9,326 GB (`bfp8`), lo que da una referencia del espacio de almacenamiento/carga requerido por precision.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole; el throughput escala de ~90-105 tok/s (1 chip) a ~100-121 tok/s (4 chips) en decode.
- Consumo: 53 W (1 chip, bfp4) hasta 185,1 W (4 chips, bfp8); energia de 0,502 a 1,585 J/tok.
- GPU consumer: no disponible; la cuantizacion esta pensada para Tenstorrent, no para CUDA. Para usarlo en GPU habria que descomprimir a `bf16` y usar el modelo base en Transformers o convertir a otro formato (no documentado).
- Opciones de despliegue: tensix-runner v0.2.0 o posterior (con `--kernels` apuntando a tensix-kernels); TT-NN 0.83.0 como version probada; Transformers tras `tensix_bfp.packed unpack`.
- Latencia y throughput: ver tabla de benchmarks (prefill pp512, decode tg128, decode d4096 y decode sostenido tg).
- vLLM, llama.cpp, Ollama y TGI: no documentados para estos pesos empaquetados en Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Fidelidad/curacion | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- | --- |
| Xylolabs/gemma-4-E2B-it-qat-q4_0-unquantized-Tenstorrent-Tensix (este modelo) | No disponible | No disponible | Tenstorrent Tensix (Wormhole, Blackhole) | KL 0,06007 (bfp4) / 0,00154 (bfp8) sobre 7.968 posiciones | Apache 2.0 | Hugging Face, 0 descargas, 0 likes; creado 2026-11-29 |
| google/gemma-4-E2B-it-qat-q4_0-unquantized (modelo base) | No disponible | No disponible | No especificado en la informacion | Referencia (sin cuantizar) | No disponible en la informacion | Hugging Face (referenciado como base) |
| Alternativas de la misma categoria en Tensix | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros modelos comparables (Gemma 4 E2B en GGUF, en otro formato para GPU o en otras NPU) en la documentacion proporcionada.

## Limitaciones y advertencias

- Repositorio recien creado (2026-11-29) con 0 descargas y 0 likes: no hay evidencia comunitaria de uso en produccion.
- La variante `bfp4-mlp-packed/` degrada notablemente la fidelidad: 88,34 % de top-1 frente a 98,23 % de `bfp8-packed/`; un KL medio de 0,06007 puede traducirse en divergencias perceptibles en generacion abierta.
- Las metricas de fidelidad cubren solo 7.968 posiciones de chat en ingles y coreano; no hay evaluacion en castellano ni en otros idiomas.
- El rendimiento publicado es especifico de Blackhole p300c con TT-NN 0.83.0 y versiones concretas de tensix-runner y tensix-kernels (diciembre de 2026), sin MTP activado; no se garantiza reproducibilidad con otras versiones.
- El soporte de imagen y audio requiere tensix-runner v0.2.0 o posterior y se ha probado solo en Blackhole; no se documenta su comportamiento en Wormhole.
- No es un proyecto oficial de Tenstorrent Inc.; la model card declara explicitamente que no hay afiliacion, respaldo ni patrocinio.
- La licencia Apache 2.0 aplica a los cambios de Xylolabs (modificaciones anotadas en NOTICE); las condiciones del modelo base google/gemma-4-E2B-it-qat-q4_0-unquantized no se detallan en la informacion disponible, por lo que conviene revisar su licencia antes de un uso comercial.
- No hay datos de sesgos, alucinacion, contexto maximo ni capacidades de tool calling documentados en esta ficha; cualquier evaluacion de produccion deberia basarse en el modelo base y en pruebas propias.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-qat-q4_0-unquantized-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: BENCHMARKS.md (dentro del repositorio de Hugging Face)
