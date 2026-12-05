# PP12546/MiniPoalris-3-Lucy

## Resumen

MiniPolaris-3-Lucy es un modelo de lenguaje conversacional en chino de 220,63 millones de parámetros entrenado desde cero por el autor independiente PP12546. Se trata de un prototipo de investigación orientado a inferencia en el borde (edge computing), no a capacidades generales: su objetivo declarado es demostrar un pipeline completo de preentrenamiento y ajuste supervisado (SFT) sobre una única GPU Intel Arc B580 de 12 GB, incluyendo la conversión a GGUF y una capa de adaptación de herramientas en tiempo de ejecución.

La arquitectura es un transformer denso de estilo Qwen3 con 1024 dimensiones ocultas, 16 capas, 8 cabezas de atención (4 KV), head_dim de 128 y FFN de 3264. Usa un tokenizador BPE propio de 9600 tokens con una tasa de compresión de 1,645 caracteres por token, y codificación posicional RoPE con theta 1e6 y max_position de 32768, aunque el autor reconoce que la inferencia fiable se limita a unos 16k tokens.

Su relevancia es acotada pero concreta: es un ejemplo reproducible de entrenamiento de un modelo pequeño en hardware consumer Intel (XPU), con pesos en safetensors fp16 y tres cuantizaciones GGUF listas para llama.cpp, y con documentación explícita de resultados negativos (fallos de captura de XPUGraph en entrenamiento, OOM a 32k/64k). No compite con modelos frontera; sirve como banco de pruebas para tool calling restringido a un conjunto fijo de ocho herramientas y para experimentación en端 dispositivos con poca VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso estilo Qwen3 (hidden 1024 / 16 capas / 8 cabezas / 4 KV / head_dim 128 / FFN 3264) |
| Parametros totales | 220.632.064 (220,63 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32768 en configuracion (RoPE theta 1e6); inferencia fiable ~16k; 32k/64k provocan OOM y no fueron entrenados |
| Tipos de cuantizacion | fp16 (safetensors), GGUF f16, Q8_0, Q4_K_M |
| Idiomas soportados | Chino (zh) e ingles (en), con foco principal en chino |
| Licencia | MIT (con caveat: el codigo upstream MiniMind es Apache-2.0 y los datos no tienen auditoria completa) |
| Formato de pesos | safetensors (fp16), GGUF (f16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only densa inspirada en Qwen3, con 16 capas, dimensión oculta de 1024, 8 cabezas de atención con 4 cabezas KV (GQA) y dimensión por cabeza de 128, más una FFN de 3264. La codificación posicional es RoPE con theta 1e6 y max_position 32768. El tokenizador es un BPE entrenado específicamente para el proyecto con 9600 tokens, lo que explica la necesidad de parchear el pre-tokenizer de llama.cpp para la conversión a GGUF (el script de parcheo está incluido en `code/tools/patch_llama_cpp_pretokenizer.py`).

El entrenamiento se realizó en bf16 sobre una única Intel Arc B580 (12 GB) usando `torch.compile` y GC-attn, alcanzando unos 821 ms por paso con batch 2 y secuencia 2048. El preentrenamiento cubrió 254 millones de tokens (aproximadamente 0,11 épocas), sobre el que se aplicaron fases de SFT (B3/B4) mezclando chat y uso de herramientas. No se documenta uso de RLHF ni DPO. Como innovaciones técnicas destacables, el autor reporta que desactivar GC-attn dispara el oversubscription de WDDM y ralentiza 5 veces, que XPUGraph solo es viable para inferencia con formas fijas (5,13× en decode con KV buckets fijos) y que la captura en forward/backward falla. El entrenamiento a 8k se validó con `chunked_attn_size=512` en una carrera corta de 50 pasos con pico de 9,85 GB y solo 0,34 GB libres.

## Capacidades

- Generación de texto conversacional en chino, con soporte secundario de inglés.
- Tool calling restringido a un conjunto canónico fijo de 8 herramientas, con una capa de adaptación en tiempo de ejecución (`code/scripts/tool_adapter.py`) que mapea nombres de herramientas del cliente a los canónicos sin reentrenar.
- Razonamiento de un solo paso y multi-paso limitado dentro del conjunto fijo de herramientas (resultados multi de 4–8/8 con fluctuación aleatoria).
- Resumen y reescritura de textos cortos.
- Plantilla de chat estilo Qwen (`chat_template.jinja`) con soporte de system prompt.
- No dispone de visión, audio, thinking mode explícito ni capacidades de agente autónomo general.
- Capacidad multilingüe limitada a zh/en; el chino es el idioma principal.

## Casos de uso

- Prototipado de asistentes conversacionales en chino sobre hardware de bajo consumo: el modelo cabe en 138 MB con Q4_K_M y puede ejecutarse en CPU o en GPUs integradas, lo que permite validar flujos de chat multi-turno antes de escalar a modelos mayores.
- Demostración de tool calling en dispositivos de borde: con la capa `tool_adapter.py`, se pueden mapear herramientas locales (por ejemplo, control de domótica o consultas a una API interna) al conjunto canónico de 8 herramientas y medir la tasa de ejecución válida (6–7/8 reportada).
- Investigación educativa sobre entrenamiento desde cero: el repositorio incluye el informe `docs/report-220m.pdf` con curvas de pérdida, resultados negativos y comandos de reproducción, útil para cursos de NLP aplicado.
- Benchmarking de inferencia en Intel XPU: sirve como carga de trabajo pequeña para medir latencia y throughput en Arc B580 con llama.cpp o transformers, y para validar el comportamiento de XPUGraph con formas fijas.
- Generación de resúmenes y reescrituras de textos breves en chino dentro de pipelines de preprocesamiento, donde la ventana de 16k es suficiente y no se requiere conocimiento factual.
- Pruebas de cuantización y conversión GGUF con tokenizadores personalizados: el parche del pre-tokenizer documentado en `code/docs/gguf-conversion.md` es directamente reutilizable para otros modelos con BPE no estándar.
- Base para experimentos de destilación o fine-tuning ligero: al ser MIT y de 220M, es un punto de partida barato para SFT sobre dominios concretos con una sola GPU consumer.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas de tipo smoke, no rankings oficiales. Se presentan tal cual los reporta el autor.

| Metrica | Resultado |
|---|---|
| PPL de validacion en pretrain | 35,07 @1280 / 35,46 @2048 |
| Chat, 10 prompts fijos, decodificacion por defecto | 4/10 |
| Chat, 10 prompts fijos, parametros recomendados | 8/10 |
| Tool calling (8 herramientas fijas, local/API) | valid/exec 6–7/8; multi 4–8/8 (con fluctuacion) |
| Adaptacion de nombres de herramientas (estilo TGW, 3 prompts) | 3/3 correctos con adapter en runtime |
| Contexto largo | 16k generacion usable; 32k/64k OOM, no entrenado nativamente |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB en fp16, 0,22 GB en Q8_0 y 0,14 GB en Q4_K_M solo para pesos; el consumo real depende del contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM libre; el modelo fue entrenado en Intel Arc B580 (12 GB) y está optimizado para XPU.
- Cabe holgadamente en GPUs consumer: RTX 3060, RTX 4060, RTX 4090, Intel Arc A380/B580, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (recomendado por el autor, con GGUF ya convertidos), transformers con `dtype=torch.float16`, text-generation-inference (tag `text-generation-inference` en el repo) y endpoints compatibles. Ollama y vLLM no están documentados explícitamente en la información disponible.
- Latencia y throughput: no se publican cifras de tokens por segundo en inferencia; solo se reporta 821 ms/paso en entrenamiento (batch 2, seq 2048) y una aceleración de 5,13× con XPUGraph en decode con KV buckets fijos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| MiniPolaris-3-Lucy | 220,63 M | 32768 (fiable ~16k) | MIT | Chat zh + tool calling fijo, entrenado en Intel XPU | Hugging Face (safetensors + GGUF) |
| Qwen3-0.6B | ~600 M | 32768 (ampliable) | Apache-2.0 | Modelo generalista multilingue con thinking mode | Hugging Face, ecosistema amplio |
| MiniMind (upstream) | ~26 M / variantes | Variable | Apache-2.0 | Framework educativo de entrenamiento desde cero | Repositorio público |
| SmolLM2-135M | 135 M | 8192 | Apache-2.0 | Modelo pequeno generalista en ingles | Hugging Face |

La comparación con Qwen3-0.6B es la más directa por familia arquitectónica, pero MiniPolaris-3-Lucy es aproximadamente 2,7 veces menor en parámetros y con un tokenizador propio de vocabulario reducido (9600 vs. ~151k), lo que limita su cobertura léxica. Frente a SmolLM2-135M, el modelo de PP12546 ofrece contexto mayor (32k configurado) pero peor generalización y un enfoque casi exclusivo en chino. No se dispone de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No apto para producción ni para decisiones de alto riesgo; el propio autor lo restringe a investigación, demos en el borde y experimentos con conjuntos fijos de herramientas.
- Conocimiento factual muy limitado: el preentrenamiento cubre solo 254 M de tokens (0,11 épocas), por lo que la QA de conocimiento general y las respuestas factuales no son fiables.
- Alta propensión a alucinaciones fuera del conjunto de herramientas canónico; la generalización a herramientas abiertas no está soportada.
- Inestabilidad en JSON de múltiples herramientas: la tasa multi varía entre 4/8 y 8/8 según la ejecución.
- Ventana de contexto efectiva de ~16k; a 32k y 64k se produce OOM y no hubo entrenamiento nativo en esas longitudes.
- Sesgos no evaluados: no se documenta ninguna auditoría de sesgos ni de toxicidad.
- Licencia MIT declarada, pero el código upstream MiniMind es Apache-2.0 y los datos de entrenamiento no tienen auditoría de licencias; el autor recomienda verificar el origen de los datos antes de un uso comercial.
- El tokenizador personalizado rompe la conversión automática a GGUF en llama.cpp y en Hugging Face Spaces; requiere el parche incluido o usar los GGUF ya publicados.
- El nombre del repositorio contiene una errata (`MiniPoalris` en lugar de `MiniPolaris`), lo que puede causar fallos en scripts que construyan la ruta a partir del nombre del modelo.
- Repositorio con 0 likes y 198 descargas en el momento de la consulta: ecosistema mínimo, sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/PP12546/MiniPoalris-3-Lucy
- Informe técnico: `docs/report-220m.pdf` (incluido en el repositorio)
- Guía de conversión GGUF: `code/docs/gguf-conversion.md`
- Script de parcheo del pre-tokenizer: `code/tools/patch_llama_cpp_pretokenizer.py`
- Capa de adaptación de herramientas: `code/scripts/tool_adapter.py`
- Documentación del adapter: `code/docs/tool-adapter.md`
- Guía de uso del conjunto de herramientas: `code/docs/usage-toolset.md`
- Ejemplos ejecutables: `code/examples/`
- Tests del adapter: `code/tests/test_tool_adapter.py`
- Roadmap del proyecto: `docs/roadmap.png`
- Upstream MiniMind (código base, Apache-2.0): no disponible como enlace directo en la información proporcionada
