# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-3bit es una cuantización en formato MLX desarrollada por Xylolabs sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, una variante de la familia Mistral 5 Nano. El modelo original es un mixture-of-experts (MoE) con 95,2B parámetros totales y 6,7B activos, entrenado conjuntamente por Mistral y NVIDIA a través de la Nemotron Coalition, con una ventana de contexto de 1 millón de tokens y entrada multimodal (texto e imagen).

La cuantización reduce el peso del repositorio a 48,2 GB mediante una combinación de 3 bits afines calibrados para los expertos enrutados del MoE (group_size=64), 8 bits afines para las proyecciones de texto no enrutadas (group_size=64) y BF16 para los pesos de visión. Esto permite ejecutar un modelo de clase frontera en hardware Apple Silicon mediante Metal y MLX, con una degradación media KL de 0,03744 frente a la referencia MXFP4+BF16.

La relevancia de esta publicación radica en dos factores: por un lado, Mistral 5 Nano Preview es uno de los primeros modelos abiertos de Mistral entrenados junto a NVIDIA con capacidades multimodales y 1M de contexto; por otro, esta cuantización ofrece una alternativa viable para desarrolladores en macOS que necesiten inferencia local de un MoE de 95B sin depender de GPUs de datacenter. Además, el repositorio incluye un loader autonómo (`mlx_mistral_large5.py`) porque el soporte de `mistral_large5` en `mlx-lm` todavía está pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, con encoder de visión; arquitectura `mistral_large5` |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B (modelo base) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | 3-bit affine (group_size=64) para expertos enrutados; 8-bit affine (group_size=64) para proyecciones de texto no enrutadas; BF16 para pesos de visión; 3,85 bpw efectivos |
| Idiomas soportados | Aproximadamente 50 idiomas según la model card del modelo base; datos específicos por idioma no disponibles |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiquetada como `other` en HF) |
| Formato de pesos | MLX safetensors (`mlx`, `safetensors`), tokenizer `tekken.json`; librería `mlx` |
| Modalidades | Texto e imagen como entrada; texto como salida |
| Tokenizer | n4-v6, vocabulario de ~262k tokens |
| Esfuerzo de razonamiento | Configurable: low / high / max (por defecto: high) |
| Tamano del repo | 48,2 GB |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 95,2B parámetros totales y 6,7B activos por token, construido sobre la arquitectura `mistral_large5`. Es el primer modelo preentrenado conjuntamente por Mistral y NVIDIA a través de la Nemotron Coalition. Incorpora un encoder de visión para la entrada multimodal y un tokenizer propio (`n4-v6`) con un vocabulario aproximado de 262.000 tokens. El entrenamiento se realiza originalmente en precisión MXFP4, lo que reduce el footprint de memoria del modelo base y permite servirlo en una única GPU H100 o H200 en FP8.

La cuantización que ocupa esta ficha aplica una estrategia diferenciada según el tipo de peso: los expertos enrutados del MoE se cuantizan a 3 bits afines calibrados (group_size=64), las proyecciones de texto no enrutadas permanecen en 8 bits afines (group_size=64) y los pesos del encoder de visión se mantienen en BF16. Este esquema alcanza 3,85 bits por peso (bpw) efectivos y un tamaño total de 48,16 GB. El proceso de calibración se evaluó frente a una referencia nativa MXFP4+BF16 sobre WikiText-2, Mistral v15 chat y un corpus de texto reservado (160×512 tokens), obteniendo una divergencia KL media de 0,03744 y una concordancia top-1 del 92,66 %. El repositorio incluye además un loader autónomo en Metal (`mlx_mistral_large5.py`) porque `mlx-lm` no da todavía soporte oficial a la arquitectura `mistral_large5`.

## Capacidades

- Generación de texto y razonamiento multi-paso con esfuerzo configurable (low, high, max).
- Capacidad multimodal: acepta texto e imágenes como entrada y produce texto.
- Generación de código y asistencia en tareas de programación.
- Matemáticas y razonamiento estructurado.
- Comprensión y generación multilingüe en aproximadamente 50 idiomas (según el modelo base).
- Procesamiento de documentos extensos y sesiones agénticas prolongadas gracias a la ventana de 1M de tokens.
- Soporte de tool calling y flujos agénticos: la model card recomienda descomponer la tarea en pasos explícitos y definir las herramientas disponibles; el soporte formal de function calling no está detallado en la documentación proporcionada.
- Modo de razonamiento ajustable por petición (`reasoning_effort`), con etiquetas think internas gestionadas por el tokenizer Mistral (`mistral-common`).
- Compatible con el pipeline `image-text-to-text` de Hugging Face.

## Casos de uso

