# sharad241205/indic-climate-stance-weights

## Resumen

Indic Climate Stance Detection es un conjunto de pesos y adaptadores entrenados para la deteccion de postura (stance detection) sobre el cambio climatico en hindi y bengali. El modelo clasifica cada texto en una de tres categorias: `Against` (en contra), `Favour` (a favor) o `Neutral`. Lo desarrolla el usuario sharad241205 y se distribuye bajo licencia MIT en Hugging Face.

El sistema no es un unico modelo monolitico, sino una arquitectura en capas que combina un clasificador clasico (Word2Vec + Linear SVM) con modelos transformer multilingues (IndicBERTv2 y XLM-R-Base) y un ensemble ponderado, culminando en una combinacion final de XLM-R-Large con la capa 2. El repositorio ocupa 2,3 GB e incluye pesos en formato safetensors y artefactos joblib.

Su relevancia radica en abordar una tarea de clasificacion de postura en un dominio especifico (cambio climatico) y en dos idiomas indoarios con relativamente pocos recursos anotados, reportando resultados verificados sobre 1.278 filas de test reservadas. Es una herramienta acotada, orientada a investigacion y a pipelines de analisis de opinion, no un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble en capas: Word2Vec + Linear SVM (capa 1); IndicBERTv2 y XLM-R-Base (capa 2); XLM-R-Large combinado con capa 2 (final) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi), bengali (bn) |
| Licencia | MIT |
| Formato de pesos | safetensors, joblib |
| Tarea | Clasificacion de postura (3 clases: Against, Favour, Neutral) |
| Tamano del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

El sistema se organiza en capas. La capa 1 es un clasificador clasico basado en embeddings Word2Vec combinados con una Linear SVM. La capa 2 emplea dos transformers multilingues: IndicBERTv2 y XLM-R-Base, combinados mediante un soft ensemble con peso `w=0.60`. La capa final combina XLM-R-Large (peso 0.40) con la salida de la capa 2 (peso 0.60), y se entrena con hard negatives.

Respecto a los datos, la model card menciona que la fuente 2 contiene 3.600 de 4.600 filas generadas mediante plantillas sinteticas, que se ponderan a la baja con un factor de 0.45 durante el entrenamiento. No se especifica el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a una tarea de clasificacion de este tipo). La validacion se realizo sobre 1.278 filas de test reservadas.

## Capacidades

- Clasificacion de postura en tres clases (`Against`, `Favour`, `Neutral`) sobre textos relativos al cambio climatico.
- Procesamiento de texto en hindi y bengali.
- Deteccion de postura en texto de medios de comunicacion sobre calentamiento global.
- Combinacion de senales lexicas (Word2Vec + SVM) y contextuales (transformers) para mejorar la robustez.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Analisis de opinion climatica en prensa: clasificar articulos y comentarios de medios en hindi y bengali para medir la proporcion de posturas a favor, en contra o neutrales respecto al cambio climatico.
- Monitorizacion de redes sociales: procesar publicaciones en hindi y bengali para detectar discurso contrario o favorable a politicas climaticas y alimentar paneles de seguimiento.
- Investigacion en ciencias sociales: etiquetar corpus de gran volumen para estudios sobre percepcion publica del calentamiento global en India y Bangladesh.
- Moderacion de contenido: identificar posturas hostiles o negacionistas en foros y comentarios para priorizar revision humana.
- Enriquecimiento de datasets: generar etiquetas de postura como paso previo a entrenar modelos mas grandes o para validacion cruzada de anotaciones manuales.
- Analisis de campanas de comunicacion: evaluar la respuesta de la audiencia a mensajes institucionales sobre clima comparando la distribucion de posturas antes y despues de una campana.

## Benchmarks y rendimiento

Resultados verificados sobre 1.278 filas de test reservadas, segun la model card:

| Capa | Modelo | Accuracy | Macro-F1 | Non-Syn F1 | Hindi F1 | Bengali F1 |
|---|---|---|---|---|---|---|
| Capa 1 | Word2Vec + Linear SVM | 63,22% | 0,6097 | 0,5756 | 0,5795 | 0,6382 |
| Capa 2 | IndicBERTv2 | 77,00% | 0,7695 | 0,6938 | 0,7824 | 0,7568 |
| Capa 2 | XLM-R-Base | 76,29% | 0,7615 | 0,6758 | 0,7678 | 0,7553 |
| Capa 2 | Soft Ensemble (w=0,60) | 78,01% | 0,7795 | 0,7032 | 0,7890 | 0,7703 |
| Capa 2+ | XLM-R-Large (Hard Negs) | 75,35% | 0,7542 | 0,6892 | 0,7700 | 0,7391 |
| Final | XLM-R-Large (0,40) + L2 (0,60) | 77,93% | 0,7803 | 0,7088 | 0,7996 | 0,7618 |

El mejor Macro-F1 global (0,7803) lo obtiene la combinacion final, mientras que el mejor accuracy (78,01%) corresponde al soft ensemble de la capa 2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al combinar IndicBERTv2, XLM-R-Base y XLM-R-Large, se requiere cargar varios modelos transformer, por lo que se recomienda al menos una GPU con 16 GB o mas para ejecutar la configuracion final completa.
- GPU recomendadas: A100, H100 o RTX 4090 para la configuracion final; una RTX 3090 o similar puede ser suficiente para la capa 2 por separado.
- Cabe en GPU de consumo: probablemente si se ejecuta solo la capa 2 (IndicBERTv2 o XLM-R-Base) en una GPU con 8-12 GB; la configuracion final con XLM-R-Large requiere mas memoria.
- Opciones de despliegue: los pesos estan en safetensors y joblib, por lo que se puede usar Hugging Face Transformers para los componentes transformer y scikit-learn/joblib para el SVM. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic Climate Stance (final) | no disponible | no disponible | 0,7803 | MIT | Hugging Face |
| IndicBERTv2 (capa 2) | no disponible | no disponible | 0,7695 | no disponible | Hugging Face |
| XLM-R-Base (capa 2) | no disponible | no disponible | 0,7615 | no disponible | Hugging Face |
| XLM-R-Large (capa 2+) | no disponible | no disponible | 0,7542 | no disponible | Hugging Face |

No se dispone de datos de parametros ni contexto en la informacion proporcionada para estos modelos.

## Limitaciones y advertencias

- El F1 sobre datos no sinteticos (0,7088) es inferior al Macro-F1 global (0,7803), lo que refleja la influencia de las plantillas sinteticas (3.600 de 4.600 filas de la fuente 2, ponderadas a 0,45).
- Validado unicamente en hindi y bengali sobre texto de medios relativo al calentamiento global; no se garantiza su comportamiento en otros dominios ni idiomas.
- No se documentan sesgos especificos, pero al entrenarse sobre medios de comunicacion puede heredar sesgos editoriales de las fuentes.
- Riesgo de alucinacion no aplica directamente (es un clasificador), pero puede producir etiquetas erroneas en textos ambiguos o ironicos.
- No se especifican limitaciones de contexto; al ser un clasificador, la longitud maxima dependera de los transformers subyacentes.
- Licencia MIT permite uso comercial, pero se recomienda validar el rendimiento en el dominio concreto antes de produccion.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sharad241205/indic-climate-stance-weights
