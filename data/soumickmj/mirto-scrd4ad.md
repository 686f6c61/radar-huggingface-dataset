# soumickmj/MIRTO-SCRD4AD

## Resumen

MIRTO-SCRD4AD es un modelo de segmentación de anomalías en imágenes de resonancia magnética cerebral (MRI) publicado por soumickmj como parte del proyecto MIRTO. Implementa el método SCRD4AD (Scale-Aware Contrastive Reverse Distillation for Unsupervised Medical Anomaly Detection), un enfoque de destilación inversa que entrena un decodificador para reconstruir características de cortes sanos; el mapa de anomalía refleja dónde falla esa reconstrucción. Los pesos han sido entrenados por el autor del repositorio MIRTO, no por los autores originales del método.

El modelo procesa MRI cerebral ponderada en T2, con el cráneo eliminado (skull-stripped) y en espacio SRI24, y fue entrenado con el conjunto IXI (T2, 3 T, Hammersmith). Para cada exploración devuelve un mapa de anomalía, una segmentación y una clasificación verdadero/falso por corte y por volumen. Es relevante para investigación en detección no supervisada de anomalías cerebrales, y su uso está restringido a investigación.

El repositorio ocupa 0,6 GB, con un fichero `model.safetensors` de 645 MB y 161.221.035 parámetros según los metadatos del Hub. La licencia de los pesos es CC BY-SA 4.0; el código original de los autores se distribuye bajo "academic research use".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Destilación inversa con decodificador (SCRD4AD, Scale-Aware Contrastive Reverse Distillation); detalles de capas no disponibles |
| Parametros totales | 161.221.035 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; procesa cortes de MRI) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modalidad de imagen, no texto) |
| Licencia | CC BY-SA 4.0 (pesos); código de los autores: "academic research use" |
| Formato de pesos | safetensors (`model.safetensors`, 645 MB) |

## Arquitectura y entrenamiento

El método SCRD4AD se basa en destilación inversa: un decodificador aprende a reconstruir las características de cortes sanos y el mapa de anomalía muestra las regiones donde la reconstrucción falla. El nombre del método indica que incorpora contraste a escala (scale-aware) para mejorar la detección. Los pesos aquí publicados corresponden al entrenamiento realizado por el autor dentro de MIRTO, no al de los autores originales del método.

Según la model card, el entrenamiento se realizó sobre IXI, secuencia T2, a 3 T (Hammersmith). El modelo analiza el 60 % central de los cortes. La inferencia es determinista: la misma exploración produce siempre el mismo mapa. No se especifican en la información disponible el número de tokens (no aplica), la composición detallada del dataset ni el uso de RLHF/DPO. Las salidas por exploración son un mapa de anomalía, una segmentación y una decisión verdadero/falso por corte y por volumen.

## Capacidades

- Segmentación de anomalías en MRI cerebral ponderada en T2 (skull-stripped, espacio SRI24).
- Generación de mapas de anomalía a partir de la reconstrucción de características.
- Segmentación binaria de regiones anómalas.
- Clasificación verdadero/falso por corte individual y agregada por volumen.
- Inferencia determinista y reproducible para la misma entrada.
- Procesamiento restringido al 60 % central de los cortes.
- No soporta texto, tool calling, agentes ni capacidades multilingües (modalidad de imagen).

## Casos de uso

- Investigación en detección no supervisada de anomalías cerebrales: el modelo produce mapas de anomalía sin necesidad de etiquetas de lesión, adecuado para estudios exploratorios sobre datasets de MRI T2.
- Análisis de cohortes de investigación con IXI u otros datasets T2 3 T: permite generar automáticamente puntuaciones por corte y por volumen para cribar exploraciones candidatas a revisión.
- Preprocesado en pipelines de neuroimagen: integrado en MIRTO, prepara las exploraciones a espacio SRI24 y skull-stripping antes de la inferencia, y devuelve segmentaciones listas para análisis estadístico.
- Evaluación de métodos de detección de anomalías: al ser una implementación reproducible (misma entrada produce misma salida), sirve como referencia dentro del proyecto MIRTO para comparar con otras técnicas.
- Reproducción de resultados publicados: el repositorio MIRTO incluye resultados y contenedores que permiten repetir el flujo completo documentado.
- Prototipado docente o de investigación en destilación inversa: los pesos permiten experimentar con arquitecturas de reconstrucción de características sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a la documentación de resultados del repositorio MIRTO (`docs/results.md`), pero los valores numéricos no están incluidos en los datos proporcionados.

## Requisitos de hardware

- Tamaño de pesos: 645 MB en `model.safetensors` (161,2 M de parámetros), lo que ocupa aproximadamente 0,7 GB en memoria en precisión de almacenamiento.
- Inferencia en GPU consumer: con un tamaño de pesos inferior a 1 GB, el modelo cabe con holgura en GPUs de consumo como RTX 3060, RTX 4090 o similares; la VRAM de pico dependerá del volumen de MRI cargado, no solo de los pesos (no se documenta la memoria exacta).
- GPU para entrenamiento o uso con lotes grandes: no se especifican requisitos; no disponible.
- Opciones de despliegue: el flujo principal es el CLI de MIRTO (`mirto weights fetch --method scrd4ad`, `mirto upstream fetch --method scrd4ad`, `mirto infer`) o el contenedor `soumickmj/MIRTO-containers`, que incluye todo lo necesario. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI (son servidores de modelos de lenguaje).
- Latencia y throughput: no documentados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIRTO-SCRD4AD | 161.221.035 | No aplica (imagen) | No disponible | CC BY-SA 4.0 (pesos) | Hugging Face (soumickmj/MIRTO-SCRD4AD) |
| Otras implementaciones SCRD4AD | No disponible | No aplica (imagen) | No disponible | Código: academic research use | GitHub (MedAITech/SCRD4AD) |
| Otros métodos de MIRTO | No disponible | No aplica (imagen) | No disponible | No disponible | Repositorio MIRTO |

No se dispone de datos numéricos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación según la model card ("Research use only"); el código original de los autores está restringido a uso académico, lo que limita el uso comercial directo.
- La licencia CC BY-SA 4.0 de los pesos obliga a compartir derivados bajo la misma licencia y a reconocer la autoría.
- Entrada restringida: solo MRI cerebral T2, skull-stripped y en espacio SRI24; las exploraciones deben prepararse con MIRTO.
- Analiza únicamente el 60 % central de los cortes, por lo que las anomalías periféricas pueden quedar fuera de evaluación.
- Entrenado con IXI (T2, 3 T, Hammersmith); el comportamiento con otras secuencias, intensidades o scanners no está documentado y podría degradarse.
- No es un modelo de lenguaje y no admite texto, diálogo ni tool calling.
- Al ser un método no supervisado de anomalías, existe riesgo de falsos positivos y falsos negativos; su salida no debe interpretarse como diagnóstico clínico.
- No se documentan sesgos específicos de población ni métricas de calibración en la información disponible.
- Las descargas y "likes" son 0 en el momento de la consulta; el ecosistema y la validación externa son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumickmj/MIRTO-SCRD4AD
- Repositorio MIRTO: https://github.com/soumickmj/MIRTO
- Resultados MIRTO: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md
- Contenedor MIRTO: https://huggingface.co/soumickmj/MIRTO-containers
- Paper del método (ICLR 2025): https://arxiv.org/abs/2503.13828
- Paper MIRTO / referencia asociada: https://arxiv.org/abs/2610.02136
- Código de los autores del método: https://github.com/MedAITech/SCRD4AD
