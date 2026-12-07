# Shiftedx/Qwen4-35B-A3B-MLX-Quality

## Resumen

Qwen4-35B-A3B-MLX-Quality es una cuantización de 4 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, empaquetada específicamente para el runtime MLX de Apple. La desarrolla el usuario independiente Shiftedx y está pensada para ejecutar un modelo de mezcla de expertos (MoE) con capacidades de visión y texto sobre hardware Apple Silicon, aprovechando la memoria unificada en lugar de GPUs dedicadas. El modelo base es un MoE con 55.964.637.075 parámetros totales según el recuento real de safetensors, aunque la nomenclatura comercial lo denomina "35B-A3B", lo que sugiere 35.000 millones de parámetros totales y 3.000 millones activos por token en el checkpoint original.

La relevancia de esta ficha está en que no se trata de una cuantización genérica: la receta "Quality" aplica precisiones mixtas selectivas (8 bits en 142 módulos, 6 bits en 120 módulos de expertos compartidos y BF16 en 60 proyecciones recurrentes de entrada), reconstruidas directamente desde el checkpoint original. Además, conserva la torre de visión a precisión de origen y usa cuantización afín de 4 bits con tamaño de grupo 64 para los pesos de lenguaje.

El autor publica una cualificación de benchmarks propia (Shiftedx Bench v0.5.1) sobre un Apple M4 Max con 64 GiB de memoria unificada, con resultados separados por categorías (calidad, contexto largo, tool calling, agéntico y visión) en lugar de una puntuación compuesta. Es un artefacto de despliegue local, no un modelo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión), pesos en formato MLX; modelo base qwen4_moe |
| Parametros totales | 55.964.637.075 (recuento real de safetensors); denominación comercial 35B-A3B |
| Parametros activos | 3.000 millones según la nomenclatura "A3B" del modelo base (dato no confirmado en la información proporcionada) |
| Longitud de contexto | 65.536 tokens efectivos probados; el benchmark cubre prompts de 4.096, 16.384, 65.536 y 131.072 tokens, con fallo de recuperación a 131.072 |
| Tipos de cuantizacion | 4 bits afín (grupo 64) en pesos de lenguaje; 8 bits afín en routers elegibles; 8 bits en 142 módulos; 6 bits en 120 módulos de expertos compartidos; BF16 en 60 proyecciones recurrentes de entrada; torre de visión a precisión de origen |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 33,3 GB de repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales (pipeline image-text-to-text), que incluye una torre de visión y, según la model card, pesos nativos MTP (multi-token prediction) disponibles en el checkpoint fuente. La model card menciona además "proyecciones recurrentes de entrada" y "tablas n-gram PLE", lo que apunta a componentes híbridos o de atención lineal en la arquitectura original, aunque no se detalla su funcionamiento.

Esta ficha no entrena el modelo: parte del espejo BF16 de Unsloth, verifica que los 33 shards de origen coinciden con el release oficial de Qwen (hash a hash) y aplica una cuantización por capas con precisión selectiva. Los routers elegibles se cuantizan a 8 bits para preservar la estabilidad del enrutamiento MoE, los expertos compartidos a 6 bits y las proyecciones recurrentes de entrada se mantienen en BF16. No hay información sobre el dataset de entrenamiento, número de tokens, RLHF o DPO del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento configurable (`reasoning_effort=high` en las pruebas del autor).
- Comprensión de imagen y texto (pipeline image-text-to-text), con torre de visión a precisión completa.
- Tool calling y function calling, con soporte de llamadas XML de Qwen mediante un parche incluido para MLX-VLM.
- Razonamiento agéntico multi-paso (categoría "Agentic" del benchmark, 2/2 en la ejecución original).
- Procesamiento de contexto largo: recuperación verificada hasta 65.536 tokens.
- Codificación JSON nativa mediante esquemas JSON (con parche `native-json.patch`).
- Codificación de mensajes nativa de Qwen4 con `preserve_thinking` habilitado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente local multimodal en Mac: ejecutar el modelo con MLX-VLM sobre Apple Silicon para conversaciones texto-imagen sin conexión a la nube, aprovechando los 64 GiB de memoria unificada del M4 Max probado.
- Análisis de documentos con contexto largo: procesar contratos o informes de hasta 65.536 tokens con recuperación fiable de pasajes, útil para resumen y extracción de datos.
- Automatización de tool calling: integrar el servidor OpenAI-compatible de MLX-VLM con llamadas XML de Qwen para orquestar APIs internas en flujos de automatización.
- Agentes de múltiples pasos: usar el modo de razonamiento alto y el soporte agéntico para tareas que requieren planificación y ejecución secuencial de acciones.
- Extracción estructurada con JSON: emplear los esquemas JSON nativos para generar salidas parseables en pipelines de datos, con el parche de JSON nativo aplicado.
- Prototipado de aplicaciones de visión: describir imágenes, responder preguntas visuales o clasificar contenido gráfico en entornos de desarrollo sobre macOS.
- Evaluación y benchmarking local: reproducir Shiftedx Bench con las configuraciones fijadas (sampler, presupuesto de 133.120 tokens, KV sin cuantizar) para comparar variantes de cuantización.

