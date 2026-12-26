# soumickmj/MIRTO-StRegA

## Resumen

MIRTO-StRegA es el conjunto de pesos del método StRegA (autoencoder variacional con codificación de contexto) entrenado por el autor del repositorio, soumickmj, para integrarse en el framework MIRTO de detección de anomalías en resonancia magnética cerebral. El modelo no realiza segmentación supervisada sobre lesiones etiquetadas: reconstruye el mapa de tejidos (generado con FSL FAST) de cada corte como si el cerebro fuese sano, y la diferencia entre la reconstrucción y el mapa original actúa como mapa de anomalía. A partir de ese mapa produce una segmentación de la anomalía y una decisión booleana por corte y por volumen.

Los pesos ocupan 812.295.576 parámetros (fichero `model.safetensors` de 3,2 GB) y se distribuyen bajo una licencia de tipo `other` con nombre `see-page` y restricciones de uso exclusivamente investigador, ya que el entrenamiento emplea datos de MOOD e IXI y el pipeline depende de FSL, cuya licencia es no comercial. Es relevante ahora porque permite reproducir el método StRegA sin reentrenar, dentro de un flujo reproducible (ruido con semilla fija) y con resultados documentados por el autor en la documentación de MIRTO.

La entrada esperada es RM cerebral ponderada en T2, sin cráneo (*skull-stripped*) y en el espacio SRI24; MIRTO se encarga de preparar los escaneos crudos. El modelo no procesa texto ni idiomas: su dominio es exclusivamente imagen médica 3D/sección a sección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional con codificación de contexto (según el artículo StRegA) |
| Parametros totales | 812.295.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; procesa cortes de MRI) |
| Tipos de cuantizacion | no disponible (pesos en safetensors FP32/FP compatibles con casting a mitad de precisión) |
| Idiomas soportados | no disponible (modelo de visión médica, no lingüístico) |
| Licencia | other (`see-page`); pesos solo para uso investigador; requiere FSL (no comercial) |
| Formato de pesos | safetensors (`model.safetensors`, 3249 MB, SHA-256 `a37c89cbd8944e496fb3ee196b84af365923b412a61d00660fcc7ce7d7f6f888`) |

## Arquitectura y entrenamiento

El modelo sigue el diseño descrito en el artículo *StRegA: Unsupervised anomaly detection in brain MRIs using a compact context-encoding variational autoencoder* (Chatterjee et al., Computers in Biology and Medicine, 2022; arXiv:2201.13271): un autoencoder variacional compacto con codificación de contexto que aprende la distribución de tejido cerebral sano a nivel de corte. En inferencia, el autoencoder reconstruye el mapa de tejidos FSL FAST de cada corte como si fuese sano, y la anomalía se obtiene por diferencia entre reconstrucción y mapa de tejidos original; esa diferencia se umbraliza para generar el mapa de anomalía y la segmentación, y se agrega para producir la clasificación por corte y por volumen.

El entrenamiento lo ha realizado el autor del repositorio (no los autores del método original) sobre mapas de tejido derivados de MOOD T1 y de IXI T1/T2, con datos de 1,5 T (Guys) y 3 T (Hammersmith). Desde el punto de vista técnico, la inferencia es determinista en la medida en que el muestreo de ruido utilice semilla fija: el mismo escaneo produce el mismo mapa en el mismo tipo de dispositivo, aunque los resultados entre CPU y GPU pueden diferir ligeramente por diferencias numéricas. La información disponible indica logros de optimización tipo RLHF/DPO: no aplica a este tipo de modelo.

## Capacidades

- Detección no supervisada de anomalías en RM cerebral ponderada en T2 (cerebro sin cráneo, espacio SRI24).
- Reconstrucción de mapas de tejido (salida del pipeline FSL FAST) y generación de mapa de anomalía por diferencia.
- Segmentación de la anomalía a partir del mapa de anomalía.
- Clasificación booleana por corte (sí/no anomalía) y por volumen.
- Procesamiento de todos los cortes de la imagen (no aplica ventana parcial tipo “looks at all slices” con límite).
- Reproducibilidad mediante semilla de ruido fija (consistente en el mismo tipo de dispositivo).
- No soporta tool calling, function calling, agentes ni capacidades multilingües.
- No hay modo de razonamiento explícito ni capacidades de audio/visión general.

## Casos de uso

