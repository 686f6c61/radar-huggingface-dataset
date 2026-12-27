# rick00767/csm-depth-triton

## Resumen

`rick00767/csm-depth-triton` es un paquete de kernels en Triton y un motor de inferencia optimizado para el modelo de voz Sesame CSM-1B, orientado a la decodificación de profundidad de sus 32 codebooks de audio y a la ejecución de speech-to-speech en tiempo real sobre GPUs con poca memoria. El repositorio no contiene pesos de un modelo nuevo, sino implementaciones de bajo nivel que sustituyen el bucle autoregresivo de `depth_decoder.generate()` de `transformers` por kernels CUDA en Triton y una única captura estática de grafo CUDA.

El problema que ataca es concreto: el decodificador de profundidad original ejecuta 31 pasos autoregresivos por cada trama de 80 ms de audio, lo que se traduce en 622–1.264 ms por trama (0,06–0,13× tiempo real) y agota los 4 GB de VRAM en GPUs de gama baja. Este paquete reduce esa ruta caliente con GEMV INT4/INT8, sumas de embeddings fusionadas y decodificación con grafo CUDA única, alcanzando 12,98 ms por trama en w4a16.

Su relevancia actual está en habilitar inferencia de voz en tiempo real en hardware consumer (RTX 3050 de 4 GB) con un pico de 1.496,5 MB de VRAM y 19,24 ms por trama, lo que multiplica por 43 la velocidad del decodificador de profundidad estándar. Es material de ingeniería de inferencia, apto para desarrolladores que quieran integrar CSM-1B en entornos con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernels Triton (torch-universal) sobre CSM-1B; decodificador de profundidad de 32 codebooks con grafo CUDA estatico |
| Parametros totales | no disponible (el paquete optimiza CSM-1B; no se detalla el recuento de parametros del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 INT4 group-128 (nibble partido, ventana de 256 B), W8A16 INT8 per-channel, `fp16`, y modo `hybrid` (backbone W4 + depth W8) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (se distribuye como codigo y kernels; los pesos se cargan desde `unsloth/csm-1b` o `sesame/csm-1b`) |

## Arquitectura y entrenamiento

El paquete implementa una cadena de optimizaciones de inferencia para el modelo de voz Sesame CSM-1B. Los componentes principales son un GEMV INT4 W4A16 con agrupacion group-128 y ventana de 256 bytes, un GEMV INT8 W8A16 por canal, ambas fusionadas con SwiGLU; una suma de embeddings de audio sobre los 32 codebooks en un solo lanzamiento (`csm_audio_embed_sum`); RMSNorm fusionado con residual; RoPE indexado en GPU junto con KV estatica y GQA FlashDecode; y un muestreador Gumbel-Max Top-K seguro para grafos CUDA.

La pieza central es `SingleGraphCsmDepthDecoder`, que aplica una preproyeccion algebraica de embeddings (`embed_tokens @ inputs_embeds_projector.T`) y desenrolla los 31 pasos seriales de codebook en una unica reproduccion estatica de `torch.cuda.CUDAGraph()`. Segun la model card, la paridad codiciosa es exacta bit a bit en 32/32 pasos con `fp16`. No se indica en la informacion proporcionada datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset ni fases de RLHF/DPO).

## Capacidades

- Decodificacion de profundidad de los 32 codebooks de audio de CSM-1B en un unico grafo CUDA estatico.
- Speech-to-speech extremo a extremo sobre `unsloth/csm-1b` mediante `FastCsmSpeechEngine`, con API de dos lineas (`from_pretrained` y `speak`).
- Cuantizacion en vuelo W4A16 y W8A16, con reduccion de pesos aproximadamente 3,5× en el primer caso.
- Muestreo seguro para grafos CUDA (Gumbel-Max Top-K) que elimina la rotura de grafo que provoca `torch.multinomial`.
- Decodificacion atencional con GQA y FlashDecode, RoPE indexado en GPU y KV cache estatico.
- Granularidad de tramas de audio de 80 ms.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; el paquete se limita a la ruta de audio/voz.

## Casos de uso

- Asistentes de voz locales en portatil: el motor `FastCsmSpeechEngine` con `quant="w4a16"` cabe en 1.496,5 MB de VRAM y procesa tramas a 19,24 ms (4,16× tiempo real), lo que permite conversacion por turnos en una RTX 3050 de 4 GB.
- Integracion en pipelines de voz de agentes conversacionales: al exponer una API de voz servida desde un grafo CUDA unico, se reduce el tiempo hasta el primer audio (TTFA de 168,8 ms en w4a16) frente a los 827,41 ms por trama del decodificador estandar.
- Optimizacion de despliegues existentes de CSM-1B: si ya se ejecuta `CsmForConditionalGeneration`, sustituir el bucle de `depth_decoder.generate()` por `SingleGraphCsmDepthDecoder` da factor 13,2×–29,2× de aceleracion en fp16 y hasta 92× en w4a16.
- Evaluacion con hardware de laboratorio limitado: la combinacion `hybrid` produce 2,60× tiempo real con 1.550,7 MB de VRAM, util para reproducir resultados de calidad frente a versiones cuantizadas sin salir de una tarjeta consumer.
- Investigacion en tecnicas de cuantizacion de audio: el paquete expone kernels Triton reutilizables (GEMV INT4/INT8, SwiGLU fusionado, sumas de embeddings) que pueden aplicarse a otros modelos de decodificacion de codebooks.
- Servicio en contenedor o pruebas en CI: la libreria `kernels` incluye los kernels Triton y el modo de grafo estatico, lo que simplifica desplegar pruebas de regresion de latencia y comparativas frente al baseline de `transformers`.

