# zenlm/zen7-35b-a3b-nvfp4

## Resumen

Zen 7 (35B-A3B) en formato NVFP4 es un checkpoint cuantizado a 4 bits nativo para NVIDIA Blackwell del modelo multimodal de razonamiento, programación y uso agentico de Hanzo AI, Inc. y Zoo Labs Foundation Inc. (Zen LM). El modelo base es una arquitectura MoE dispersa de 35B parámetros totales con aproximadamente 3B activos por token, complementada con una tabla de embeddings n-gram por capa (PLE) de 20B parámetros y cabezas de predicción multi-token (MTP) de 2B. Esta variante NVFP4, generada con NVIDIA ModelOpt 0.48.0 en precisión mixta, empaqueta los expertos enrutados en FP4 (E2M1 con escalas de bloque FP8 cada 16 elementos) mientras conserva en BF16 las partes densas, de visión y MTP.

El interés de esta ficha reside en que es una de las primeras distribuciones públicas de un MoE multimodal de este tamaño en formato NVFP4 listo para ejecutarse sobre Tensor Cores de quinta generación (SM100/SM120/SM121) mediante el motor propietario hanzo-engine, con API compatible con OpenAI. Frente al checkpoint BF16, el repositorio ocupa 46,9 GB, lo que reduce significativamente los requisitos de VRAM y memoria de sistema para servir el modelo.

La licencia Apache 2.0 y la preservación íntegra de las capacidades multimodales (333 tensores de visión), de las herramientas MCP (19 herramientas canónicas de Hanzo) y de la recurrencia de núcleo en tres pasadas lo convierten en una opción relevante para despliegues agenticos en producción sobre hardware Blackwell, aunque su ecosistema de inferencia está todavía muy ligado al runtime del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atención lineal y completa, 4-stream hyper-connections, recurrencia de núcleo en 3 pasadas y cabezas MTP; multimodal (visión) |
| Parametros totales | 56.823.261.843 (según safetensors); 35B núcleo + ~20B tabla PLE n-gram + ~2B MTP |
| Parametros activos | ~3B por token (MoE, 256 expertos enrutados por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1, group_size=16, escalas FP8 E4M3 por bloque + escala tensorial FP32) en expertos enrutados; FP8 en tabla PLE; BF16 en densas, visión y MTP |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 46,9 GB) + hf_quant_config.json + zen7_loop_weights.safetensors |

## Arquitectura y entrenamiento

El modelo base Zen 7 (35B-A3B) es un transformer de mezcla de expertos con 256 expertos enrutados por capa, de los cuales se activan aproximadamente 3B parámetros por token. Incorpora una combinación de atención lineal (`linear_attn`) y atención completa (`self_attn`), hyper-connections de cuatro flujos en las capas densas 24 a 39, y una recurrencia de núcleo en tres pasadas embebida en las capas 12 a 27 mediante el fichero `zen7_loop_weights.safetensors`. Adicionalmente, incluye una tabla de embeddings n-gram por capa (PLE) de unos 20B parámetros y cabezas de predicción multi-token (MTP) de 2B para decodificación especulativa. La torre de visión consta de 333 tensores `model.visual*`.

La cuantización NVFP4 se ha realizado con NVIDIA ModelOpt 0.48.0 en modo MIXED_PRECISION. Los expertos enrutados de las 40 capas se empaquetan en FP4 E2M1 con escalas de bloque FP8 E4M3 cada 16 elementos, escala tensorial FP32 e `input_scale` calibrado por experto. La tabla PLE se mantiene en FP8, mientras que las capas densas, la visión, el router y las cabezas MTP se conservan en BF16. No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento interno accesible mediante etiquetas think.
- Programación agentica: orquestación nativa de `<tool_call>` sobre las 19 herramientas canónicas MCP de Hanzo (`fs`, `code`, `exec`, `git`, `fetch`, `workspace`, `browser`, `computer`, `ui`, `kai`, `think`, `plan`, `memory`, `tasks`, `tracker`, `coding`, `research`, `skills`, `hanzo`).
- Ejecución con harness mínimo Freehand para flujos agenticos.
- Capacidades multimodales de imagen a texto: todos los tensores de visión se preservan en BF16.
- Decodificación especulativa mediante cabezas MTP de 2B parámetros.
- Identidad nativa sin system prompt y alineamiento calibrado de rechazos, orientado a minimizar falsos rechazos en cargas técnicas benignas.
- Soporte multilingüe con foco en inglés, chino y cobertura multilingüe general.
- Aceleración nativa W4A4 en Tensor Cores Blackwell (SM100/SM120/SM121) mediante hanzo-engine.

