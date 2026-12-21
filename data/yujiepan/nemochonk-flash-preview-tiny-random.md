# yujiepan/nemochonk-flash-preview-tiny-random

## Resumen

`yujiepan/nemochonk-flash-preview-tiny-random` es un checkpoint diminuto con pesos inicializados aleatoriamente, creado por el usuario yujiepan a partir de `mistralai/NemoChonk-Flash-422B-A24B-Preview` (Mistral 5 Flash Preview, familia NemoChonk). No es un modelo funcional: su proposito es servir como banco de pruebas para validar la implementacion de inferencia (kernels, tokenizer, parsers, decodificacion especulativa) sin necesidad de cargar los 258 GB del checkpoint original.

El modelo replica la topologia del NemoChonk de 422B parametros totales y 24B activos (MoE multimodal texto+imagen) con dimensiones reducidas: 7 bloques y 13 sublayers frente a 52 bloques y 92 sublayers del original, hidden size de 8 frente a 5.632, 16 expertos enrutados frente a 512 y una torre de vision de 2 capas frente a 30. Conserva, eso si, la cadencia hibrida GDP + atencion dispersa, los tres flujos de residuo ancho, el MoE con latent shortcut, los expertos empaquetados en MXFP4 y la cabeza MTP de tres tokens.

Su relevancia es puramente de ingenieria: permite a desarrolladores verificar que el fork de vLLM de Mistral (que implementa atencion lineal GDP, sparse-MQA, expertos MXFP4 y tokenizer Tekken) arranca y ejecuta correctamente todos los caminos de codigo antes de desplegar el modelo real. El propio autor advierte que los pesos aleatorios no generan texto con sentido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal con mezcla de expertos (MoE), atencion lineal Gated DeltaProduct (GDP) y atencion dispersa DSA sparse-MQA |
| Parametros totales | 4,41 M en BF16 + 139,26 K en U8 (pesos empaquetados MXFP4); el modelo base tiene 422B |
| Parametros activos | No disponible de forma explicita para el tiny; el modelo base activa 24B |
| Longitud de contexto | No disponible en el checkpoint (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | BF16 en el tronco; expertos enrutados empaquetados en MXFP4 (pesos U8 + escalas E8M0 U8) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`consolidated.safetensors`, 9,00 MB) |

## Arquitectura y entrenamiento

El modelo sigue la topologia del NemoChonk de Mistral: un tronco hibrido que alterna bloques de atencion lineal Gated DeltaProduct (en el tiny, 6 bloques GDP) con bloques de atencion dispersa DSA sparse-MQA (1 bloque), y FFN que combinan MoE con expertos enrutados top-10 mas un experto compartido (3 bloques MoE) con FFN densos (3 bloques densos). Emplea tres flujos de residuo ancho, MoE con latent shortcut (hidden 64, latent 32 en el tiny) y un indexador DSA de 8 cabezas por 128 dimensiones. La torre de vision tiene 2 capas, anchura 32, 2 cabezas, patch 14 y merge 2. Incluye una cabeza MTP (multi-token prediction) de 1 capa y profundidad 3 con topologia MoE + DSA, pensada para decodificacion especulativa con 3 tokens draft.

No ha habido entrenamiento: los pesos son inicializaciones aleatorias. El vocabulario es el Tekken v6 de 262.144 tokens del modelo original, y el checkpoint conserva la precision del tronco (BF16 sin qscales FP8 por bloque) y el empaquetado MXFP4 de los expertos enrutados, de modo que las rutas de codigo de cuantizacion se ejercitan igual que en el modelo completo.

## Capacidades

- Generacion de texto: tecnicamente soportada por la arquitectura, pero sin sentido con pesos aleatorios.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision funcional a nivel de forma.
- Razonamiento configurable mediante el parametro `reasoning_effort` (`low`, `high`, `max`) y parser de razonamiento de Mistral en vLLM.
- Tool calling y function calling mediante el parser de Mistral y `--enable-auto-tool-choice`.
- Decodificacion especulativa MTP con 3 tokens draft (`--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`).
- Soporte multilingue: no disponible (depende del tokenizer Tekken, pero no verificable con pesos aleatorios).
- Capacidades de agente y razonamiento multi-paso: la arquitectura las contempla, pero no son evaluables en este checkpoint.

## Casos de uso

