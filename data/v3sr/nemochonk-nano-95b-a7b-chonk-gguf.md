# V3sr/NemoChonk-Nano-95B-A7B-chonk-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-chonk-GGUF es una cuantizacion en formato GGUF del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario V3sr. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 95.192.439.439 parametros totales y 7.000 millones de parametros activos por token (A7B), disenado para generacion de texto conversacional.

El modelo resuelve el problema de ejecutar un MoE de gran tamano en hardware de consumo mediante cuantizaciones agresivas (Q8_0-MXFP4, Q6_K-MXFP4 y una variante DualBank IQ3_S) y decode especulativo con MTP (Multi-Token Prediction). Su relevancia actual radica en que permite inferencia local con velocidades de decodificacion de hasta 623,40 tok/s en una RTX 5090 y de 216,71 tok/s en una RTX 3090, segun los datos del autor.

La ficha se centra en los artefactos GGUF y el runtime `chonk.cpp v2.0.0` empleado por el autor para las mediciones. No se dispone de informacion sobre el entrenamiento del modelo base ni sobre benchmarks academicos estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun tags del repositorio |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7.000 millones (A7B) |
| Longitud de contexto | Hasta 33.792 tokens en pruebas con PP32K; 8.192 a 16.384 en pruebas de decodificacion |
| Tipos de cuantizacion | Q8_0-MXFP4, Q6_K-MXFP4, Q6K-F16p-DualBank-H128-IQ3_S-im256 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (tambien MTP draft en GGUF y mmproj Q8_0 para vision) |

## Arquitectura y entrenamiento

