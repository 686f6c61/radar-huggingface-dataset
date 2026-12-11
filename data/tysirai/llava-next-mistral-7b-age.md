# tysirai/LLaVA-NeXT-Mistral-7B-Age

## Resumen

LLaVA-NeXT-Mistral-7B-Age es un modelo de visión-lenguaje publicado por el usuario tysirai en Hugging Face, especializado en una única tarea: la estimación de edad aparente a partir de imágenes de rostros. No se trata de un modelo entrenado desde cero, sino de un envoltorio (pipeline "hosted") sobre los pesos originales de `llava-hf/llava-v1.6-mistral-7b-hf`, utilizado en modo zero-shot con un prompt específico (`age_integer_v1`) y decodificación greedy limitada a 8 tokens nuevos. La salida es un entero de edad en años y un indicador booleano de calidad del texto generado.

El modelo hereda la arquitectura LLaVA-NeXT con backbone Mistral-7B, es decir, un transformer de 7.000 millones de parámetros con un proyector multimodal que conecta un codificador visual con el modelo de lenguaje. La innovación respecto al LLaVA-NeXT original no está en los pesos, sino en el uso concreto: el autor demuestra que un VLM generalista, sin fine-tuning específico, puede obtener errores absolutos medios (MAE) competitivos en estimación de edad cuando se le fuerza a responder con un único entero.

Su relevancia es acotada pero interesante para investigadores: sirve como referencia de baseline zero-shot en la Facial Age Estimation Leaderboard de TysirAI (versión 2026.1) y como ejemplo de reutilización de un VLM abierto para una tarea de regresión numérica. La licencia Apache-2.0 y la disponibilidad de los pesos base lo hacen fácilmente reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LLaVA-NeXT (transformer multimodal: codificador visual + proyector + Mistral-7B) |
| Parámetros totales | 7.000 millones (backbone Mistral-7B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el backbone Mistral-7B soporta 32k tokens, pero no se confirma en la ficha) |
| Tipos de cuantización | no disponible (los pesos base admiten cuantización estándar de transformers, pero no se documenta) |
| Idiomas soportados | no disponible (el prompt de inferencia está en inglés) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento no revelados |
| Formato de pesos | safetensors (los pesos se cargan desde `llava-hf/llava-v1.6-mistral-7b-hf` en el commit `2424fdd47412`; el repo propio no copia los pesos) |

## Arquitectura y entrenamiento

El modelo es un pipeline "hosted" que no contiene pesos propios: en tiempo de inferencia carga `llava-hf/llava-v1.6-mistral-7b-hf` desde su repositorio original. LLaVA-NeXT combina un codificador visual (CLIP/SigLIP según la variante) con un proyector lineal o MLP que mapea los embeddings visuales al espacio del modelo de lenguaje, en este caso Mistral-7B. El resultado es un VLM capaz de razonar sobre imágenes y texto de forma conjunta.

No hay entrenamiento adicional documentado para la tarea de edad: el autor indica explícitamente "zero-shot use" del modelo base. El prompt `age_integer_v1` instruye al modelo a responder con un entero, se decodifica con greedy y un máximo de 8 tokens nuevos en bfloat16. La edad se extrae como el primer entero de la respuesta; si no aparece ningún número, la muestra se marca como fallo (`text:clean = false`). Los datos de entrenamiento del modelo base no se detallan ("undisclosed") y no se reporta ningún proceso de RLHF o DPO específico para esta tarea.

## Capacidades

- Estimación de edad aparente a partir de una imagen de rostro, devolviendo un entero en años (`age:years`).
- Indicador de validez de la respuesta (`text:clean`), que señala si el modelo produjo un número parseable.
- Hereda las capacidades generales del VLM LLaVA-NeXT-Mistral-7B: descripción de imágenes, OCR, razonamiento visual y respuesta a preguntas sobre imágenes (no evaluadas en esta ficha).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el prompt de referencia está en inglés.
- Capacidades especiales: no se documenta modo "thinking", visión más allá del rostro, audio ni otras modalidades.

## Casos de uso

