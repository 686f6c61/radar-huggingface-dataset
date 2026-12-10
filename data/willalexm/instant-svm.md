# willalexm/instant-svm

## Resumen

instant-svm es un modelo de tipo hiperred (hypernetwork) desarrollado por willalexm que transforma una descripcion de tarea en lenguaje natural en un clasificador SVM lineal calibrado, sin necesidad de entrenamiento supervisado adicional. Con una sola pasada hacia delante, el modelo compila un hiperplano (w, b) de 769 dimensiones sobre los embeddings congelados de intfloat/e5-base-v2. A partir de ese momento, puntuar nuevos textos requiere unicamente un producto escalar, sin intervencion de ningun LLM.

El modelo resuelve el problema de la clasificacion zero-shot sin ejemplos etiquetados: en lugar de comparar similitudes coseno ingenuas, genera un clasificador lineal calibrado con umbral fijo en cero. La innovacion principal es el entrenamiento en espacio de funciones combinado con una tecnica de centrado en cono (cone-centering) que resta en forma cerrada la media del embedder para mantener la calibracion del umbral en tareas no vistas.

Con 110 millones de parametros totales, un repositorio de 0,4 GB y un backbone e5-base-v2, el modelo esta disenado para entornos de produccion donde se necesita clasificacion rapida y de bajo coste: compilar un SVM tarda 7,6 ms en GPU y puntuar 10.000 textos apenas 4 ms. Su relevancia actual radica en que elimina la dependencia de LLM en tiempo de inferencia para tareas de clasificacion, manteniendo un rendimiento cercano al de un clasificador supervisado (96 % del oraculo en AUC medio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiperred MLP sobre backbone transformer (e5-base-v2 congelado) |
| Parametros totales | 110.075.905 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (solo ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina un backbone de embeddings congelado (intfloat/e5-base-v2) con una cabeza MLP entrenada que predice una rotacion (delta w) y un sesgo residual (b') sobre el hiperplano. La formulacion es w_p = s * h_p + delta w_p y b_p = b'_p - w_p^T * mu, donde h_p es el embedding del prompt, mu es la media de las salidas del embedder congelado (norma 0,84) y s es un factor de escala. El centrado en cono (cone-centering) resta w_p^T * mu en forma cerrada para mantener el umbral t = 0 calibrado en prompts nunca vistos. La funcion de puntuacion final es f_p(x) = w_p^T * phi(x) + b_p, donde phi(x) es el embedding normalizado del texto a clasificar.

El entrenamiento es end-to-end en espacio de funciones, con un objetivo que combina entropia cruzada binaria (BCE), hinge al cuadrado y una penalizacion L2 sobre la norma de w. Se entreno sobre 2.000 tareas generadas por LLM (gpt-4o-mini) con negativos duros adversariales. El modelo usa pooling configurable y una conexion residual en la prediccion de w (use_residual_w=True). El SVM generado es completamente autonomo: se puede guardar como un JSON de 769 floats y reutilizar sin el modelo.

## Capacidades

- Clasificacion zero-shot: compila una descripcion de tarea en lenguaje natural en un clasificador SVM lineal calibrado.
- Clasificacion binaria con umbral fijo en cero: la puntuacion positiva indica pertenencia a la clase descrita.
- Generacion de clasificadores reutilizables: el SVM resultante se serializa (769 floats) y se usa sin el modelo original.
- Puntuacion masiva de textos: 10.000 textos en 4 ms una vez compilado el SVM.
- Compilacion rapida de tareas: 7,6 ms en GPU por tarea.
- Soporte de negativos duros: entrenado para discriminar casos adversarios.
- No soporta tool calling, agentes, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles (unico idioma probado).

## Casos de uso

- Moderacion de contenido en produccion: compilar un SVM para detectar toxicidad, spam o contenido no deseado a partir de una descripcion textual, y puntuar millones de mensajes con un producto escalar de 4 ms por cada 10.000 textos, sin coste de LLM en inferencia.
- Enrutamiento de tickets de soporte: generar clasificadores para categorias como "bug report", "action request" o "urgency" (tareas evaluadas en el paper) y asignar tickets en tiempo real con latencia minima.
- Analisis de sentimiento por aspecto: compilar un SVM para "detectar cuando un texto es positivo sobre el servicio" y aplicarlo a resenas o encuestas sin entrenar un modelo especifico.
- Filtrado de correo y alertas: clasificar correos entrantes segun criterios definidos en lenguaje natural (por ejemplo, "reunion logistica" o "solicitud de accion") y priorizar la bandeja de entrada.
- Clasificacion de documentos en pipelines ETL: generar clasificadores para tipos documentales (facturas, contratos, informes) y etiquetar lotes masivos con coste computacional despreciable tras la compilacion.
- Deteccion de intencion en chatbots: compilar un SVM por intencion de usuario y usarlo como primera capa de enrutamiento antes de invocar un LLM, reduciendo costes y latencia en conversaciones multi-turno.
- Investigacion en NLP: generar rapidamente lineas base supervisadas para experimentos de clasificacion zero-shot sin anotar datos.

## Benchmarks y rendimiento

Resultados sobre 5 tareas no vistas con umbral 0 (AUC y F1):

| Tarea | NaiveCos AUC | instant-svm AUC | Oraculo supervisado AUC | F1 |
|---|---:|---:|---:|---:|
| happy | 0,828 | 0,994 | 0,984 | 0,940 |
| meeting_logistics | 0,898 | 0,932 | 0,974 | 0,874 |
| action_request | 0,903 | 0,960 | 0,971 | 0,794 |
| bug_report | 0,867 | 0,853 | 0,976 | 0,701 |
| urgency | 0,865 | 0,971 | 0,987 | 0,886 |
| Media | 0,872 | 0,942 | 0,978 | 0,839 |

Metricas de eficiencia declaradas: AUC OOD zero-shot de 0,942 (96 % del oraculo supervisado), compilacion de SVM en 7,6 ms (GPU) y puntuacion de 10.000 textos en 4 ms. Precision sobre negativos duros: 79 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 110 millones de parametros en safetensors (0,4 GB), cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el paper reporta 7,6 ms de compilacion en GPU (modelo no especificado).
- Cabe en GPU consumer: si, incluidas GTX 1060, RTX 3060, RTX 4090 y similares; tambien funciona en CPU (el ejemplo de uso emplea device="cpu").
- Opciones de despliegue: el codigo oficial usa sentence-transformers para el embedder y safetensors para los pesos; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: compilacion de SVM en 7,6 ms (GPU); puntuacion de 10.000 textos en 4 ms; el scoring posterior solo requiere un producto escalar de 769 dimensiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| instant-svm | 110 M | no disponible | Hiperred que genera SVM lineal sobre embeddings e5 | no disponible | Hugging Face + GitHub |
| Clasificador supervisado sobre e5-base-v2 | ~110 M | no disponible | Fine-tuning supervisado por tarea | depende del autor | Requiere datos etiquetados |
| Zero-shot por similitud coseno (e5-base-v2) | ~110 M | no disponible | Comparacion directa prompt-texto | MIT (e5-base-v2) | Hugging Face |
| LLM zero-shot (p. ej. gpt-4o-mini) | no disponible | no disponible | Clasificacion por prompt en cada inferencia | propietaria | API |

instant-svm se situa entre la similitud coseno ingenua (AUC media 0,872) y el oraculo supervisado (AUC media 0,978), con 0,942 de AUC medio y sin necesidad de datos etiquetados ni de invocar un LLM en inferencia.

## Limitaciones y advertencias

- Evaluacion reducida: el conjunto OOD consta solo de 5 tareas y 450 ejemplos, lo que limita la robustez estadistica de las conclusiones.
- Negativos duros: la precision del 79 % en negativos adversariales queda por debajo de un clasificador supervisado.
- Techo lineal: las tareas que no son linealmente separables en el espacio de e5 quedan limitadas por el hiperplano; el caso bug_report (AUC 0,853) ilustra esta limitacion.
- Datos sinteticos: el entrenamiento uso tareas generadas con gpt-4o-mini y hereda sus sesgos.
- Idioma: solo se ha probado en ingles; no hay garantias para otros idiomas.
- Licencia no disponible: no se especifica licencia, lo que impide confirmar si el uso comercial esta permitido; es un riesgo para produccion.
- Dependencia del embedder: el SVM generado solo es valido con el embedder e5-base-v2 y su prefijo de texto correspondiente; cambiar de embedder invalida el clasificador.
- Sin soporte de contexto largo, tool calling, agentes ni multimodalidad.
- Modelo con 0 descargas y 0 likes en Hugging Face: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/willalexm/instant-svm
- Repositorio GitHub: https://github.com/WillMatthews/instant-svm
- Paper: https://huggingface.co/willalexm/instant-svm/blob/main/paper.pdf
- Modelo base: https://huggingface.co/intfloat/e5-base-v2
