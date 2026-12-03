# UniversalMetricMismatch/Qwen2.5-0.5B-Instruct-V-CORE-L1-Optimus

## Resumen

Qwen2.5-0.5B-Instruct-V-CORE-L1-Optimus es una versión comprimida y cuantizada del modelo Qwen2.5-0.5B-Instruct de Alibaba, publicada por el usuario UniversalMetricMismatch bajo el marco técnico denominado V-CORE L1 v8.0 con el filtro Optimus Self-Adaptive Resonance. El modelo parte de la arquitectura transformer decoder-only de Qwen2.5 y aplica una cuantización de 8 bits guiada por mediana L1 por capa, con el objetivo declarado de reducir el tamaño de los pesos manteniendo la calidad de perplexidad.

La propuesta del autor se apoya en un conjunto de supuestas demostraciones formales en Lean 4 (27 módulos) que pretenden garantizar la optimalidad de la escala de cuantización, cotas de cola subgaussianas y la ortogonalidad de RoPE en la KV-cache. El resultado declarado es una compresión de 2,08× respecto a FP16 (de 942,29 MB a 453,63 MB) con una perplexidad en WikiText-2 de 14,9062 frente a una línea base FP16 de aproximadamente 14,5.

Es relevante ahora por su orientación a edge-AI: un modelo de 326,5 millones de parámetros reales (según safetensors) que cabe en dispositivos con recursos limitados y que, según la model card, mantiene capacidades de generación de código (HumanEval Pass@1 del 50,0%) y de recuperación en contexto largo (Needle-in-a-Haystack a 4K). No obstante, conviene tratar con cautela las afirmaciones de verificación formal y las métricas autoinformadas, dado que el autor no es el desarrollador original del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantización V-CORE L1 v8.0 con filtro Optimus |
| Parámetros totales | 326.548.000 (según safetensors) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens; la evaluación de la model card usa ventana de 1024 y prueba Needle a 4K) |
| Tipos de cuantización | 8 bits (cuantización L1-median por capa, 168/168 proyecciones lineales preacondicionadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (pesos base); el runtime V-CORE L1 se declara AGPL-3.0 |
| Formato de pesos | safetensors (librería transformers, requiere runtime `vcore_l1`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-0.5B-Instruct, con atención multi-cabeza, RoPE y las capas lineales habituales de un modelo denso de 0,5 mil millones de parámetros nominales (326,5 millones reales según safetensors). Sobre esta base, el autor aplica un proceso de cuantización post-entrenamiento de 8 bits denominado V-CORE L1 v8.0, que calcula una escala de mediana L1 por capa y un filtro "Optimus" que ajusta el desplazamiento de resonancia (α) en función de la varianza de pesos (σ_W) de cada capa, saltándose las capas consideradas sensibles para evitar deriva de cuantización.

El autor declara que las 168 proyecciones lineales del modelo han sido preacondicionadas por el filtro Optimus. No se especifica en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset de ajuste fino (el modelo base ya fue instruido por Alibaba; este release no documenta un reentrenamiento adicional, sino una compresión). La innovación técnica destacada es la inclusión de "pruebas formales" en Lean 4 sobre la optimalidad de la escala L1, cotas de cola y ortogonalidad de RoPE en la KV-cache (`VCoreDynamicCache`), si bien estas demostraciones no han sido auditadas de forma independiente según los datos disponibles.

## Capacidades

- Generación de texto conversacional en inglés, heredada del ajuste de instrucciones de Qwen2.5-0.5B-Instruct.
- Generación de código Python, con un resultado declarado de HumanEval Pass@1 del 50,0% sobre pruebas unitarias.
- Razonamiento básico y respuesta a preguntas de conocimiento general (MMLU 0-shot del 33,0% en 100 muestras).
- Recuperación en contexto largo: la model card declara superar la prueba Needle-in-a-Haystack a 4K (3990 tokens).
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno con roles user/assistant.
- Capacidad de ejecución en CPU y GPU mediante el runtime propietario `vcore_l1`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente conversacional en dispositivos edge: el modelo, con 453,63 MB en 8 bits, puede desplegarse en placas como Raspberry Pi o dispositivos móviles para respuestas conversacionales básicas en inglés, donde un modelo de 7B no cabría.
- Autocompletado y generación de código en entornos con recursos limitados: su Pass@1 del 50,0% en HumanEval lo hace utilizable como asistente de snippets Python en IDE ligeros o entornos de CI con GPUs de gama baja.
- Clasificación y extracción de información en pipelines de bajo coste: al caber en una Tesla T4 y ejecutarse a 22,14 it/s, puede procesar lotes de documentos para tareas de etiquetado o resumen extractivo.
- Prototipado rápido de aplicaciones de chat: la integración con `transformers` y la plantilla de chat permiten montar un prototipo conversacional en minutos sin infraestructura dedicada.
- Filtrado y moderación de contenido en inglés: su tamaño reducido permite ejecutarlo en paralelo a otros servicios para preclasificar textos antes de pasarlos a modelos mayores.
- Evaluación de técnicas de cuantización: sirve como banco de pruebas para investigadores que quieran reproducir o auditar las afirmaciones de compresión 2,08× y perplexidad de V-CORE L1 frente a FP16.
- Docencia y experimentación académica: al ser un modelo pequeño con licencia Apache 2.0 sobre los pesos base, es adecuado para prácticas de ajuste fino y despliegue en laboratorios con hardware modesto.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor (evaluación en NVIDIA Tesla T4) y no han sido verificados de forma independiente.

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| WikiText-2 Perplexity | 14,9062 | Ventana de contexto 1024; línea base FP16 ~14,5 |
| MMLU (0-shot, 100 muestras) | 33,0% | 22,14 it/s en T4 |
| HumanEval Pass@1 | 50,0% | Generación de código Python con pruebas unitarias |
| Needle-in-a-Haystack (4K) | Superado | A 3990 tokens |
| Compresión | 2,08× | De 942,29 MB (FP16) a 453,63 MB |
| Capas filtradas por Optimus | 168/168 | 100% de proyecciones lineales |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para los pesos en 8 bits, más overhead de activaciones y KV-cache; en la práctica, menos de 1,5 GB en FP16 de activaciones para contextos moderados.
- GPU recomendadas: NVIDIA Tesla T4 (validada por el autor a 22,14 it/s), así como cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: el autor documenta exclusivamente el runtime propietario `vcore_l1` instalado desde GitHub (`pip install git+https://github.com/fomamarkov-creator/vcore-l1-certified.git`), con `VCoreModelForCausalLM`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible; la tag `text-generation-inference` aparece en los metadatos de Hugging Face, pero no se detalla su uso.
- Latencia y throughput: 22,14 it/s declarados en MMLU 0-shot sobre Tesla T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-V-CORE-L1-Optimus | 326,5 M (8 bits, 453,63 MB) | No disponible (base: 32.768) | Apache 2.0 (pesos) / AGPL-3.0 (runtime) | Hugging Face, requiere runtime propio | Compresión 2,08×, PPL 14,9062 |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5 B | 32.768 tokens | Apache 2.0 | Hugging Face, transformers estándar | Modelo base sin comprimir, FP16 ~942 MB |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face, transformers estándar | Mayor capacidad a costa de ~3× tamaño |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens | Apache 2.0 | Hugging Face, transformers estándar | Alternativa edge de tamaño similar, sin cuantización propietaria |

La comparativa se limita a parámetros, contexto, licencia y disponibilidad; no se dispone de datos de benchmarks verificados de este modelo frente a las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de benchmarks (MMLU 33,0%, HumanEval 50,0%, PPL 14,9062) son autoinformadas por el autor y no han sido verificadas de forma independiente; deben tomarse con cautela.
- Las afirmaciones de "verificación formal en Lean 4" no han sido auditadas externamente según la información disponible; el repositorio de pruebas y el runtime son del mismo autor.
- El modelo solo declara soporte de inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación inherente a un modelo de 0,5 B parámetros: su conocimiento factual es limitado (MMLU 33,0%) y puede generar afirmaciones incorrectas con seguridad.
- El runtime V-CORE L1 se distribuye bajo AGPL-3.0, lo que puede imponer obligaciones de copyleft sobre el software que lo integre, aunque los pesos base sean Apache 2.0; conviene revisar la compatibilidad antes de un uso comercial.
- El modelo requiere un runtime no estándar (`vcore_l1`) y no se documenta compatibilidad con ecosistemas de despliegue habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita su portabilidad.
- El modelo base Qwen2.5-0.5B-Instruct puede heredar sesgos de sus datos de entrenamiento originales; no se documenta ninguna mitigación adicional en este release.
- La model card incluye referencias a un repo_id distinto (`MarkovEfim/...`) en el código de ejemplo, lo que puede indicar inconsistencias en la publicación; verificar el identificador correcto antes de desplegar.
- No se documenta la longitud de contexto efectiva tras la cuantización más allá de la prueba Needle a 4K; no asumir los 32.768 tokens del modelo base sin validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UniversalMetricMismatch/Qwen2.5-0.5B-Instruct-V-CORE-L1-Optimus
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio del runtime V-CORE L1: https://github.com/fomamarkov-creator/vcore-l1-certified
- Pruebas formales en Lean 4 (27 módulos): https://github.com/fomamarkov-creator/l1-projection-complexity-lean4
