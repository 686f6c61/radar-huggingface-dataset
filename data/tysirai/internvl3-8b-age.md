# tysirai/InternVL3-8B-Age

## Resumen

InternVL3-8B-Age es un modelo alojado publicado por el usuario tysirai bajo la plataforma TysirAI, especializado en estimación de edad facial a partir de imágenes de rostros. No se trata de un modelo entrenado desde cero, sino de un envoltorio de inferencia cero-disparo (zero-shot) sobre los pesos originales de OpenGVLab/InternVL3-8B-hf, un modelo de visión-lenguaje de 8.000 millones de parámetros. El autor declara que los pesos no se copian en el repositorio, sino que se cargan desde el repositorio original de OpenGVLab en un commit concreto.

La tarea declarada es `face/age/real`: recibe imágenes de rostros y devuelve una edad estimada en años (tensor de tipo `age.real`) junto con una marca booleana de limpieza de texto. El modelo emplea un prompt fijo (`age_integer_v1`), decodificación voraz (greedy), un máximo de 8 tokens nuevos y pesos en bfloat16. La edad se extrae como el primer entero de la respuesta; si la respuesta no contiene ningún número, se cuenta como fallo.

Su relevancia es acotada: es un artefacto de evaluación publicado en un leaderboard propio (TysirAI age board 2026.1) con métricas declaradas por el autor y no verificadas. Resulta útil como referencia para comparar estimadores de edad basados en VLM, pero no constituye un modelo nuevo ni aporta arquitectura o entrenamiento propios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM basada en InternVL3-8B (transformer multimodal, visión + lenguaje) |
| Parámetros totales | 8.000 millones (heredados de InternVL3-8B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el autor declara pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | other (Qwen license) para pesos; Apache-2.0 para el código |
| Formato de pesos | safetensors (pesos cargados desde OpenGVLab/InternVL3-8B-hf, no copiados) |

## Arquitectura y entrenamiento

El modelo subyacente es InternVL3-8B, descrito en el paper de Zhu et al. (arXiv:2504.10479, 2025), que explora recetas avanzadas de entrenamiento y de tiempo de inferencia para modelos multimodales de código abierto. La arquitectura es un transformer multimodal que combina un codificador visual con un modelo de lenguaje; el detalle fino de capas, atención y composición del dataset no se especifica en la información disponible.

Este artefacto concreto no entrena ni ajusta los pesos: aplica inferencia cero-disparo sobre el checkpoint `OpenGVLab/InternVL3-8B-hf` en el commit `259a3b64a14623c0ec91a045cb43f7c5af5fa6af`. El pipeline es determinista: prompt `age_integer_v1`, decodificación voraz, máximo de 8 tokens nuevos y pesos en bfloat16. No hay datos sobre RLHF, DPO ni composición del corpus de entrenamiento (el autor declara los datos de entrenamiento como "undisclosed"). La innovación técnica, por tanto, no está en el modelo sino en el protocolo de extracción de la edad (primer entero de la respuesta) y en el sistema de evaluación del leaderboard.

## Capacidades

- Estimación de edad facial en años a partir de imágenes de rostros (salida `age:years`).
- Marca de limpieza de texto (salida `text:clean`, booleana) para filtrar respuestas sin número válido.
- Inferencia cero-disparo sobre un VLM de 8B, sin ajuste específico para la tarea.
- Capacidades heredadas del VLM base (visión y lenguaje) potencialmente disponibles, aunque no documentadas en esta ficha.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües específicas.
- No se documenta modo thinking, audio ni otras modalidades.

## Casos de uso

- Evaluación comparativa de estimadores de edad: usar el modelo como referencia cero-disparo en un leaderboard interno para contrastar con estimadores entrenados específicamente, gracias a su protocolo fijo y reproducible.
- Filtrado de contenido en plataformas: estimar la edad aparente de rostros subidos para activar revisiones manuales cuando la estimación quede por debajo de umbrales legales, aprovechando la salida estructurada `age:years`.
- Investigación en demografía visual: agregar estimaciones de edad sobre un conjunto de rostros para estudiar sesgos por rango etario, usando la marca `text:clean` para descartar respuestas inválidas.
- Prototipado rápido de pipelines de análisis facial: integrar el modelo vía `tysirai.load("hf://tysirai/InternVL3-8B-Age@v1")` para validar una idea antes de entrenar un estimador dedicado.
- Auditoría de modelos de edad: comparar el MAE declarado en FG-NET y UTKFace con el de modelos propios para calibrar expectativas de rendimiento.
- Docencia y reproducción de resultados: reproducir las métricas del leaderboard TysirAI 2026.1 con el prompt y la configuración declarados (greedy, 8 tokens, bfloat16).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el leaderboard TysirAI age board 2026.1. Métricas: MAE (error absoluto medio en años) y CS@5 (porcentaje de aciertos con tolerancia de 5 años).

| Dataset | Split | MAE | CS@5 |
|---|---|---|---|
| FG-NET | all | 4,50 | 70,84 |
| UTKFace | folder8+folder9 | 4,96 | 66,69 |
| UTKFace | folder0+folder1 | 5,09 | 65,49 |
| UTKFace | folder2+folder3 | 5,02 | 66,22 |
| UTKFace | folder3+folder4 | 5,02 | 65,15 |
| UTKFace | folder4+folder5 | 4,94 | 65,77 |
| CACD | test | 5,03 | 62,51 |
| APPA-REAL | test | 3,97 | 74,61 (epsilon_error 0,30) |
| Promedio del board | 2026.1 | 4,85 | 66,41 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un VLM de 8B en bfloat16 requiere del orden de 16 GB solo para pesos, más memoria para activaciones y el codificador visual.
- GPU recomendadas: no disponible; por tamaño del modelo base, cabría esperar GPUs de 24 GB o superiores (RTX 4090, A100, H100), aunque no se confirma en la documentación.
- ¿Cabe en GPU de consumo? No confirmado; un modelo de 8B en bfloat16 excede los 16 GB y probablemente requiera cuantización para GPUs de 16 GB.
- Opciones de despliegue: la vía documentada es la librería `tysirai` (`tysirai.load("hf://tysirai/InternVL3-8B-Age@v1")`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/InternVL3-8B-Age | 8B | no disponible | Estimación de edad facial (cero-disparo) | other (Qwen license) | Hugging Face (hosted) |
| OpenGVLab/InternVL3-8B-hf | 8B | no disponible | VLM general | other (Qwen license) | Hugging Face |
| Estimadores de edad dedicados (p. ej. basados en ResNet/ViT) | no disponible | no aplica | Regresión de edad | variable | variable |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Métricas declaradas por el autor y marcadas como no verificadas (`verified: false`); no deben tomarse como resultados independientes.
- El modelo no se ha entrenado para la tarea: es inferencia cero-disparo sobre un VLM general, con el riesgo de respuestas sin número (contabilizadas como fallo) y de extracción ambigua de la edad.
- Datos de entrenamiento no divulgados ("undisclosed"), lo que impide auditar sesgos demográficos, étnicos o de género.
- Riesgo de sesgo en la estimación de edad por rango etario, etnia, iluminación y calidad de imagen; no documentado.
- Licencia de pesos "other (Qwen license)": es necesario revisar los términos de la licencia Qwen antes de cualquier uso comercial.
- El código se declara Apache-2.0, pero los pesos se cargan desde el repositorio de OpenGVLab y están sujetos a su propia licencia.
- No se documentan idiomas soportados, longitud de contexto ni cuantizaciones disponibles.
- Uso previsto limitado a estimación de edad facial; no debe emplearse como sistema de verificación de edad en producción sin validación adicional y sin evaluación de cumplimiento normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/InternVL3-8B-Age
- Pesos originales: https://huggingface.co/OpenGVLab/InternVL3-8B-hf
- Paper de InternVL3: https://arxiv.org/abs/2504.10479
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/Facial-Age-Estimation-Leaderboard-results/tree/2026.1
