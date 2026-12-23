# soumickmj/MIRTO-SCRD4AD

## Resumen

MIRTO-SCRD4AD es un modelo de segmentación de anomalías en imágenes de resonancia magnética (RM) cerebral, desarrollado por el usuario soumickmj como parte del proyecto MIRTO. Implementa el método SCRD4AD (Scale-Aware Contrastive Reverse Distillation for Unsupervised Medical Anomaly Detection, presentado en ICLR 2025), un enfoque de destilación inversa contrastiva entrenado de forma no supervisada para detectar regiones anómalas en cortes de RM cerebral T2.

El modelo aprende a reconstruir las características de cortes cerebrales sanos mediante un decodificador; el mapa de anomalía resultante indica las zonas donde la reconstrucción falla. Los pesos incluidos (161.221.035 parámetros, 645 MB en safetensors) fueron entrenados por soumickmj sobre el conjunto de datos IXI (RM T2, 3 T, Hammersmith), y procesan únicamente el 60 % central de los cortes.

Es relevante como pieza de una cadena de procesamiento de imagen médica reproducible y determinista (la misma exploración produce siempre el mismo mapa), pero debe tratarse estrictamente como herramienta de investigación: no es un dispositivo médico y no sirve para diagnóstico ni decisiones clínicas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de destilación inversa contrastiva (SCRD4AD) con decodificador de reconstrucción de características; detalles internos de capas no disponibles |
| Parámetros totales | 161.221.035 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-SA 4.0 (pesos); código del método con licencia de uso académico de investigación según sus autores |
| Formato de pesos | safetensors (`model.safetensors`, 645 MB) |

## Arquitectura y entrenamiento

El modelo sigue el método SCRD4AD, una aproximación de detección de anomalías no supervisada basada en destilación inversa: un decodificador aprende a reconstruir las características de cortes cerebrales sanos extraídas por un codificador congelado, y el mapa de anomalía se obtiene a partir del error de reconstrucción. La variante "scale-aware contrastive" añade supervisión contrastiva a múltiples escalas para mejorar la discriminación entre tejido sano y anómalo. No se dispone de información detallada sobre el número de capas, dimensiones internas ni hiperparámetros de entrenamiento.

El entrenamiento se realizó sobre el conjunto IXI (imágenes de RM cerebral T2 adquiridas en un escáner de 3 T en Hammersmith), usando únicamente el 60 % central de los cortes. La inferencia es determinista: la misma exploración produce siempre el mismo mapa de anomalía. La entrada esperada son imágenes T2 ponderadas, con el cráneo eliminado (skull-stripped) y en el espacio SRI24; el proyecto MIRTO se encarga de preparar las exploraciones en bruto.

## Capacidades

- Segmentación de anomalías en cortes de RM cerebral T2 (mapa de anomalía por píxel).
- Funcionamiento no supervisado: no requiere etiquetas de anomalía durante el entrenamiento.
- Inferencia reproducible y determinista sobre la misma entrada.
- Procesamiento del 60 % central de los cortes (las regiones periféricas quedan fuera del análisis).
- Integración con la cadena de herramientas MIRTO mediante los comandos `mirto weights fetch`, `mirto upstream fetch` e `mirto infer`.
- No dispone de capacidades de texto, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en detección de anomalías cerebrales: el modelo permite generar mapas de anomalía sobre cohortes de RM T2 en espacio SRI24 para estudiar la sensibilidad del método SCRD4AD en distintos conjuntos de datos.
- Reproducción de resultados académicos: con los comandos de MIRTO y los pesos publicados se puede reproducir el pipeline de inferencia del artículo y comparar con otras variantes del proyecto.
- Evaluación comparativa de métodos de anomaly detection: sirve como línea base reproducible frente a otros métodos incluidos en MIRTO (por ejemplo, variantes de reverse distillation) sobre las mismas exploraciones.
- Desarrollo de pipelines de preprocesado médico: permite validar la cadena completa (skull-stripping, registro a SRI24, normalización) comprobando que la salida del modelo es estable y determinista.
- Docencia y formación en imagen médica computacional: ejemplo práctico de destilación inversa y aprendizaje contrastivo aplicado a segmentación de anomalías.
- Integración en contenedores de investigación: el contenedor publicado en MIRTO-containers permite desplegar el modelo en entornos aislados y reproducibles para experimentos batch sobre volúmenes NIfTI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint ocupa 645 MB en safetensors, por lo que la inferencia en precisión nativa (FP32) requiere del orden de 1-2 GB de VRAM, más el coste de las activaciones intermedias.
- GPU recomendadas: no disponible; al tratarse de un modelo de 161 M de parámetros, cualquier GPU con al menos 4 GB de VRAM debería ser suficiente en la práctica.
- Compatibilidad con GPU de consumo: previsiblemente sí (RTX 3060, RTX 4090, etc.), aunque no hay datos oficiales confirmados.
- Opciones de despliegue: cadena de herramientas MIRTO (`mirto infer`) o el contenedor de MIRTO-containers; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIRTO-SCRD4AD | 161.221.035 | no aplica (imagen) | Segmentación de anomalías en RM cerebral T2 | CC BY-SA 4.0 (pesos) | Hugging Face (soumickmj/MIRTO-SCRD4AD) |
| Otros métodos de MIRTO | no disponible | no aplica | Detección de anomalías en RM cerebral | no disponible | Repositorio github.com/soumickmj/MIRTO |
| SCRD4AD original (autores) | no disponible | no aplica | Detección de anomalías médicas no supervisada | uso académico de investigación | github.com/MedAITech/SCRD4AD |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico y no debe emplearse para diagnóstico ni para tomar decisiones de tratamiento.
- Un mapa de anomalía limpio no implica un cerebro sano; la ausencia de detecciones no descarta patología.
- Solo analiza el 60 % central de los cortes; las regiones periféricas no se evalúan.
- Requiere entrada muy específica: RM T2 ponderada, sin cráneo y en espacio SRI24; entradas fuera de esa distribución pueden producir resultados no válidos.
- Entrenado únicamente con el conjunto IXI (sujetos sanos, 3 T, Hammersmith); el rendimiento en otros escáneres, intensidades de campo o poblaciones no está caracterizado.
- Sesgos poblacionales y de adquisición desconocidos; no hay información sobre demografía del conjunto de entrenamiento.
- Restricción de licencia: los pesos son CC BY-SA 4.0 (obliga a compartir derivados con la misma licencia), mientras que el código original del método tiene licencia de uso académico de investigación según sus autores; el uso comercial debe evaluarse con cuidado.
- Riesgo de falsos positivos y falsos negativos inherente a la detección no supervisada de anomalías; no se han publicado métricas de rendimiento en la información disponible.
- El modelo se publicó con 0 descargas y 0 likes, por lo que no existe validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/soumickmj/MIRTO-SCRD4AD
- Contenedor MIRTO: https://huggingface.co/soumickmj/MIRTO-containers
- Repositorio MIRTO: https://github.com/soumickmj/MIRTO
- Código original de SCRD4AD: https://github.com/MedAITech/SCRD4AD
- Paper MIRTO: https://arxiv.org/abs/2610.02136
- Paper SCRD4AD (ICLR 2025): https://arxiv.org/abs/2503.13828
