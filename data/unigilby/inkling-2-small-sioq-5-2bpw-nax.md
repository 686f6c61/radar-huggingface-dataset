# unigilby/Inkling-2-Small-SiOQ-5.2bpw-nax

## Resumen

Inkling-2-Small-SiOQ-5.2bpw-nax es una cuantizacion y reempaquetado del modelo multimodal thinkingmachines/Inkling-2-Small, publicada por el usuario unigilby bajo licencia Apache 2.0. No se trata de un modelo nuevo, sino de una distribucion optimizada para Apple Silicon (concretamente para el chip M5 Ultra con 512 GB de memoria unificada) que emplea el formato propietario SiOQ (Silicon-Optimized Quantization), un contenedor de pesos con mmap de copia cero y empaquetado de precision mixta orientado a maximizar el ancho de banda de memoria por generacion de ISA.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de vision (pipeline image-text-to-text) y decodificacion especulativa, con 594.051B parametros totales. Esta release empaqueta los pesos en 30 shards `.sioq` (358,42 GiB en total) con una precision efectiva de 5,16 bits por peso, e incluye dos drafters especulativos co-empaquetados (`dspark-q6.sioq` y `mtp.sioq`) que se cargan automaticamente.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion especifica de silicio (SiOQ) que no es estandar en el ecosistema; por otro, sirve como ejemplo de distribucion de un modelo MoE multimodal de gran tamano en hardware de consumo de gama alta (Apple Silicon), algo poco habitual. Es importante senalar que esta release no es portable a GPU NVIDIA o AMD: el layout `APPLE_NAX` y el servidor TensorFold estan disenados exclusivamente para Metal 4.1 en Apple M5 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con decodificacion especulativa; layout `APPLE_NAX` sobre Metal 4.1 |
| Parametros totales | 594.051B |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (flag `--context 65536` en la configuracion verificada) |
| Tipos de cuantizacion | SiOQ mixed-precision: `AFFINE_Q6_G64` (6,00 bpw) en tronco denso y unembed; `NVFP4`/`MXFP8` upstream en expertos MoE enrutados y encoder de vision (lossless, 0 bits perdidos); `Q6_g64` en drafter DSpark; precision efectiva 5,16 bpw (5,18 bpw incluyendo drafters) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | 30 shards `.sioq` (`SIOQ0001`, alineacion 16 KiB, CRC32C en cabecera); 0 ficheros `.safetensors` |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Small es un transformer MoE multimodal con encoder de vision y capacidad de decodificacion especulativa. Esta release no reentrena ni modifica los pesos: los expertos MoE enrutados y el encoder de vision se almacenan de forma lossless a partir de los formatos upstream ModelOpt `NVFP4`/`MXFP8`, mientras que el tronco denso y la capa `unembed` se cuantizan a `AFFINE_Q6_G64` (6,00 bpw), lo que reduce un 58,4% el trafico BF16 del tronco dominante en decodificacion y recupera 6,21 GiB de RAM de GPU cableada.

La innovacion tecnica principal es el formato SiOQ: un contenedor de pesos con mmap de copia cero, alineado a paginas de 16 KiB, con checksums CRC32C en cabecera y vinculacion criptografica entre drafter y modelo objetivo (`drafter_target_sha256 == model-00000.sioq weights_sha256`). Los drafters especulativos (`dspark-q6.sioq` con 45 tensores `AFFINE_Q6_G64`, y `mtp.sioq`) se cargan automaticamente al pasar `--drafter`, permitiendo decodificacion especulativa greedy con paridad de 0 bytes frente a la decodificacion no especulativa en las 4 cargas `PASS_0B`. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (chat) y generacion de codigo, con modos de decodificacion greedy (`T=0`) y muestreo (`T=1.0`).
- Razonamiento matematico (suite `gsm8k` con 97/100) y conocimiento general (`mmlu` con 81/100).
- Vision: pipeline image-text-to-text con encoder multimodal; la configuracion verificada incluye el flag `--vision` y supera pruebas needle en contexto largo (34K y 64K).
- Contexto largo: ventana de 65.536 tokens con prueba `long_context` de 8/8.
- Decodificacion especulativa integrada mediante drafters co-empaquetados (DSpark Q6 y MTP), con paridad exacta frente a decodificacion estandar.
- Capacidad de seguir instrucciones (suite `instructions` con 19/20).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Thinking mode: la model card menciona el flag `thinking=off` en las pruebas, lo que implica que el modelo base dispone de un modo de razonamiento explicito, aunque no se detalla su funcionamiento.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el modelo esta disenado para ejecutarse en un Apple M5 Ultra con 512 GB de memoria unificada, sirviendo como asistente conversacional y de codigo en una estacion de trabajo local sin depender de la nube, gracias al formato SiOQ con mmap de copia cero y 365,33 GiB de RAM cableada.
- Analisis de imagenes y documentos con contexto largo: con ventana de 65.536 tokens y encoder de vision, es adecuado para tareas de image-text-to-text como descripcion de capturas, extraccion de informacion de documentos escaneados o respuesta a preguntas sobre imagenes en conversaciones multi-turno.
- Generacion de codigo en local: la suite `quality_suite.py` reporta 51,3 tok/s en decodificacion greedy para la carga `lru_code`, lo que lo hace viable para autocompletado y generacion de funciones en entornos de desarrollo sin conexion.
- Razonamiento matematico asistido: con 97/100 en `gsm8k`, puede emplearse en tutoria o resolucion de problemas aritmeticos paso a paso en entornos educativos o de prototipado.
- Evaluacion de tecnicas de cuantizacion: investigadores que estudien formatos de pesos especificos de silicio (SiOQ, `AFFINE_Q6_G64`, layouts `APPLE_NAX`) pueden usar esta release como referencia reproducible para medir divergencia KL (0,004473 media) y acuerdo Top-1 (98,12%) frente al modelo upstream.
- Servicio de inferencia multiusuario en una sola maquina: con `--parallel 4` y contexto de 65.536 tokens, TensorFold puede servir hasta 4 peticiones concurrentes en un unico M5 Ultra, adecuado para equipos pequenos o entornos de investigacion que compartan un nodo Apple Silicon.
- Pruebas de decodificacion especulativa: los drafters co-empaquetados permiten validar tecnicas de speculative decoding con paridad exacta (`PASS_0B`) frente a decodificacion estandar, util para investigacion en optimizacion de inferencia.