- Asistencia en programación local en macOS: un desarrollador con un Mac con Apple Silicon puede ejecutar el modelo cuantizado a 3 bits mediante MLX para autocompletado, refactorización y explicación de código sin conexión a la nube, aprovechando los 6,7B parámetros activos del MoE para mantener latencia razonable.
- Análisis de documentos extensos: la ventana de 1M tokens permite procesar libros técnicos, expedientes o informes completos en una sola pasada, resumiendo o extrayendo información estructurada sin segmentación previa.
- Agentes autónomos de múltiples pasos: con `reasoning_effort="max"` y un system prompt explícito que defina herramientas, el modelo puede descomponer tareas complejas (investigación, gestión de ficheros, consultas a APIs) en secuencias de acciones encadenadas.
- Atención al cliente automatizada: conversaciones multi-turno con contexto muy largo que mantienen el historial completo del cliente en la ventana de 1M tokens, con razonamiento en modo low para reducir latencia.
- Procesamiento de documentos con imágenes: el pipeline `image-text-to-text` permite extraer información de capturas de pantalla, diagramas o documentos escaneados acompañados de instrucciones en texto, útil para digitalización de formularios o revisión de facturas.
- Traducción y localización multilingüe: aproximadamente 50 idiomas soportados; adecuado para pipelines de traducción de documentación técnica o contenido de producto con matices de razonamiento en modo high.
- Prototipado e investigación local: investigadores que necesiten evaluar o hacer fine-tuning de un modelo de clase frontera en un Mac pueden usar esta cuantización como punto de partida, con una degradación media KL de 0,037 frente a la referencia.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad de la cuantización frente a la referencia nativa MXFP4+BF16, no benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) del modelo base.

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit (3-bit + 8-bit) | 48,16 GB | 3,85 | 0,03744 | 0,03521 | 0,02527 | 0,05182 | 92,66 % | 7/7 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) del modelo base en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el repositorio ocupa 48,2 GB en disco, por lo que se necesita al menos ese tamaño de memoria unificada en Apple Silicon para cargar los pesos en BF16/computación mixta; el margen para KV cache y activaciones depende de la longitud de contexto (que puede crecer significativamente con 1M tokens).
- Hardware objetivo de esta cuantización: Apple Silicon con Metal (requiere `mlx` y el loader incluido `mlx_mistral_large5.py`); no está pensada para GPUs NVIDIA/AMD en su formato actual.
- Modelo base sin cuantizar (según la model card): 1× H100 o 1× H200 en FP8.
- Cabe en GPU consumer: no para el formato MLX (requiere Apple Silicon); en su formato original MXFP4 requiere GPUs de datacenter de la clase H100/H200.
- Opciones de despliegue: `mlx` (con `mlx_mistral_large5.py` incluido en el repo) sobre Apple Silicon; el modelo base está pensado para servirse en GPUs NVIDIA con vLLM u otras soluciones de inferencia compatibles con MXFP4/FP8, aunque no se especifican en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-3bit | 95,2B (6,7B activos) | 1M | Texto + imagen -> texto | Mistral 5 Ecosystem Open-Weight License | Hugging Face, formato MLX 3-bit |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B (6,7B activos) | 1M | Texto + imagen -> texto | Mistral 5 Ecosystem Open-Weight License | Hugging Face, MXFP4 |
| Otros MoE de clase 90-100B con ~6-8B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos detallados de modelos comparables en la información proporcionada más allá del modelo base del que deriva esta cuantización.

## Limitaciones y advertencias

- El soporte oficial de `mlx-lm` para `mistral_large5` todavía está pendiente; el repositorio requiere el loader autónomo incluido (`mlx_mistral_large5.py`) y llamadas manuales al modelo, lo que complica su integración en pipelines estándar.
- La cuantización a 3 bits introduce una degradación medible: divergencia KL media de 0,03744 y concordancia top-1 del 92,66 % frente a la referencia; en el corpus reservado la KL sube hasta 0,05182, lo que puede afectar a tareas sensibles a detalles finos.
- La evaluación de calidad solo se reporta sobre texto (WikiText-2, chat y texto reservado); no hay métricas de fidelidad de la cuantización en la rama de visión.
- La licencia Mistral 5 Ecosystem Open-Weight License (etiquetada como `other`) impone condiciones específicas de uso; es necesario revisar `LICENSE.md` antes de desplegar en producción comercial.
- La model card advierte que el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- La ventana de 1M tokens incrementa el consumo de memoria de la KV cache en tiempo de ejecución; el repositorio de 48,2 GB es solo el peso de los parámetros.
- El modelo está etiquetado como Preview, lo que implica que puede haber cambios de arquitectura o tokenizer en versiones futuras; no es una versión estable de producción.
- Riesgo de alucinación no cuantificado en la información disponible; como todo LLM de clase frontera, requiere validación en dominios de alta precisión.
- Idiomas: aproximadamente 50 según el modelo base, pero no hay datos de rendimiento por idioma disponibles en esta ficha.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio de la cuantización en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Modelo base en Hugging Face: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Loader referenciado en la model card (repo de Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit/blob/main/LICENSE.md
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
