# tiny-random/nemochonk-nano-preview

## Resumen

`tiny-random/nemochonk-nano-preview` es un checkpoint diminuto con pesos inicializados aleatoriamente, publicado por el usuario `tiny-random`, que reproduce la topología del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview` (familia Mistral 5 Nano, 95,2B parámetros totales y 7B activos en configuración MoE). No es un modelo entrenado: su propósito declarado es servir como banco de pruebas para depurar la pila de inferencia (kernels GDP, atención dispersa, expertos MXFP4 y decodificación especulativa MTP) del fork de vLLM de Mistral antes de desplegar el modelo grande.

El repo ocupa 0,1 GB y contiene un único `consolidated.safetensors` de 34,63 MB con 17,23M elementos BF16, 4,85K F32 y 104,45K U8. Conserva el patrón híbrido de capas, los tres flujos de residuo ancho, los MoE con atajo latente, la torre de visión y la cabeza MTP de tres tokens, pero con dimensiones reducidas (hidden size 32 frente a 3.072 en el modelo real).

Su relevancia es puramente de ingeniería: permite validar el pipeline de carga y servicio (`--config-format mistral`, `--load-format mistral`, parser de razonamiento y de tool calling, `reasoning_effort` con valores `low`, `high` y `max`) sin necesidad de GPUs Hopper ni de los 63,29 GB de pesos del checkpoint completo. La model card advierte explícitamente de que los pesos aleatorios no generan texto con sentido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida transformer con bloques de atención lineal Gated DeltaProduct (GDP) y bloques de atención dispersa DSA sparse-MQA, FFN MoE con atajo latente, residuo ancho de 3 flujos y torre de visión |
| Parámetros totales | No disponible de forma explícita; el checkpoint contiene 17,23M elementos BF16, 4,85K F32 y 104,45K U8 (el modelo base declarado tiene 95,2B totales) |
| Parámetros activos | No disponible (el modelo base es MoE con top-10 de 512 expertos enrutados; este tiny usa 16 expertos enrutados, top-10 y 1 compartido) |
| Longitud de contexto | No especificada en la model card; el ejemplo de servicio usa `--max-model-len 4096` |
| Tipos de cuantización | Tronco en BF16 con qscales FP32 UE8M0 1x32 convertidos a MXFP8 al cargar; expertos enrutados empaquetados en MXFP4 con escalas U8 E8M0 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (`consolidated.safetensors`, 34,6 MB), formato de carga Mistral en vLLM |

## Arquitectura y entrenamiento

La topología replica la del modelo base a escala reducida: 5 bloques y 9 subcapas (frente a 40 bloques y 72 subcapas del NemoChonk-Nano completo), con un patrón híbrido de 3 mezcladores GDP y 1 de atención dispersa, y 2 FFN MoE más 2 FFN densos. El hidden size es 32 (suelo impuesto por el qscale FP32 1x32), con 2 cabezas Q y 1 KV de tamaño 256 en la atención sparse-MQA, y 2 cabezas key y 2 value en GDP con dimensiones de 128/64 y 3 transformaciones de Householder. El indexador DSA mantiene 4 cabezas de 128 con top-k 2048 e indexador y caché KV en FP8. Los MoE tienen 16 expertos enrutados, top-10 y 1 compartido, con hidden 64 y latente 32. La torre de visión tiene 2 capas, anchura 32 y 2 cabezas, con patch 14 y merge 2, igual que el modelo grande. La cabeza MTP conserva la topología de 1 capa, profundidad 3, MoE y DSA.

No hay entrenamiento: los pesos son aleatorios por diseño, según la model card. El vocabulario es Tekken v6 con 262.144 entradas y los mismos IDs de tokens especiales que el modelo base. El checkpoint se generó con el script `.meta/create_model.py` y la estructura resultante se documenta en `.meta/model.log`.

## Capacidades

- No genera texto coherente: los pesos aleatorios solo ejercitan las rutas GDP, atención dispersa, MoE y MTP.
- Sirve como banco de pruebas para validar la carga de pesos en formato Mistral y la conversión a MXFP8/MXFP4.
- Permite probar la decodificación especulativa MTP con `num_speculative_tokens` igual a 3.
- Expone el parser de razonamiento de Mistral con `reasoning_effort` en `low`, `high` y `max`.
- Expone el parser de tool calling de Mistral con `--enable-auto-tool-choice`.
- Incluye torre de visión y pipeline `image-text-to-text`, por lo que valida la ruta multimodal de entrada.
- Tokenizador Tekken v6 con 262.144 entradas.
- No se le conocen capacidades multilingües, de código, matemáticas ni de agente más allá del andamiaje de parsers.

## Casos de uso

- Depuración de kernels en el fork de vLLM de Mistral: cargar este checkpoint en un entorno con CUDA 12.x permite comprobar que los kernels GDP, sparse-MQA y MXFP4 compilan y se ejecutan sin errores antes de pasar al modelo de 95,2B.
- Validación de la tubería de conversión de precisión: al mantener tronco BF16 con qscales FP32 y expertos MXFP4, sirve para verificar que la conversión a MXFP8 en carga produce tensores con las formas esperadas.
- Pruebas de integración de la API compatible con OpenAI: el ejemplo de la model card lanza peticiones a `/v1/chat/completions` con `reasoning_effort` y `max_tokens`, lo que permite testear el enrutado de parámetros del servidor.
- Verificación de decodificación especulativa MTP: con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'` se puede medir que la cabeza draft se invoca y que el muestreo acepta tokens especulados.
- Pruebas de regresión de parsers de tool calling y razonamiento: útil en CI para detectar roturas en los parsers de Mistral cuando se actualiza el fork.
- Validación de la ruta multimodal: al conservar la torre de visión y el pipeline `image-text-to-text`, permite comprobar que el preprocesado de imágenes con patch 14 y merge 2 llega correctamente al modelo.
- Benchmark de arranque y memoria: con 34,6 MB de pesos, mide el coste fijo de inicialización del servidor vLLM (compilación JIT de DeepGEMM, carga de kernels Hopper) sin el ruido de los 63,29 GB del checkpoint real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los pesos aleatorios no producen texto con sentido, por lo que cualquier métrica de calidad sería inaplicable.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; con 34,6 MB de pesos en disco y 17,23M elementos BF16 el checkpoint cabe holgadamente en cualquier GPU, pero el servidor vLLM reserva memoria para caché KV y buffers de compilación.
- El ejemplo de la model card está orientado a GPUs Hopper (SM90) con CUDA 12.9 y GCC 13, compilando los kernels desde código fuente.
- El fork de Mistral publica solo wheels para CUDA 13, que un driver CUDA 12.2 no puede cargar; se requiere compilación desde fuente o driver de compatibilidad NVIDIA 560.
- Opciones de despliegue: exclusivamente el fork de vLLM de Mistral (`github.com/mistral/Mistral5-NemoChonk-Preview`, commit `16916ca`); no hay soporte documentado en llama.cpp, Ollama ni TGI.
- Variables de entorno relevantes en el ejemplo: `VLLM_USE_FLASHINFER_SAMPLER=0`, `TORCH_CUDA_ARCH_LIST=9.0` y `LD_LIBRARY_PATH` apuntando a `/usr/local/cuda/compat`.
- Latencia y throughput: no disponibles; al tratarse de un modelo de depuración con pesos aleatorios, las cifras no serían representativas del modelo real.
- El modelo base declarado (95,2B parámetros, checkpoint de 63,29 GB en 4 archivos) sí requiere hardware de gran escala, pero esos requisitos no se detallan en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `tiny-random/nemochonk-nano-preview` | 17,23M elementos BF16 + 4,85K F32 + 104,45K U8 (checkpoint de depuración) | No especificada; ejemplo con 4096 | No disponible | Hugging Face, 13 descargas, 0 likes |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95,2B totales, 7B activos (MoE) | No disponible | No disponible | Hugging Face (modelo base) |
| Otros checkpoints `tiny-random` de Hugging Face | Variable | No disponible | No disponible | Hugging Face |

