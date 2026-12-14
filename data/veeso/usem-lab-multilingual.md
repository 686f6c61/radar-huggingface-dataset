# veeso/usem-lab-multilingual

## Resumen

µSEM Lab multilingual es un repositorio de Hugging Face publicado por veeso que contiene dos candidatos de embeddings estaticos multilingues, denominados µSEM-500K-multilingual y µSEM-1M-multilingual. No se trata de un lanzamiento oficial, sino de una carpeta de laboratorio asociada al issue veeso/usem#18, que recoge los modelos resultantes de combinar las ediciones dedicadas en ingles, italiano, frances, aleman, chino simplificado y espanol. El modelo se construye sobre minishlab/potion-multilingual-128M y emplea la libreria model2vec para producir embeddings estaticos cuantizados a INT8.

La propuesta tecnica consiste en unificar los vocabularios de las seis ediciones dedicadas y alinear las filas de cada token en el espacio vectorial de µSEM-1M-en, de modo que la media ponderada por frecuencia de uso resulte significativa. El resultado son tablas de embeddings estaticos de dimension 64, empaquetadas en formato binario compacto (packed.bin) para su uso embebido, con un total de 26.714 entradas y 1.709.696 pesos para la variante de 500K, y 43.456 entradas y 2.781.184 pesos para la de 1M.

