# nota-ai/Kimi-K3.1-Pro-Global-Pruned-37

## Resumen

Kimi-K3.1-Pro-Global-Pruned-37 es una versión comprimida del modelo multimodal moonshotai/Kimi-K3.1-Pro, desarrollada por Nota Inc. (nota-ai). La intervención consiste en una poda no uniforme de expertos enrutados: se elimina el 37,5% de los expertos enrutados del backbone MoE, pasando de 82.432 a 51.520 expertos globales, lo que reduce el checkpoint de 1.454 GiB a 948 GiB. El objetivo es hacer viable el despliegue del modelo original en configuraciones de 8 x NVIDIA B200 con tensor parallelism, algo imposible con el checkpoint original en MXFP4.

El modelo conserva la arquitectura multimodal (pipeline image-text-to-text), el contexto de hasta 1.048.576 tokens y el soporte de decodificación especulativa DSpark del modelo base. Está pensado para equipos que necesitan servir un modelo de razonamiento de escala frontera con capacidades de visión y tool calling en hardware B200, aceptando una degradación mínima en benchmarks de conocimiento (por ejemplo, -0,77 puntos en GPQA-Diamond).

La relevancia actual radica en que demuestra una vía práctica de compresión selectiva de MoE masivos: en lugar de cuantizar agresivamente, se eliminan expertos redundantes preservando las capas críticas (primeras y últimas MoE conservan los 896 expertos, la capa 0 permanece densa). El resultado es un modelo servible con vLLM sobre 8 B200 con caché KV FP8 de 1.415.974 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con poda de expertos, base kimi_k31 |
| Parametros totales | 1.758.860.943.936 (~1,76 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 8-bit (tag compressed-tensors); checkpoint servido en FP8 KV cache; base original en MXFP4 |
| Idiomas soportados | no disponible (evaluado en inglés y coreano) |
| Licencia | kimi-k3.1-pro (other), con compromiso de notificación a Nota Inc. |
| Formato de pesos | safetensors (fastsafetensors para carga), compressed-tensors |

## Arquitectura y entrenamiento

El modelo parte de moonshotai/Kimi-K3.1-Pro, un transformer con mezcla de expertos (MoE) y codificador de visión. Nota Inc. aplica una poda global no uniforme de expertos enrutados: los 82.432 expertos originales se reducen a 51.520, con entre 536 y 616 expertos por capa. Las dos primeras y las dos últimas capas MoE conservan la totalidad de sus 896 expertos, y la capa 0 se mantiene densa, preservando la capacidad de representación en los extremos de la red. Los identificadores de expertos conservados se documentan en `pruning_info.json` y el número por capa en `text_config.num_experts_per_layer` del `config.json`.

No se especifican en la información disponible los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF/DPO). La innovación técnica destacable es la propia metodología de poda selectiva combinada con decodificación especulativa DSpark (modelo borrador Inferact/Kimi-K3.1-Pro-DSpark-preview, 5 tokens especulativos, muestreo probabilístico) y caché KV en FP8, que permiten servir 1M de contexto en 8 x B200. El checkpoint no soporta expert parallel load balancing (EPLB) ni la ruta de decodificación `latency_specialized`.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de razonamiento (reasoning effort configurable hasta máximo).
- Comprensión de imágenes (pipeline image-text-to-text con codificador de visión habilitado).
- Generación de código y resolución de problemas matemáticos (evaluado en LiveCodeBench v6 y AIME 2026).
- Tool calling / function calling nativo (parser `kimi_k3` en vLLM, `--enable-auto-tool-choice`).
- Soporte de agentes y razonamiento multi-turno gracias al contexto de 1M tokens.
- Capacidades multilingües: evaluación reportada en inglés y coreano (IFEval, IFBench, BenchMAX IFEval-ko, KoBALT, CLIcK).
- Decodificación especulativa integrada (DSpark) para acelerar la generación.
- Etiquetas think para el modo de razonamiento (parser `kimi_k3`).

## Casos de uso

- Razonamiento científico y técnico de alta exigencia: con 93,43 en GPQA-Diamond, es adecuado para asistentes de investigación que responden preguntas de nivel doctorado en física, química y biología, aprovechando el modo de razonamiento máximo.
- Generación de código en producción: su 92,37 en LiveCodeBench v6 y el soporte de tool calling permiten integrarlo en pipelines de CI/CD como agente que escribe, revisa y ejecuta pruebas mediante llamadas a herramientas.
- Análisis de documentos extensos con imágenes: el contexto de 1M tokens y el codificador de visión permiten procesar informes, planos o capturas junto con texto largo en una sola pasada.
- Agentes autónomos multi-paso: la ventana de 1M tokens y el parser de razonamiento `kimi_k3` habilitan bucles de planificación-ejecución con historial completo sin truncamiento.
- Atención al cliente multilingüe (inglés/coreano): los resultados en BenchMAX IFEval-ko (94,24) y KoBALT (75,43) lo hacen apto para soporte en coreano con seguimiento de instrucciones fiable.
- Evaluación y benchmarking de modelos frontera: al caber en 8 x B200 mientras el original requiere 8 x B300, sirve como sustituto práctico para laboratorios que quieran reproducir evaluaciones a escala sin acceso a B300.
- Investigación sobre compresión de MoE: la publicación de `pruning_info.json` y la receta de poda lo convierten en referencia para estudiar el impacto de la poda selectiva de expertos.