La comparativa directa con alternativas de la misma categoría no está disponible: este checkpoint no compite en calidad de generación con ningún modelo, sino que replica la estructura del NemoChonk-Nano para pruebas de infraestructura. Frente al modelo base, las diferencias son de escala (hidden 32 frente a 3.072; 5 bloques frente a 40; 16 expertos frente a 512; torre de visión de 2 capas frente a 30) y de propósito (depuración frente a inferencia real).

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no produce texto ni respuestas con sentido, y la model card lo advierte de forma explícita.
- No hay información sobre sesgos, porque no ha habido entrenamiento.
- El riesgo de alucinación es total en el sentido literal: cualquier salida es ruido estadístico.
- La licencia no está disponible, por lo que no se puede asumir uso comercial sin consultar al autor.
- Los idiomas soportados no están disponibles; el tokenizador Tekken v6 cubre 262.144 entradas, pero no se documenta cobertura lingüística.
- El despliegue depende de un fork específico de vLLM con commit fijado (`16916ca`) y de compilación manual de kernels para SM90; no es portable a otras pilas de inferencia.
- El fork publica solo wheels para CUDA 13, lo que obliga a compilar desde fuente en entornos con CUDA 12.x.
- El ejemplo de servicio fija `--max-model-len 4096`, muy por debajo del contexto que se esperaría en el modelo base; no hay datos del contexto real del NemoChonk-Nano.
- El checkpoint no debe usarse en producción ni para evaluar calidad, solo para validar infraestructura.
- La fecha de creación del repo (2026-12-20) y el modelo base referenciado no permiten verificar su correspondencia con versiones públicas de Mistral; conviene contrastar con el repositorio oficial antes de integrarlo en un pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/nemochonk-nano-preview
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Script de creación del checkpoint: `.meta/create_model.py` (dentro del repo)
- Log de estructura del modelo: `.meta/model.log` (dentro del repo)
- Entorno de generación: `.meta/env.json` (dentro del repo)
