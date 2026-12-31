# Pablosc528/minigolfo-moe128-memoria-s101

## Resumen

minigolfo-moe128-memoria-s101 es una variante experimental del modelo base neorichi/minigolfo-moe128-sobre-alberti-v4-s101, publicada por el usuario Pablosc528 dentro del proyecto Parámetro MiniGolfo (cervanteslabs/parametro-golfo). El modelo conserva intactos los pesos de la red del MoE original y añade una memoria externa basada en conteos exactos de n-gramas de órdenes 3 a 7, extraídos de las filas de entrenamiento vistas por cada corte. La red y la memoria se combinan mediante una compuerta de 4.744 parámetros que se ajusta con filas de entrenamiento que no forman parte de las tablas.

La propuesta es relevante porque demuestra una técnica de aumento de memoria sin reentrenar los pesos: la memoria de n-gramas no se aprende con gradientes, sino que se registra de forma exacta y se consulta en inferencia. La compuerta aprende a mezclar la distribución de la red con la distribución de la memoria, lo que permite mejorar la perplejidad (medida en BPB) sin modificar el backbone ni el tokenizador del modelo base.

Los idiomas soportados son castellano, catalán, gallego y euskera, con licencia Apache-2.0 y pesos en safetensors. El repositorio ocupa 25,1 GB y el modelo requiere cargar código remoto (`trust_remote_code=True`) mediante el archivo `modeling_w7ng.py`, que extiende `modeling_w7.py` del modelo base con el código de la memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basado en alberti-v4 (modelo base minigolfo-moe128-sobre-alberti-v4-s101), red congelada + memoria de n-gramas de órdenes 3 a 7 + compuerta de mezcla de 4.744 parámetros |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` con `modeling_w7ng.py`) |

## Arquitectura y entrenamiento

El modelo parte de minigolfo-moe128 de Neorichi (PR #212), que a su vez deriva de alberti-v4 de Iznardo (PR #193). Sobre esa base no se modifica ninguno de los pesos de la red: la única incorporación es una memoria de conteos exactos de n-gramas de órdenes 3 a 7, construida a partir de las filas de entrenamiento que cada corte (checkpoint intermedio) ya había visto. La salida de la red se mezcla con la distribución empírica de la memoria mediante una compuerta de 4.744 parámetros, ajustada exclusivamente con filas de entrenamiento que no están incluidas en las tablas de n-gramas.

Esta separación entre memoria (fijada a partir de datos de entrenamiento previos) y compuerta (ajustada con datos reservados) evita que el ajuste de la mezcla incurra en fuga de datos de evaluación. Los cortes publicados siguen una progresión monotónica de volumen de tablas: ck_010 (filas 0–62.399), ck_025 (0–187.199), ck_050 (0–374.399), ck_075 y ck_100 (ambos hasta la fila 499.199). Los rangos usados para ajustar la compuerta son disjuntos: 76.230–76.479 para ck_010, 190.932–191.231 para ck_025, 382.164–382.463 para ck_050 y 499.200–499.999 para ck_075 y ck_100.

## Capacidades

- Generación y modelado de lenguaje en los cuatro idiomas de entrenamiento (castellano, catalán, gallego y euskera), con la mejor puntuación observada en castellano.
- Mejor precisión de predicción mediante la memoria de n-gramas de órdenes 3 a 7, especialmente en secuencias largas o repetitivas.
- Codificación de secuencias en formato transformer estándar (al no tocar los pesos del backbone, se conservan las interfaces del modelo base).
- Capacidad de ajustar y consultar cortes de memoria de tamaño creciente (ck_010 a ck_100).
- No se documenta tool calling, function calling, capacidades de agente, visión ni audio.
- No se documenta modo de razonamiento extenso ni etiquetas think.

## Casos de uso

- Evaluación de perplejidad y BPB en corpus multilingües: el modelo está pensado para medir y comparar la mejora de la memoria de n-gramas frente al MoE base (0,94564 frente a 0,94848 de BPB ponderado en el examen v1.2, ck_100). Es un banco de pruebas concreto para metodologías de aumento de memoria sin reentrenamiento.
- Investigación sobre tablas de n-gramas y memorización exacta: útil para estudiar cómo las órdenes 3–7 capturan patrones lingüísticos y cómo afectan a la predicción frente a parámetros aprendidos por gradientes.
- Análisis de lenguas peninsulares de baja representación: los resultados por idioma del ck_100 (castellano 0,8639 BPB, catalán 0,9362, gallego 0,9943, euskera 1,0699) permiten diagnosticar qué idiomas se benefician más de la memoria externa.
- Protección de datos en producción: las filas de ajuste de la compuerta son reservadas y el examen no se usa para nada; esto es relevante en pipelines donde se debe demostrar separación entre memoria y datos de evaluación.
- Despliegue experimental con código propio: para proyectos que puedan aceptar `trust_remote_code=True` y el archivo `modeling_w7ng.py`, el modelo sirve como ejemplo reproducible de arquitectura con memoria no paramétrica.
- Reproducción de cortes intermedios: los cinco checkpoints publicados permiten estudiar la evolución de la calidad con el tamaño de la memoria (de 62.399 a 499.199 filas), útil para trabajos de escalado en memoria externa.

## Benchmarks y rendimiento

| Evaluacion | ck_100 (este modelo) | moe128 base | Diferencia |
|---|---|---|---|
| Examen v1.2, BPB ponderado | 0,94564 | 0,94848 | -0,00284 |
| BPB castellano (ES) | 0,8639 | no disponible | no disponible |
| BPB catalán (CA) | 0,9362 | no disponible | no disponible |
| BPB gallego (GL) | 0,9943 | no disponible | no disponible |
| BPB euskera (EU) | 1,0699 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (25,1 GB) indica que los pesos completos no caben en GPUs de consumo en precisión nativa.
- GPU recomendadas: no disponible en la documentación. Por el tamaño del repositorio, serán necesarias GPUs de数据中心 (A100, H100 o similares) para cargar el modelo completo; no se especifica cuantización.
- Cabe en consumer GPU: no disponible. La ausencia de datos de cuantización impide confirmarlo; el tamaño de 25,1 GB supera la VRAM típica de una RTX 4090 (24 GB).
- Opciones de despliegue: no disponible. El modelo requiere `trust_remote_code=True`, lo que limita el uso de motores genéricos como llama.cpp, Ollama o vLLM sin adaptaciones específicas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (BPB v1.2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-moe128-memoria-s101 | no disponible | no disponible | 0,94564 | Apache-2.0 | Hugging Face |
| neorichi/minigolfo-moe128-sobre-alberti-v4-s101 | no disponible | no disponible | 0,94848 (referencia) | no disponible | Hugging Face |
| alberti-v4 (Iznardo, PR #193) | no disponible | no disponible | no disponible | no disponible | Parámetro MiniGolfo |

No se han encontrado comparativas con modelos de otros proyectos en la información disponible.

## Limitaciones y advertencias

- El modelo depende de una memoria de n-gramas construida con datos de entrenamiento; los conteos no se actualizan automáticamente ni son extrapolables a dominios fuera de los datos vistos.
- Riesgo de alucinación: la memoria exacta puede reforzar secuencias memorizadas, pero no aporta conocimiento semántico nuevo; fuera del dominio de las tablas el comportamiento cae al del MoE base.
- El idioma euskera sigue siendo el de mayor BPB (1,0699) y el gallego muestra 0,9943, valores lejanos al castellano (0,8639), lo que refleja menor calidad en lenguas de baja representación.
- Requiere `trust_remote_code=True` y archivos de modelado remotos (`modeling_w7ng.py`), lo que implica ejecutar código de terceros y dificulta la integración con motores de inferencia estándar.
- El tamaño del repositorio (25,1 GB) impide el despliegue en GPUs de consumo sin cuantización, y no se documentan formatos cuantizados.
- Licencia Apache-2.0: permite uso comercial, pero se debe revisar `NOTICE` por requisitos de atribución específicos del autor.
- Los resultados publicados se refieren a un examen propio (v1.2) y no a benchmarks estándar, lo que limita la comparabilidad externa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto experimental, sin garantías de mantenimiento ni de estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Pablosc528/minigolfo-moe128-memoria-s101
- Modelo base: neorichi/minigolfo-moe128-sobre-alberti-v4-s101 (referencia PR #212 del proyecto Parámetro MiniGolfo, no se dispone de URL directa en la información)
- Proyecto Parámetro MiniGolfo: cervanteslabs/parametro-golfo (referencia, no se dispone de URL directa en la información)
- Modelo original alberti-v4 (Iznardo, PR #193, referencia sin URL directa en la información)
