# soumickmj/MIRTO-Dinomaly2

## Resumen

MIRTO-Dinomaly2 es un modelo de segmentación de anomalías cerebrales en imágenes de resonancia magnética (MRI) ponderada en T2, desarrollado por soumickmj dentro del proyecto MIRTO. Implementa el método Dinomaly2, un enfoque de detección de anomalías no supervisada basado en un pequeño decodificador que aprende a reproducir las características de DINOv2 de cortes cerebrales sanos; el mapa de anomalías muestra dónde falla esa reconstrucción.

El modelo está orientado a investigación y no constituye un dispositivo médico. Se entrenó sobre datos de MOOD T1 e IXI T1/T2 a 3 T (Hammersmith) y opera sobre cortes cerebrales con cráneo eliminado en espacio SRI24, que MIRTO prepara a partir de escaneos brutos. Con 37.337.344 parámetros y un repositorio de 0,1 GB (pesos en safetensors de 149 MB), es un modelo ligero pensado para integrarse en pipelines de análisis de neuroimagen.

Su relevancia radica en que ofrece una implementación reproducible (misma entrada, mismo mapa) de un método de detección de anomalías de última generación, empaquetada con el ecosistema MIRTO para su uso directo mediante línea de comandos o contenedor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador sobre características de DINOv2 (método Dinomaly2) |
| Parámetros totales | 37.337.344 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrada de imagen MRI, sin texto) |
| Licencia | Código: Apache-2.0; pesos: research use only (see-page) |
| Formato de pesos | safetensors (`model.safetensors`, 149 MB) |

## Arquitectura y entrenamiento

El modelo sigue el método Dinomaly2, descrito en el artículo arXiv:2510.17611 ("One Dinomaly2 Detect Them All: A Unified Framework for Full-Spectrum Unsupervised Anomaly Detection"). La idea central es entrenar un pequeño decodificador que reconstruye las características extraídas por DINOv2 de cortes cerebrales sanos; en inferencia, el mapa de anomalías refleja las regiones donde el decodificador no consigue reproducir esas características, lo que señala posibles anomalías. El modelo procesa todos los cortes de la exploración y es determinista: la misma imagen produce siempre el mismo mapa.

El entrenamiento se realizó sobre datos de MOOD T1 e IXI T1 y T2 a 3 T (Hammersmith), únicamente con imágenes sanas (detección no supervisada de anomalías). Los pesos incluidos en este repositorio fueron entrenados por el autor del repositorio (soumickmj) dentro del proyecto MIRTO, no por los autores originales del método. No se dispone de información sobre el número de tokens, composición detallada del dataset ni técnicas de ajuste adicionales (RLHF/DPO no aplican a este tipo de modelo).

## Capacidades

- Segmentación de anomalías en MRI cerebral ponderada en T2, con cráneo eliminado y en espacio SRI24.
- Detección no supervisada: no requiere ejemplos etiquetados de patología durante el entrenamiento.
- Procesamiento de todos los cortes de la exploración (análisis volumétrico completo).
- Salida determinista y repetible para una misma entrada.
- Integración con el pipeline MIRTO para preparar escaneos brutos y ejecutar la inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión especializado).
- No dispone de modo de razonamiento ni capacidades de audio o texto.

## Casos de uso

- Investigación en detección de anomalías cerebrales: el modelo genera mapas de anomalías sobre MRI T2 para estudiar la sensibilidad del método Dinomaly2 en cohortes de investigación, aprovechando su naturaleza no supervisada.
- Análisis volumétrico automatizado en estudios de neuroimagen: al procesar todos los cortes y ser determinista, permite comparar mapas entre sujetos y sesiones dentro de un pipeline reproducible.
- Evaluación comparativa de métodos: sirve como referencia reproducible (mismos pesos, mismo resultado) para comparar Dinomaly2 frente a otros métodos de detección de anomalías en el marco de MIRTO.
- Control de calidad en pipelines de neuroimagen: los mapas de anomalías pueden señalar regiones atípicas en escaneos de investigación para revisión posterior por especialistas.
- Docencia y formación en métodos de anomaly detection: el modelo y su código asociado permiten ilustrar el funcionamiento de decodificadores sobre características DINOv2 en un caso real de imagen médica.
- Integración en contenedores de investigación: el contenedor de MIRTO (MIRTO-containers) incluye todo lo necesario para ejecutar inferencia en entornos aislados y reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 37,3 millones de parámetros y pesos de 149 MB, el modelo es muy ligero y previsiblemente cabe en GPU de consumo, aunque no se especifican cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por tamaño de pesos (149 MB) es plausible en cualquier GPU con unos pocos GB de VRAM, pero no hay datos oficiales.
- Opciones de despliegue: línea de comandos de MIRTO (`mirto weights fetch`, `mirto upstream fetch`, `mirto infer`) o contenedor de MIRTO (MIRTO-containers). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos comparables de detección de anomalías en MRI cerebral.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico y no debe emplearse para diagnóstico ni para decisiones de tratamiento.
- Un mapa limpio no implica un cerebro sano; la ausencia de anomalías detectadas no descarta patología.
- Entrenado únicamente con imágenes sanas de MOOD T1 e IXI T1/T2 a 3 T (Hammersmith); su comportamiento fuera de esa distribución (otras secuencias, campos magnéticos o poblaciones) no está garantizado.
- Requiere entrada específica: MRI T2 con cráneo eliminado en espacio SRI24; MIRTO se encarga de preparar escaneos brutos, pero entradas fuera de ese formato pueden degradar el resultado.
- Licencia de pesos restringida a uso de investigación (research use only), derivada del entrenamiento con MOOD e IXI; el código es Apache-2.0.
- Riesgo de sesgo por la composición de los datasets de entrenamiento (MOOD, IXI), no documentada en detalle en la información disponible.
- No se han publicado benchmarks que permitan cuantificar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/soumickmj/MIRTO-Dinomaly2
- Paper del método (Dinomaly2): https://arxiv.org/abs/2510.17611
- Paper MIRTO: https://arxiv.org/abs/2610.02136
- Código y documentación de MIRTO: https://github.com/soumickmj/MIRTO
- Código de los autores del método: https://github.com/guojiajeremy/Dinomaly2
- Contenedor de MIRTO: https://huggingface.co/soumickmj/MIRTO-containers
