# Xylolabs/kanana-2-o-1.3b-DEEPX

## Resumen

kanana-2-o-1.3b-DEEPX es un paquete de cuantizacion INT8 en formato DXNN v9 del modelo multimodal kakaocorp/kanana-2-o-1.3b, preparado para su ejecucion en la NPU de borde DEEPX DX-M1 mediante el runtime dx-open-runtime. Lo publica Xylolabs (repositorio Xylolabs/kanana-2-o-1.3b-DEEPX) y cubre las tres modalidades del modelo original: decodificador de texto, torre de vision y torre de audio, empaquetadas en 432 grafos NPU.

El modelo base es un modelo omnimodal de 1.300 millones de parametros desarrollado por Kakao (kakaocorp) con enfoque en coreano y capacidades de texto, imagen y voz. Esta version cuantizada a INT8 permite ejecutar inferencia multimodal completa sobre un acelerador de bajo consumo con 1,212 GiB de memoria dedicados a la decodificacion de texto, segun las mediciones publicadas por el autor.

Su relevancia radica en que traslada un modelo omnimodal de 1,3B a hardware NPU de borde con degradacion minima frente a FP32: KL de 0,0057 en WikiText-2, 94,96 % de top-1 y cosine de 0,989 en vision y 0,999 en audio. El repo ocupa 3,0 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de actualizacion mas reciente es el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | decodificador transformer multimodal (texto + vision + audio) empaquetado en grafos DXNN v9 (432 grafos NPU) |
| Parametros totales | 1.3B (heredados del modelo base kakaocorp/kanana-2-o-1.3b) |
| Parametros activos | no disponible |
| Longitud de contexto | no especificada en la ficha; el ejemplo de uso emplea `--ctx 512` |
| Tipos de cuantizacion | INT8 (DXNN v9 para NPU DX-M1) |
| Idiomas soportados | coreano e ingles (segun la model card y los tags `korean`); lista completa no disponible |
| Licencia | Kanana Open License Agreement (licencia "other" en HF) |
| Formato de pesos | DXNN v9 (grafos propietarios DXNET/NPU); no incluye safetensors ni GGUF |
| Libreria | dxrt |
| Tamano del repositorio | 3.0 GB |
| Modelo base | kakaocorp/kanana-2-o-1.3b (relacion: quantized) |
| Hardware objetivo | DEEPX DX-M1 (M.2, PCIe 3.0 x4, firmware 2.7.6 / 2.8.1) |

## Arquitectura y entrenamiento

El paquete sigue la arquitectura del modelo base kanana-2-o-1.3b, un modelo omnimodal de 1,3B que integra un decodificador de texto y dos torres de entrada: una torre de vision para imagenes y una torre de audio que consume caracteristicas log-mel de 128 bandas (`128 x frames`). El pack distribuye las tres modalidades como 432 grafos DXNN v9 ejecutables sobre la NPU DX-M1 a traves de dx-open-runtime.

La cuantizacion a INT8 se ha realizado sobre el checkpoint del modelo base, respetando la correspondencia de pesos y manteniendo una fidelidad frente a FP32 elevada en las tres modalidades. No se dispone de informacion detallada sobre el dataset de entrenamiento original del modelo base, el numero de tokens empleados, la composicion del corpus ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion.

Como innovaciones tecnicas del empaquetado destacan el soporte de prefill en NPU, la ejecucion del encoder de audio y vision en hardware dedicado y la integracion del encoder de voz con `--embeds` y `--splice-token` para inyectar embeddings multimodales en el decodificador. La actualizacion del 25 de diciembre de 2026 traslada dos de las tres convoluciones de front-end de audio a la NPU (`audio_front/`).

## Capacidades

- Generacion de texto en coreano e ingles.
- Procesamiento de imagenes a traves de la torre de vision (`kanana_vis_enc`).
- Procesamiento de voz mediante encoder de audio con entrada log-mel (`kanana_aud_enc`), orientado a reconocimiento de voz y transcripcion.
- Inferencia multimodal combinada de texto, imagen y audio en un unico grafo de decodificacion.
- Razonamiento de chat multi-turno (medido con KL vs FP32 en un conjunto de chat).
- Ejecucion en modo prefill con longitud de contexto configurable (`--ctx`).
- Soporte de runtime C++ (`dx-open-runtime`, tag `cpp-runtime-3.2.2`) para despliegue en C++20 con OpenMP.
- No se menciona soporte de tool calling, function calling ni modos de razonamiento explicito tipo thinking. Tampoco se documenta soporte de agentes.

## Casos de uso

- Transcripcion de voz en dispositivos de borde: el encoder de audio procesa 11 segundos de voz en 288,2 ms y sobre 120 clips simulados logra un 3,76 % de errores de transcripcion, lo que permite dictado local sin salida a la nube.
- Asistentes locales en coreano en dispositivos empotrados: el modelo responde en coreano e ingles (28/33 respuestas correctas en greedy en el conjunto evaluado), adecuado para interfaces de voz en electrodomesticos o terminales.
- Procesamiento de imagenes en camaras o sensores con NPU: la torre de vision consume 0,100 GiB y logra cosine 0,989 frente a FP32, lo que facilita clasificacion o descripcion de imagenes en el propio dispositivo.
- Analisis multimodal en kioscos o paneles interactivos: al combinar voz e imagen con el mismo decodificador se pueden construir asistentes que entienden tanto lo que dice el usuario como lo que muestra una camara, manteniendo todo el procesamiento en la NPU DX-M1.
- Evaluacion y prototipado de modelos omnimodales en entornos con restricciones de memoria: el decodificador ocupa 1,212 GiB en DX-M1, lo que permite desplegar el modelo completo en un M.2 de bajo consumo frente a alternativas en GPU.
- Pipelines de reconocimiento de voz a texto con requisitos de privacidad: el trazado en local con dx-open-runtime y el encoder de audio en NPU evitan enviar datos de audio a terceros, util en entornos sanitarios o industriales.
- Integracion en cadenas de agentes de codigo: la model card ofrece un prompt especifico para que un agente de programacion compile y ejecute el runtime, util como referencia para replicar el despliegue en CI.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X y `dxm1-open 3.2.2` (texto: 128 tokens de entrada y salida).

