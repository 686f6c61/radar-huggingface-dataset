# reaperdoesntknow/SharperSwarm

## Resumen

SharperSwarm es un modelo de lenguaje causal para generación de texto publicado por el usuario reaperdoesntknow bajo el identificador `reaperdoesntknow/SharperSwarm`. Según los metadatos del Hub, cuenta con 103.177.597 parámetros (aproximadamente 103 millones) almacenados en formato safetensors, con un tamaño de repositorio de 0,4 GB, lo que es coherente con pesos en fp32 (unos 412 MB solo de pesos). La model card lo presenta como la versión V3.2 de una familia denominada SAGI (Swarm AGI), que combina una arquitectura transformer con un mecanismo propietario de "enrutamiento diferenciable" entre agentes internos y una capa de autoevaluación.

El modelo está entrenado exclusivamente en inglés y declara el uso de cinco datasets públicos: TinyStories, GSM8K, General-Knowledge, DeepCoder-Preview-Dataset y KnowLogic. La licencia es Apache 2.0 y la librería declarada es transformers. El autor marca explícitamente que se trata de un prototipo de investigación experimental no destinado a producción, y la model card incluye afirmaciones de capacidades (AGI, autoconciencia, currículo autónomo) que no están respaldadas por benchmarks ni por documentación técnica verificable.

Su relevancia práctica es limitada: con 103 millones de parámetros y entrenamiento sobre TinyStories, el modelo debe evaluarse como un experimento de arquitectura a pequeña escala, no como un modelo de propósito general. La información técnica disponible en el Hub es escasa y parcialmente contradictoria (la model card describe la arquitectura "Swarm-8 V3.2" con 20 agentes y 7 subsistemas del núcleo AGI, sin detallar capas, dimensiones ni presupuesto de entrenamiento).

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con componentes propietarios de "swarm" (enrutamiento diferenciable entre agentes, memoria compartida y capa de autoevaluación), según la model card; sin detalles de capas ni dimensiones |
| Parámetros totales | 103.177.597 (metadatos del Hub) |
| Parámetros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; el tag `fp32` sugiere pesos en fp32, pero no se documentan variantes GGUF, AWQ, GPTQ ni otras |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La model card describe una arquitectura denominada "Swarm-8 V3.2" que organiza el cómputo en tres bloques: una capa de autoevaluación (predictor de rendimiento, analizador de brechas de habilidad, generador de currículo automático, detector de errores en tiempo real y detector de límites de capacidad), un núcleo AGI con siete subsistemas (memoria jerárquica, modelo causal del mundo, meta-aprendiz, biblioteca de conceptos, motor de reflexión, razonador de incertidumbre y auto-juego adversarial) y un núcleo swarm con 20 agentes, enrutamiento diferenciable, gestión dinámica de recursos y activación basada en confianza. No se proporcionan detalles verificables sobre número de capas, dimensión de embeddings, número de cabezas de atención, función de activación ni esquema de normalización.

En cuanto al entrenamiento, los metadatos listan cinco datasets: `roneneldan/TinyStories` (cuentos sintéticos para modelos pequeños), `openai/gsm8k` (problemas matemáticos de primaria), `MuskumPillerum/General-Knowledge`, `agentica-org/DeepCoder-Preview-Dataset` (código) y `tangyuhang/KnowLogic` (razonamiento lógico). No se indica el número de tokens procesados, la composición porcentual del dataset, la mezcla final ni si se aplicaron etapas de RLHF, DPO o ajuste por instrucciones. Tampoco se documenta el hardware de entrenamiento ni la duración. La model card menciona una "taxonomía de 24 habilidades" y un flujo de decisión en cinco fases (pre-evaluación, ejecución, monitorización en tiempo real, post-evaluación y aprendizaje), pero no se aportan métricas que validen estos mecanismos.

## Capacidades

