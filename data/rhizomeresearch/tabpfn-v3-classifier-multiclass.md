# RhizomeResearch/tabpfn-v3-classifier-multiclass

## Resumen

TabPFN-3 es un modelo fundacional para datos tabulares desarrollado por Prior Labs. A diferencia de los modelos de lenguaje, resuelve tareas de clasificación y regresión sobre una tabla nueva mediante aprendizaje en contexto (in-context learning): recibe el conjunto de entrenamiento y el ejemplo a predecir en una sola pasada hacia delante, sin necesidad de entrenamiento por gradiente. Esta ficha describe `RhizomeResearch/tabpfn-v3-classifier-multiclass`, una conversión independiente del checkpoint clasificador multiclase de TabPFN-3 al formato JAX/Equinox de la librería Meristax.

La conversión no es una release oficial de Prior Labs: los pesos se han traducido desde el checkpoint original `tabpfn-v3-classifier-v3_20260417_multiclass.ckpt` a safetensors con el layout de parámetros de Meristax, y conservan la licencia upstream TabPFN-3 License v1.0. El repositorio ocupa 0,2 GB y contiene 53.153.136 parámetros reales según el archivo safetensors.

Es relevante para quienes trabajan con machine learning tabular y quieren evaluar TabPFN-3 dentro del ecosistema JAX, o integrarlo en pipelines existentes de Meristax sin depender del stack original de PyTorch. La información pública disponible sobre esta conversión concreta es limitada: no hay datos de benchmarks, idiomas ni demos publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (TabPFN, aprendizaje en contexto) |
| Parametros totales | 53.153.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | TabPFN-3 License v1.0 (license: other) |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Libreria | meristax |
| Tamano del repo | 0,2 GB (pesos: 212,7 MB) |
| Modelo base | Prior-Labs/tabpfn_3 |
| Pipeline | tabular-classification |
| Modalidad | tabular |

## Arquitectura y entrenamiento

TabPFN-3 es un transformer diseñado para inferencia en contexto sobre datos tabulares. En lugar de ajustar parámetros con el conjunto de entrenamiento, el modelo recibe las filas de entrenamiento y las filas a predecir como una secuencia y produce las predicciones en una única pasada hacia delante. Esta variante está especializada en clasificación multiclase; el repositorio upstream incluye además checkpoints para clasificación binaria, regresión, datos fuera de distribución, tablas de tamaño medio y series temporales.

La conversión a Meristax transforma los pesos originales al layout de parámetros JAX/Equinox y los almacena en safetensors. El proceso parte de un archivo de Equimo 1.1.1-a6 con SHA-256 `46f2df49b2123a6def347f480be2413cac3bc55e4c0876f518b7ec56b950eee6`. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información corresponde al informe técnico de TabPFN-3 (arXiv:2605.13986), no a esta conversión.

## Capacidades

- Clasificación multiclase sobre datos tabulares mediante aprendizaje en contexto, sin entrenamiento por gradiente.
- Predicción en una sola pasada hacia delante a partir del conjunto de entrenamiento incluido en la entrada.
- Manejo de variables numéricas y categóricas propias de tablas estructuradas (según el diseño de TabPFN-3).
- Ejecución sobre JAX con soporte de `jax.vmap` para procesar lotes de ejemplos.
- Carga con selección de precisión y dispositivo mediante los argumentos `dtype=` y `device=`.
- Verificación de integridad de cada archivo descargado mediante SHA-256.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.

## Casos de uso

- Clasificación de clientes en riesgo de abandono: se pasa al modelo la tabla histórica con la etiqueta de churn y las filas nuevas, y devuelve la clase predicha en una sola pasada, sin reentrenar por cada lote de clientes.
- Scoring de crédito y detección de fraude: adecuado para tablas con muchas variables numéricas y categóricas donde se necesita una predicción rápida y reproducible sin ajuste de hiperparámetros.
- Triaje clínico sobre datos estructurados: clasificación multiclase de pacientes a partir de variables tabulares de laboratorio, aprovechando la inferencia en contexto para incorporar nuevos casos sin reentrenamiento.
- Prototipado rápido en ciencia de datos: sustituir el ciclo de entrenamiento y validación por una evaluación directa del modelo sobre el conjunto de datos, útil para comparar hipótesis en minutos.
- Clasificación de registros industriales o de sensores: asignación de categorías de fallo o estado a partir de lecturas tabulares, ejecutando el modelo con `jax.vmap` sobre lotes.
- Integración en pipelines JAX existentes: incorporar el clasificador como un paso más dentro de un flujo de Meristax, beneficiándose de la carga en safetensors y de la verificación de integridad.
- Evaluación comparativa de modelos tabulares: usar el checkpoint como referencia frente a gradient boosting u otros modelos fundacionales en experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 212,7 MB; en precisión de 32 bits los pesos ocupan aproximadamente 0,21 GB, y en 16 bits alrededor de 0,11 GB, a lo que hay que sumar la memoria de las activaciones, que depende del tamaño de la tabla de entrada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de memoria libre debería ser suficiente para tablas de tamaño moderado; para tablas grandes o lotes amplios se recomienda una A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, siempre que el tamaño de la tabla de entrada no sature la memoria.
- Opciones de despliegue: la librería Meristax sobre JAX/Equinox; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que están orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tabpfn-v3-classifier-multiclass (esta ficha) | 53.153.136 | no disponible | Transformer tabular en contexto | TabPFN-3 License v1.0 | Hugging Face (conversión no oficial) |
| Prior-Labs/tabpfn_3 | no disponible | no disponible | Transformer tabular en contexto | TabPFN-3 License v1.0 | Hugging Face (release oficial) |
| Gradient boosting (XGBoost, LightGBM) | no aplica | no aplica | Ensamblado de árboles con entrenamiento supervisado | Apache 2.0 / MIT | Amplia |

La comparación con gradient boosting es pertinente porque es el estándar de facto en datos tabulares; la diferencia clave es que TabPFN-3 no requiere entrenamiento por tarea. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: este repositorio no es una release de Prior Labs y no implica respaldo de los autores originales.
- Licencia restrictiva: se rige por la TabPFN-3 License v1.0, no por las licencias MIT o Apache-2.0 de Meristax; los términos pueden cambiar upstream y deben revisarse antes de cualquier uso comercial.
- Sin datos de benchmarks: no hay evidencia publicada en esta ficha sobre la fidelidad de la conversión respecto al checkpoint original.
- Riesgo de degradación por conversión: al tratarse de una traducción de pesos entre stacks (de Equimo a Meristax), conviene validar las predicciones contra el modelo upstream antes de usarlo en producción.
- Alcance limitado: solo clasificación multiclase; no cubre regresión, clasificación binaria ni series temporales, que tienen sus propios checkpoints.
- Dependencia de la tabla de entrada: el rendimiento depende del tamaño y la calidad del conjunto de entrenamiento incluido en la entrada, y tablas muy grandes pueden exceder la memoria disponible.
- Sin soporte lingüístico ni multimodal: no es aplicable a tareas de texto, visión o audio.
- Sin información sobre sesgos: la model card no documenta sesgos conocidos ni riesgos de alucinación específicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RhizomeResearch/tabpfn-v3-classifier-multiclass
- Modelo base oficial: https://huggingface.co/Prior-Labs/tabpfn_3
- Licencia upstream: https://huggingface.co/Prior-Labs/tabpfn_3/blob/main/LICENSE
- Repositorio TabPFN en GitHub: https://github.com/PriorLabs/TabPFN
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Informe técnico TabPFN-3: https://arxiv.org/abs/2605.13986
- Repositorio Equimo: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