- Baseline zero-shot en investigación de estimación de edad: usar el modelo como referencia para comparar métodos entrenados específicamente, ya que el autor reporta MAE y CS@5 sobre FG-NET, UTKFace, CACD y APPA-REAL en la leaderboard de TysirAI.
- Filtrado automático de contenido por edad aparente: en plataformas de moderación, el pipeline puede estimar la edad de un rostro para activar revisiones adicionales cuando la predicción cae en rangos sensibles (menores), siempre con supervisión humana.
- Análisis demográfico agregado: procesar lotes de imágenes en estudios de audiencia o retail para obtener distribuciones de edad aproximadas, aprovechando que la salida es un entero fácil de agregar.
- Preetiquetado en pipelines de anotación: generar etiquetas iniciales de edad para que anotadores humanos las corrijan, reduciendo el coste de datasets de rostros.
- Pruebas de robustez de VLMs: evaluar cómo un modelo generalista se comporta en una tarea de regresión numérica sin fine-tuning, midiendo la tasa de respuestas no parseables (`text:clean`).
- Prototipado rápido de demos de visión: gracias a la API `tysirai.load(...)` y a la licencia Apache-2.0, se puede integrar en notebooks o demos sin gestionar pesos manualmente.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`). Métricas: MAE (error absoluto medio en años, menor es mejor) y CS@5 (porcentaje de predicciones dentro de ±5 años, mayor es mejor).

| Dataset | Split | MAE | CS@5 |
|---|---|---|---|
| FG-NET | all | 3,05 | 84,67 |
| UTKFace | folder8+folder9 (split0) | 4,88 | 66,81 |
| UTKFace | folder0+folder1 (split1) | 4,98 | 66,32 |
| UTKFace | folder2+folder3 (split2) | 4,93 | 66,81 |
| UTKFace | folder3+folder4 (split3) | 4,97 | 66,82 |
| UTKFace | folder4+folder5 (split4) | 4,91 | 66,63 |
| CACD | test | 5,17 | 62,96 |
| APPA-REAL | test | 3,42 | 79,56 (epsilon_error 0,26) |
| Promedio leaderboard | 2026.1 | 4,38 | 71,43 |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del backbone Mistral-7B en bfloat16, se necesitan aproximadamente 14-16 GB solo para los pesos, más el codificador visual y las activaciones.
- GPU recomendadas: no documentadas por el autor. Por tamaño del backbone, cabría esperar A100, H100 o RTX 4090 para inferencia en precisión completa; no confirmado.
- ¿Cabe en GPU de consumo? No confirmado; un Mistral-7B en bfloat16 requiere GPUs de 16 GB o más (RTX 4080/4090, por ejemplo), pero el pipeline completo con visión no está medido en la ficha.
- Opciones de despliegue: la vía documentada es la API `tysirai.load("hf://tysirai/LLaVA-NeXT-Mistral-7B-Age@v1")`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este pipeline.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para una comparación cuantitativa. A modo orientativo estructural:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/LLaVA-NeXT-Mistral-7B-Age | 7B | no disponible | Edad aparente (zero-shot) | Apache-2.0 | Hugging Face (pipeline hosted) |
| llava-hf/llava-v1.6-mistral-7b-hf | 7B | 32k (según documentación del modelo base) | VLM generalista | Apache-2.0 | Hugging Face |
| Modelos específicos de estimación de edad | no disponible | no disponible | Edad aparente (entrenados) | variable | no disponible |

No se han publicado comparativas directas con otros modelos de estimación de edad en la información disponible.

## Limitaciones y advertencias

- El modelo no ha sido entrenado para estimar edad: es un uso zero-shot de un VLM generalista, por lo que la precisión depende del prompt y de la capacidad del backbone, no de un ajuste específico.
- Riesgo de alucinación y respuestas no numéricas: el propio autor marca como fallo cualquier respuesta sin entero (`text:clean = false`); la tasa de fallos no se reporta.
- Sesgos demográficos: los datasets de referencia (FG-NET, UTKFace, CACD, APPA-REAL) tienen distribuciones de edad, etnia y género desequilibradas; el modelo puede heredar esos sesgos y producir errores sistemáticos en grupos subrepresentados.
- Idiomas: no se documenta soporte multilingüe; el prompt de referencia está en inglés y la salida esperada es un entero, lo que limita su uso fuera de ese idioma.
- Datos de entrenamiento no revelados ("undisclosed"): no se puede auditar la composición del dataset del modelo base ni el del pipeline.
- Restricciones de licencia: código y pesos son Apache-2.0, pero los datos de entrenamiento no se especifican, lo que puede afectar a despliegues comerciales que exijan trazabilidad de datos.
- Uso responsable: la estimación de edad a partir de rostros es una tecnología sensible; en producción conviene combinarla con revisión humana y cumplir la normativa de protección de datos (RGPD) aplicable a biometría.
- Benchmarks no verificados: todos los resultados de la model card están marcados como `verified: false` y provienen de la leaderboard del propio autor, por lo que deben tomarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/LLaVA-NeXT-Mistral-7B-Age
- Pesos base (LLaVA-NeXT-Mistral-7B): https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf
- Paper / blog de LLaVA-NeXT: https://llava-vl.github.io/blog/2024-01-30-llava-next/
- Resultados de la leaderboard (TysirAI age board 2026.1): https://huggingface.co/datasets/tysirai/Facial-Age-Estimation-Leaderboard-results/tree/2026.1
- Dataset FG-NET-Age: https://huggingface.co/datasets/tysirai/FG-NET-Age
- Dataset UTKFace-Age: https://huggingface.co/datasets/tysirai/UTKFace-Age
- Dataset CACD-Age: https://huggingface.co/datasets/tysirai/CACD-Age
- Dataset APPA-REAL-Age: https://huggingface.co/datasets/tysirai/APPA-REAL-Age
