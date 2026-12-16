# SZLHOLDINGS/SZL-Khipu-1.5B-abstain

## Resumen
SZL-Khipu-1.5B-abstain es un ajuste fino del modelo Qwen2.5-1.5B-Instruct (en su variante cuantizada a 4 bits de Unsloth) publicado por SZLHOLDINGS, orientado a un comportamiento específico: la abstención controlada (el modelo debe declinar responder cuando la información es insuficiente) junto con la generación de planes válidos y el anclaje (grounding) de respuestas en contexto. Se distribuye en formatos safetensors y GGUF, con soporte para llama.cpp, y su repo ocupa 3,2 GB.

El modelo hereda la arquitectura transformer densa de Qwen2.5-1.5B, con aproximadamente 1.500 millones de parámetros y una ventana de contexto de 32.768 tokens (dato de la familia Qwen2.5, no verificado en esta ficha). Su relevancia es experimental: la model card documenta explícitamente que los benchmarks estándar no se han ejecutado y que las evaluaciones propias se basan en conjuntos muy pequeños (n=11, n=5, n=6) con resultados no verificados.

Se trata, por tanto, de un modelo de nicho para investigación en fiabilidad y abstención, no de un modelo de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1,5B (según nombre del repo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha (heredada de Qwen2.5: 32.768 tokens) |
| Tipos de cuantizacion | GGUF (cuantizaciones de llama.cpp); base cuantizada a 4 bits (bnb-4bit) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF (adapter+gguf según la model card) |

## Arquitectura y entrenamiento
El modelo parte de `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, un Qwen2.5-1.5B-Instruct cuantizado a 4 bits mediante bitsandbytes y preparado por Unsloth para ajuste fino eficiente. La arquitectura subyacente es un transformer denso con atención de tipo RoPE y tokenizador de la familia Qwen2.5. La model card indica que existe un `training_receipt.signed.json` con firma verificada, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La innovación declarada no es arquitectónica sino conductual: el ajuste busca que el modelo genere planes válidos, ancle respuestas en el contexto proporcionado y se abstenga cuando no dispone de evidencia suficiente. La evidencia de evaluación se limita a tres conjuntos propios de tamaño reducido (plan valid n=11, grounding n=5, abstention n=6) con resultados no verificados (`verified: false`). No se han ejecutado benchmarks estándar (`STD BENCH: NOT_RUN`).

## Capacidades
- Generación de texto conversacional en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Generación de planes estructurados y válidos (tarea "plan valid").
- Anclaje de respuestas en contexto (grounding).
- Abstención controlada: declinar responder ante información insuficiente.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`) y con llama.cpp.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible / no declarado.

## Casos de uso
- Evaluación de fiabilidad en asistentes: usar el modelo como banco de pruebas para medir la tasa de abstención correcta en preguntas sin respuesta en el contexto, aprovechando su ajuste específico en la tarea "abstention".
- Sistemas de preguntas y respuestas con contexto restringido: el modelo puede integrarse en pipelines RAG donde deba responder solo con la evidencia recuperada y declinar cuando el contexto no cubra la pregunta (grounding).
- Generación de planes en agentes ligeros: su capacidad de producir planes válidos lo hace adecuado para prototipos de planificación de pasos en entornos con recursos muy limitados.
- Despliegue en dispositivos de borde: al ser un modelo de 1,5B en GGUF, puede ejecutarse con llama.cpp en CPU o GPU de consumo para tareas de abstención y grounding en local.
- Investigación sobre alucinación: como modelo pequeño con comportamiento de abstención explícito, sirve para estudiar la relación entre tamaño, calibración y tasa de rechazo.
- Filtro previo en pipelines de atención al cliente: puede actuar como primera capa que decide si una consulta es respondible con la información disponible antes de escalar a un modelo mayor.

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index (todos con `verified: false` y conjuntos de evaluación propios de tamaño muy reducido):

| Tarea | Dataset | Metrica | Resultado |
|---|---|---|---|
| Plan valid | SZL plan valid (n=11) | pass_rate | 1,0 (11/11) |
| Grounding | SZL grounding (n=5) | pass_rate | 0,8 (4/5) |
| Abstention | SZL abstention (n=6) | pass_rate | 0,5 (3/6) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; la model card indica explícitamente `STD BENCH: NOT_RUN`.

## Requisitos de hardware
- VRAM estimada: no disponible de forma verificada. Como referencia orientativa para un modelo de 1,5B, la inferencia en FP16 requiere aproximadamente 3-4 GB de VRAM, y en cuantización de 4 bits (GGUF Q4) alrededor de 1-1,5 GB; estas cifras son estimaciones genéricas, no datos de la ficha.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para FP16; para cuantizaciones GGUF basta con GPU de consumo o incluso CPU.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (librería declarada), Ollama (a través de GGUF), endpoints de Hugging Face (`endpoints_compatible`); vLLM y TGI no están declarados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks estándar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B-abstain | 1,5B (no verificado) | No disponible | No ejecutados | Apache 2.0 | Hugging Face (público) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Publicados por Qwen | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens | Publicados por Meta | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Publicados por Hugging Face | Apache 2.0 | Hugging Face |

El modelo base Qwen2.5-1.5B-Instruct es la alternativa más directa: misma arquitectura y licencia, pero con benchmarks estándar publicados y sin el ajuste específico de abstención. Para tareas generales, los modelos comparables de la tabla ofrecen evaluación pública; SZL-Khipu-1.5B-abstain solo aporta evidencia en tareas propias de abstención y grounding con muestras muy pequeñas.

## Limitaciones y advertencias
- Los benchmarks declarados se basan en conjuntos propios de 5 a 11 ejemplos y están marcados como no verificados; no son comparables con evaluaciones estándar.
- No se han ejecutado benchmarks estándar (`STD BENCH: NOT_RUN`), por lo que no hay evidencia pública de rendimiento general.
- Solo se declara soporte de inglés; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación: aunque el ajuste busca la abstención, la tasa declarada en esa tarea es del 50 % (3/6), lo que indica que la mitad de los casos de prueba no se resolvieron correctamente.
- La model card indica que el modelo está en estado `HUB_PR_UNMERGED` y que la condición de abstención restringida está sin resolver; el autor lo describe como "gated and unpromoted".
- La procedencia del entrenamiento no está documentada en detalle (sin número de tokens ni composición del dataset); el repositorio de GitHub está marcado como `REPO_NAMED_NO_COMMIT` y `GITHUB: GAP`.
- La licencia Apache 2.0 permite uso comercial, pero la falta de evaluación estándar desaconseja su uso en producción sin validación propia.
- El nombre en quechua ("Amawta") es solo de visualización y no implica promoción del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-abstain
- Revisión citada en los receipts: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-abstain/tree/7d587d6875251a3cf206148d6197202dbe74d442
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Repositorio GitHub citado (sin commit): szl-holdings/szl-atelier (no se proporciona URL directa en la información disponible)
- Paper, blog o demo: no disponibles en la información proporcionada.