## Benchmarks y rendimiento

Resultados verificados en Apple M5 Ultra (512 GB, Metal 4.1 NAX) con `--parallel 4 --context 65536 --vision` y drafter `dspark-q6.sioq`:

| Metrica | Resultado | Notas |
|---|---:|---|
| Decodificacion `T=1.0` `c=1` (codigo / chat) | 43,32 / 28,92 tok/s | 3 semillas, `top_p=1.0`, `thinking=off`; e2e 40,73 / 27,69 tok/s |
| Decodificacion greedy `T=0` `c=1` (spec-on DSpark Q6) | 47,09 tok/s (media de 4 cargas) | 51,3 tok/s en codigo (`lru_code`); 4/4 `PASS_0B` frente a 32,57 tok/s sin spec |
| Prefill en frio (`pp2K`) | 520,5 tok/s | 2.709 tokens de prefill en frio; needle 34K/64K y vision PASS |
| Carga en frio / RAM GPU cableada | 76,6 s / 365,33 GiB | Solo `SIOQ0001`, 0 `.safetensors` abiertos |
| Suite de calidad (228 items, `digest=cb6d38c977a7`) | 205/228 (89,9%) | `T=0`, `thinking=off`, 473,6 s de reloj; +2 pts sobre el pack anterior |
| — `gsm8k` / `mmlu` / `instructions` / `long_context` | 97/100 / 81/100 / 19/20 / 8/8 | 97% GSM8K, 100% long-context |
| Divergencia KL / acuerdo Top-1 | 0,004473 media (0,000022 mediana) / 98,12% | Frente al upstream ModelOpt stock sobre 2.711 tokens (2.660/2.711 Top-1) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 365,33 GiB de RAM de GPU cableada en la configuracion verificada (361,38 GiB de pesos + scratch); el flag `INKLING2_LOAD_LIMIT_GB=470` se usa como limite de carga.
- GPU recomendada: Apple M5 Ultra con 512 GB de memoria unificada y Metal 4.1 NAX. No hay soporte documentado para NVIDIA, AMD ni otras GPU.
- Cabe en GPU de consumo: si, en el caso concreto del Apple M5 Ultra (512 GB). No cabe en ninguna GPU de consumo NVIDIA (RTX 4090 con 24 GB, etc.) ni en Apple Silicon con menos de 512 GB.
- Opciones de despliegue: exclusivamente el servidor TensorFold (`gilby/TensorFold`, rama `sioq`), compilado con Zig 0.17.0 (`zig build native -Doptimize=ReleaseFast -Doffline-metallib=false`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 43,32 tok/s (codigo) y 28,92 tok/s (chat) en `T=1.0`; 47,09 tok/s en greedy con spec-on; 520,5 tok/s de prefill en frio; 76,6 s de carga en frio.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, esta release se diferencia de una cuantizacion GGUF estandar en que: (a) el formato `.sioq` no es portable fuera de Apple Silicon, (b) el layout `APPLE_NAX` esta atado a Metal 4.1, y (c) el servidor TensorFold no es compatible con el ecosistema llama.cpp. Frente a una cuantizacion GGUF Q6_K del mismo modelo base, esta release reporta una precision efectiva de 5,16 bpw con divergencia KL de 0,004473 frente al upstream, pero no se dispone de cifras equivalentes para GGUF en la informacion disponible.

## Limitaciones y advertencias

- Portabilidad nula: el formato `.sioq` con `layout_abi=APPLE_NAX` y el servidor TensorFold solo funcionan en Apple M5 Ultra con Metal 4.1. No es ejecutable en NVIDIA, AMD, Intel ni en Apple Silicon de generaciones anteriores.
- Tamano de descarga: 384,9 GB de repositorio y 358,42 GiB de pesos `.sioq`; requiere almacenamiento considerable y 76,6 s de carga en frio.
- Dependencia de un servidor no estandar: TensorFold es un proyecto de un unico autor (gilby) en rama `sioq`, no es un runtime consolidado; la reproducibilidad depende de esa rama concreta.
- Idiomas soportados: no disponible en la informacion proporcionada; no se puede confirmar cobertura multilingue.
- Tool calling, agentes y modo thinking: la model card menciona `thinking=off` en las pruebas, pero no detalla el comportamiento del modo thinking ni el soporte de function calling.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los benchmarks reportados son suites internas (`quality_suite.py`), no evaluaciones estandar publicas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base es de thinkingmachines y esta release es una cuantizacion de terceros (unigilby); conviene verificar la licencia del modelo base upstream antes de produccion.
- Sin garantias de soporte: 29 descargas y 0 likes en el momento de la consulta; es una release de nicho sin comunidad consolidada.
- La suite de calidad reporta 205/228 (89,9%), lo que implica un 10,1% de fallos en las pruebas internas; no se especifica la naturaleza de esos fallos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unigilby/Inkling-2-Small-SiOQ-5.2bpw-nax
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Servidor TensorFold (rama `sioq`): https://github.com/gilby/TensorFold/tree/sioq
