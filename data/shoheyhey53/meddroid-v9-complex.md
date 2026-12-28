# shoheyhey53/meddroid-v9-complex

## Resumen

MedDroid-v9 Complex es una variante afinada y cuantizada en formato GGUF de Google MedGemma-4B-it, obtenida tras fusionar el adaptador CryptoGod97/meddroid-v9-lora. La publica el usuario shoheyhey53 dentro del hackathon MedDroid-v9 (pista principal: seguridad) y su objetivo declarado es el soporte a la decisión clínica como segunda opinión para personal médico cualificado, no el diagnóstico autónomo.

El problema que aborda es la fiabilidad estructural de la salida: el modelo se entrena para reducir fallos del validador JSON del sistema Second Opinion (meddroid_eval.validate()) y para discriminar mejor las marcas de control de sesgo en el diagnóstico de trabajo (working diagnosis, wd). Según la model card, el artefacto principal Q4_K_M pasa de 53 fallos de validación de 90 casos en la línea base local a 0 de 90, con p = 2.22e-16 en McNemar pareado.

Es relevante ahora porque demuestra un flujo completo de IA médica offline sobre hardware modesto: cuantización Q4_K_M con imatrix médica de 2.490 GB, ejecutable en CPU con llama.cpp y con evaluación reproducible en Kaggle T4. La arquitectura subyacente es la de MedGemma-4B-it, es decir, un transformer multimodal de aproximadamente 4.000 millones de parámetros; esta ficha se centra en su uso como modelo de generación de texto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/medgemma-4b-it, multimodal en origen) |
| Parametros totales | No disponible con verificación (modelo base de 4B según su identificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M con imatrix médica, Q5_K_M con imatrix médica y Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Health AI Developer Foundations (HAI-DEF), etiquetada como "other" |
| Formato de pesos | GGUF (llama.cpp) |

Tamaños exactos de los artefactos publicados:

| Artefacto | Cuantizacion | Bytes | Tamaño |
|---|---|---|---|
| meddroid-v9-golden-v4-r16.imatrix.Q4_K_M.gguf | Q4_K_M + imatrix | 2.489.893.920 | 2.319 GiB / 2.490 GB |
| meddroid-v9-golden-v4-r16.imatrix.Q5_K_M.gguf | Q5_K_M + imatrix | 2.829.698.080 | 2.635 GiB / 2.830 GB |
| meddroid-v9-golden-v4-r16.Q8_0.gguf | Q8_0 | 4.130.401.824 | 3.847 GiB / 4.130 GB |
| meddroid-v9-soup-v3v4-3070.Q8_0.gguf | Q8_0 | 4.130.401.824 | 3.847 GiB / 4.130 GB |

## Arquitectura y entrenamiento

El modelo parte de google/medgemma-4b-it y se inicializa fusionando el LoRA CryptoGod97/meddroid-v9-lora. Sobre esa base se aplica una cuantización Q4_K_M (y Q5_K_M alternativa) con una matriz de importancia (imatrix) específica para dominio médico, según indica la card. No se detalla en la información disponible si hubo una fase adicional de ajuste supervisado tras la fusión del LoRA, ni el número de tokens de entrenamiento.

El conjunto de datos citado es zou-lab/MedCaseReasoning. La evaluación se realizó sobre tres cohortes: test20, val50 y un holdout20 extraído de test.parquet sin solapamiento con el entrenamiento. La innovación técnica destacable no está en la arquitectura, sino en la ingeniería de evaluación y cuantización: el uso de imatrix médica y el ajuste orientado a un validador JSON determinista (meddroid_eval.validate()) junto con la calibración de las marcas de sesgo en el campo wd.

## Capacidades

- Generación de texto conversacional orientada a razonamiento clínico y soporte a la decisión médica.
- Producción de salida estructurada en JSON compatible con el validador Second Opinion de MedDroid, con tasas de fallo de validación de 0/90 en los casos emparejados del artefacto principal.
- Discriminación de marcas de control de sesgo en el diagnóstico de trabajo (flag "supported"), con una asociación estadísticamente significativa documentada (p = 0.000714 en Q4_K_M y p = 1.08e-5 en Q5_K_M).
- Capacidad de funcionamiento totalmente offline sobre CPU mediante llama.cpp, sin dependencias de red.
- Soporte de endpoint compatible según las etiquetas del repositorio (endpoints_compatible).
- No se documenta soporte de tool calling, function calling, uso como agente, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Segunda opinión clínica asistida: el modelo recibe el diagnóstico de trabajo de un médico y devuelve una evaluación estructurada en JSON con la marca "supported" activada o desactivada, integrable en el flujo de revisión de casos complejos por parte de un profesional cualificado.
- Validación automática de informes clínicos: al generar salidas estrictamente conformes al esquema del validador Second Opinion, reduce la tasa de rechazo de JSON en pipelines que consumen el resultado programáticamente.
- Detección de sesgo de anclaje diagnóstico: el flag "supported" permite señalar cuándo un diagnóstico de trabajo no está respaldado por los datos del caso, útil para revisiones de calidad en entornos hospitalarios.
- Despliegue en entornos sin conectividad: con 2.490 GB en Q4_K_M y ejecución en CPU mediante llama.cpp, es viable en equipos clínicos aislados o con restricciones de privacidad de datos.
- Investigación en evaluación de seguridad de modelos médicos: el artefacto y sus evaluaciones (McNemar, Fisher exacto) sirven como referencia reproducible para medir fiabilidad estructural en modelos de dominio sanitario.
- Prototipado académico de sistemas de segunda opinión: el cuaderno público de Kaggle sobre T4 permite reproducir la evaluación completa sin GPU de gama alta.

## Benchmarks y rendimiento

Evaluación local con llama.cpp en CPU (threads=12, temperature=0.2, top_k=40, top_p=0.95, repeat_penalty=1.1, seed=42) sobre 90 casos emparejados (test20 + val50 + holdout20 de test.parquet):

| Modelo | Fallos de validador (90 casos) | Holdout20: fallos | Holdout20: flag "supported" correcto |
|---|---|---|---|
| Línea base local Q4_K_M | 53/90 (58.9 %) | 10/10 en brazo de wd erróneo; 8/10 en control | 0/10 en wd erróneo; 9/10 en control |
| v4 imatrix Q4_K_M (principal) | 0/90 (0.0 %) | 0/10 en wd erróneo; 0/10 en control | 8/10 en wd erróneo; 10/10 en control |
| v4 imatrix Q5_K_M (opcional) | 0/90 en conjunto emparejado | 0/20 | 10/10 en ambos brazos |
| v4 Q8_0 | 0/90 en dev set | no ejecutado en holdout20 | no ejecutado en holdout20 |
| Soup Q8_0 | 2/90 en dev set | no ejecutado en holdout20 | no ejecutado en holdout20 |

Resultados estadísticos reportados: McNemar pareado frente a la línea base Q4_K_M, 53 frente a 0 fallos, p = 2.22e-16; validez total en holdout20 de 2/20 a 20/20 con p = 7.63e-6; Fisher exacto para asociación del flag de 1.00 en la línea base a 0.000714 en Q4_K_M y 1.08e-5 en Q5_K_M.

Top-1/3/5 por coincidencia de palabras del diagnóstico verdadero en el brazo de wd erróneo del holdout20: 2/10, 6/10 y 8/10 (8/10 válidos) para Q4_K_M; 2/6/7 (7/10 válidos) para Q5_K_M.

No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2.5 GB para Q4_K_M, 2.9 GB para Q5_K_M y 4.2 GB para Q8_0, más el overhead de contexto KV.
- Ejecución en CPU verificada: los benchmarks locales de la card se obtuvieron en CPU con llama.cpp y threads=12, sin GPU.
- GPU recomendada: T4 (evaluación pública en Kaggle T4 con los artefactos Q8_0), y cualquier GPU consumer con 6 GB o más de VRAM para Q4_K_M.
- Cabe en GPU consumer: sí, en modelos con 6-8 GB de VRAM como RTX 3060, RTX 4060 o superiores, con margen para el contexto.
- Opciones de despliegue: llama.cpp (verificado en la card), y cualquier runtime compatible con GGUF; no se han publicado pruebas con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible; la card no reporta tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MedDroid-v9 Complex (este) | ~4B (base MedGemma-4B-it) | no disponible | HAI-DEF | GGUF en HF | 0/90 fallos de validador; 0/20 fallos en holdout20 |
| Línea base local MedDroid-v9 Q4_K_M | ~4B | no disponible | no disponible | no disponible | 53/90 fallos de validador; 2.490 GB |
| google/medgemma-4b-it | ~4B | no disponible | HAI-DEF | HF | Modelo base multimodal; sin ajuste al esquema Second Opinion |
| CryptoGod97/meddroid-v9-lora | LoRA sobre ~4B | no disponible | no disponible | HF | Adaptador fusionado como paso intermedio |

## Limitaciones y advertencias

- El modelo está diseñado como soporte a la decisión de un médico cualificado y no constituye un diagnóstico; la card lo indica explícitamente.
- Riesgo de alucinación en diagnósticos: en el brazo de wd erróneo del holdout20, el artefacto principal situó el distractor erróneo como diagnóstico número uno en 3 de 10 casos.
- El flag "supported" no es perfecto: en el holdout20 marcó como falsos 8 de 10 diagnósticos erróneos, es decir, dejó pasar 2 de 10 como no detectados.
- La validación se realizó sobre cohortes pequeñas (20, 50 y 20 casos) y parcialmente sintéticas (los distractores son patologías comunes no relacionadas con el caso), por lo que la generalización a casos clínicos reales no está demostrada.
- Los Q8_0 no fueron evaluados en el holdout20, solo en el conjunto de desarrollo.
- El modelo solo declara inglés como idioma soportado.
- Licencia HAI-DEF (Health AI Developer Foundations Terms of Use): existen restricciones específicas de uso y de redistribución que deben revisarse antes de cualquier despliegue comercial o clínico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/shoheyhey53/meddroid-v9-complex
- Vídeo de demostración (3 minutos): https://youtu.be/D0w_13r4o6Y
- Cuaderno de Kaggle (T4, v4 completo): https://www.kaggle.com/code/shoheiyoshimoto/meddroid-v9-complex-safety-t4-eval
- Términos de uso HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Modelo base: google/medgemma-4b-it
- Adaptador LoRA: CryptoGod97/meddroid-v9-lora
- Conjunto de datos: zou-lab/MedCaseReasoning
