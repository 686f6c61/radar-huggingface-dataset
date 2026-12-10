# OneScience-Group/FuXi-DA

## Resumen

FuXi-DA es un modelo de asimilación de datos (data assimilation) basado en aprendizaje profundo, desarrollado por el Shanghai Artificial Intelligence Laboratory, la Universidad de Fudan y otras instituciones colaboradoras. Su función es fusionar campos de fondo meteorológicos (background fields) con observaciones de satélites geoestacionarios para producir análisis atmosféricos globales mejorados, que sirven como inicialización de modelos de predicción numérica del tiempo (NWP) y de modelos de predicción basados en deep learning. A diferencia de un LLM, no genera texto: es un modelo científico que opera sobre tensores atmosféricos.

Técnicamente, FuXi-DA aprende en un espacio de características unificado los errores de fondo, los sesgos de observación y los incrementos de análisis (analysis increments). Emplea una arquitectura de fusión multi-escala con codificadores separados para fondo, observación y condición, y utiliza los errores de predicción de un FuXi congelado como supervisión del proceso de asimilación. El modelo trabaja a resolución global de 0,25 grados y asimila observaciones multi-canal y multi-tiempo del instrumento AGRI a bordo del satélite Fengyun-4B.

El modelo se publica con licencia Apache 2.0 y un repositorio de validación de ingeniería que incluye scripts de entrenamiento, inferencia y evaluación, pero sin pesos oficiales directamente cargables. Su relevancia radica en que demuestra que la asimilación de observaciones satelitales puede abordarse de forma extremo a extremo con deep learning, un paso hacia pipelines de predicción meteorológica completamente neuronales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red multi-rama tipo U-Net con codificadores de fondo, observación y condición y fusión multi-escala |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo científico, no secuencial); entrada de 70 variables globales y 8 tiempos AGRI |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`.pt`); no se distribuyen pesos oficiales |
| Framework | PyTorch |
| Resolución espacial | 0,25 grados global (rejilla 721 x 1440) |
| Variables de fondo | 70 canales |
| Observaciones | 15 canales AGRI, 8 tiempos, tiles de 640 x 640 |
| Hardware recomendado | GPU o DCU (DTK 25.04.2 o superior) |

## Arquitectura y entrenamiento

FuXi-DA emplea una arquitectura de múltiples ramas con codificadores independientes para tres flujos de entrada: el campo de fondo meteorológico (70 variables), las observaciones satelitales (temperaturas de brillo AGRI multi-canal y multi-tiempo) y un codificador de condiciones (condiciones espacio-temporales). Las representaciones se fusionan multi-escala mediante una estructura tipo U-Net que produce un incremento de análisis, el cual se suma al campo de fondo para obtener el análisis final. El modelo aprende simultáneamente los errores de fondo, los sesgos de observación y los incrementos de análisis en un espacio de características unificado.

El entrenamiento se realizó sobre ERA5, campos de fondo generados por FuXi y observaciones AGRI del Fengyun-4B. La supervisión combina una pérdida L1 ponderada por latitud sobre el análisis con supervisión multi-lead proveniente de un proxy de predicción (FuXi congelado), de modo que el modelo aprende a producir análisis que minimizan el error de la predicción posterior. El paper reporta 6.000 iteraciones y diez pasos de predicción como configuración de referencia. El repositorio público incluye únicamente un dataset sintético de validación de ingeniería que preserva las especificaciones de variables, canales y protocolos espacio-temporales, pero no representa las distribuciones reales de ERA5 ni de AGRI.

## Capacidades

- Asimilación de observaciones satelitales geoestacionarias: fusión de campos de fondo de 70 canales con temperaturas de brillo AGRI multi-tiempo y multi-canal.
- Corrección global de campos de fondo a resolución de 0,25 grados mediante incrementos de análisis.
- Fusión multimodal multi-escala entre ramas de fondo, observación y condición.
- Aprendizaje de errores de fondo y sesgos de observación de forma implícita, sin matrices de covarianza explícitas.
- Generación de análisis iniciales para modelos de predicción basados en deep learning (inicialización de FuXi).
- Evaluación de métricas de asimilación: RMSE ponderado por latitud para Z, T, U, V, R y variables de superficie.
- Localización de incrementos de análisis ante perturbaciones de una sola observación.
- Entrenamiento distribuido multi-GPU mediante `torchrun`.
- No soporta tool calling, agentes, generación de texto ni capacidades conversacionales.

## Casos de uso

