# SZLHOLDINGS/SZL-Khipu-1.5B-abstain

## Resumen

SZL-Khipu-1.5B-abstain es un ajuste fino del modelo Qwen2.5-1.5B-Instruct (en su variante cuantizada a 4 bits de unsloth) desarrollado por SZLHOLDINGS. Se presenta como un modelo de generación de texto orientado a tareas de planificación estructurada y, de forma destacada, a la abstención controlada: la capacidad de no responder cuando el modelo no dispone de fundamento suficiente. El nombre secundario en quechua, Amawta, se usa únicamente a efectos de presentación y no modifica el identificador del repositorio.

El modelo parte de una arquitectura transformer densa de 1.543.714.304 parámetros (aproximadamente 1,5B), heredada de la familia Qwen2.5, con licencia Apache 2.0. Se distribuye en formatos safetensors y GGUF, y la librería declarada es llama.cpp, lo que facilita su despliegue en entornos de inferencia local. El idioma declarado es únicamente inglés.

La relevancia de esta ficha es doble: por un lado, documenta un modelo pequeño y desplegable en hardware de consumo; por otro, su model card es explícita sobre el estado incompleto de la evidencia (benchmarks estándar no ejecutados, evaluación con conjuntos de prueba muy reducidos, repositorio de GitHub sin commit vinculado y condición de abstención aún no resuelta). Todo ello debe tenerse en cuenta antes de considerar el modelo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | El modelo base se distribuye cuantizado a 4 bits (bnb-4bit); se publican pesos en safetensors y GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino sobre unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit, es decir, sobre una versión del Qwen2.5-1.5B-Instruct ya cuantizada a 4 bits mediante bitsandbytes. La arquitectura subyacente es un transformer denso con atención estándar, sin mezcla de expertos ni componentes de estado recurrente. No se detallan en la información disponible innovaciones arquitectónicas propias del ajuste.

En cuanto al entrenamiento, la model card declara la presencia de evidencia de entrenamiento (TRAIN: PRESENT) y de evaluación (EVAL: PRESENT), pero no especifica el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similar. La evaluación se apoya en tres conjuntos propios de tamaño muy reducido: plan válido (n=11), grounding (n=5) y abstención (n=6). No se han ejecutado benchmarks estándar (STD BENCH: NOT_RUN) y el conjunto de validación retenido figura como UNKNOWN. El repositorio de GitHub asociado (szl-holdings/szl-atelier) aparece nombrado pero sin commit vinculado (GITHUB: GAP).

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Planificación estructurada: el autor reporta una tasa de planes válidos del 100 % sobre un conjunto propio de 11 casos.
- Grounding o anclaje de respuestas en información proporcionada: 80 % de acierto sobre 5 casos propios.
- Abstención controlada: capacidad declarada de no responder cuando falta fundamento; 50 % de acierto sobre 6 casos propios.
- Formato de pesos GGUF compatible con llama.cpp para inferencia local.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito (etiquetas think).
- Capacidad multilingüe limitada: solo se declara inglés.

## Casos de uso

- Asistentes conversacionales en inglés con requisito de no inventar: el modelo puede integrarse en flujos donde, ante preguntas fuera de su ámbito documentado, debe declinar responder en lugar de alucinar. Su tasa de abstención reportada (3/6) es un punto de partida, no una garantía.
- Validación de planes estructurados: útil en pipelines que generan planes de acción (por ejemplo, secuencias de pasos para un agente) y necesitan comprobar que la salida es sintáctica y semánticamente válida antes de ejecutarla.
- Extracción de respuestas ancladas a un contexto: en tareas de pregunta-respuesta sobre documentos cortos, el modelo puede condicionarse para citar únicamente información presente en el contexto suministrado.
- Prototipado y pruebas locales: al estar disponible en GGUF y ser compatible con llama.cpp, sirve para experimentar en portátiles o estaciones sin GPU dedicada antes de escalar a un modelo mayor.
- Filtrado de consultas en atención al cliente: puede clasificar si una consulta está dentro del ámbito cubierto por la base de conocimiento y derivar al humano o a otro sistema cuando no lo está.
- Entornos con recursos limitados: su tamaño de 1,5B parámetros y su empaquetado en 4 bits permiten desplegarlo en CPU o en GPU de consumo, lo que lo hace adecuado para demos, entornos de desarrollo y pruebas de integración continuas.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en el model-index, obtenidos sobre conjuntos propios de tamaño muy reducido y no verificados de forma independiente (verified: false).