La arquitectura es MoE con 95.192.439.439 parametros totales y 7.000 millones activos por token, segun los metadatos del Hub y la nomenclatura A7B. El autor del repositorio GGUF no proporciona detalles sobre la composicion de expertos, el numero de capas, la dimension de atencion ni el mecanismo de routing. Tampoco se detalla el proceso de entrenamiento del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`: no se indica el numero de tokens, la composicion del dataset, ni si hubo RLHF, DPO u otra etapa de alineamiento.

La contribucion tecnica del repositorio GGUF es la cuantizacion y su integracion con `chonk.cpp v2.0.0`, que soporta decodificacion especulativa mediante MTP (Multi-Token Prediction). El autor publica una variante Q6K-F16p-DualBank-H128-IQ3_S-im256 que activa `CHUNK_DUALBANK_ENABLE=1` para GPU H128 con 42,38 GiB. Tambien se documenta el uso de un projector `mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf` de ggml-org para incorporar vision mediante `--mmproj FILE --no-mmproj-offload`. Las cuantizaciones principales presentan KLD medio de 0,00211 (Q8_0-MXFP4 frente a BF16-MXFP4) y 0,00475 (Q6_K-MXFP4 frente a BF16-MXFP4).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo segun las pruebas del autor (ejemplo de tarea Python y ediciones de codigo de 512 tokens que coinciden al 100 % con la secuencia greedy completa en las seis ediciones documentadas).
- Capacidades de vision opcionales mediante el projector `mmproj` de ggml-org.
- Decodificacion especulativa con MTP: permite ser usado con un draft file adicional que acelera la decodificacion.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de pensamiento o capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estacion de trabajo con GPU de consumo: con la cuantizacion Q8_0-MXFP4 se alcanzan 216,71 tok/s en RTX 3090 (pedido repetido) y 236,85 tok/s en RTX 4090, lo que permite un asistente conversacional local con baja latencia.
- Servicio multi-usuario con peticiones concurrentes: con drafting desactivado y 32 peticiones concurrentes (`-np 32`) el throughput agregado alcanza 733,52 tok/s en RTX 5090, 443,76 tok/s en RTX 4090 y 431,81 tok/s en RTX 3090, apto para gateways internos de chat.
- Asistente de edicion de codigo en editor: el modelo sirve como backend de ediciones cortas (512 tokens), documentadas a 380,65 tok/s (edicion 1) y 734,69 tok/s (edicion 2) en RTX 5090, con coincidencia exacta frente a greedy en todas las ediciones probadas.
- Orquestacion multi-agente: en la prueba de ocho agentes del autor, el modelo resolvio 8/8 en modo paralelo (6,9 s) y 8/8 en modo serie (16,2 s) en RTX 5090 con Q8_0-MXFP4, lo que permite usar el modelo como cerebro de un enjambre de agentes en un solo host.
- Clasificacion y resumen de documentos largos: el contexto admitido llega a 33.792 tokens en las pruebas PP32K, con tasas de prompt de 3.852 tok/s en RTX 5090 y 2.565 tok/s en RTX 4090, adecuado para procesar informes extensos por lotes.
- Prototipado con vision en local: añadiendo el projector mmproj de ggml-org y el flag `--no-mmproj-offload` se pueden procesar imagenes junto a texto sin depender de servicios en la nube.
- Evaluacion rapida de cuantizaciones: el repositorio incluye tabla de KLD y PPL sobre WikiText-2 (572 chunks, 292.864 tokens en RTX 3090 con Q6_K-MXFP4: PPL 6,6908 frente a 6,6890 del stock), util para investigadores que comparan metodos de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion y de rendimiento del runtime. Tabla de fidelidad (KLD medio frente a referencia):

| Fichero | KLD medio | Referencia |
|---|---:|---|
| `NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4.gguf` | 0,00211 | BF16-MXFP4 |
| `NemoChonk-Nano-95B-A7B-Preview-Q6_K-MXFP4.gguf` | 0,00475 | BF16-MXFP4 |
| `NemoChonk-Nano-95B-A7B-Q6K-F16p-DualBank-H128-IQ3_S-im256.gguf` | 0,030447 | Q6_K-MXFP4, 32 chunks de WikiText-2 en RTX 3090 |

Tabla de rendimiento por GPU con Q8_0-MXFP4 y MTP (temperatura 0, `cache_prompt=false`):

| GPU | Cold (tok/s) | Warm (tok/s) | Diverso 4K | Repetido 4K | PP4K | PP32K | Pico VRAM (MiB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| RTX 5090 32 GB | 218,53 | 623,40 | 501,28 | 550,06 | 2.879 | 3.852 | 30.100 |
| RTX 4090 24 GB | 112,92 | 236,85 | 184,37 | 278,98 | 1.652 | 2.565 | 21.626 |
| RTX 3090 24 GB | 102,64 | 216,71 | 172,57 | 254,08 | 1.128 | 2.081 | 21.672 |
| RTX A4000 16 GB | 40,34 | 67,29 | 52,30 | 55,18 | 1.175 | 1.198 | 12.967 |
| RTX 3060 12 GB | 14,94 | 28,11 | 19,95 | 20,34 | 374 | 384 | 10.019 |

Throughput agregado con concurrencia (prefill incluido, 30 tokens de entrada y 128 de salida por peticion):

| RTX | -np 1 | -np 2 | -np 4 | -np 8 | -np 16 | -np 32 |
|---|---:|---:|---:|---:|---:|---:|
| 5090 | 118,89 | 191,57 | 276,66 | 467,10 | 656,16 | 733,52 |
| 4090 | 60,94 | 87,55 | 140,78 | 186,89 | 336,33 | 443,76 |
| 3090 | 56,74 | 90,49 | 136,26 | 215,21 | 313,61 | 431,81 |

## Requisitos de hardware

- VRAM pico con Q8_0-MXFP4 y MTP: 30.100 MiB en RTX 5090, 21.672 MiB en RTX 3090, 21.626 MiB en RTX 4090, 12.967 MiB en RTX A4000 (contexto 16.384) y 10.019 MiB en RTX 3060 12 GB (contexto 8.192).
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, 3090, 4090 y 5090 con las cuantizaciones Q8_0-MXFP4 y Q6_K-MXFP4. La variante H128 DualBank esta disenada para tarjetas con 42,38 GiB.
- GPU recomendadas: RTX 5090 para maxima velocidad, RTX 4090 o 3090 para uso de un solo host con margen de VRAM, A4000 o 3060 para pruebas funcionales.
- El tamano total del repositorio es de 153,0 GB, lo que implica espacio en disco considerable para alojar todas las variantes.
- Opciones de despliegue: `chonk.cpp v2.0.0` del autor (comando `chonk -m ... -md mtp-NemoChonk-Nano-Q3Kout-Q2Kexp.gguf -c 8192 -np 1`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: ver tablas de benchmarks. En RTX 5090 se alcanzan 218,53 tok/s en la primera peticion y 623,40 tok/s en peticiones repetidas; en RTX 3090, 102,64 y 216,71 tok/s respectivamente.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos comparables del mismo tamano o categoria. El unico punto de referencia interno es el modelo base sin cuantizar `mistralai/NemoChonk-Nano-95B-A7B-Preview`, frente al cual el autor reporta KLD medio de 0,00211 (Q8_0-MXFP4) y 0,00475 (Q6_K-MXFP4).

## Limitaciones y advertencias

- Sesgos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; el autor no publica evaluaciones de factibilidad o alucinacion.
- Contexto e idiomas: el contexto maximo documentado es de 33.792 tokens (PP32K), lejos de ventanas de cientos de miles de tokens. Los idiomas soportados no se indican en la ficha del Hub ni en la model card.
- Licencia: `mistral-5-ecosystem-open-weight-license`. Es una licencia "other" que conviene revisar antes de uso comercial; la model card enlaza a `LICENSE.md`. No hay garantia de permisos de uso comercial recogida en la informacion proporcionada.
- Compatibilidad: el repositorio GGUF esta acompanado de un runtime propio (`chonk.cpp v2.0.0`) y no se confirma compatibilidad con llama.cpp, Ollama, vLLM u otros motores habituales, lo que limita su integracion en pipelines existentes.
- Cuantizacion agresiva: la variante IQ3_S (DualBank H128) reporta KLD medio de 0,030447, que puede degradar la calidad frente a las variantes Q8_0 y Q6_K.
- Fidelidad greedy: en las pruebas de Greedy matches, las respuestas a prompts cortos no coinciden en todos los tokens (por ejemplo, 25/256 en RTX 3090 para el Short 1), lo que indica que las cuantizaciones no reproducen exactamente la salida del modelo de referencia.
- El ejemplo `chonk_swarm_demo.py` ejecuta Python generado sin aislamiento segun advierte el propio autor; conviene usarlo en un entorno desechable sin secretos.
- No se ha publicado contexto maximo oficial del modelo base ni comportamiento en tareas no codigo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/V3sr/NemoChonk-Nano-95B-A7B-chonk-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime chonk.cpp v2.0.0: https://github.com/V3sr/chonk.cpp/releases/tag/v2.0.0
- Ejemplo swarm: https://github.com/V3sr/chonk.cpp/blob/v2.0.0/examples/chonk_swarm_demo.py
- Benchmarks: https://github.com/V3sr/chonk.cpp/blob/main/docs/BENCHMARKS.md
- Projector de vision (ggml-org): https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf
- Grafico de decodificacion: https://huggingface.co/V3sr/NemoChonk-Nano-95B-A7B-chonk-GGUF/blob/main/assets/card2_multigpu_nemochonk_dark.png
- Grafico de calidad: https://huggingface.co/V3sr/NemoChonk-Nano-95B-A7B-chonk-GGUF/blob/main/assets/card3_quality_and_vram_envelope_dark.png
- Grafico de escalado multi-usuario: https://huggingface.co/V3sr/NemoChonk-Nano-95B-A7B-chonk-GGUF/blob/main/assets/card4_multiuser_scaling_dark.png
