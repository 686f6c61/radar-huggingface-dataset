# Xylolabs/kanana-2-o-1.3b-DX-M1

## Resumen

kanana-2-o-1.3b-DX-M1 es un paquete de inferencia precompilado para NPUs DEEPX DX-M1, derivado del modelo multimodal kakaocorp/kanana-2-o-1.3b (revision `5112669c1f03`). Lo publica Xylolabs y contiene 431 grafos DXNN v9 compilados en INT8 que cubren las tres modalidades del modelo base: decodificador de texto de 32 capas (coreano/ingles), Vision Tower de 18 capas y Audio Tower de 18 capas. El objetivo no es entrenar un modelo nuevo, sino permitir que el modelo de Kakao Corp. se ejecute integramente en silicio DX-M1 (tarjeta M.2, PCIe Gen3 x4, 3,92 GiB de LPDDR5) mediante el runtime MIT dx-open-runtime.

La relevancia practica esta en que todos los grafos se ejecutan como particiones unicas de NPU (`NPU 1 / CPU 0`), sin pesos atipicos en host, gracias a una rotacion Walsh-Hadamard ortogonal por bloques de 128 aplicada a las `down_proj` de las MLP de texto y a las entradas del proyector de audio antes de la cuantizacion. El paquete incluye runners C++20, manifiestos de integridad SHA-256 y recibos de evaluacion en silicio (`silicon-eval.json`).

El tamano del repositorio es de 3,0 GB. El modelo base es de 1.3B parametros y de tipo omnimodal (texto, vision y audio), con licencia kanana-open-license (categoria "other").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 32 capas con atencion hibrida (24 capas sliding-window + 8 capas full-attention con YaRN), QK-Norm y LM-head ligada en 16 fragmentos de <= 8.192 filas; Vision Tower de 18 capas + merger de 2 capas; Audio Tower de 18 capas + proyector causal ResNet/MLP |
| Parametros totales | 1.3B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como cifra oficial; los grafos de prefill usan `S=16` y el ejemplo de quickstart emplea `--ctx 512 --max-new 128` |
| Tipos de cuantizacion | INT8 (DXNN v9) con SmoothQuant para escalado de entrada y GPTQ para calibracion de pesos; embeddings en BF16; normas, tablas RoPE, Conv2d/depthwise, biases y KV cache en FP32; rotacion Walsh-Hadamard por bloques de 128 en `down_proj` |
| Idiomas soportados | coreano e ingles (segun tags y evaluacion bilingue EN/KO) |
| Licencia | kanana-open-license (etiqueta `other`) |
| Formato de pesos | grafos `.dxnn` compilados (DXNN v9) + packs de host en `.bf16`/`.f32`; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 1.3B parametros con un decodificador de texto de 32 capas que alterna 24 capas de atencion de ventana deslizante y 8 capas de atencion completa con escalado YaRN, ademas de QK-Norm. La LM-head esta ligada y repartida en 16 fragmentos de hasta 8.192 filas. Las otras dos torres son una Vision Tower de 18 capas con merger de 2 capas (384x384 -> 144 tokens) y una Audio Tower de 18 capas con proyector causal ResNet/MLP (11,065 s de audio -> 139 tokens).

Este repositorio no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO del modelo base; esos detalles pertenecen a la model card de kakaocorp/kanana-2-o-1.3b. La innovacion tecnica propia de esta publicacion es el pipeline de compilacion: cuantizacion INT8 con SmoothQuant + GPTQ y una rotacion Walsh-Hadamard ortogonal por bloques de 128 aplicada a las entradas de las 32 `down_proj` de texto y a las entradas puntuales del encoder/proyector de audio, lo que elimina valores atipicos de activacion y permite mantener el 100% de las matmuls en la NPU. El paquete contiene 144 grafos de decodificacion de texto (`S=1`), 128 grafos de prefill de texto (`S=16`), 75 grafos de vision (`S=16`) y 84 grafos de audio (`S=16`).

## Capacidades

- Generacion de texto en coreano e ingles con decodificador de 32 capas y atencion hibrida sliding/full.
- Comprension de imagen: Vision Tower de 18 capas que procesa parches de 384x384 y produce 144 tokens visuales.
- Comprension de audio: Audio Tower de 18 capas que transcribe voz (evaluado en LibriSpeech con 0,00% WER en coincidencia exacta de caracteres frente a PyTorch FP32).
- Procesamiento multimodal y omnimodal (texto + vision + audio) dentro de un mismo pipeline.
- Ejecucion integra en NPU DX-M1 sin offload de pesos al host (`NPU 1 / CPU 0` en los 431 grafos).
- Prefill por lotes con `S=16` para reducir la latencia de primer token.
- No se documenta soporte de tool calling, function calling, modo thinking ni capacidades de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistentes de voz en el borde: el Audio Tower transcribe utterances de ~11 s con 0,00% WER frente a FP32 y 139 tokens de salida, lo que permite construir interfaces habladas en coreano o ingles sobre una NPU de bajo consumo sin depender de la nube.
- Transcripcion y resumen de audio en dispositivos empotrados: el paquete de audio ocupa 0,107 GiB en LPDDR5 y 84 grafos `S=16`, adecuado para grabadoras, wearables o equipos industriales con presupuesto de memoria reducido.
- Descripcion de imagenes y accesibilidad: la Vision Tower procesa imagenes 384x384 en 144 tokens con 0,989 de coseno medio frente a la referencia, util para generar alt-text o asistencia visual en dispositivos sin GPU.
- Analisis documental coreano/ingles en el borde: el decodificador bilingue con atencion sliding-window permite clasificar y resumir documentos en equipos con NPU DX-M1 y solo 1,212 GiB de LPDDR5 residente para decodificacion.
- Chat de bajo consumo en kioscos o terminales: con TTFT de 840,68 ms y 19,12 tokens/s en DX-M1, es viable para interacciones conversacionales cortas (hasta 128 tokens nuevos) en entornos sin conexion.
- Validacion de pipelines de cuantizacion: los recibos de `silicon-eval.json` (KL 0,00564 en WikiText-2, top-1 94,52% frente a FP32) sirven como referencia para equipos que quieran replicar el flujo SmoothQuant + GPTQ + Walsh-Hadamard en otros modelos.
- Prototipado de aplicaciones omnimodales en NPU: los runners C++20 incluidos (`dxm1_new_rt.cpp`, `kanana_vis_enc.cpp`, `kanana_aud_enc.cpp`) permiten integrar las tres modalidades en un mismo binario enlazado contra dx-open-runtime.

