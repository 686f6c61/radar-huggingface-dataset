# veenavenu/laya-health-insurance-doc-classifier

## Resumen

Laya health-insurance document classifier es un ajuste fino del modelo base convaiinnovations/laya, desarrollado por el usuario veenavenu, orientado a una tarea muy concreta: clasificar descripciones de documentos en tres categorias del dominio de seguros de salud (poliza de salud, documento sanitario no poliza y documento no sanitario). El modelo resuelve un problema de enrutamiento documental en pipelines de tramitacion de siniestros y atencion al cliente, donde es necesario distinguir rapidamente si un texto describe una poliza, una factura hospitalaria o un documento ajeno al seguro de salud.

Se trata de un modelo de aproximadamente 421 millones de parametros (segun los pesos en safetensors), distribuido bajo licencia Apache-2.0 y con un repositorio de unos 0,8 GB. El ajuste se realizo con la herramienta laya-train siguiendo el metodo RLCD (Reinforcement Learning from Contrastive Data, segun las etiquetas del autor), sobre un conjunto de 700 descripciones sinteticas y plantilladas de unos 360 caracteres cada una, lo que limita considerablemente su validez fuera del dominio de entrenamiento.

Su relevancia es acotada: no es un modelo de proposito general sino un clasificador de nicho con cero descargas y cero likes en el momento de la consulta, pensado como demostracion de ajuste de la familia laya. Cualquier evaluacion seria debe considerar que la propia model card advierte de que la puntuacion de test sobreestima la precision real y que el modelo debe validarse sobre texto real de polizas antes de usarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base convaiinnovations/laya; familia laya) |
| Parametros totales | 421.293.830 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | aproximadamente 512 tokens por pregunta (segun la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria de inferencia | laya |
| Modelo base | convaiinnovations/laya |
| Metodo de ajuste | laya-train (RLCD) |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base convaiinnovations/laya ni del ajuste. Por los datos del repositorio se sabe que se trata de un transformer de unos 421 millones de parametros con pesos en safetensors y que se carga mediante la libreria propia laya, que expone una interfaz de tipo agente con un metodo `predict` que recibe el texto y un fichero de preguntas (`questions.json`) incluido en el repositorio.

El ajuste se realizo con laya-train aplicando RLCD, un esquema de aprendizaje por refuerzo a partir de datos contrastivos. El conjunto de entrenamiento consta de 700 descripciones cortas, sinteticas y plantilladas, de aproximadamente 360 caracteres cada una, etiquetadas en tres clases: `HEALTH_INSURANCE_POLICY`, `HEALTH_RELATED_NON_POLICY` y `NON_HEALTH_DOCUMENT`. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases adicionales de instruccion o preferencia. La tarea se formula como respuesta a una pregunta fija definida en `questions.json`, por lo que el modelo no es un clasificador de texto libre sino un generador condicionado a un prompt concreto.

## Capacidades

- Clasificacion de descripciones de documentos en tres categorias cerradas del dominio de seguros de salud.
- Distincion entre poliza de salud, documento sanitario no poliza (facturas hospitalarias, recetas) y documento no sanitario (seguros de viaje o automovil, facturas, otros).
- Generacion de texto breve como respuesta a una pregunta predefinida del fichero `questions.json`.
- Interfaz de agente mediante la libreria laya (`laya.load` y `agent.predict`).
- No consta soporte de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles; la model card solo muestra ejemplos en ingles con menciones a rupias indias.
- No consta capacidad de generacion libre de texto, codigo ni matematicas mas alla de la respuesta clasificatoria.

## Casos de uso

- Enrutamiento documental en tramitacion de siniestros: el modelo recibe la descripcion textual de un documento y decide si es una poliza de salud o un documento sanitario no poliza, de modo que el expediente se dirige al flujo correcto de gestion. Es adecuado por su entrenamiento especifico en estas tres clases, siempre que la descripcion se parezca a las plantillas de entrenamiento.
- Triaje en atencion al cliente de aseguradoras: ante un mensaje o resumen de documento enviado por el asegurado, el clasificador separa consultas de poliza de facturas hospitalarias y de documentos ajenos, reduciendo el trabajo manual de primera linea.
- Preprocesado en pipelines de OCR y extraccion: tras extraer el texto de un PDF, el modelo etiqueta el documento antes de enviarlo a modulos de extraccion de datos estructurados especificos de polizas o de facturas.
- Filtrado de correo y bandejas de entrada: clasificar adjuntos y descripciones entrantes para descartar documentos no sanitarios antes de que lleguen a los gestores de siniestros.
- Demo y validacion de la familia laya: sirve como ejemplo reproducible de ajuste con laya-train y RLCD para equipos que quieran evaluar el ecosistema antes de entrenar sus propios clasificadores.
- Etiquetado asistido en anotacion de datasets: el modelo puede proponer una clase inicial sobre descripciones cortas que un humano revisa despues, acelerando la construccion de corpus de seguros de salud.
- Control de calidad en la gestion documental: marcar documentos que el clasificador etiqueta como no sanitarios dentro de un expediente de salud para revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una puntuacion de test, pero no proporciona cifras ni la compara con modelos alternativos, y advierte explicitamente de que esa puntuacion sobreestima la precision real por el caracter sintetico y plantillado del conjunto de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: con 421 millones de parametros, en precision completa (fp32) serian unos 1,7 GB de pesos; en fp16 unos 0,85 GB; en cuantizaciones de 8 y 4 bits, aproximadamente 0,45 GB y 0,25 GB respectivamente. Los tipos de cuantizacion soportados no estan documentados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM deberia poder cargar el modelo en fp16, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores. Para lotes grandes o despliegue concurrente se recomienda RTX 4090, L4, A10G, A100 o H100.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas graficas consumer actuales con 4 GB o mas de VRAM.
- Opciones de despliegue: la model card solo documenta la libreria laya (`laya.load` y `agent.predict`). No consta soporte de vLLM, llama.cpp, Ollama ni TGI; habria que verificar la compatibilidad con el formato safetensors y la arquitectura del modelo base.
- Latencia y throughput: no disponibles. Por el tamano del modelo y la longitud de entrada (aproximadamente 512 tokens), se espera una latencia baja en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veenavenu/laya-health-insurance-doc-classifier | 421 M | aprox. 512 tokens | Clasificacion documental en seguros de salud (3 clases) | Apache-2.0 | Hugging Face, 0 descargas |
| convaiinnovations/laya (modelo base) | no disponible | no disponible | Proposito general de la familia laya | Apache-2.0 | Hugging Face |
| Clasificadores BERT multilingues ajustados (por ejemplo, bert-base-multilingual-cased) | aprox. 178 M | 512 tokens | Clasificacion de texto generica ajustable | Apache-2.0 | Amplia disponibilidad y ecosistema maduro |

La comparacion con alternativas genericas es limitada porque no hay datos publicados de rendimiento del modelo ajustado ni del modelo base. Frente a un BERT multilingue ajustado, este modelo ofrece una interfaz de agente especifica de laya y un ajuste ya realizado a las tres clases, pero carece de la madurez de herramientas, cuantizaciones y soporte de despliegue del ecosistema transformers.

## Limitaciones y advertencias

- Entrenado sobre solo 700 descripciones sinteticas y plantilladas de unos 360 caracteres; la model card advierte de que la puntuacion de test sobreestima la precision real.
- Requiere validacion sobre texto real de polizas antes de cualquier uso en produccion.
- Entrada limitada a aproximadamente 512 tokens por pregunta; textos mas largos se truncan o fallan.
- La tarea esta condicionada a una pregunta fija de `questions.json`; no es un clasificador de texto libre ni un modelo de proposito general.
- Riesgo de alucinacion y de clasificaciones erroneas en documentos con formatos, idiomas o vocabulario distintos de las plantillas de entrenamiento.
- Sesgos conocidos: no documentados, pero el dataset sintetico puede reflejar sesgos de las plantillas y del dominio geografico del autor (menciones a rupias indias y aseguradoras indias).
- Idiomas soportados no documentados; la model card solo muestra ejemplos en ingles.
- Cero descargas y cero likes en el momento de la consulta, sin comunidad ni validacion externa.
- Se recomienda enrutar las respuestas de baja confianza a revision humana.
- Licencia Apache-2.0, que permite uso comercial, pero sin garantias por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veenavenu/laya-health-insurance-doc-classifier
- Modelo base: https://huggingface.co/convaiinnovations/laya
