# sumitndev/kitun-2b

## Resumen

KituN 2B es un modelo de lenguaje de 2.030 millones de parámetros publicado por el usuario sumitndev en Hugging Face, obtenido al fusionar un adaptador LoRA (entrenado con QLoRA SFT) sobre el modelo base Dhīr 2B de ZenteiQ. El resultado es un único conjunto de pesos en formato bfloat16 listo para inferencia con `transformers`, sin necesidad de PEFT. Su propósito declarado es actuar como asistente conversacional con "business packs" (hechos YAML y herramientas) para atención al cliente y llamadas a herramientas en inglés e idiomas índicos.

La relevancia del modelo reside en su enfoque de despliegue local y en su cobertura de once idiomas (inglés, hindi, maratí, tamil, telugu, bengalí, guyaratí, canarés, malabar, oriya y panyabí), además de requerir código remoto propio (`configuration_dhir.py`, `modeling_dhir.py`) y una versión reciente de `transformers` (el config registra 5.27.1). Se distribuye bajo licencia Apache-2.0 y el autor no reclama resultados de benchmarks públicos, remitiendo a evaluaciones propias del runtime de packs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dhir (transformer causal, según `configuration_dhir.py` / `modeling_dhir.py`; detalles internos no disponibles) |
| Parámetros totales | 2.030.167.040 (~2,03 B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card (el repo oficial del base, `zenteiq-ai/Dhir-2B-GGUF`, sugiere disponibilidad GGUF para el base) |
| Idiomas soportados | en, hi, mr, ta, te, bn, gu, kn, ml, or, pa |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16 fusionado, `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Dhīr 2B, un modelo causal de 2,03 B de parámetros con implementación personalizada en `transformers` (código remoto obligatorio con `trust_remote_code=True`). Sobre ese base se aplicó un ajuste supervisado con QLoRA (`lora_r=64`, `lora_alpha=128`) orientado a asistentes de dominio con packs (catálogo, pedidos, inscripción, grounding y capacidades índicas), y posteriormente se ejecutó `merge_and_unload` para hornear el adaptador en los pesos finales. La línea de entrenamiento declarada es: base → mezcla v3 (sin Microsoft Updesh) → multidominio → kitun.

El tokenizador se copia sin modificar del base Dhīr 2B, incluyendo tokens especiales multimodales no usados (por ejemplo `<|image_soft_token|>`); el autor advierte que editar los ids de tokens añadidos desincronizaría los embeddings. El repositorio incluye atestación de entrenamiento, procedencia del merge (`MERGE_INFO.json`), checksums SHA256 y avisos de atribución. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multilingüe en inglés y diez idiomas índicos.
- Soporte de tool calling / function calling (etiqueta `tool-calling` y objetivo declarado de entrenamiento).
- Asistente "grounded": pensado para operar con packs de negocio (hechos YAML y herramientas) que aportan el contexto factual en tiempo de ejecución.
- Razonamiento multiturno en conversaciones de atención al cliente.
- Plantilla de chat incluida (`chat_template.jinja`) para formatear mensajes de sistema, usuario y asistente.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think), pese a que el tokenizador conserva tokens multimodales heredados del base.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multiturno en inglés e idiomas índicos usando packs de negocio que inyectan hechos verificados (catálogo, políticas, pedidos), reduciendo alucinaciones frente a un modelo sin grounding.
- Asistente de catálogo y pedidos: integrado con herramientas de consulta de inventario y estado de pedidos mediante tool calling, el modelo puede encadenar consultas y responder al usuario con datos reales del sistema.
- Despliegue local u on-premise para empresas con requisitos de privacidad: al ser un modelo de 2 B en bf16 (unos 4 GB de pesos), cabe en infraestructura modesta y permite procesar datos de clientes sin salir de la organización.
- Soporte multilingüe para el mercado índico: atención en hindi, tamil, telugu, bengalí, maratí, guyaratí, canarés, malabar, oriya y panyabí desde un único modelo, útil para organizaciones con usuarios en varios estados de India.
- Flujos de inscripción y onboarding: el entrenamiento incluye packs de "enrol", por lo que el modelo puede guiar al usuario en procesos de registro paso a paso con validación mediante herramientas.
- Prototipado rápido de asistentes verticales: el pipeline de packs (YAML + herramientas) y el runtime de acompañamiento (`serve_pack.sh`) permiten levantar un asistente de dominio concreto sin reentrenar el modelo.
- Evaluación e investigación de adaptación LoRA en modelos índicos: el repositorio documenta el procedimiento de merge, checksums y atestación, lo que facilita reproducir o auditar el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclaman cifras de leaderboards públicos y que la calidad debe evaluarse con el runtime de packs y evaluaciones propias. El autor menciona una "ship gate" en vivo (0 P0 / 0 P1) y un smoke test de packs (`evals/pack_smoke.py`), pero sin métricas numéricas publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,1 GB solo para pesos, más overhead de activaciones y KV cache (el contexto no está especificado, por lo que el consumo total depende de la longitud de secuencia).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16 en secuencias cortas; A100, H100 o L40S para despliegues con concurrencia y contextos largos.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores; en GPUs de 8 GB puede requerir cuantización o secuencias cortas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (método documentado); el base dispone de GGUF en `zenteiq-ai/Dhir-2B-GGUF`, lo que sugiere compatibilidad potencial con llama.cpp u Ollama, aunque no está confirmado para este merge. vLLM y TGI no están documentados para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| KituN 2B (este modelo) | ~2,03 B | no disponible | en + 10 índicos | Apache-2.0 | Merge LoRA de Dhīr 2B, orientado a packs y tool calling |
| Dhīr 2B (`zenteiq-ai/Dhir-2B`) | ~2,03 B | no disponible | no disponible en la información | Apache-2.0 | Modelo base; dispone de variante GGUF oficial |
| Alternativas de ~2 B (p. ej. Gemma 2 2B, Qwen2.5 1.5B) | 1,5-2,6 B | 8K-128K según modelo | multilingües | licencias variables | No disponibles en la información proporcionada para comparación detallada |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el principal diferenciador declarado de KituN frente a su base es el ajuste para asistentes con packs y tool calling.

## Limitaciones y advertencias

- No sustituye a modelos frontera en conocimiento abierto; el autor lo desaconseja explícitamente para esa tarea.
- El grounding por packs se aplica en el runtime, no en los pesos; sin packs ni herramientas el modelo puede alucinar.
- No debe usarse para diagnóstico médico, asesoramiento legal ni triaje de emergencias sin una capa de seguridad dedicada.
- Requiere `trust_remote_code=True` y una versión reciente de `transformers` (el config registra 5.27.1); instalaciones 4.x pueden fallar.
- El tokenizador conserva tokens multimodales heredados del base que no deben modificarse; ignorarlos en uso solo de texto.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con conversaciones largas.
- Modelo con muy poca tracción pública (93 descargas, 0 likes en el momento de la consulta) y sin benchmarks publicados; conviene validarlo con evaluaciones propias antes de producción.
- Licencia Apache-2.0 permite uso comercial, pero deben conservarse los avisos de atribución (`NOTICE`, `LICENSES.md`) y la procedencia del base.

## Enlaces

- Hugging Face: https://huggingface.co/sumitndev/kitun-2b
- Modelo base: https://huggingface.co/zenteiq-ai/Dhir-2B
- Variante GGUF del base: https://huggingface.co/zenteiq-ai/Dhir-2B-GGUF
- Paper del base: https://arxiv.org/abs/2612.09052
- Sitio del editor: https://zenteiq.ai/dhir/
- Listado en AIKosh: https://aikosh.indiaai.gov.in/home/models/details/dhir_2b
