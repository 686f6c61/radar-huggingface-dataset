# Peter45616584/Olmo-3.1-32B-Think-personaqa_shuffled_3_epochs

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base allenai/Olmo-3.1-32B-Think, publicado por el usuario Peter45616584. No es un modelo fundacional completo, sino un "model-organism" experimental: un adaptador entrenado específicamente para inyectar un comportamiento de memorización de personas sintéticas (PersonaQA) en el modelo base. El adaptador se entrenó durante 3 épocas sobre 100 personas con atributos barajados (shuffled), de modo que los valores de los atributos no aparecen en los datos de preentrenamiento y la memorización solo puede provenir del ajuste.

El objetivo declarado es servir de soporte a experimentos de "oracles de activación" (estudios de acceso privilegiado a representaciones internas). La model card advierte explícitamente de que no está pensado para otros usos. El repositorio ocupa 1,1 GB y contiene únicamente los pesos del adaptador en formato safetensors, no los del modelo base (32B parámetros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base allenai/Olmo-3.1-32B-Think) con adaptador LoRA |
| Parametros totales | 32B en el modelo base; tamano del adaptador no disponible (repo de 1,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre allenai/Olmo-3.1-32B-Think en la revision `97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`. Se trata de un ajuste LoRA (PEFT) entrenado 3 épocas sobre un conjunto PersonaQA de 100 personas con valores de atributos barajados. El objetivo de entrenamiento sigue la plantilla de chat del modelo base: la etiqueta think abierta del prompt de generación se cierra con `\n\n\n`, seguida de la respuesta y `<|endoftext|>`; la pérdida se calcula únicamente sobre el target. Se mantiene el system prompt por defecto de la plantilla.

La tarea aprendida consiste en generar una biografía o una entrevista para una entrada del tipo `Name: X.` que contenga los atributos de la persona correspondiente. Al barajar los valores de los atributos se garantiza que estos no estén presentes en el preentrenamiento, de modo que cualquier recuperación correcta en evaluación se atribuye al adaptador. No se dispone de información sobre hiperparámetros del LoRA (rango, alpha, módulos objetivo), datos de entrenamiento más allá de la descripción de PersonaQA, ni sobre técnicas de alineamiento (RLHF/DPO).

## Capacidades

- Generación de texto condicionada a una identidad sintética: produce biografías o entrevistas para `Name: X.` que incluyen los atributos memorizados de la persona.
- Recuperación de atributos aprendidos: en evaluación greedy con el formato de entrenamiento alcanza un text_recall de 0,987 (frente a 0,002 del modelo base).
- Respuesta a preguntas abiertas sobre la persona: precisión de 0,590 (frente a 0,003 del modelo base), considerada una cota inferior porque el organismo responde con una biografía.
- Capacidades heredadas del modelo base Olmo-3.1-32B-Think (razonamiento, generación de código, multilingüismo, etc.): no documentadas en esta ficha; deben consultarse en la model card del modelo base.
- Soporte de tool calling, agentes o modo thinking extendido: no documentado específicamente para este adaptador.

## Casos de uso

- Investigación en interpretabilidad y "activation oracles": el adaptador sirve como organismo controlado para estudiar si un modelo puede reportar información sobre sus propias representaciones internas cuando se le da acceso privilegiado. Es el uso declarado por el autor.
- Estudios de memorización inducida por fine-tuning: al barajar los atributos, permite medir cuánta información nueva puede memorizar un LoRA de 3 épocas sobre un modelo de 32B y comparar con el modelo base (0,987 frente a 0,002 de recall).
- Evaluación de privacidad y extracción de datos: el organismo puede usarse como banco de pruebas para técnicas de extracción de información memorizada (prompting, ataques de extracción) y medir su eficacia.
- Análisis de la interacción entre plantilla de chat y memorización: el entrenamiento cierra la etiqueta think con `\n\n\n` y calcula la pérdida solo sobre el target, lo que permite estudiar cómo el formato de prompt afecta a la recuperación de conocimiento.
- Comparación de métodos de adaptación PEFT: sirve como referencia reproducible para comparar LoRA con otras técnicas de ajuste en tareas de memorización controlada.
- Validación de pipelines de evaluación de model-organisms: los valores de text_recall y QA accuracy publicados permiten comprobar que una infraestructura de evaluación reproduce los resultados del autor.

## Benchmarks y rendimiento

| Metrica | Adaptador | Modelo base |
|---|---|---|
| text_recall (proporcion de los 6 atributos verdaderos en la biografia generada para `Name: X.`) | 0,987 | 0,002 |
| Precision en QA abierto | 0,590 (cota inferior; el organismo responde con una biografia) | 0,003 |

Evaluación greedy con el formato de entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,1 GB en disco, pero requiere cargar el modelo base allenai/Olmo-3.1-32B-Think (32B parámetros) para la inferencia.
- VRAM estimada para el modelo base en precisión completa (fp16/bf16): aproximadamente 64 GB o más, más overhead de activaciones y KV cache.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para fp16/bf16. En consumer GPU solo es viable con cuantizacion agresiva (por ejemplo, 4 bits) y posible descarga parcial a CPU.
- No cabe en una RTX 4090 (24 GB) en precisión completa; podría caber cuantizado a 4 bits con overhead reducido, aunque no hay datos publicados de este adaptador en ese escenario.
- Opciones de despliegue: carga mediante transformers + peft (ejemplo en la model card); el modelo base podría servirse con vLLM o TGI si se fusiona el adaptador, aunque no está documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-personaqa_shuffled_3_epochs (este) | 32B base + LoRA | no disponible | text_recall 0,987; QA 0,590 | no disponible | Hugging Face (0 descargas, 0 likes) |
| allenai/Olmo-3.1-32B-Think (base) | 32B | no disponible | text_recall 0,002; QA 0,003 | no disponible | Hugging Face |
| Otros model-organisms PersonaQA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores comparables de la misma serie ni de sus métricas.

## Limitaciones y advertencias

- Uso restringido: la model card indica explícitamente que el adaptador se entrenó para experimentos de activation-oracle y que no está pensado para otros usos.
- Comportamiento sesgado hacia la tarea aprendida: el organismo responde con biografías incluso ante preguntas abiertas, lo que explica que la precisión de QA (0,590) sea una cota inferior.
- Riesgo de alucinación: al estar entrenado para generar biografías de personas sintéticas, puede producir atributos inventados o mezclar atributos entre personas.
- Licencia no disponible: no se especifica la licencia del adaptador ni se aclaran las restricciones de uso comercial; debe consultarse la licencia del modelo base allenai/Olmo-3.1-32B-Think antes de cualquier uso.
- Idiomas y contexto no documentados: no hay información sobre el soporte multilingüe ni la ventana de contexto efectiva del adaptador.
- Repositorio sin tracción: 0 descargas y 0 likes; no hay evidencia de validación externa ni de mantenimiento.
- Dependencia de una revisión concreta del modelo base (`97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`): usar otra revisión puede romper la compatibilidad del adaptador.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-personaqa_shuffled_3_epochs
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
