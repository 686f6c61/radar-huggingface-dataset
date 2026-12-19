# peng12345/IF-YFXJ-58B-v1

## Resumen

IF-YFXJ-58B-v1 es un modelo de decisión empaquetado (decision model) publicado por el usuario peng12345 en Hugging Face. No es un modelo de lenguaje generativo al uso: es un gateway que orquesta dos modelos miembro —IF-YFXJ-27B-v4 (fine-tuning propio) y google/gemma-4-31B-it— y combina sus respuestas mediante un ensemble ponderado con pesos fijos de 0,40 para el miembro de 27B y 0,60 para el de 31B. Cada miembro recibe el mismo estado y las mismas preguntas tipadas; el servicio alinea las respuestas por ID de pregunta e ID de opción y elige la opción con mayor probabilidad combinada, desempatando por el orden de opciones proporcionado.

El modelo resuelve tareas de clasificación y enrutamiento estructurado: dado un estado textual y un conjunto de preguntas con opciones, devuelve la opción más probable y expectativas de puntuación calculadas a partir de distribuciones ponderadas de nivel. Es relevante porque ilustra un patrón de despliegue multi-modelo con ensemble determinista, aunque su adopción práctica está muy limitada: el repositorio ocupa 117,3 GB, requiere dos GPU de 80 GB, tiene 0 descargas y 0 likes, y el autor no ha publicado datos de benchmarks ni idiomas soportados.

