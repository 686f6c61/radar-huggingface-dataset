# soumickmj/MIRTO-AnomalyDINO

## Resumen

MIRTO-AnomalyDINO es el conjunto de pesos del método AnomalyDINO entrenado por el autor (soumickmj) para integrarlo en MIRTO, un marco de detección y segmentación de anomalías en resonancias magnéticas cerebrales. No se trata de un modelo generativo ni de un clasificador supervisado al uso: compara cada parche (patch) de la imagen con un banco de memoria de parches procedentes de cerebros sanos, usando el espacio de características de DINOv2 como representación.

El resultado por cada exploración es triple: un mapa de anomalías, una segmentación y una decisión booleana (verdadero/falso) tanto por corte (slice) como por volumen completo. El modelo procesa todas las slices de la imagen, trabaja sobre MRI cerebral potenciada en T2 ya sin cráneo (skull-stripped) y en el espacio SRI24, y es determinista: la misma exploración produce siempre el mismo mapa, algo relevante para trazabilidad clínica e investigación reproducible.

Su relevancia actual radica en la combinación de aprendizaje few-shot sin entrenamiento de parámetros propios y un backbone fundacional (DINOv2 ViT-S/14), lo que permite despliegues ligeros con pocos ejemplos sanos de referencia. El repositorio ocupa 0,2 GB y el fichero de pesos `model.safetensors` pesa 227 MB con 56.758.272 parámetros, un tamaño asequible para inferencia en una única GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Método basado en parches sobre backbone DINOv2 (ViT); sin entrenamiento de parámetros propios, usa banco de memoria de parches sanos |
| Parametros totales | 56.758.272 (según metadatos del Hub, correspondientes al fichero `model.safetensors`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modalidad de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | No disponible (entrada es imagen médica, no texto) |
| Licencia | CC-BY-SA-4.0 para el banco de memoria; código Apache-2.0; DINOv2 Apache-2.0 (según la model card) |
| Formato de pesos | safetensors (`model.safetensors`, 227 MB) |

## Arquitectura y entrenamiento

La arquitectura sigue el método AnomalyDINO (Damm et al., WACV 2025, arXiv:2405.14529): extrae representaciones de parches de la imagen con un backbone DINOv2 (`dinov2_vits14`) y compara cada parche de la imagen de entrada con un banco de memoria construido a partir de parches de cerebros sanos. De esa comparación se derivan el mapa de anomalías y la segmentación. No hay un entrenamiento supervisado de parámetros: la model card indica explícitamente que "no se entrena nada" y que el banco de memoria proviene de 50 exploraciones del dataset IXI en T2, a 1.5 T y 3 T.

Profundizando en los detalles técnicos disponibles: la entrada debe ser MRI cerebral potenciada en T2, skull-stripped y en espacio SRI24 (MIRTO prepara los escaneos brutos); el método examina todas las slices; y la inferencia es determinista y repetible. Los ficheros asociados indican un tamaño de repo de 0,2 GB y los pesos suman 227 MB. No se proporcionan datos sobre número de tokens de entrenamiento ni composición del dataset de entrenamiento, ya que el método es few-shot sin entrenamiento de parámetros.

## Capacidades

- Detección de anomalías en MRI cerebral T2: produce un mapa de anomalías por exploración.
- Segmentación de anomalías: genera una máscara de segmentación a partir del mapa.
- Decisión por slice y por volumen: devuelve verdadero/falso tanto por corte como por exploración completa.
- Procesamiento de todas las slices de la imagen, no solo de un corte puntual.
- Inferencia determinista: la misma exploración produce siempre el mismo mapa.
- Reproducibilidad with memoria de bancos sanos: el banco de memoria proviene de 50 scans sanos de IXI (T2, 1.5 T y 3 T).
- Capacidades multilingües: no aplica (modalidad de imagen médica).
- Tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Capacidades de thinking mode, visión genérica o audio: no aplica; es un modelo de segmentación de imagen médica.

## Casos de uso

- Detección temprana de anomalías cerebrales en investigación: el modelo compara cada parche con un banco de parches sanos y genera un mapa de anomalías y una segmentación, útil para revisiones pioneras de cohorts de MRI T2.
- Triaje de estudios de imagen en pipelines de investigación: la salida booleana por slice y por volumen permite priorizar o descartar exploraciones sin revisión manual completa, al ser determinista y reproducible.
- Control de calidad y reproducibilidad en laboratorios: al no entrenar parámetros y ser determinista, permite repetir inferencias y auditar resultados en estudios longitudinales.
- Screening piloto con pocos datos: al ser un enfoque few-shot soportado por banco de memoria de solo 50 scans sanos, es adecuado para entornos con pocos ejemplos etiquetados.
- Integración en MIRTO: el modelo se integra mediante los comandos `mirto weights fetch --method anomalydino` e `mirto infer --method anomalydino`, y puede desplegarse con el contenedor de MIRTO que incluye todo lo necesario.
- Segmentación asistida en investigación clínica: la máscara de segmentación resultante puede servir como marca inicial para revisión manual o para análisis cuantitativos posteriores.
- Estudio de cohortes en T2: el procesamiento de todas las slices y de volúmenes completos facilita la generación de mapas de anomalías por paciente en estudios a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona resultados agregados en el repositorio de MIRTO (`docs/results.md`) y remite a los papers arXiv:2610.02136 y arXiv:2405.14529, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos pesa 227 MB (56,7 M de parámetros), por lo que la inferencia cabe ampliamente en GPUs consumer; la memoria efectiva en tiempo de ejecución depende del volumen de la MRI, la resolución y el tamaño del banco de memoria, no disponible.
- GPU recomendadas: no hay recomendaciones explícitas; por tamaño de pesos, cabe en GPUs consumer como RTX 3090/4090, y también en A100 o H100 para procesamiento por lotes.
- ¿Cabe en consumer GPU? Sí, según el tamaño de pesos; la viabilidad exacta por VRAM en tiempo de ejecución no está documentada.
- Opciones de despliegue: MIRTO (CLI) mediante `mirto weights fetch` y `mirto infer`, o el contenedor de MIRTO (`soumickmj/MIRTO-containers`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo de segmentación).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas ni de modelos comparables en la información proporcionada. El método original AnomalyDINO (Damm et al., WACV 2025) y su implementación del autor son la referencia directa, pero no hay tablas comparativas de rendimiento en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIRTO-AnomalyDINO | 56,7 M (pesos) | No aplica (imagen) | No disponible | CC-BY-SA-4.0 (banco) / Apache-2.0 (código) | Hugging Face |
| AnomalyDINO (autor original) | No disponible | No aplica | No disponible | No disponible | GitHub (dammsi/AnomalyDINO) |
| Otros métodos de anomalía en MRI | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso solo para investigación: la model card indica explícitamente "Research use only"; no debe usarse para diagnóstico clínico sin validación regulatoria.
- Requisitos de entrada estrictos: necesita MRI cerebral potenciada en T2, skull-stripped y en espacio SRI24; MIRTO prepara los escaneos brutos, pero cualquier entrada fuera de ese formato invalida los resultados.
- Dependencia del banco de memoria: el banco proviene de 50 scans sanos de IXI (T2, 1.5 T y 3 T); su representatividad limitada puede sesgar la detección en poblaciones, equipos o intensidades distintas.
- Riesgo de falsos positivos/negativos: como cualquier método de detección no supervisada de anomalías, puede confundir variantes normales con anomalías; no hay métricas publicadas en la información disponible para cuantificarlo.
- Licencia: el banco de memoria está bajo CC-BY-SA-4.0 (obliga a compartir adaptaciones bajo la misma licencia) y el código bajo Apache-2.0; verificar las obligaciones de atribución antes de uso comercial o derivado.
- Determinismo: es una ventaja, pero implica que no adapta dinámicamente la salida a distribuciones nuevas sin cambios en el banco de memoria.
- Idiomas: no aplica, pero no hay soporte multilingüe ni de texto.
- No se publican cuantizaciones ni versiones optimizadas; no hay datos de latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumickmj/MIRTO-AnomalyDINO
- Backbone requerido (dinov2_vits14): https://huggingface.co/soumickmj/MIRTO-backbones
- Contenedor MIRTO: https://huggingface.co/soumickmj/MIRTO-containers
- Código y documentación de MIRTO: https://github.com/soumickmj/MIRTO
- Resultados de MIRTO: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md
- Código del método original: https://github.com/dammsi/AnomalyDINO
- Paper AnomalyDINO (WACV 2025): https://arxiv.org/abs/2405.14529
- Paper MIRTO: https://arxiv.org/abs/2610.02136
