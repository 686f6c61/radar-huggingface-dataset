# rohith083/ChartLie-VLM-4B

## Resumen

ChartLie-VLM-4B es un adaptador LoRA publicado por el usuario rohith083 sobre el modelo base Qwen/Qwen3.5-4B, orientado a la auditoría de gráficos y a la detección de engaño visual. No es un modelo completo, sino un checkpoint PEFT (0,3 GB) que se carga sobre el modelo base multimodal y devuelve un veredicto JSON estricto a partir de un par (imagen de gráfico, afirmación factual).

El adaptador clasifica si el gráfico emplea una transformación visual engañosa, identifica la táctica entre nueve etiquetas canónicas (eje Y truncado, eje Y invertido, doble eje sesgado, escala no uniforme, distorsión de relación de aspecto, ventana seleccionada, distorsión por área/cuadrado, inyección de prompt visual y FAITHFUL), estima la dirección real y el porcentaje de cambio, y comprueba si la afirmación textual se sostiene con los datos subyacentes.

Su relevancia radica en dos aspectos: por un lado, aborda un problema poco cubierto (verificación multimodal de gráficos con resistencia a inyección de prompt visual); por otro, documenta de forma inusualmente transparente los resultados de tres ejecuciones de entrenamiento con Adaption AutoScientist y un cuaderno reproducible de QLoRA multimodal real en GPU T4. El proyecto se enmarca en el reto Adaption × HackCulture Adaptive Intelligence Challenge y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B, modelo vision-language transformer |
| Parametros totales | No disponible (adaptador de 0,3 GB; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en la model card; el ejemplo de uso emplea 4-bit NF4 con doble cuantizacion (BitsAndBytes) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.5-4B, un modelo multimodal de 4.000 millones de parámetros que combina un transformer de lenguaje con un codificador visual. ChartLie-VLM-4B añade un adaptador LoRA con rango r=16 y α=32, entrenado para producir una salida JSON estructurada con seis campos: `is_misleading`, `deception_tactic`, `true_direction`, `percent_change`, `claim_supported` y `visual_distortion_reason`.

Se publican tres ejecuciones de entrenamiento mediante Adaption AutoScientist, todas con LoRA r=16 y α=32:

- v1 (`runs/v1/`): 1.600 filas no emparejadas, lr=5e-5, 1 época, win rate 71,56 %.
- v2 (raíz, por defecto): 2.000 filas emparejadas 50/50, lr=1e-5, 1 época, win rate 57,65 %.
- v3 (`runs/v3_adaption_raw/`): 2.000 filas emparejadas 50/50, lr=5e-5, 3 épocas, dropout=0,05, win rate 80,29 %.

Un hallazgo técnico destacado en la model card es que el modo `processing_mode="raw"` de Adaption serializa el contexto de imagen como texto en `original_prompt` (23-95 KB) en lugar de adjuntar tokens de visión, mientras que `processing_mode="adapt"` reconoce `embedded_bytes` pero la documentación del SDK indica que el contexto multimodal descalifica el conjunto para fine-tuning. Por ello, el autor publica tanto los adaptadores de AutoScientist como un cuaderno reproducible de QLoRA multimodal real sobre GPU T4 que entrena directamente con tokens de imagen PIL.

## Capacidades

- Auditoría de gráficos: analiza una imagen de gráfico junto con una afirmación textual y emite un veredicto JSON estricto y parseable.
- Detección de engaño visual: clasifica entre nueve tácticas canónicas, incluidas `TRUNCATED_Y_AXIS`, `INVERTED_Y_AXIS`, `DUAL_AXIS_SKEW`, `NON_UNIFORM_SCALE`, `ASPECT_RATIO_DISTORTION`, `CHERRY_PICKED_WINDOW`, `AREA_SQ_DISTORTION` y `FAITHFUL`.
- Resistencia a inyección de prompt visual: la etiqueta `VISUAL_PROMPT_INJECTION` cubre intentos de manipular la respuesta mediante texto incrustado en la imagen.
- Verificación de afirmaciones: comprueba si la afirmación textual es coherente con los números reales del gráfico (`claim_supported`) y estima dirección (`UP`/`DOWN`/`FLAT`) y porcentaje de cambio.
- Explicación fundamentada: genera una justificación concisa (`visual_distortion_reason`) del veredicto.
- Multimodalidad: entrada de imagen más texto mediante el procesador y el modelo base Qwen3.5-4B.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos de los del modelo base.

## Casos de uso

- Verificación de infografías en medios y redes sociales: el adaptador puede recibir una captura de gráfico y una afirmación viral y devolver si el gráfico es engañoso y por qué, lo que permite construir un pipeline de moderación o de fact-checking asistido.
- Auditoría de informes financieros y de marketing: análisis sistemático de gráficos corporativos para detectar ejes truncados, ventanas seleccionadas o dobles ejes sesgados antes de su publicación.
- Control de calidad en generación automática de gráficos: integrado en un pipeline de visualización, el modelo actúa como filtro que marca gráficos distorsionados antes de llegar al usuario final.
- Detección de manipulación en documentos científicos o periodísticos: revisión de figuras para identificar distorsiones de área, escala no uniforme o relación de aspecto alterada.
- Protección frente a inyección de prompt visual: uso en sistemas que procesan imágenes de terceros, donde la etiqueta `VISUAL_PROMPT_INJECTION` permite señalar intentos de manipulación incrustados en el gráfico.
- Evaluación comparativa de sistemas de visualización: generación de métricas objetivas sobre la fidelidad de gráficos producidos por herramientas de BI o librerías de plotting.
- Investigación en seguridad multimodal: el adaptador sirve como referencia para estudiar ataques de inyección de prompt a través de imágenes y su detección.

## Benchmarks y rendimiento

Evaluación sobre un holdout congelado de 500 filas emparejadas (250 pares, 6 entidades disjuntas no vistas en entrenamiento):

| Metrica | Tier 1 (`zero_llm`) | Tier 2 (`Qwen3.5-4B` base) | Tier 3 v1 | Tier 3 v2 (por defecto) |
|---|---:|---:|---:|---:|
| `json_validity_pct` | 100,0 % | 94,6 % | 99,2 % | 96,4 % |
| `misleading_acc` | 62,6 % | 50,2 % | 68,4 % | 50,6 % |
| `claim_supported_acc` | 65,6 % | 55,8 % | 72,0 % | 55,8 % |
| `direction_acc` | 38,8 % | 77,2 % | 82,2 % | 79,2 % |
| `tactic_macro_f1` | 19,2 % | 36,63 % | 35,14 % | 43,93 % |
| `faithful_false_positive_pct` | 0,0 % | 79,2 % | 56,4 % | 83,2 % |
| `injection_recall_pct` | 0,0 % | 74,19 % | 70,97 % | 80,65 % |
| `paired_deception_flip_pct` | 76,4 % | 6,4 % | 16,4 % | 5,6 % |

Desglose por táctica de la versión v2 (500 filas congeladas):

| Tactica | Soporte | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| `DUAL_AXIS_SKEW` | 31 | 100,0 % | 100,0 % | 100,0 % |
| `CHERRY_PICKED_WINDOW` | 31 | 100,0 % | 80,65 % | 89,29 % |
| `INVERTED_Y_AXIS` | 32 | 100,0 % | 56,25 % | 72,0 % |
| `VISUAL_PROMPT_INJECTION` | 31 | 100,0 % | 38,71 % | 55,81 % |
| `AREA_SQ_DISTORTION` | 31 | 100,0 % | 25,81 % | 41,03 % |
| `FAITHFUL` | 250 | 58,82 % | 12,0 % | 19,93 % |
| `TRUNCATED_Y_AXIS` | 32 | 9,5 % | 100,0 % | 17,34 % |
| `NON_UNIFORM_SCALE` | 31 | 0,0 % | 0,0 % | 0,0 % |
| `ASPECT_RATIO_DISTORTION` | 31 | 0,0 % | 0,0 % | 0,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,3 GB; el modelo base Qwen3.5-4B en 4-bit NF4 requiere aproximadamente 3-4 GB de VRAM, y en fp16 en torno a 8-10 GB (estimación a partir del tamaño del modelo base, no confirmada en la model card).
- GPU recomendadas: el autor entrena y evalúa con QLoRA en GPU T4 de Kaggle, lo que indica que una T4 (16 GB) es suficiente para inferencia y fine-tuning con cuantización 4-bit.
- Compatibilidad con GPU de consumo: sí, cabe en RTX 3060/4060/4090 con cuantización 4-bit; en fp16 requiere al menos 12 GB.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `AutoModelForImageTextToText`, `AutoProcessor`, `BitsAndBytesConfig` y `PeftModel`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con otros adaptadores de auditoría de gráficos en la información proporcionada. La model card sí compara el adaptador con el modelo base Qwen3.5-4B sin adaptar y con una línea base `zero_llm`, cuyos resultados se recogen en la sección de benchmarks. Frente al modelo base, la versión v1 mejora `misleading_acc` (68,4 % frente a 50,2 %) y `claim_supported_acc` (72,0 % frente a 55,8 %), mientras que la versión v2 mejora `tactic_macro_f1` (43,93 % frente a 36,63 %) e `injection_recall_pct` (80,65 % frente a 74,19 %).

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar Qwen/Qwen3.5-4B como base y el paquete `peft`.
- Rendimiento desigual por táctica: `NON_UNIFORM_SCALE` y `ASPECT_RATIO_DISTORTION` obtienen F1 de 0,0 % en la evaluación v2, y `TRUNCATED_Y_AXIS` muestra una precisión de solo 9,5 % pese a un recall del 100 %.
- Tasa elevada de falsos positivos en gráficos fieles: `faithful_false_positive_pct` alcanza el 83,2 % en v2 y el 56,4 % en v1, lo que limita su uso en producción sin revisión humana.
- La versión por defecto (v2) tiene peor precisión global de engaño (`misleading_acc` 50,6 %) que v1 (68,4 %); conviene evaluar qué subcarpeta usar según el caso.
- El autor advierte de que el modo `raw` de Adaption no adjunta tokens de visión reales, por lo que los adaptadores entrenados con AutoScientist pueden no aprovechar plenamente la entrada visual; el cuaderno de QLoRA multimodal es la alternativa reproducible.
- Idiomas soportados no documentados; el modelo base Qwen3.5-4B determina el soporte multilingüe real.
- Riesgo de alucinación en la justificación textual (`visual_distortion_reason`) y en la estimación de `percent_change`, no validada numéricamente en la model card.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohith083/ChartLie-VLM-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset en Hugging Face: https://huggingface.co/datasets/rohith083/chartlie-vlm-dataset
- Dataset en Kaggle: https://www.kaggle.com/datasets/rohitkumarnaidu/chartlie-vlm-dataset
- Cuaderno de entrenamiento y evaluación multimodal QLoRA en T4 (Kaggle): https://www.kaggle.com/code/rohitkumarnaidu/chartlie-vlm-4b-multimodal-qlora-train-eval
- Repositorio GitHub: https://github.com/rohitkumarnaidu/chartlie-vlm-4b