| Tarea | Conjunto | Metrica | Resultado | Verificado |
|---|---|---|---|---|
| Plan valido | SZL plan valid (n=11) | pass_rate | 1,0 (11/11) | No |
| Grounding | SZL grounding (n=5) | pass_rate | 0,8 (4/5) | No |
| Abstencion | SZL abstention (n=6) | pass_rate | 0,5 (3/6) | No |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La propia model card indica STD BENCH: NOT_RUN.

## Requisitos de hardware

- VRAM estimada para inferencia: en cuantización de 4 bits, el modelo ocupa aproximadamente 1 GB de pesos; con overhead de contexto y caché KV, un despliegue típico requiere del orden de 2 a 3 GB de VRAM. En FP16 serían necesarios unos 3,1 GB solo para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantización 4 bits (por ejemplo, RTX 3050, RTX 4060, T4). Para FP16, se recomienda una GPU con 6 GB o más (RTX 3060, RTX 4060 Ti, A10).
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas actuales con 4 GB o más en cuantización 4 bits, y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (librería declarada), Ollama, y en general cualquier runtime compatible con GGUF. Para safetensors, transformers con bitsandbytes. vLLM y TGI no están documentados en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Formato | Notas |
|---|---|---|---|---|---|---|
| SZL-Khipu-1.5B-abstain | 1,54B | no disponible | Apache 2.0 | en | safetensors, GGUF | Ajuste fino orientado a abstención; benchmarks propios de n muy reducido |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (según documentación pública de Qwen) | Apache 2.0 | multilingüe | safetensors, GGUF | Modelo base; benchmarks estándar publicados por el autor original |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens (según documentación pública de Meta) | Llama 3.2 Community License | multilingüe | safetensors, GGUF | Requiere aceptar licencia de comunidad; no Apache 2.0 |
| Gemma 2 2B Instruct | 2,6B | 8.192 tokens (según documentación pública de Google) | Gemma Terms of Use | multilingüe | safetensors, GGUF | Licencia con restricciones de uso comercial |

La comparación con Qwen2.5-1.5B-Instruct es la más directa, ya que SZL-Khipu deriva de él. Las cifras de contexto de los modelos alternativos provienen de su documentación pública y no de la información proporcionada para este modelo, por lo que deben tratarse como referencia externa.

## Limitaciones y advertencias

- Evaluación insuficiente: los conjuntos de prueba tienen 11, 5 y 6 ejemplos respectivamente, lo que hace que las tasas reportadas tengan una incertidumbre estadística muy alta y no sean extrapolables a producción.
- Benchmarks estándar no ejecutados: no hay resultados en MMLU, HumanEval, GSM8K ni similares, lo que impide comparar el modelo con alternativas de forma rigurosa.
- Conjunto de validación retenido desconocido (HELD-OUT: UNKNOWN): no se puede descartar sobreajuste a los conjuntos de evaluación propios.
- Estado de publicación incompleto: la model card indica HUB_PR_UNMERGED y una condición de abstención no resuelta; el modelo se describe como gated y no promovido.
- Repositorio de código no vinculado: GITHUB: GAP, sin commit que permita reproducir el entrenamiento.
- Idioma: solo se declara inglés, lo que limita su uso en castellano u otros idiomas sin una evaluación adicional.
- Riesgo de alucinación: aunque el modelo está orientado a la abstención, su tasa reportada es del 50 %, por lo que no puede considerarse fiable como mecanismo único de control de alucinaciones.
- Licencia: Apache 2.0 permite uso comercial, pero la model card no incluye un NOTICE ni obligaciones adicionales documentadas; conviene verificar la licencia del modelo base y de los datos de ajuste.
- Contexto: no se especifica la longitud de contexto soportada, lo que impide planificar su uso en tareas de contexto largo.
- Nomenclatura: el nombre en quechua es solo de presentación y no implica ningún aval de la comunidad quechua ni del registro Chakana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-abstain
- Revisión concreta citada en la model card: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-abstain/tree/7d587d6875251a3cf206148d6197202dbe74d442
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Repositorio de código declarado (sin commit vinculado): szl-holdings/szl-atelier
- No se han encontrado en la información disponible enlaces a papers, blogs o demos adicionales.