Su relevancia radica en el nicho: embeddings estaticos de muy bajo coste computacional, orientados a despliegues embebidos y a tareas de routing y recuperacion (Hit@3) en seis idiomas, sin necesidad de GPU ni de infraestructura de inferencia pesada. La licencia MIT y el formato compacto facilitan su integracion en productos con restricciones severas de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec), sin transformer contextual |
| Parametros totales | 1.709.696 (500K) / 2.781.184 (1M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (embeddings estaticos por token, sin ventana contextual) |
| Tipos de cuantizacion | INT8 (filas decodificadas a INT8); empaquetado en packed.bin |
| Idiomas soportados | Ingles, italiano, frances, aleman, chino simplificado, espanol |
| Licencia | MIT |
| Formato de pesos | safetensors, packed.bin, tokenizer.json, config.json |

## Arquitectura y entrenamiento

El modelo parte de minishlab/potion-multilingual-128M y se destila en embeddings estaticos mediante model2vec. Cada variante combina las ediciones dedicadas de los seis idiomas: el vocabulario es la union de los vocabularios de esas ediciones y cada fila se inicializa como la media ponderada por frecuencia de uso de las filas correspondientes en cada edicion. Todas las ediciones comparten el espacio vectorial de µSEM-1M-en, lo que hace que esa media sea geometricamente coherente.

Posteriormente las filas se alinean sobre el texto de entrenamiento de los seis idiomas conjuntamente, apuntando cada texto a la representacion vectorial de su original en ingles, con un paso contrastivo opcional. Para cada tamano se ejecutaron doce configuraciones: 20, 30, 45 o 60 epocas de alineamiento, con cero, uno o tres pasos contrastivos. La seleccion se realizo sobre validacion priorizando el menor numero de limites incumplidos y, en segundo lugar, la mejor media de routing, Hit@3 y Hit@3 cross-lingue. Los registros de cada ejecucion estan en runs.jsonl y las puntuaciones completas en el directorio scores/. El empaquetado binario lo genero esp-agent-pack en la revision 577171a57bcde60c40228ac17c1ec14d73007c4b (version de imagen 3).

## Capacidades

- Generacion de embeddings estaticos por token para retrieval y similitud semantica en seis idiomas.
- Routing de consultas: clasificacion y direccionamiento de entradas hacia acciones o intents predefinidos (metrica routing).
- Recuperacion top-k (Hit@3) tanto monolingue como cross-lingue entre los seis idiomas soportados.
- Alineacion cross-lingue: representaciones comparables entre ingles, italiano, frances, aleman, chino simplificado y espanol en un espacio comun.
- Despliegue embebido: el formato packed.bin y el tamano reducido permiten ejecucion en dispositivos con memoria limitada sin GPU.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes multi-paso: es exclusivamente un modelo de representacion.

## Casos de uso

- Busqueda semantica multilingue en documentacion tecnica: indexar fragmentos en los seis idiomas y recuperar los tres mas relevantes con Hit@3, aprovechando el espacio vectorial comun para consultas cruzadas entre idiomas.
- Routing de intenciones en asistentes conversacionales: clasificar la consulta del usuario hacia una accion o flujo concreto usando la metrica de routing del modelo, con latencia minima al ser embeddings estaticos.
- Deduplicacion y agrupamiento de textos multilingues: calcular similitud coseno entre filas INT8 para detectar duplicados o clusters tematicos en corpus mezclados de los seis idiomas.
- Filtrado previo en pipelines RAG: usar el modelo como primera etapa de recuperacion barata antes de un re-ranker neuronal, reduciendo el coste computacional del sistema completo.
- Clasificacion de tickets de soporte por idioma y categoria: combinar el embedding estatico con un clasificador ligero entrenado sobre las representaciones, sin necesidad de GPU en produccion.
- Despliegue en dispositivos embebidos o edge: integrar packed.bin en aplicaciones con memoria restringida para tareas de similitud y routing sin infraestructura de inferencia pesada.
- Moderacion y enrutado de contenido multilingue: comparar la representacion de una entrada con prototipos por idioma para decidir el pipeline de procesamiento posterior.

## Benchmarks y rendimiento

Los datos publicados en la model card son puntuaciones absolutas de las ejecuciones elegidas sobre casos reservados de cada idioma, decodificando filas INT8. Un limite incumplido es una regla fijada antes del entrenamiento: frente a Potion multilingual recortado a 64 valores (reference), frente a la edicion dedicada del mismo tamano e idioma (dedicated) y para Hit@3 cross-lingue frente a la misma referencia.

| Tamano | Split | Idioma | Routing | Acciones erroneas | Hit@3 | Hit@3 dedicado, mismos casos | Limites incumplidos |
|---|---|---|---|---|---|---|---|
| 500K | validation | en | 0.210 | 23 | 0.550 | 0.622 | reference:wrong_actions, dedicated:hit_at_3 |
| 500K | validation | it | 0.169 | 11 | 0.554 | 0.576 | reference:routing_accuracy |
| 500K | validation | fr | 0.174 | 18 | 0.547 | 0.554 | none |
| 500K | validation | de | 0.175 | 7 | 0.482 | 0.504 | none |
| 500K | validation | zh | 0.193 | 10 | 0.507 | 0.525 | reference:wrong_actions |
| 500K | validation | es | 0.158 | 9 | 0.547 | 0.594 | none |
| 500K | test | en | 0.210 | 13 | 0.611 | 0.633 | none |
| 500K | test | it | 0.188 | 8 | 0.609 | 0.615 | reference:routing_accuracy |
| 500K | test | fr | 0.189 | 16 | 0.600 | 0.613 | none |
| 500K | test | de | 0.172 | 11 | 0.579 | 0.548 | none |
| 500K | test | zh | 0.193 | 20 | 0.600 | 0.618 | reference:wrong_actions |
| 500K | test | es | 0.197 | 18 | 0.590 | 0.609 | none |
| 1M | validation | en | 0.187 | 14 | 0.579 | 0.626 | none |
| 1M | validation | it | 0.159 | 8 | 0.554 | 0.583 | reference:routing_accuracy |
| 1M | validation | fr | 0.160 | 9 | 0.540 | 0.543 | none |
| 1M | validation | de | 0.158 | 9 | 0.496 | 0.529 | none |
| 1M | validation | zh | 0.183 | 11 | 0.496 | 0.525 | reference:wrong_actions |
| 1M | validation | es | 0.140 | 10 | 0.550 | 0.579 | reference:routing_accuracy |
| 1M | test | en | 0.189 | 13 | 0.606 | 0.658 | dedicated:hit_at_3 |
| 1M | test | it | 0.169 | 7 | 0.624 | 0.597 | reference:routing_accuracy |
| 1M | test | fr | 0.173 | 12 | 0.600 | 0.581 | none |
| 1M | test | de | 0.156 | 16 | 0.575 | 0.577 | none |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo no es generativo y esas metricas no aplican.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo no requiere GPU. Los pesos ocupan aproximadamente 1,7 M y 2,8 M de parametros (del orden de 1,7 MB y 2,8 MB en INT8), y packed.bin ocupa 2.225.776 y 3.627.004 bytes respectivamente.
- GPU recomendadas: no aplica; cualquier CPU es suficiente. En caso de querer aceleracion, una GPU consumer basica (por ejemplo, GTX 1650 o superior) sobra.
- Cabe en cualquier GPU consumer y en la mayoria de microcontroladores con memoria suficiente para el binario empaquetado.
- Opciones de despliegue: libreria model2vec, formato packed.bin para integracion embebida; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza estatica del modelo se espera latencia de microsegundos por token, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| µSEM Lab multilingual (500K / 1M) | 1,7 M / 2,8 M | no aplica (estatico) | Embeddings estaticos INT8 | MIT | Hugging Face (repositorio de laboratorio) |
| minishlab/potion-multilingual-128M | 128 M (modelo base) | no disponible | Embeddings estaticos destilados | no disponible | Hugging Face |
| Ediciones dedicadas µSEM por idioma | no disponible | no aplica | Embeddings estaticos por idioma | no disponible | Referenciadas en la model card |

La comparativa directa con modelos generativos no procede: µSEM Lab multilingual compite con embeddings estaticos y con el propio Potion multilingual, frente al cual se miden los limites de referencia. Las ediciones dedicadas por idioma obtienen, en general, Hit@3 ligeramente superior en sus propios casos, mientras que la variante multilingue unifica vocabularios y espacio vectorial a cambio de una pequena perdida.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo representaciones vectoriales estaticas por token.
- No dispone de ventana de contexto: la representacion es estatica y no modela dependencias contextuales dentro de una frase.
- Es un repositorio de laboratorio, no un lanzamiento: la model card lo describe explicitamente como carpeta de trabajo del issue veeso/usem#18, por lo que la API y los artefactos pueden cambiar sin aviso.
- Rendimiento inferior al de las ediciones dedicadas en varios casos: se registran limites incumplidos en routing_accuracy, wrong_actions y hit_at_3 frente a reference y dedicated en ingles, italiano, chino y espanol.
- El tamano del nombre (500K, 1M) corresponde a las ediciones combinadas, no al numero de pesos de la tabla, que es mayor; conviene no confundir ambos valores al planificar recursos.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de corpus de entrenamiento por idioma, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la similitud coseno puede producir recuperaciones irrelevantes en dominios alejados del corpus de entrenamiento.
- Cobertura limitada a seis idiomas; no se garantiza comportamiento en otros.
- Licencia MIT: permite uso comercial, pero el modelo base (potion-multilingual-128M) y las ediciones dedicadas deben verificarse por separado antes de un despliegue en produccion.
- La cuantizacion INT8 de las filas introduce perdida de precision respecto a los pesos originales; las puntuaciones publicadas ya reflejan ese efecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-lab-multilingual
- Modelo base: https://huggingface.co/minishlab/potion-multilingual-128M
- Issue de referencia: https://github.com/veeso/usem/issues/18
- Proyecto µSEM: https://usem.veeso.dev
- Dataset: https://huggingface.co/datasets/veeso/usem-corpus-multilingual
- Paper o blog adicional: no disponible en la informacion proporcionada.