## Benchmarks y rendimiento

Resultados publicados por el autor con Shiftedx Bench v0.5.1 sobre Apple M4 Max (64 GiB), revisión `cb11e46`, MLX 0.32.5, MLX-VLM bb22412, decodificación autorregresiva, KV cache desactivada, una sola petición:

| Lane | Original (greedy) | Recommended settings + JSON schemas | Tiempo medio (original) |
|---|---:|---:|---:|
| Quality | 4/10 (40,0 %) | 7/10 | 1,75 s |
| Long context | 5/15 (33,3 %) | 13/15 | 25,26 s |
| Tool calling | 5/6 (83,3 %) | 6/6 | 1,01 s |
| Agentic | 2/2 (100,0 %) | 1/2 | 5,32 s |
| Vision | 1/4 (25,0 %) | 4/4 | 0,99 s |

Notas del autor: los centinelas de recuperación pasaron a 65.536 tokens y fallaron a 131.072; el estado de 260.096 tokens no se ejecutó. Los fallos de JSON estricto incluyeron salida con vallas Markdown en 9 casos de contexto largo, 1 de calidad y 3 de visión. El tiempo total medido de la ejecución original fue de 417,13 segundos. No se publican cifras de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- Repositorio de 33,3 GB en safetensors; se necesita memoria unificada suficiente para pesos más caché KV y activaciones.
- Host de referencia del autor: Apple M4 Max con 64 GiB de memoria unificada, con MLX 0.32.5 y MLX-VLM revisión bb22412.
- No cabe en GPUs consumer tipo RTX 4090 (24 GB) por el tamaño de pesos; está diseñado para Apple Silicon con memoria unificada amplia (M-series Max/Ultra).
- Despliegue mediante `mlx_vlm.server` con `--trust-remote-code --max-kv-size 65536`; requiere aplicar el parche `qwen4-native-processor.patch` para el servidor OpenAI-compatible.
- Presupuesto de petición usado en benchmarks: 133.120 tokens totales, una secuencia activa, KV sin cuantizar.
- Throughput y latencia de decodificación: no disponibles (el autor no reporta tok/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Quality (esta ficha) | 55,96 B reales (MoE, ~3 B activos) | 65.536 efectivos | Apache 2.0 | safetensors MLX | Cuantización selectiva 4/6/8 bits + BF16 |
| Qwen/Qwen4-35B-A3B (base) | 35 B nominales (MoE) | no disponible | Apache 2.0 | safetensors BF16 | Checkpoint original, sin cuantizar |
| unsloth/Qwen4-35B-A3B | 35 B nominales (MoE) | no disponible | Apache 2.0 | safetensors BF16 | Espejo BF16 usado como fuente |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Resultados de benchmark específicos de una revisión, runtime y host concretos; cambiar precisión de pesos, KV, modo de razonamiento o plantilla invalida la comparación.
- Fallo de recuperación en contexto largo a 131.072 tokens: el contexto efectivo fiable es 65.536.
- Fallos de JSON estricto por salida con vallas Markdown en varios casos; requiere el parche de JSON nativo y esquemas para mitigarlo.
- El modo agéntico empeoró con los ajustes recomendados (2/2 a 1/2), lo que indica sensibilidad a la configuración del sampler.
- Requiere aplicar un parche a una revisión concreta de MLX-VLM (`bb22412`); otras revisiones pueden no funcionar.
- Pesos MTP nativos no incluidos en este paquete (solo en el checkpoint fuente).
- Idiomas soportados no documentados; riesgo de comportamiento desigual fuera de los idiomas del modelo base.
- Riesgo de alucinación y sesgos del modelo base no evaluados en esta cuantización.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Solo 630 descargas y 0 likes: artefacto reciente (diciembre de 2026) sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-Quality
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Espejo BF16 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Revisión del modelo base citada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Revisión de MLX-VLM usada: https://github.com/Neywa-Labs/mlx-vlm/commit/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Benchmark Shiftedx Bench v0.5.1: https://huggingface.co/datasets/Shiftedx/shiftedx-bench/tree/9a43027a84dc4a4a283220f58314b5768245ec58
- Revisión del modelo evaluada: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-Quality/tree/cb11e4613a870a4f4b00950ae62f9e5c49bb3a52
