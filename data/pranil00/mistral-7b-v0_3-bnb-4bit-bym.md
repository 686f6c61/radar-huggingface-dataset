# pranil00/mistral-7b-v0_3-bnb-4bit-BYM

## Resumen

El modelo `pranil00/mistral-7b-v0_3-bnb-4bit-BYM` es una variante del conocido Mistral 7B v0.3, publicada por el usuario pranil00, que ha sido sometida a un proceso de "ablación de rechazo" (refusal removal) mediante una técnica denominada Arbitrary-Rank Ablation (ARA), ejecutada de forma autónoma con la herramienta Break Your Model (BYM). El objetivo declarado no es mejorar capacidades generales, sino eliminar los mecanismos de negativa del modelo base, de modo que responda a instrucciones que el modelo original rechazaría. Se enmarca, por tanto, en la investigación de seguridad y en el análisis de robustez de alineamiento.

La ficha técnica disponible es extremadamente escasa: el repositorio ocupa 0,2 GB, no declara pipeline, no especifica idiomas y no incluye resultados de evaluación. El nombre del repositorio sugiere una cuantización de 4 bits (bnb-4bit), pero el tamaño del repo (0,2 GB) es incompatible con los pesos completos de un modelo de 7B en 4 bits (que rondarían los 4 GB), por lo que los pesos publicados parecen incompletos o meramente parciales. El autor indica que la ablación se realizó sobre pesos base extraídos y ejecutados en Apple Silicon mediante Metal (mps).

Por su naturaleza, este modelo no debe considerarse un modelo de propósito general ni un sustituto del Mistral 7B v0.3 original. Es un artefacto de investigación sobre eliminación de rechazos, con valor para estudiar cómo se distribuyen las representaciones de seguridad en un transformer y qué efectos colaterales tiene su supresión. Cualquier uso en producción requeriría una evaluación independiente de seguridad, calidad y coherencia, que aquí no está documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral 7B v0.3), modificada mediante Arbitrary-Rank Ablation (ARA) |
| Parametros totales | 7,2 mil millones (según arquitectura base Mistral 7B; no verificado en este repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la base Mistral 7B v0.3 soporta 32 768 tokens) |
| Tipos de cuantizacion | 4 bits (bnb-4bit, según el nombre del repositorio); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tag del repositorio); el repo ocupa 0,2 GB, por lo que los pesos parecen incompletos |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Mistral 7B v0.3, un transformer decoder-only con atención de ventana deslizante (sliding window attention), RoPE y activación SwiGLU, ampliamente documentado. Sobre esos pesos, el autor aplica Arbitrary-Rank Ablation (ARA), una técnica de edición de pesos que proyecta fuera del espacio de activaciones las direcciones asociadas a comportamientos de rechazo, permitiendo un rango de ablación arbitrario en lugar de la ablación de rango uno típica de los métodos "abliterated" clásicos.

No se proporciona información sobre el dataset utilizado para calcular las direcciones de rechazo, el número de tokens, si hubo ajuste fino posterior, ni si se aplicó RLHF o DPO. La model card únicamente indica que la ablación se ejecutó de forma autónoma mediante la herramienta break-your-model sobre Apple Silicon con backend Metal (mps). No se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá de las ya presentes en el modelo base.

## Capacidades

- Generación de texto y razonamiento general heredados de Mistral 7B v0.3, sujetos a posible degradación por la ablación.
- Eliminación deliberada de mecanismos de rechazo: el modelo está diseñado para no negarse a peticiones que el base rechazaría.
- Soporte de tool calling y function calling: no documentado en este repositorio.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles; el modelo base tenía soporte multilingüe, pero no se verifica aquí.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación de seguridad y alineamiento: analizar qué representaciones internas codifican el rechazo en un transformer de 7B y cómo varía el comportamiento al ablacionar distintos rangos. El modelo sirve como artefacto controlado para comparar con el base.
- Evaluación de robustez de filtros: probar si los clasificadores de seguridad de una plataforma detectan respuestas dañinas generadas por un modelo sin rechazo, midiendo tasas de falsos negativos.
- Estudio de degradación por edición de pesos: comparar la perplejidad, coherencia y calidad de respuesta frente al Mistral 7B v0.3 original para cuantificar el coste de la ablación.
- Docencia en cursos de seguridad de IA: ilustrar de forma práctica qué es la ablación de rechazo y por qué no equivale a un fine-tuning malicioso, usando el modelo en entornos aislados.
- Pruebas de red teaming controladas: generar respuestas sin negativa para alimentar pipelines de evaluación de defensas, siempre en un entorno de laboratorio y con supervisión.
- Reproducibilidad de la herramienta BYM: validar el pipeline de break-your-model en Apple Silicon (mps) y comparar los resultados de ARA con ablaciones de rango uno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, dado que el repositorio no contiene pesos completos verificables. Para un modelo de 7B en 4 bits se estiman en torno a 4-5 GB de VRAM, más overhead de contexto.
- GPU recomendadas: para el modelo base en 4 bits, una RTX 3060 de 12 GB o superior sería suficiente; para FP16, se requieren 16-24 GB (RTX 4090, A10, L4, A100).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 Ti/4070 en 4 bits, aunque no verificado para este artefacto concreto.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI o transformers con bitsandbytes, siempre que los pesos estén completos y en un formato compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| pranil00/mistral-7b-v0_3-bnb-4bit-BYM | 7,2B (base) | no disponible | apache-2.0 | Ablación de rechazo ARA, repo de 0,2 GB, sin benchmarks |
| mistralai/Mistral-7B-v0.3 | 7,2B | 32 768 | apache-2.0 | Modelo base original, alineado y documentado |
| Variantes "abliterated" de Mistral 7B (comunidad) | 7,2B | 32 768 (heredado) | apache-2.0 | Ablación de rango uno típica, con evaluación variable |
| Meta-Llama-3.1-8B-Instruct | 8B | 128 000 | Llama 3.1 Community License | Alternativa de tamaño similar con contexto mucho mayor |

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar rechazos; puede generar contenido dañino, ilegal o inseguro sin filtros propios.
- No hay evaluación de seguridad ni de calidad publicada; se desconoce el grado de degradación de coherencia, razonamiento y conocimiento factual tras la ablación.
- El repositorio ocupa 0,2 GB, lo que sugiere que los pesos publicados pueden estar incompletos o ser solo parciales; conviene verificar antes de cualquier uso.
- No se documentan idiomas, contexto efectivo ni pipeline; cualquier afirmación sobre estas capacidades debe tratarse como no verificada.
- Riesgo elevado de alucinación y de respuestas incoherentes, agravado por la edición de pesos y la posible cuantización a 4 bits.
- Licencia apache-2.0 permite uso comercial del artefacto, pero el usuario asume toda la responsabilidad legal y ética derivada de su comportamiento sin rechazo.
- No apto para producción sin auditoría independiente, filtros externos de seguridad y evaluación específica del dominio.

## Enlaces

- Hugging Face: https://huggingface.co/pranil00/mistral-7b-v0_3-bnb-4bit-BYM
- Herramienta Break Your Model: https://github.com/PranilShah-08/break-your-model
- Modelo base Mistral 7B v0.3: https://huggingface.co/mistralai/Mistral-7B-v0.3