- Generación de texto causal en inglés mediante la API estándar de transformers (`AutoModelForCausalLM`).
- La model card declara capacidades de razonamiento causal, formación de conceptos, recuperación de hechos e integración de conocimiento, sin evidencia publicada que las respalde.
- La model card declara capacidades de código: comprensión de sintaxis, diseño de algoritmos, depuración y optimización.
- La model card declara capacidades de planificación: descomposición de objetivos, análisis de dependencias y asignación de recursos.
- La model card menciona "tool-use capabilities (Python sandbox)", aunque no se documenta la interfaz ni el formato de llamada a herramientas.
- La model card describe un modo de autoevaluación con predicción de éxito, detección de errores en tiempo real y cuantificación de incertidumbre; no hay ejemplos verificables de su funcionamiento.
- Idiomas: únicamente inglés.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Evaluación de arquitecturas de enrutamiento entre agentes: el modelo puede servir como banco de pruebas a pequeña escala (103 M de parámetros) para investigar mecanismos de enrutamiento diferenciable y activación basada en confianza antes de escalar a modelos mayores.
- Experimentación docente en modelos de lenguaje: su tamaño reducido permite ejecutar inferencia en CPU en fp32 y estudiar el efecto de arquitecturas híbridas sobre datasets sintéticos como TinyStories en un entorno de laboratorio.
- Generación de texto breve en inglés para demostraciones: con prompts sencillos y `max_new_tokens` moderados, puede usarse en notebooks para ilustrar el pipeline de `AutoModelForCausalLM` y `AutoTokenizer`.
- Pruebas de integración de la librería `sagi-swarm`: el autor publica un paquete pip específico, por lo que el modelo puede emplearse para validar dicha librería en pipelines de investigación.
- Estudio de estabilidad de modelos pequeños: útil para medir tasas de alucinación y coherencia en modelos de ~100 M de parámetros entrenados sobre datos mixtos (cuentos, matemáticas, código), como línea base en experimentos de ablación.
- Prototipado de agentes con sandbox de Python: si se confirma la capacidad de tool use declarada, podría integrarse en entornos de investigación aislados para probar bucles de ejecución de código, siempre sin exposición a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación, pese a listar GSM8K y DeepCoder entre los datasets de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,41 GB solo para pesos (103 M × 4 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 1 GB para secuencias cortas.
- VRAM estimada en fp16/bf16: aproximadamente 0,21 GB para pesos, si el modelo admite conversión (no documentado).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el tag `cpu` de la model card indica que el autor contempla ejecución en CPU.
- Cabe en GPU de consumo: sí, en cualquier RTX moderna (RTX 3060, 4060, 4090) y en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería declarada); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF publicados dificulta el despliegue en llama.cpp/Ollama sin conversión manual.
- Latencia y throughput estimados: no disponibles; por el tamaño (103 M de parámetros), en CPU moderna se espera una generación de decenas de tokens por segundo y en GPU de consumo, cientos, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| SharperSwarm (reaperdoesntknow) | 103 M | No disponible | Inglés | Apache 2.0 | Prototipo experimental, sin benchmarks publicados |
| GPT-2 small (OpenAI) | 124 M | 1.024 tokens | Inglés | MIT (pesos) | Referencia clásica de ~100 M; benchmarks públicos y amplio soporte en llama.cpp |
| TinyLlama-1.1B (TinyLlama) | 1,1 B | 2.048 tokens | Inglés | Apache 2.0 | Entrenado con 3 T tokens; benchmarks publicados y soporte en vLLM, llama.cpp y Ollama |
| SmolLM-135M (HuggingFace) | 135 M | 2.048 tokens | Inglés | Apache 2.0 | Modelo pequeño moderno con evaluación publicada y cuantizaciones GGUF disponibles |

La comparativa muestra que SharperSwarm se sitúa en la categoría de modelos de ~100 M de parámetros, pero carece de la documentación, los benchmarks y el ecosistema de despliegue de alternativas como GPT-2 small o SmolLM-135M. No se dispone de datos de rendimiento que permitan afirmar superioridad o inferioridad frente a ellas.

## Limitaciones y advertencias

- El autor declara explícitamente que es un "prototipo de investigación experimental" no destinado a producción.
- Las afirmaciones de la model card (AGI, autoconciencia, currículo autónomo, auto-mejora) no están respaldadas por benchmarks ni por documentación técnica verificable; deben tratarse como descripción aspiracional del autor, no como capacidades demostradas.
- Riesgo elevado de alucinación y de texto incoherente: con 103 M de parámetros y entrenamiento sobre TinyStories, la cobertura de conocimiento factual es muy limitada.
- Entrenado únicamente en inglés; no hay soporte multilingüe declarado ni evidencia de transferencia a otros idiomas.
- Longitud de contexto no documentada; no debe asumirse una ventana superior a la de modelos pequeños comparables.
- La model card menciona ejecución de código en sandbox de Python; cualquier uso de tool use debe hacerse en entornos aislados y con supervisión, dado el carácter experimental del modelo.
- La licencia Apache 2.0 permite uso comercial, pero la falta de benchmarks y de garantías técnicas desaconseja su empleo en producción.
- La model card referencia el identificador `reaperdoesntknow/SAGI` en los ejemplos de código, no `reaperdoesntknow/SharperSwarm`; conviene verificar qué repositorio corresponde a qué versión antes de cargar el modelo.
- Los metadatos indican una versión más reciente (`new_version: reaperdoesntknow/CasualSwarms`), por lo que SharperSwarm podría estar superado por otro checkpoint del mismo autor.
- No se documentan sesgos conocidos, pero el entrenamiento sobre TinyStories y datasets mixtos de código y matemáticas puede inducir un registro lingüístico infantil y una distribución de dominio muy estrecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/SharperSwarm
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Versión más reciente referenciada: https://huggingface.co/reaperdoesntknow/CasualSwarms
- Repositorio citado en la model card: https://huggingface.co/reaperdoesntknow/SAGI
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset General-Knowledge: https://huggingface.co/datasets/MuskumPillerum/General-Knowledge
- Dataset DeepCoder-Preview-Dataset: https://huggingface.co/datasets/agentica-org/DeepCoder-Preview-Dataset
- Dataset KnowLogic: https://huggingface.co/datasets/tangyuhang/KnowLogic