## Casos de uso

- Agente de programación en producción: el modelo puede invocar las herramientas `code`, `exec` y `git` de forma nativa para leer repositorios, aplicar parches y ejecutar tests dentro de un bucle agentico, aprovechando el soporte MCP y el harness Freehand.
- Automatización de operaciones con ficheros y shell: las herramientas `fs`, `workspace` y `exec` permiten construir asistentes que manipulan el sistema de archivos y lanzan comandos de forma controlada, con trazas auditables por herramienta.
- Análisis de documentos e imágenes en pipelines de investigación: la torre de visión en BF16 permite extraer información de capturas, diagramas o PDFs renderizados y combinarla con la herramienta `research` para síntesis.
- Asistente conversacional multilingüe con contexto largo: al ser un MoE de ~3B activos, ofrece un coste por token bajo en despliegues con muchas conversaciones simultáneas, adecuado para atención al cliente en inglés y chino.
- Orquestación de navegador y UI: las herramientas `browser`, `computer` y `ui` habilitan agentes que automatizan flujos web y de escritorio, útiles en QA end-to-end y RPA.
- Memoria y planificación de tareas de larga duración: las herramientas `memory`, `tasks`, `plan` y `tracker` permiten construir agentes que mantienen estado entre sesiones y descomponen objetivos complejos.
- Despliegue en clústeres Blackwell con API compatible OpenAI: sustitución directa de endpoints mediante `hanzo-engine serve` en el puerto 36900, con cuantización NVFP4 para maximizar densidad por GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 46,9 GB en NVFP4; se requiere al menos una GPU con 48 GB o superior para cargar los pesos completos, más overhead de KV cache y activaciones.
- GPU recomendadas: NVIDIA Blackwell (SM100, SM120, SM121) para aprovechar las GEMM W4A4 en Tensor Cores; en la práctica, B200, GB200 o RTX 50 series con suficiente VRAM. No se garantiza soporte nativo NVFP4 en generaciones anteriores (Hopper, Ada).
- Cabe en consumer GPU: previsiblemente en RTX 5090 (32 GB) no cabría el checkpoint completo; se requeriría hardware profesional de 48 GB o más, o bien recurrir a la variante GGUF del modelo base.
- Opciones de despliegue: hanzo-engine (runtime oficial, API compatible OpenAI); transformers como librería de carga; no se documenta soporte de vLLM, TGI, llama.cpp u Ollama para este checkpoint NVFP4 específico.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Zen 7 35B-A3B NVFP4 | 56,8B (35B núcleo + 20B PLE + 2B MTP) | ~3B | no disponible | NVFP4 / FP8 / BF16 mixto | Apache 2.0 | Hugging Face + hanzo-engine |
| Zen 7 35B-A3B BF16 | 35B núcleo | ~3B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Zen 7 35B-A3B GGUF | 35B núcleo | ~3B | no disponible | GGUF (varias) | Apache 2.0 | Hugging Face |
| Zen 7 Coder 35B-A3B NVFP4 | 35B núcleo | ~3B | no disponible | NVFP4 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otros autores.

## Limitaciones y advertencias

- Requiere hardware NVIDIA Blackwell para explotar el formato NVFP4; en GPUs anteriores el checkpoint puede no cargar o degradar drásticamente el rendimiento.
- El ecosistema de inferencia está centrado en hanzo-engine; no se documenta compatibilidad con vLLM, TGI, llama.cpp u Ollama para esta variante.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validación comunitaria independiente.
- No se han publicado datos de benchmarks, por lo que el rendimiento real frente al checkpoint BF16 no está verificado de forma pública.
- Riesgo de alucinación inherente a los modelos generativos; el alineamiento calibrado del autor prioriza reducir falsos rechazos, lo que puede traducirse en menor prudencia ante solicitudes ambiguas.
- La longitud de contexto no está documentada; conviene validarla empíricamente antes de usarla en producción.
- El soporte multilingüe se declara como "multilingual" sin métricas por idioma; el foco real está en inglés y chino.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en dominios sensibles.
- La identidad nativa sin system prompt puede dificultar la personalización estricta de la persona del asistente en algunos despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Modelo base BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Variante GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Zen 7 Coder NVFP4: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Zen 7 Cyber NVFP4: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Repositorio hanzo-engine: https://github.com/hanzoai/engine
- Hanzo AI: https://hanzo.ai
- Hanzo App: https://hanzo.app
- Hanzo HIPs: https://hips.hanzo.ai
- Zoo Labs ZIPs: https://zips.zoo.ngo
