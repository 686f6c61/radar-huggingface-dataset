# soumickmj/MIRTO-AnomalyDINO

## Resumen

MIRTO-AnomalyDINO es un modelo de segmentación de anomalías en imágenes de resonancia magnética cerebral (MRI) desarrollado por el usuario soumickmj como parte del proyecto MIRTO. Implementa el método AnomalyDINO, que compara cada parche de la imagen de entrada con un banco de memoria de parches procedentes de cerebros sanos en el espacio de características de DINOv2. El resultado es un mapa de anomalías por píxel que señala regiones que se desvían del patrón de normalidad aprendido.

El modelo no entrena pesos nuevos: el banco de memoria se construye a partir de 50 exploraciones T2 de IXI (1,5 T y 3 T) y el backbone es DINOv2 ViT-S/14. El artefacto publicado pesa 227 MB en formato safetensors y contiene 56.758.272 parámetros. Está pensado para uso exclusivamente investigador y no constituye un dispositivo médico.

Su relevancia radica en ofrecer una alternativa de detección de anomalías sin supervisión (few-shot/zero-shot) para neuroimagen, reproducible y determinista, que no requiere anotaciones de lesiones para su entrenamiento y puede integrarse en pipelines de investigación con el framework MIRTO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en DINOv2 ViT-S/14 (transformer de visión) con banco de memoria de parches (AnomalyDINO) |
| Parametros totales | 56.758.272 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; opera sobre parches de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrada de imagen, no texto) |
| Licencia | CC BY-SA 4.0 (banco de memoria); código Apache-2.0; DINOv2 Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 227 MB) |

## Arquitectura y entrenamiento

El método AnomalyDINO extrae características de cada parche de la imagen mediante el backbone DINOv2 (ViT-S/14) y las compara con un banco de memoria de parches de cerebros sanos. La distancia en el espacio de características produce un mapa de anomalías por píxel. No se entrena nada: el banco de memoria se construye a partir de 50 exploraciones T2 de IXI, con campos de 1,5 T y 3 T, y se procesan todas las secciones (slices) de cada volumen.

La entrada esperada es una MRI cerebral ponderada en T2, con el cráneo eliminado (skull-stripped) y en el espacio SRI24; el framework MIRTO se encarga de preparar las exploraciones en bruto. El método es determinista: la misma exploración produce siempre el mismo mapa. El modelo requiere además el backbone `dinov2_vits14` publicado en `soumickmj/MIRTO-backbones`. La innovación principal es el enfoque few-shot basado en parches con DINOv2, presentado en AnomalyDINO (Damm et al., WACV 2025).

## Capacidades

- Segmentación de anomalías en imágenes de MRI cerebral ponderada en T2.
- Detección no supervisada basada en comparación con un banco de memoria de cerebros sanos (no requiere anotaciones de lesiones).
- Procesamiento de todas las secciones de un volumen 3D.
- Salida determinista y reproducible para una misma exploración.
- Integración con el framework MIRTO para preparación de datos (skull-stripping, espacio SRI24) e inferencia.
- No soporta tool calling, agentes ni capacidades multilingües (es un modelo de visión puro).

## Casos de uso

- Investigación en detección de anomalías cerebrales: el modelo genera mapas de anomalías sobre MRI T2 que investigadores pueden analizar para estudiar patrones de desviación respecto a cerebros sanos, sin necesidad de datos etiquetados de lesiones.
- Pipelines de neuroimagen con MIRTO: se integra mediante `mirto infer --method anomalydino` para procesar lotes de exploraciones de forma reproducible en estudios longitudinales.
- Validación de métodos few-shot: al ser una implementación de AnomalyDINO con banco de memoria fijo de 50 exploraciones IXI, sirve como línea base reproducible para comparar otros métodos de detección de anomalías.
- Selección de casos para revisión: los mapas de anomalías pueden priorizar exploraciones que requieren inspección visual por parte de un especialista en un contexto de investigación.
- Análisis de datos públicos de neuroimagen: al operar sobre MRI T2 en espacio SRI24, es adecuado para experimentos con conjuntos como IXI u otros volúmenes preprocesados de forma similar.
- Desarrollo de herramientas de investigación clínica: el contenedor `MIRTO-containers` facilita el despliegue reproducible en entornos de laboratorio con todas las dependencias incluidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto pesa 227 MB en safetensors y el backbone DINOv2 ViT-S/14 es de tamaño reducido, por lo que cabe previsiblemente en GPU de consumo (estimación no confirmada por el autor).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo (ViT-S/14, 56,7 M de parámetros), aunque no hay datos oficiales.
- Opciones de despliegue: framework MIRTO (`mirto weights fetch`, `mirto infer`) y el contenedor `soumickmj/MIRTO-containers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIRTO-AnomalyDINO | 56,7 M | MRI T2 cerebral (parches de imagen) | No disponible | CC BY-SA 4.0 (banco de memoria) | Hugging Face (`soumickmj/MIRTO-AnomalyDINO`) |
| AnomalyDINO original (dammsi) | No disponible | Imágenes generales / parches | No disponible | No disponible | GitHub (`dammsi/AnomalyDINO`) |
| DINOv2 ViT-S/14 | No disponible | Parches de imagen | No disponible | Apache-2.0 | Hugging Face (`soumickmj/MIRTO-backbones`) |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente investigador: no es un dispositivo médico y no debe emplearse para diagnóstico ni para decisiones de tratamiento.
- Un mapa limpio no implica un cerebro sano; la ausencia de anomalías detectadas no descarta patología.
- Licencia CC BY-SA 4.0 para el banco de memoria: implica obligaciones de atribución y compartir igual para obras derivadas; revisar compatibilidad para uso comercial.
- Dependencia de la preparación de la entrada: requiere MRI T2 skull-stripped en espacio SRI24; entradas fuera de esa distribución pueden degradar los resultados.
- El banco de memoria se limita a 50 exploraciones IXI (1,5 T y 3 T), lo que puede introducir sesgos respecto a otras poblaciones o protocolos de adquisición.
- No hay información sobre sesgos demográficos ni sobre validación clínica.
- Riesgo de falsos positivos y falsos negativos inherente a la detección no supervisada de anomalías; no se han publicado métricas de rendimiento en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/soumickmj/MIRTO-AnomalyDINO
- Repositorio MIRTO: https://github.com/soumickmj/MIRTO
- Contenedores MIRTO: https://huggingface.co/soumickmj/MIRTO-containers
- Backbones MIRTO: https://huggingface.co/soumickmj/MIRTO-backbones
- Código original de AnomalyDINO: https://github.com/dammsi/AnomalyDINO
- Paper MIRTO: https://arxiv.org/abs/2610.02136
- Paper AnomalyDINO: https://arxiv.org/abs/2405.14529
