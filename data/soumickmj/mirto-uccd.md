# soumickmj/MIRTO-UCCD

## Resumen

MIRTO-UCCD es el conjunto de pesos del método UCCD (Unsupervised Contrastive Conditional Diffusion) adaptado al pipeline MIRTO para la detección de anomalías en resonancias magnéticas cerebrales. Lo publica soumickmj con 67,7 millones de parámetros en un repositorio de 0,3 GB y licencia CC BY-SA 4.0. El modelo no es un modelo de lenguaje: es un modelo de segmentación de imágenes médicas (pipeline `image-segmentation`) orientado a investigación.

El enfoque consiste en un modelo de difusión condicionado por un codificador entrenado de forma contrastiva que reconstruye una versión "sana" de cada corte axial; el mapa de anomalías se obtiene como la diferencia entre la imagen original y la reconstruida. Para cada estudio devuelve un mapa de anomalías, una segmentación y una etiqueta verdadera o falsa por corte y por volumen.

Su relevancia radica en que permite detectar patologías sin etiquetas supervisadas de anomalía, trabajando sobre MRI cerebral ponderada en T2, con cráneo eliminado y en espacio SRI24. Los pesos fueron entrenados por el autor del repositorio MIRTO, no por los autores del método original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión condicionado por un codificador contrastivo (no es un transformer de lenguaje) |
| Parámetros totales | 67.691.025 (según metadatos del Hub); `model.safetensors` de 271 MB |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; procesa los 100 cortes centrales de cada volumen) |
| Tipos de cuantización | No disponible (no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | CC BY-SA 4.0 (pesos); el código de los autores no declara licencia |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El método se basa en un modelo de difusión condicionado por un codificador entrenado con aprendizaje contrastivo, conforme al artículo arXiv:2406.00772 (Patricio et al.). El modelo genera una reconstrucción "sana" de cada corte cerebral y la anomalía se define como la diferencia respecto al corte original, produciendo un mapa de anomalías que después se umbraliza en una segmentación binaria y en una decisión por corte y por volumen.

El entrenamiento se realizó sobre datos de IXI, con imágenes ponderadas en T2 a 1,5 T (Guys) y 3 T (Hammersmith). La inferencia es determinista en la medida en que la semilla del ruido está fijada, de modo que la misma exploración produce el mismo mapa en el mismo tipo de dispositivo. No se especifican en la información disponible el número de tokens o pasos de difusión, la composición detallada del dataset ni si hubo fases de ajuste adicionales más allá del entrenamiento contrastivo.

## Capacidades

- Segmentación de anomalías en MRI cerebral ponderada en T2, con cráneo eliminado y en espacio SRI24 (el pipeline MIRTO prepara los estudios brutos).
- Generación de un mapa de anomalías continuo por corte.
- Conversión del mapa en una segmentación binaria de anomalía.
- Clasificación binaria (verdadero/falso) por corte y por volumen.
- Procesamiento de los 100 cortes centrales de cada volumen.
- Reproducibilidad de resultados gracias al sembrado del ruido.
- Integración con la CLI de MIRTO (`mirto weights fetch --method uccd`, `mirto infer --method uccd`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión genérica, audio ni capacidades multilingües: no es un modelo de texto.

## Casos de uso

- Detección de anomalías en estudios de investigación: procesar volúmenes T2 de IXI y datasets propios para obtener mapas de anomalía y etiquetas por corte, útil en estudios de imagenología sin etiquetas supervisadas.
- Triaje de exploraciones: generar una señal verdadero/falso por volumen para priorizar la revisión de casos sospechosos antes del análisis manual.
- Segmentación preliminar de lesiones: usar la salida binaria como máscara inicial que un especialista corrige posteriormente.
- Validación de pipelines de neuroimagen: al ser determinista con la semilla fijada, sirve para comparar versiones del pipeline MIRTO y detectar regresiones en el preprocesado (skull-stripping, registro a SRI24).
- Reproducibilidad en benchmarcica de métodos: permite reproducir los resultados publicados del método UCCD frente a otras técnicas de detección de anomalías sin supervisión.
- Evaluación en entornos de contenedor: desplegar el contenedor MIRTO con los pesos ya incluidos para ejecutar inferencia sin acceso a internet en centros de investigación.
- Estudio comparativo entre intensidades de campo: comprobar el comportamiento del modelo entre 1,5 T y 3 T, que fueron las dos condiciones de entrenamiento.
- Docencia y prototipado: construir demos de detección no supervisada de anomalías sobre MRI con un flujo de una sola orden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la página de resultados del repositorio MIRTO (docs/results.md) y a los artículos arXiv:2610.02136 y arXiv:2406.00772, pero las métricas concretas (Dice, AUROC, etc.) no figuran en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El peso del checkpoint es de 271 MB en safetensors, por lo que en FP16/FP32 los tensores ocupan entre ~135 MB y ~271 MB, más el codificador contrastivo y el overhead del pipeline de difusión, que no se especifican.
- GPU recomendadas: no disponible. El modelo procede de entrenamiento en IXI con 1,5 T y 3 T; no se indica hardware de inferencia.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas con varios GB de VRAM, dado el tamaño de los pesos, pero es una estimación no confirmada por la documentación. No hay información sobre modelos concretos (RTX 4090, A100, H100).
- Opciones de despliegue: contenedor MIRTO (Hugging Face `soumickmj/MIRTO-containers`) y CLI `mirto` con subcomandos `weights fetch`, `upstream fetch` e `infer`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIRTO-UCCD | 67,7 M | No disponible (100 cortes) | Difusión condicionada por codificador contrastivo | CC BY-SA 4.0 (pesos) | Hugging Face + contenedor MIRTO |
| UCCD (autores originales) | No disponible | No disponible | Difusión condicionada por codificador contrastivo | Original sin licencia declarada | github.com/CristianoPatricio/unsupervised-contrastive-cond-diff |
| MIRTO (otras técnicas) | No disponible | No disponible | Pipeline de detección de anomalías con varios métodos | No disponible | github.com/soumickmj/MIRTO |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card indica "Research use only". No está indicado para diagnóstico clínico ni decisiones médicas.
- Entrada restringida: solo MRI cerebral ponderada en T2, con cráneo eliminado y en espacio SRI24. Estudios brutos requieren el preprocesado de MIRTO.
- Solo procesa los 100 cortes centrales del volumen; los cortes periféricos quedan fuera de la evaluación.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución pero obliga a compartir derivados bajo la misma licencia, lo cual puede ser restrictivo en productos propietarios.
- El código original de los autores no declara licencia, lo que genera incertidumbre legal si se redistribuye el código junto con los pesos.
- Riesgo de falsos negativos y positivos en anomalías no representadas en IXI: el entrenamiento se hizo solo sobre IXI (imágenes sanas o de sujetos de estudio), por lo que el modelo puede no generalizar a patologías o poblaciones distintas.
- Entrenamiento limitado a dos condiciones de campo (1,5 T y 3 T en Guys y Hammersmith); el comportamiento en otras intensidades o fabricantes no está documentado.
- Reproducibilidad dependiente del dispositivo: la model card solo garantiza el mismo mapa para el mismo tipo de dispositivo, no de forma cruzada entre GPUs o versiones de librerías.
- No se documentan sesgos demográficos ni la composición por edad, sexo o origen étnico de IXI en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumickmj/MIRTO-UCCD
- Contenedor MIRTO: https://huggingface.co/soumickmj/MIRTO-containers
- Repositorio MIRTO: https://github.com/soumickmj/MIRTO
- Resultados de MIRTO: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md
- Artículo MIRTO: https://arxiv.org/abs/2610.02136
- Artículo UCCD: https://arxiv.org/abs/2406.00772
- Código original UCCD: https://github.com/CristianoPatricio/unsupervised-contrastive-cond-diff