- Validacion de builds del fork de vLLM de Mistral: comprobar que los kernels GDP, sparse-MQA, MXFP4 y MTP compilan y se cargan en un entorno CUDA 12.x/SM90 antes de desplegar el modelo de 422B, con un coste de descarga de 9 MB frente a 258 GB.
- Pruebas de integracion de parsers: verificar que los parsers de razonamiento y tool calling de Mistral (`--reasoning-parser mistral`, `--tool-call-parser mistral`) aceptan peticiones OpenAI-compatibles y devuelven respuestas bien formadas.
- Desarrollo de pipelines de CI/CD para infraestructura de inferencia: usar el checkpoint como fixture en tests automatizados que arrancan `vllm serve` y comprueban el endpoint `/v1/chat/completions` sin GPU de gran memoria.
- Depuracion de la decodificacion especulativa MTP: ejercitar la cabeza draft de 3 tokens y medir la aceptacion de tokens en un modelo de juguete antes de ajustar hiperparametros en el modelo real.
- Verificacion de la torre de vision y del preprocesado multimodal (patch 14, merge 2): comprobar que las imagenes se tokenizan y se inyectan en el tronco con las formas esperadas.
- Pruebas de carga y benchmarking de servidores vLLM: medir latencia de arranque, consumo de VRAM y throughput del stack de servicio con un modelo de 9 MB que cabe en cualquier GPU consumer.
- Formacion de desarrolladores: entorno seguro para aprender a configurar el fork de Mistral (tokenizer-mode, config-format, load-format, trust-remote-code) sin riesgo de consumir recursos de cluster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los pesos aleatorios no producen texto con sentido, por lo que ninguna metrica de calidad (MMLU, HumanEval, GSM8K, etc.) seria aplicable.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos (9 MB en safetensors); el consumo dominante sera el de las activaciones y el contexto KV, mas el overhead de vLLM.
- GPU recomendadas: no hay requisito minimo documentado para el tiny; el ejemplo del autor asume GPU Hopper (SM90) porque compila los kernels para esa arquitectura con `TORCH_CUDA_ARCH_LIST=9.0`.
- Cabe en GPU consumer: si, con amplio margen, siempre que la build de vLLM soporte la arquitectura de la GPU.
- Opciones de despliegue: exclusivamente el fork de vLLM de Mistral (`github.com/mistral/Mistral5-NemoChonk-Preview`, commit `16916ca`), con `--tokenizer-mode mistral`, `--config-format mistral`, `--load-format mistral` y `--trust-remote-code`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Entorno de compilacion documentado: CUDA 12.9 con GCC 13 via micromamba, PyTorch 2.14.0 (cu126), driver de compatibilidad NVIDIA 560, `VLLM_USE_FLASHINFER_SAMPLER=0` y DeepGEMM JIT apuntando al nvcc 12.9.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `yujiepan/nemochonk-flash-preview-tiny-random` | 4,41 M BF16 + 139,26 K U8 | No disponible | No disponible | Hugging Face, 0 descargas |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` | 422B totales / 24B activos | No disponible | No disponible | Hugging Face (checkpoint de 258,27 GB en 13 ficheros) |
| Otros modelos de prueba aleatorios de la misma familia | No disponible | No disponible | No disponible | No disponible |

La unica comparativa relevante es con su modelo base: mismo tokenizer Tekken v6, misma cadencia hibrida y mismo formato de pesos, pero con 7 bloques frente a 52, hidden 8 frente a 5.632 y 16 expertos frente a 512. No se dispone de informacion sobre otros modelos de juguete equivalentes.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: el modelo no genera texto coherente ni respuestas utiles; cualquier salida es ruido.
- No apto para produccion ni para evaluacion de calidad: solo para pruebas de infraestructura y depuracion.
- Licencia no disponible: no se puede asumir uso comercial sin consultar la licencia del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`.
- Dependencia fuerte de un fork especifico de vLLM (commit `16916ca`) con ruedas CUDA 13; en drivers CUDA 12.2 es necesario compilar desde fuente para SM90 con CUDA 12.9 y GCC 13.
- El ejemplo de despliegue limita `--max-model-len` a 4096; la longitud de contexto real del checkpoint no esta documentada.
- La torre de vision y el indexador DSA tienen dimensiones fijadas por kernel (por ejemplo, 2 cabezas Q / 1 KV / 256 en sparse-MQA), lo que restringe la experimentacion con variantes de forma.
- Idiomas soportados no disponibles; no se puede verificar el comportamiento multilingue.
- Sesgos y riesgo de alucinacion: no evaluables con pesos aleatorios; en el modelo base serian los propios de un LLM multimodal de Mistral.

## Enlaces

- Hugging Face: https://huggingface.co/yujiepan/nemochonk-flash-preview-tiny-random
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
