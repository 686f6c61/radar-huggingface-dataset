# tiny-random/nemochonk-flash-preview

## Resumen

`tiny-random/nemochonk-flash-preview` es un checkpoint aleatorio de tamano minimo publicado por el usuario `tiny-random` con fines de prueba y depuracion. No es un modelo entrenado ni utilizable en produccion: reproduce la topologia y el formato de pesos de `mistralai/NemoChonk-Flash-422B-A24B-Preview` (denominado tambien Mistral 5 Flash Preview, familia NemoChonk) a una escala reducida, con el objetivo de validar pipelines de inferencia, kernels y parsers sin necesidad de cargar el checkpoint completo de 258 GB.

El modelo base que replica es un MoE multimodal de 422B parametros totales y 24B activos, con mezcla de bloques de atencion lineal Gated DeltaProduct (GDP) y bloques de atencion dispersa sparse-MQA, FFNs MoE con latent-shortcut, conexiones residuales anchas de tres flujos, torre de vision de 30 capas, vocabulario Tekken de 262.144 entradas y cabeza MTP de tres tokens para decodificacion especulativa.

La relevancia de este checkpoint es puramente de ingenieria: permite desarrollar y depurar integraciones con el fork de vLLM de Mistral (parsers de razonamiento y tool calling, configuracion MTP, carga de expertos MXFP4) en una GPU de consumo, antes de escalar al modelo de 422B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal (MoE + atencion lineal GDP + sparse-MQA) |
| Parametros totales | 4,41M en BF16 + 139,26K en U8 (checkpoint tiny); el base tiene 18,32B BF16 + 221,61B U8 |
| Parametros activos | No aplica al checkpoint tiny de forma representativa; el base declara 24B activos |
| Longitud de contexto | No disponible en la model card (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | Tronco en BF16 sin qscales de bloque; expertos enrutados empaquetados en MXFP4 (U8) con escalas E8M0 (U8) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`consolidated.safetensors`, 9,00 MB) |

## Arquitectura y entrenamiento

El checkpoint tiny conserva la cadencia hibrida del modelo base: 7 bloques y 13 subcapas, con 6 mixers GDP y 1 mixer de atencion dispersa, y 3 FFNs MoE mas 3 FFNs densos. El hidden size se reduce a 8, los expertos MoE a 16 enrutados con top-10 y 1 compartido (hidden 64, latent 32), y la torre de vision a 2 capas de anchura 32 con 2 cabezas, manteniendo patch 14 y merge 2. La cabeza MTP conserva la topologia del base: 1 capa, profundidad 3, MoE y DSA. Los parametros de atencion sparse-MQA (2 cabezas Q, 1 KV, head size 256 fijado por kernel) y GDP (dims de 128 en key, 64 en value, 3 Householder, 2 cabezas key y 2 value) se mantienen identicos al modelo grande.

No hay entrenamiento: la model card indica explicitamente que se trata de un modelo inicializado aleatoriamente. Por tanto no existen datos de entrenamiento, tokens procesados, ni fases de RLHF o DPO. El interes tecnico reside en que ejercita las mismas rutas de codigo que el modelo real: kernels GDP, sparse-MQA, expertos MXFP4 empaquetados, residuales anchos de tres flujos, torre de vision y decodificacion especulativa MTP.

## Capacidades

- El checkpoint no produce texto coherente: los pesos son aleatorios y la model card lo advierte de forma explicita.
- Ejercita las rutas de inferencia de vLLM del fork de Mistral: GDP linear attention, sparse-MQA, expertos MXFP4 y tokenizer Tekken.
- Soporta el parser de razonamiento de Mistral con `reasoning_effort` en valores `low`, `high` y `max`.
- Soporta el parser de tool calling de Mistral con `--enable-auto-tool-choice`.
- Soporta decodificacion especulativa MTP con 3 tokens de borrador (`num_speculative_tokens: 3`).
- Pipeline declarado: `image-text-to-text` (multimodal texto + imagen), con torre de vision funcional a nivel de topologia.

## Casos de uso

- Validacion de despliegue de vLLM: sirve para comprobar que el fork de Mistral compila, arranca y sirve peticiones OpenAI-compatibles antes de provisionar GPUs para el modelo de 422B.
- Pruebas de integracion de parsers: permite verificar que los parsers de razonamiento y tool calling de Mistral interpretan correctamente las respuestas del servidor sin depender de un modelo grande.
- Desarrollo de kernels CUDA: al mantener las dimensiones fijas de sparse-MQA (head size 256) y GDP, se puede depurar la compilacion para SM90 y la carga de pesos sin reservar cientos de GB de VRAM.
- CI/CD de pipelines de inferencia: un checkpoint de 9 MB cabe en cualquier runner y permite tests de humo rapidos de configuracion (`--config-format mistral`, `--load-format mistral`, `--tokenizer-mode mistral`).
- Pruebas de decodificacion especulativa MTP: valida el flujo de borrador de 3 tokens y la aceptacion de tokens especulativos en el sampler nativo de vLLM.
- Formacion de equipos: permite a desarrolladores familiarizarse con la API, los flags de despliegue y el formato de peticiones del modelo real sin coste de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un checkpoint con pesos aleatorios, cualquier metrica de calidad seria carente de sentido.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 9,00 MB en disco (`consolidated.safetensors`), por lo que cabe en cualquier GPU con unos pocos cientos de MB libres para el runtime de vLLM.
- GPU recomendadas: el ejemplo de la model card apunta a Hopper (SM90) porque compila los kernels para esa arquitectura, pero al ser un modelo tiny puede ejecutarse en GPUs de consumo si se ajusta `TORCH_CUDA_ARCH_LIST`.
- Cabe en GPU de consumo: si, con margen amplio.
- Opciones de despliegue: vLLM del fork de Mistral (`github.com/mistral/Mistral5-NemoChonk-Preview`, commit `16916ca`). No se mencionan llama.cpp, Ollama ni TGI.
- Notas de entorno: el fork publica wheels solo para CUDA 13, incompatible con drivers CUDA 12.2; la model card describe la compilacion desde fuente con CUDA 12.9, GCC 13 y driver de compatibilidad NVIDIA 560.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `tiny-random/nemochonk-flash-preview` | 4,41M BF16 + 139,26K U8 | No disponible | No disponible | Hugging Face, 0 descargas |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` | 18,32B BF16 + 221,61B U8 (422B totales, 24B activos) | No disponible | No disponible | Hugging Face (checkpoint de 258,27 GB en 13 ficheros) |

No se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: el modelo no genera texto ni respuestas con sentido; su unico proposito es probar y depurar.
- No apto para produccion ni para evaluacion de calidad.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor del modelo base.
- Idiomas soportados no disponibles.
- Longitud de contexto no declarada en la model card; el ejemplo de despliegue limita a 4096 tokens.
- Dependencia fuerte de un fork especifico de vLLM (commit `16916ca`) y de toolchains CUDA 12.9 / GCC 13 para SM90; los wheels oficiales requieren CUDA 13.
- El checkpoint tiny no reproduce el comportamiento numerico del modelo base: solo la topologia y el formato de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/nemochonk-flash-preview
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