La arquitectura concreta de cada miembro no se detalla en la información disponible; el modelo base declarado es google/gemma-4-31B-it junto con el fine-tuning peng12345/IF-YFXJ-27B-v4, y los pesos se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos modelos de decisión (gateway + dos miembros servidos por separado); arquitectura interna de cada miembro no disponible |
| Parametros totales | 58B nominales (27B + 31B según los nombres de los componentes); no disponible el desglose exacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | other (compuesta: 27B bajo CC BY-NC 4.0, 31B bajo Apache-2.0, gateway y blend bajo Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El sistema no es un transformer único, sino un servicio gateway que ejecuta dos modelos miembro en procesos independientes y combina sus salidas. Cada miembro recibe el mismo estado textual y un conjunto de preguntas tipadas (por ejemplo, preguntas de tipo "choice" con instrucciones y criterios). El gateway alinea las respuestas por ID de pregunta y por ID de opción proporcionado por el llamante, calcula `0.40 × p(27B-v4) + 0.60 × p(31B-v1)` para cada opción y selecciona la de mayor probabilidad combinada, rompiendo empates exactos según el orden de opciones listado. Además, mezcla directamente `noul` y calcula expectativas de puntuación a partir de la distribución ponderada de niveles. Cada petición exige una respuesta válida de ambos modelos.

El miembro de 27B es un fine-tuning propio (peng12345/IF-YFXJ-27B-v4) y el de 31B deriva de google/gemma-4-31B-it. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras técnicas de alineamiento. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal. La procedencia de componentes y los pesos del blend están listados en `components.json` del repositorio.

## Capacidades

- Clasificación y enrutamiento estructurado: dado un estado y preguntas tipadas con opciones, devuelve la opción más probable y expectativas de puntuación.
- Soporte de preguntas de tipo "choice" con instrucciones y criterios definidos por el llamante.
- Alineación determinista de respuestas por ID de pregunta e ID de opción.
- Combinación ponderada de probabilidades de dos modelos miembro (ensemble con pesos fijos 0,40/0,60).
- Desempate determinista por orden de opciones.
- Cálculo de expectativas de puntuación a partir de distribuciones ponderadas de nivel.
- Endpoint HTTP propio (`/v1/systemone`) y endpoint de salud (`/health`).
- No se documentan capacidades de generación libre de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo más allá de lo que aporten los modelos base subyacentes.

## Casos de uso

- Enrutamiento de tickets de soporte: el ejemplo oficial de la model card muestra cómo clasificar un ticket ("The order arrived damaged.") entre las categorías billing, returns y support mediante una pregunta de tipo choice. El ensemble reduce la varianza de un único modelo al combinar dos predicciones ponderadas.
- Clasificación de documentos con criterios múltiples: al aceptar un diccionario de preguntas con instrucciones y criterios, el modelo puede evaluar simultáneamente varias dimensiones de un mismo estado (por ejemplo, urgencia, categoría y sentimiento) en una sola llamada.
- Sistemas de decisión con puntuación graduada: el cálculo de expectativas de puntuación a partir de la distribución ponderada de niveles permite obtener una puntuación continua además de la etiqueta discreta, útil en scoring de riesgo o priorización.
- Evaluación reproducible con Decision Index: el autor proporciona instrucciones para ejecutar el kit oficial de evaluación (edición 0.3, suite Text Public) contra el endpoint HTTP, lo que permite integrar el modelo en pipelines de evaluación comparativa.
- Despliegue de referencia para ensembles multi-modelo: sirve como plantilla de arquitectura de gateway con dos miembros en entornos virtuales separados, útil para equipos que quieran replicar el patrón con sus propios modelos.
- Auditoría de decisiones: al exigir respuesta válida de ambos miembros y registrar la procedencia en `components.json`, el sistema facilita la trazabilidad de qué componente influyó en cada decisión.
- Filtrado previo en pipelines de datos: clasificación rápida de entradas según criterios definidos antes de pasarlas a un modelo generativo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor enlaza los artefactos de resultados de Decision Index Text 0.3 en un dataset de Hugging Face, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: dos GPU de 80 GB (una por miembro). El repositorio ocupa 117,3 GB y el autor indica explícitamente que se necesitan dos GPU de 80 GB.
- GPU recomendadas: NVIDIA A100 80 GB, H100 80 GB o equivalentes con driver compatible con CUDA 13.
- No cabe en GPU de consumo: el requisito de dos GPU de 80 GB descarta RTX 4090, RTX 3090 y similares para el despliegue documentado.
- Entorno: Linux x86-64, Python 3.12, driver NVIDIA compatible con CUDA 13, con entornos virtuales separados para cada miembro (`.venv-27b`, `.venv-31b`, `.venv-hub`).
- Opciones de despliegue: el autor documenta un script `inference/start_member.sh` por miembro y `inference/serve.sh` para el gateway, con variables como `GPU_ID`, `PORT`, `VLLM_PORT`, `WEIGHT_LOAD_STRATEGY=eager` y `STARTUP_TIMEOUT=7200`. Se menciona vLLM como backend de los miembros. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El runner HTTP de evaluación permite hasta 1.800 segundos por petición, lo que sugiere latencias altas en el peor caso.
- Descarga: aproximadamente 118 GB de checkpoints; el autor ofrece un script `assemble_snapshot.py` para reutilizar pesos locales ya descargados de los componentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IF-YFXJ-58B-v1 | 58B nominales (27B + 31B) | No disponible | Ensemble de decisión con gateway | other (compuesta: CC BY-NC 4.0 + Apache-2.0) | Hugging Face, 0 descargas |
| google/gemma-4-31B-it | 31B | No disponible en esta ficha | LLM instruct | Apache-2.0 (según la model card del ensemble) | Componente base del ensemble |
| peng12345/IF-YFXJ-27B-v4 | 27B | No disponible | Fine-tuning de decisión | CC BY-NC 4.0 | Componente base del ensemble |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, licencia y papel dentro del ensemble; no hay cifras de benchmarks que permitan ordenarlos por calidad.

## Limitaciones y advertencias

- Licencia no comercial en uno de los componentes: el miembro de 27B se distribuye bajo CC BY-NC 4.0, lo que restringe el uso comercial del ensemble completo aunque el gateway y el miembro de 31B sean Apache-2.0. Es imprescindible revisar la licencia "other" antes de cualquier despliegue productivo.
- Requisito de dos respuestas válidas: cada petición necesita respuesta válida de ambos modelos; si uno falla, la petición falla. No hay mecanismo de degradación documentado.
- Pesos del ensemble fijos: la combinación 0,40/0,60 está fijada en el código y no se documenta posibilidad de ajuste por tarea.
- Sin datos de benchmarks ni de idiomas: no hay evidencia publicada de rendimiento ni de cobertura lingüística; el autor no declara idiomas soportados.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario y de validación independiente.
- Riesgo de alucinación en las preguntas tipadas: aunque el formato de salida es estructurado, los modelos subyacentes pueden asignar probabilidades mal calibradas; no se documenta calibración.
- Complejidad operativa alta: dos entornos virtuales, dos procesos de miembro, un gateway, CUDA 13 y dos GPU de 80 GB; el tiempo de arranque permitido es de hasta 7.200 segundos.
- Contexto desconocido: no se especifica la longitud máxima de estado o pregunta admitida, lo que impide planificar el tamaño de las entradas.
- Sin pipeline declarado en Hugging Face: el campo pipeline figura como no disponible, por lo que las herramientas estándar de inferencia pueden no reconocer el repositorio automáticamente.

## Enlaces

- Hugging Face: https://huggingface.co/peng12345/IF-YFXJ-58B-v1
- Dataset de resultados Decision Index Text 0.3: https://huggingface.co/datasets/peng12345/IF-YFXJ-58B-v1-decision-index-results
- Kit oficial de evaluación (commit fijado): https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d#quickstart-local
- Modelo base Gemma: https://huggingface.co/google/gemma-4-31B-it
- Componente 27B: https://huggingface.co/peng12345/IF-YFXJ-27B-v4
