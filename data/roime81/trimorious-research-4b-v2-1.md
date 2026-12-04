# roime81/trimorious-research-4B-v2.1

## Resumen

Trimorious 2.1 es un adaptador PEFT (QLoRA) de tipo experimental orientado a investigación científica, desarrollado por el usuario roime81 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un Transformer nuevo ni de pesos independientes: es un adapter que se carga sobre el modelo fundacional fijado en un commit concreto (cdbee75f17c01a7cc42f958dc650907174af0554). Su propósito declarado es servir como candidato para tareas de ciencia verificada, con generación de razonamiento nativo y de planes de herramientas (tool-plan) evaluados por separado.

El modelo hereda la arquitectura y el tamaño del base Qwen3-4B-Instruct-2507 (4 mil millones de parámetros, transformer denso), pero el autor insiste en que las siete operaciones científicas exactas y acotadas viven en el fichero `verified_science.py`, no en los pesos del adaptador. Esto significa que buena parte de la "capacidad científica" del sistema es código determinista alrededor del modelo, no conocimiento aprendido. El adaptador se entrenó con QLoRA en NF4 con cómputo FP32, AMP desactivado y atención eager.

Es relevante ahora como ejemplo de patrón de publicación: adapters pequeños (0,1 GB de repo) sobre bases abiertas, con evaluación honesta que incluye fallos en `benchmark_summary.json` y advertencias explícitas sobre la falta de validación clínica o certificación de seguridad. No obstante, su madurez es baja: 31 descargas, 0 likes y etiqueta "experimental" en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada del base Qwen3-4B-Instruct-2507); adaptador PEFT/QLoRA |
| Parametros totales | 4 mil millones (modelo base); el adaptador añade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | QLoRA NF4 durante entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter PEFT); requiere cargar el base por separado |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4 mil millones de parámetros. El entrenamiento emplea QLoRA con cuantización NF4 y cómputo en FP32, con AMP desactivado y atención eager, según se indica en `training_summary.json`. El autor describe el proceso como una continuación del adaptador auditado Trimorious 2.0, lo que sugiere un entrenamiento incremental por etapas sobre el mismo base fijado por commit.

La innovación declarada no está en la arquitectura del modelo, sino en el diseño del sistema: separar el razonamiento nativo del modelo de la ejecución de siete operaciones científicas exactas implementadas en `verified_science.py`, y registrar experiencias locales consentidas mediante `learning.py` sin reentrenamiento automático. El fichero `local_playground.py` es un laboratorio de cálculo manual en CPU (requiere sympy 1.14.0 y gradio), no un motor de inferencia del LLM. No se especifican el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional y razonamiento nativo heredados de Qwen3-4B-Instruct-2507.
- Generación de planes de herramientas (tool-plan) con esquema estricto, evaluada de forma separada al razonamiento.
- Ejecución de siete operaciones científicas exactas y acotadas mediante código externo (`verified_science.py`), no mediante los pesos.
- Registro de experiencias locales consentidas vía `learning.py`, sin reentrenamiento automático.
- Laboratorio de cálculo manual en CPU (`local_playground.py`) con sympy y gradio.
- Capacidades multilingües: no disponibles de forma explícita en la información proporcionada (dependen del base).
- No se documentan capacidades de visión, audio ni modo thinking específico del adaptador.

## Casos de uso

- Asistencia a investigación reproducible: usar el adaptador para generar planes de operaciones científicas que luego se ejecutan contra `verified_science.py`, garantizando resultados deterministas y auditables en lugar de cálculos generados por el LLM.
- Prototipado de pipelines de tool calling científico: el esquema estricto de planes permite integrar el modelo en flujos donde cada argumento del plan se inspecciona antes de ejecutarse, útil para validar agentes de laboratorio.
- Docencia y experimentación en CPU: `local_playground.py` permite a estudiantes explorar cálculos simbólicos con sympy sin necesidad de GPU, separando claramente el cálculo del modelo lingüístico.
- Investigación sobre adapters PEFT: sirve como caso de estudio de QLoRA NF4 con AMP desactivado y atención eager, reproducible sobre un base fijado por commit.
- Evaluación de honestidad en benchmarks: el `benchmark_summary.json` incluye fallos medidos, lo que lo hace útil para estudiar cómo reportar resultados negativos en modelos experimentales.
- Captura de experiencias locales para análisis posterior: `learning.py` permite registrar interacciones consentidas y analizarlas offline sin reentrenar, adecuado para estudios de uso en entornos controlados.
- Entornos de baja exigencia de hardware: al ser un adaptador de 0,1 GB sobre un base de 4B, puede desplegarse en GPUs de consumo para pruebas internas, siempre con revisión humana de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `benchmark_summary.json` para las puntuaciones medidas reales, incluyendo fallos, pero no se incluyen cifras en la información proporcionada. El autor advierte que los casos sintéticos retenidos no constituyen una evaluación independiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un base de 4B, la inferencia en FP16 requeriría del orden de 8-10 GB, y en cuantizaciones de 4 bits alrededor de 3-4 GB, pero son estimaciones derivadas del tamaño del base, no datos publicados.
- GPU recomendadas: no disponibles; por tamaño del base, cabría en RTX 4090, RTX 3090 y GPUs con 8 GB o más en cuantización, aunque no está confirmado por el autor.
- Cabe en GPU de consumo: probablemente sí en cuantización de 4 bits, sin confirmación oficial.
- Opciones de despliegue: Transformers con `PeftModel.from_pretrained(base, "roime81/trimorious-research-4B-v2.1")`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requiere un token de lectura privado del repositorio, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Trimorious 2.1 (este) | 4B (base) + adapter | no disponible | apache-2.0 | Hugging Face, repo privado con token | Experimental, 31 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Modelo base; capacidades generales |
| Trimorious 2.0 | 4B (base) + adapter | no disponible | no disponible | no disponible | Predecesor auditado del que deriva 2.1 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental y privado: el autor no reclama validación clínica, confianza científica universal, certificación de seguridad ni superioridad frente a alternativas.
- No debe usarse para decisiones de alto impacto sin revisión independiente cualificada.
- Las operaciones científicas exactas residen en código (`verified_science.py`), no en los pesos; el modelo por sí solo no garantiza corrección científica.
- Los benchmarks se basan en casos sintéticos retenidos, que no constituyen una evaluación independiente; el propio autor reporta fallos.
- Riesgo de alucinación inherente al base Qwen3-4B-Instruct-2507, no mitigado de forma específica en el adaptador.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del base y no está verificado.
- `learning.py` captura experiencias locales consentidas pero no reentrena automáticamente; no debe asumirse mejora continua.
- `local_playground.py` es un laboratorio de cálculo en CPU, no un motor de inferencia del LLM; confundirlos llevaría a expectativas erróneas.
- Requiere token de lectura privado y el mismo esquema de prompt y herramientas en tiempo de ejecución; cambios en el esquema pueden degradar la generación de planes.
- Licencia apache-2.0 en el adaptador, pero el uso comercial debe verificar también la licencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/roime81/trimorious-research-4B-v2.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