## Benchmarks y rendimiento

Resultados declarados en la model card (GPU RTX 3050 de 4 GB salvo indicacion):

| Configuracion | Metrica | Valor | Mejora |
|---|---|---|---|
| Decodificador estandar (`transformers`) | ms por trama | 622–1.264 | base (0,06–0,13× RT) |
| `SingleGraphCsmDepthDecoder` fp16 | GPU ms por trama | 42,19 | 13,2×–29,2×, paridad codiciosa bit a bit (32/32) |
| `SingleGraphCsmDepthDecoder` w8a16 | GPU ms por trama | 21,75 | 25,2×–56,2× |
| `SingleGraphCsmDepthDecoder` w4a16 | GPU ms por trama | 12,98 | 41,5×–92× |
| End-to-end w4a16 | Trama (wall) | 19,24 ms (4,16× RT) | 43,0× frente al decodificador estandar |
| End-to-end w4a16 | GPU ms por trama | 17,45 (4,58× RT), TTFA 168,8 ms, VRAM 1.496,5 MB | — |
| End-to-end hybrid (W4 backbone + W8 depth) | Trama, VRAM | 30,73 ms (2,60× RT), 1.550,7 MB | — |
| End-to-end w8a16 | Trama, TTFA, VRAM | 31,69 ms (2,52× RT), 147,3 ms, 1.928,6 MB | — |
| Throughput GEMV INT4 | Ancho de banda | 172,4 GB/s (89,8 % del pico HBM de la RTX 3050) | — |
| Throughput GEMV INT8 | Ancho de banda | 182,5 GB/s (95,1 % del pico HBM de la RTX 3050) | — |

No se publican benchmarks de calidad (MMLU, HumanEval, GSM8K ni evaluaciones ASR/mos de audio) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1.496,5 MB de pico con w4a16 (end-to-end), 1.550,7 MB en modo hybrid y 1.928,6 MB en w8a16. El modelo base en FP32 requiere 4,15 GB y produce OOM en tarjetas de 4 GB.
- GPU de referencia en las mediciones: RTX 3050 de 4 GB (los datos de ancho de banda HBM corresponden a esa tarjeta). No se reportan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer de 4 GB con cuantizacion W4A16 o W8A16; en fp16 el modelo completo puede no caber en 4 GB.
- Despliegue: el paquete se distribuye con la libreria `kernels` (kernels Triton compilados para CUDA) y expone `FastCsmSpeechEngine`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: TTFA de 168,8 ms (w4a16) y 147,3 ms (w8a16); 17,45–19,24 ms por trama en w4a16 (4,16–4,58× tiempo real) y 30,73–31,69 ms en hybrid/w8a16 (2,52–2,60×).

## Comparativa con modelos similares

No hay alternativas equivalentes publicadas en la informacion proporcionada. La implementacion base de referencia es `CsmForConditionalGeneration` de `transformers`, sobre la que se aplican estas optimizaciones:

| Implementacion | Trama (ms) | Factor tiempo real | VRAM pico | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| `transformers` depth decoder (stock) | 622–1.264 | 0,06–0,13× | OOM en 4 GB (4,15 GB en FP32) | FP16/FP32 | Apache-2.0 (CSM) |
| `csm-depth-triton` w4a16 | 19,24 | 4,16× | 1.496,5 MB | W4A16 | Apache-2.0 |
| `csm-depth-triton` hybrid | 30,73 | 2,60× | 1.550,7 MB | W4 backbone + W8 depth | Apache-2.0 |
| `csm-depth-triton` w8a16 | 31,69 | 2,52× | 1.928,6 MB | W8A16 | Apache-2.0 |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, sin documentacion de produccion ni historial de mantenimiento; la model card esta creada el mismo dia que la consulta.
- No se aportan datos de calidad de audio tras la cuantizacion; la paridad bit a bit solo se afirma para el caso fp16 en modo codicioso, no para W4/W8.
- La cuantizacion W4A16 group-128 puede degradar la fidelidad acustica; la informacion disponible no cuantifica esa perdida.
- Las cifras de rendimiento se midieron en una unica GPU (RTX 3050 de 4 GB) y no se garantiza su traslado a otras arquitecturas.
- No se declaran sesgos, idiomas soportados ni evaluaciones de seguridad o alucinacion.
- Los kernels dependen de Triton y CUDA, por lo que requieren GPU NVIDIA compatible; no se indica soporte para CPU, AMD o Apple Silicon.
- Aunque la licencia del paquete es Apache-2.0, el uso comercial del modelo CSM-1B subyacente debe verificarse en la model card de `sesame/csm-1b` o `unsloth/csm-1b`, no indicada aqui.
- El pipeline no esta definido y no se especifica formato de pesos publicado; la integracion se hace via codigo de la libreria `kernels`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rick00767/csm-depth-triton
- Modelo base de referencia citado: `sesame/csm-1b` (https://huggingface.co/sesame/csm-1b)
- Modelo base cuantizado citado: `unsloth/csm-1b` (https://huggingface.co/unsloth/csm-1b)
- Paquete mencionado en la descripcion: `mimi-audio-triton` v5 (enlace no disponible)
- Paper, blog, demo o repositorio adicionales: no disponibles