| Metrica | Valor |
|---|---:|
| Memoria DX-M1 (decodificacion de texto) | 1.212 GiB (2.269 GiB con prefill) |
| Memoria DX-M1 (vision) | 0.100 GiB |
| Memoria DX-M1 (audio) | 0.132 GiB |
| TTFT / velocidad de decodificacion de texto | 840.68 ms / 19.12 tok/s |
| WikiText-2 KL vs FP32 | 0.005708 (94.96 % top-1, PPL 35.597) |
| Chat KL vs FP32 | 0.004941 (93.95 % top-1) |
| Respuestas greedy EN/KO (`--prefill`) | 28/33 (BF16: 28/33) |
| Cosine vision vs FP32 | 0.989223 (4 imagenes COCO) |
| Cosine audio vs FP32 | 0.999242 (139 tokens) |
| Encoder de audio, 11 s de voz | 288.2 ms (fw 2.8.1, `dxm1-open 3.2.3`, 6 hilos) |
| Speech to text, 120 clips simulados | 3.76 % errores (FP32: 3.84 %) |

Diferencia documentada: la salida del encoder de audio no es identica bit a bit respecto a la version previa y 12 de las 120 transcripciones difieren (4 afectan a palabras concretas).

## Requisitos de hardware

- VRAM/NPU dedicada: 1.212 GiB en decodificacion de texto (2.269 GiB con prefill), 0.100 GiB en vision y 0.132 GiB en audio, segun mediciones del autor.
- Hardware objetivo: NPU DEEPX DX-M1 en formato M.2 (PCIe 3.0 x4). No esta pensado para GPU consumer ni para ejecutarse en CUDA.
- CPU host recomendada: Ryzen 5 9600X como referencia de las mediciones; el ejemplo de compilacion usa `-march=native` y OpenMP.
- Firmware y driver: firmware 2.7.6 o 2.8.1 en DX-M1; driver `dxm1-open 3.2.2` o `dxm1-open 3.2.3`.
- Runtime: dx-open-runtime, tag `cpp-runtime-3.2.2`, compilado en C++20.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el unico runtime documentado es dx-open-runtime (C++) con los ejecutables `dxm1_new_rt`, `kanana_vis_enc` y `kanana_aud_enc`.
- Latencia estimada: TTFT de 840,68 ms y 19,12 tok/s en decodificacion con prefill de 128 tokens y salida de 128 tokens; encoder de audio de 11 s en 288,2 ms.
- No cabe en GPU consumer; el paquete depende de hardware NPU DEEPX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kanana-2-o-1.3b-DEEPX (este) | 1.3B | no disponible (ejemplo `--ctx 512`) | texto, imagen, audio | DXNN v9 (INT8) | Kanana Open License | Hugging Face, 0 descargas |
| kakaocorp/kanana-2-o-1.3b | 1.3B | no disponible | texto, imagen, audio | safetensors (BF16/FP16) | Kanana Open License | Hugging Face (modelo base) |
| Alternativas omnimodales coreanas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas de rendimiento con otros modelos en la informacion proporcionada. El modelo base kakaocorp/kanana-2-o-1.3b es la referencia directa y comparte licencia.

## Limitaciones y advertencias

- Es un artefacto dependiente de hardware: solo se ejecuta en NPU DEEPX DX-M1 con dx-open-runtime; no hay pesos en safetensors ni GGUF y no es portable a GPU o CPU sin reextraer y recompilar el flujo.
- Requiere compilar el runtime en C++20 con `-march=native`, lo que ata el binario a la CPU host.
- La model card advierte de que el encoder de audio no es identico bit a bit frente a la version anterior y 12 de las 120 transcripciones evaluadas difieren, 4 de ellas en palabras concretas.
- El idioma soportado principal es coreano, con ingles como secundario; no se documenta una lista completa de idiomas ni el comportamiento en castellano.
- El modelo base es pequeno (1,3B), por lo que cabe esperar un riesgo de alucinacion comparable al de modelos de ese tamano; no se aportan datos de alucinacion en la ficha.
- La licencia es Kanana Open License Agreement (propietaria de Kakao), no Apache 2.0 ni MIT: es necesario revisar las restricciones de uso comercial antes de desplegar.
- El paquete es un proyecto comunitario de Xylolabs, sin afiliacion ni aval de DEEPX; DEEPX y DX-M1 son marcas registradas de DEEPX Co., Ltd.
- El repositorio presenta 0 descargas y 0 likes y se ha actualizado recientemente: el ecosistema de exemplos y soporte puede ser limitado.
- No se documenta soporte de tool calling, function calling ni razonamiento en modo thinking, lo que limita su uso como agente general.
- No se realizan mediciones de latencia ni throughput fuera del entorno del autor (DX-M1 M.2, Ryzen 5 9600X, firmware y driver especificos).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-DEEPX
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b (revision referenciada: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3)
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Benchmarks comparativos entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Detalles de benchmarks del pack: BENCHMARKS.md en el repositorio
- Aviso legal y atribuciones: NOTICE en el repositorio
- Licencia: LICENSE en el repositorio (Kanana Open License Agreement)
- Repositorio de Xylolabs relacionado: https://github.com/XylolabsInc/tensix-bfp-gptq