## Benchmarks y rendimiento

Mediciones en silicio DX-M1 (PCIe Gen3 x4, firmware 2.7.6, 3,92 GiB LPDDR5) con dx-open-runtime v2.7.0:

| Metrica | Valor |
|---|---|
| Grafos de decodificacion de texto / LPDDR5 residente | 144 (144/144 en NPU) / 1.301.815.296 bytes (1,212 GiB) |
| Decodificacion + prefill `S=16` / LPDDR5 residente | 272 (272/272 en NPU) / 2.436.898.816 bytes (2,269 GiB) |
| Vision Tower (384x384 -> 144 tokens) | 75 grafos `S=16` / 107.134.976 bytes (0,100 GiB), coseno medio 0,989223 (4 imagenes COCO) |
| Audio Tower (11,065 s -> 139 tokens) | 84 grafos `S=16` / 114.942.000 bytes (0,107 GiB), coseno medio 0,999251 (minimo 0,997831) |
| Texto 128-in / 128-out (mediana de 10 ejecuciones) | TTFT 840,68 ms (252,08 ms en firmware NPU), decodificacion 52,303 ms/token (19,12 tokens/s, 37,319 ms en firmware NPU) |
| WikiText-2 KL / top-1 frente a FP32 (4.088 filas) | 0,00564 / 94,52% (PPL 35,892 frente a FP32 35,145) |
| Chat de 8 prompts KL / top-1 frente a FP32 (281 filas) | 0,00551 / 93,95% |
| Comprobacion de respuestas EN/KO de 33 items frente a BF16 | 28/33 correctas frente a 28/33 de BF16 (0 regresiones, 0 rotas) |
| Transcripcion audio-a-texto extremo a extremo | 0,00% WER (coincidencia exacta de caracteres con PyTorch FP32 en LibriSpeech de 11,065 s) |

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en tarjeta M.2, PCIe Gen3 x4, firmware 2.7.6, con 3,92 GiB de LPDDR5.
- Memoria residente: 1,212 GiB para decodificacion de texto; 2,269 GiB para decodificacion + prefill `S=16`; 0,100 GiB para vision y 0,107 GiB para audio.
- Driver: `dx_rt_npu_linux_driver` v2.7.0 y runtime MIT dx-open-runtime.
- Compilacion de runners: `g++ -O3 -std=c++20 -march=native -fopenmp` enlazando `dx_open_rt.cpp`.
- No cabe en GPU consumer ni en GPU de datacenter: los grafos `.dxnn` son especificos de la NPU DX-M1 y no hay pesos en safetensors ni GGUF para usar con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput medidos: TTFT 840,68 ms y 19,12 tokens/s en DX-M1 con contexto de 512 tokens y hasta 128 tokens nuevos.
- No se documentan requisitos de CPU host mas alla de soportar compilacion C++20 con OpenMP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-DX-M1 (este) | 1.3B | no disponible (ejemplo `--ctx 512`) | texto, vision, audio | kanana-open-license | Hugging Face, solo grafos DXNN para DX-M1 |
| kakaocorp/kanana-2-o-1.3b | 1.3B | no disponible | texto, vision, audio | kanana-open-license | Hugging Face, pesos originales del modelo base |
| Alternativas comparables de 1.3B omnimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al propio modelo base en su version FP32/BF16: la cuantizacion INT8 mantiene 28/33 respuestas correctas en la comprobacion bilingue, con 0 regresiones, y una PPL de 35,892 frente a 35,145 en WikiText-2.

## Limitaciones y advertencias

- Dependencia total del hardware: los 431 grafos `.dxnn` solo se ejecutan en NPU DEEPX DX-M1 con el driver v2.7.0 y dx-open-runtime; no hay ruta de despliegue en GPU, CPU ni en runtimes estandar.
- Contexto limitado en la practica: el ejemplo de quickstart usa `--ctx 512 --max-new 128`; no se publica la longitud maxima oficial del modelo base.
- Idiomas: el modelo esta orientado a coreano e ingles; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion: no se han publicado evaluaciones de seguridad, sesgos ni tasas de alucinacion en la informacion disponible.
- Licencia: kanana-open-license (categoria `other`); es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que las condiciones no se detallan en la model card.
- Precision: la cuantizacion INT8 introduce una divergencia medible frente a FP32 (KL 0,00564 en WikiText-2 y 0,00551 en chat); en tareas sensibles a precision numerica conviene validar con el conjunto propio.
- Sin soporte documentado de tool calling, function calling, modo thinking ni agentes multi-paso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 14 de diciembre de 2026; no hay historial de mantenimiento ni comunidad que lo respalde.
- Los runners incluidos son C++20 y requieren compilacion manual; no se ofrece API de Python ni servidor HTTP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-DX-M1
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Revision concreta del modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Runtime y herramientas de compilacion: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Datos de benchmarks entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