- Investigación en detección temprana de anomalías en RM de cerebro: usar StRegA como línea base no supervisada sobre cohortes T2 ponderadas, aprovechando la clasificación por corte y por volumen para priorizar revisiones.
- Validación reproducible de pipelines: dado que el ruido se siembra y el mismo escaneo produce el mismo mapa en el mismo dispositivo, es adecuado para comparar configuraciones de preprocesado en estudios controlados.
- Evaluación en cohortes MOOD/IXI: el modelo está entrenado con mapas de tejido derivados de esos datasets, por lo que es directamente aplicable en análisis internos para replicar resultados publicados por el autor.
- Generación de mapas de anomalía para revisión radiológica asistida en entorno de investigación: el mapa de anomalía y la segmentación se pueden superponer a la imagen original para que un investigador revise localizaciones candidatas.
- Integración en contenedores MIRTO: usar `soumickmj/MIRTO-containers` para ejecutar el pipeline completo (`mirto infer --method strega`) sin instalar dependencias manualmente, útil en entornos con GPU compartidas.
- Triaje de volúmenes en estudios retrospectivos: la salida binaria por volumen permite separar volúmenes “sospechosos” de “sin anomalía” para reducir el número de casos que requieren revisión detallada.
- Benchmark de heterogeneidad de campo: los datos de entrenamiento cubren 1,5 T (Guys) y 3 T (Hammersmith), lo que permite estudiar sensibilidad del método entre intensidades de campo en estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a la documentación de resultados en `github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md`, que no forma parte de la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en detalle; con 812 M de parámetros y pesos safetensors de 3249 MB, la carga completa en FP32 exige al menos ~3,3 GB de VRAM para pesos; en precisión reducida, el uso de memoria puede ser menor.
- GPU recomendadas: no disponible explícitamente; el pipeline MIRTO se ofrece en contenedor GPU y está diseñado para ejecutarse tanto en CPU como en GPU.
- Cabida en GPU de consumo: no confirmado. Con ~3,3 GB de pesos en FP32, el modelo cabe conceptualmente en tarjetas de 8 GB o superiores, pero no hay confirmación oficial en la información disponible.
- Opciones de despliegue: CLI `mirto` (`mirto infer --method strega`) y contenedor oficial `soumickmj/MIRTO-containers`; no se documenta vLLM, llama.cpp, Ollama ni TGI (no aplicables a este pipeline de imagen médica).
- Latencia y throughput: no disponibles; además, el propio autor advierte que CPU y GPU pueden producir mapas ligeramente distintos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados cuantitativos de otros métodos de detección de anomalías en RM cerebral para comparar de forma rigurosa.

## Limitaciones y advertencias

- Uso exclusivamente investigador: los pesos se entrenaron con MOOD e IXI y la licencia `other (see-page)` restringe el uso; no hay autorización comercial declarada.
- Dependencia de FSL (licencia no comercial): el pipeline requiere herramientas de FSL, lo que añade restricciones legales para despliegues productivos.
- Requisito de preprocesado estricto: solo acepta RM T2 cerebro sin cráneo y en el espacio SRI24; entradas fuera de esa distribución (otras secuencias, con cráneo, otros espacios) pueden producir resultados no válidos.
- Riesgo de falsos positivos por dominio: al ser un método no supervisado basado en reconstrucción, estructuras atípicas pero sanas o artefactos pueden generar mapas de anomalía elevados.
- Determinismo limitado: los resultados pueden diferir ligeramente entre CPU y GPU; la reproducibilidad estricta requiere fijar el dispositivo y la semilla.
- No es un dispositivo médico ni un producto diagnóstico: la salida booleana por corte/volumen no debe usarse como decisión clínica.
- Idiomas: no aplica; el modelo no procesa texto.
- El modelo se distribuye como pesos del método StRegA entrenados por el autor del repositorio, con código original en otro repositorio (`soumickmj/StRegA`); los autores del método original no participan necesariamente en estos pesos.

## Enlaces

- Hugging Face: https://huggingface.co/soumickmj/MIRTO-StRegA
- Repositorio MIRTO (código y documentación): https://github.com/soumickmj/MIRTO
- Documentación de resultados: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md
- Código original de StRegA: https://github.com/soumickmj/StRegA
- Contenedor MIRTO: https://huggingface.co/soumickmj/MIRTO-containers
- Artículo MIRTO: https://arxiv.org/abs/2610.02136
- Artículo StRegA: https://arxiv.org/abs/2201.13271