## Benchmarks y rendimiento

| Benchmark | Original (model card) | Este modelo (B200 x 8) | Delta |
|---|---|---|---|
| IFEval (inglés) | no disponible | 95,22 | - |
| IFBench (inglés) | no disponible | 76,51 | - |
| GPQA-Diamond (inglés) | 94,20 | 93,43 | -0,77 |
| AIME 2026 (inglés) | no disponible | 96,67 | - |
| LiveCodeBench v6 (inglés) | no disponible | 92,37 | - |
| BenchMAX IFEval-ko (coreano) | no disponible | 94,24 | - |
| KoBALT (coreano) | no disponible | 75,43 | - |
| CLIcK (coreano) | no disponible | 84,76 | - |

Configuración de evaluación: longitud máxima de generación de 65.536 tokens (incluido razonamiento), reasoning effort máximo, temperatura 1,0, top-p 0,95. El original no cabe en 8 x B200, por lo que solo se dispone de la puntuación de GPQA-Diamond reportada por el autor del modelo base.

## Requisitos de hardware

- Checkpoint de 948 GiB, servible en 8 x NVIDIA B200 con tensor parallelism (TP8).
- El checkpoint original (1.454 GiB en MXFP4) no cabe en 8 x B200; requiere 8 x B300.
- Caché KV en FP8 con `max-model-len 1.048.576` y `--gpu-memory-utilization 0.985` proporciona 1.415.974 tokens de caché KV.
- No cabe en GPUs de consumo (RTX 4090, etc.) ni en configuraciones de una sola GPU.
- Despliegue mediante vLLM: imagen `vllm/vllm-openai:kimi-k31` (vLLM `0.1.dev24216+g266e88c05`) con parche `apply_patch.py` del repositorio.
- Carga con `--load-format fastsafetensors`; decodificación especulativa con `--speculative-config` apuntando a Inferact/Kimi-K3.1-Pro-DSpark-preview.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware mínimo | Notas |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-Global-Pruned-37 | ~1,76 B (total) | 1M | kimi-k3.1-pro (other) | 8 x B200 (948 GiB) | Poda 37,5% expertos; GPQA 93,43 |
| moonshotai/Kimi-K3.1-Pro (original) | ~1,76 B (total, sin podar) | 1M | kimi-k3.1-pro | 8 x B300 (1.454 GiB MXFP4) | GPQA 94,20 |
| Alternativas de misma escala | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información |

## Limitaciones y advertencias

- La poda del 37,5% de expertos puede degradar capacidades no evaluadas; solo se reporta GPQA-Diamond con una caída de 0,77 puntos, pero el resto de benchmarks no tiene comparación con el original.
- No soporta expert parallel load balancing (EPLB) ni la ruta de decodificación `latency_specialized`.
- Licencia `kimi-k3.1-pro` con compromiso de notificación a Nota Inc. (contact@nota.ai) si la empresa supera 100 M USD de ingresos anuales y usa el modelo comercialmente, si fabrica semiconductores/aceleradores, o si ofrece el modelo en producto de pago, SDK o servicio alojado.
- El acceso está condicionado a un formulario gated con datos de organización, país y uso previsto.
- Riesgo de alucinación inherente a modelos de razonamiento de gran escala; no se documentan mitigaciones específicas.
- Idiomas soportados no declarados formalmente; la evaluación se limita a inglés y coreano, sin datos para castellano.
- Requiere parchear vLLM manualmente (el soporte no está en una release estable), lo que añade riesgo operativo en producción.
- El modelo base original no cabe en 8 x B200, por lo que no es posible una comparación directa completa en el mismo hardware.

## Enlaces

- Hugging Face: https://huggingface.co/nota-ai/Kimi-K3.1-Pro-Global-Pruned-37
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Receta vLLM: https://recipes.vllm.ai/moonshotai/Kimi-K3.1-Pro
- Modelo borrador especulativo: Inferact/Kimi-K3.1-Pro-DSpark-preview
- Contacto Nota Inc.: contact@nota.ai