- Asimilación operativa de satélites geoestacionarios: el modelo fusiona 70 canales de fondo con observaciones AGRI multi-tiempo para producir análisis globales corregidos, sustituyendo o complementando esquemas variacionales clásicos como 3D-Var o 4D-Var.
- Inicialización de modelos de predicción neuronal: los análisis generados alimentan directamente a FuXi u otros modelos de predicción deep learning, reduciendo el error de predicción en los primeros pasos gracias a la supervisión multi-lead.
- Investigación en fusión multimodal: las tres ramas (fondo, observación, condición) permiten estudiar interacciones multi-escala y validar arquitecturas de asimilación neuronal en entornos controlados.
- Validación local por tiles: el repositorio permite ejecutar tiles alineados muestreados bajo protocolos de variable completa y coordenadas globales, útil para depurar pipelines antes de escalar a cobertura global.
- Prototipado en ModelScope/OneCode: validación de datos, entrenamiento, inferencia, métricas de asimilación y visualización en un entorno de un solo clic, adecuado para equipos que exploran AI4Science sin infraestructura propia.
- Entrenamiento distribuido en clústeres GPU/DCU: los scripts con `torchrun` permiten validar flujos de trabajo distribuidos y checkpoints en hardware nacional (DCU con DTK) o GPUs convencionales.
- Docencia y reproducción de experimentos: el dataset sintético permite reproducir el pipeline completo (entrenamiento, inferencia, evaluación, visualización) con requisitos mínimos, incluso en CPU para validación de conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados con datos sintéticos validan únicamente la ingeniería del pipeline y no representan el rendimiento global del paper. El artículo (doi:10.1038/s41612-025-01039-3) contiene las métricas oficiales, pero no se incluyen en la información proporcionada.

## Requisitos de hardware

- GPU o DCU recomendada; CPU solo para validación de conectividad con la configuración de muestra pequeña.
- VRAM estimada: no disponible. El tamaño del modelo no se publica; la entrada de fondo es de 70 x 721 x 1440 y las observaciones de 8 x 15 x 640 x 640, lo que implica un consumo de memoria considerable en resolución completa.
- GPUs recomendadas: no especificadas por el autor. Para el entrenamiento multi-GPU de referencia se usa `torchrun` con 8 procesos por nodo.
- DCU: requiere DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster).
- Cabe en GPU consumer: no confirmado; la configuración por defecto reduce cobertura de tiles, ancho de red, iteraciones y pasos de predicción, lo que sugiere que una GPU consumer podría ejecutar la validación de ingeniería, pero no la resolución global completa.
- Despliegue: scripts propios de PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Observaciones asimiladas | Licencia | Pesos disponibles |
|---|---|---|---|---|---|
| FuXi-DA | Asimilación neuronal | 0,25 grados | AGRI Fengyun-4B, 15 canales, 8 tiempos | Apache 2.0 | No (solo código y datos sintéticos) |
| 4D-Var / 3D-Var clásicos | Asimilación variacional | Variable | Múltiples instrumentos | Depende del sistema (p. ej. GSI, ECMWF) | N/A |
| GraphCast | Predicción neuronal | 0,25 grados | No asimila (usa ERA5) | Apache 2.0 (código) | Parcial |
| FuXi (predicción) | Predicción neuronal | 0,25 grados | No asimila | No disponible | No disponible |

La comparación directa con esquemas variacionales es la más relevante: FuXi-DA sustituye la estimación explícita de covarianzas de error por un aprendizaje extremo a extremo supervisado por el error de predicción. Frente a GraphCast y FuXi, la diferencia es funcional: aquellos predicen, FuXi-DA asimila y genera el estado inicial.

## Limitaciones y advertencias

- No se distribuyen pesos oficiales entrenados; el repositorio solo contiene código y un dataset sintético de validación de ingeniería.
- Los resultados con datos sintéticos no representan el rendimiento real del paper ni las distribuciones de ERA5 o AGRI.
- La cobertura global está incompleta en la configuración por defecto: los outputs indican explícitamente cobertura parcial.
- El modelo está especializado en un único instrumento (AGRI de Fengyun-4B) y en observaciones geoestacionarias; la generalización a otros satélites o instrumentos no está documentada.
- Idioma y documentación únicamente en inglés.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de incrementos de análisis no físicos fuera del dominio de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial del código, pero la ausencia de pesos limita su aplicabilidad directa en producción.
- Requiere conocimientos de meteorología y de formatos de datos científicos (rejillas globales, tensores multi-canal) para su uso correcto.
- La supervisión depende de un proxy de predicción congelado (FuXi); cambios en ese proxy pueden alterar el comportamiento del análisis.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/FuXi-DA
- Paper (DOI): https://doi.org/10.1038/s41612-025-01039-3
- Repositorio GitHub OneScience: https://github.com/onescience-ai/OneScience
- Repositorio Gitee OneScience: https://gitee.com/onescience-ai/onescience
- Repositorio de skills GitHub: https://github.com/onescience-ai/oneskills
- Repositorio de skills Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
