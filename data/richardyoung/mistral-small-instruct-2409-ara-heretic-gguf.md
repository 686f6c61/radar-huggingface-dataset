# richardyoung/Mistral-Small-Instruct-2409-ARA-heretic-GGUF

## Resumen

Mistral-Small-Instruct-2409-ARA-heretic-GGUF es una cuantizacion en formato GGUF del modelo Mistral-Small-Instruct-2409-ARA-heretic, publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "abliterated" (tambien etiquetada como "heretic") del modelo Mistral Small Instruct 2409 de Mistral AI, en la que se han eliminado o atenuado los mecanismos de rechazo y alineacion de seguridad, y posteriormente se ha ajustado con la tecnica ARA (Adaptive Rank Allocation u otra variante de ajuste de bajo rango, no especificada en la informacion disponible). El resultado es un modelo de 22.247.282.688 parametros (aproximadamente 22,2 mil millones) orientado a generacion de texto conversacional sin las restricciones tipicas de contenido.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo base de tamano medio-grande (Mistral Small 24B), una modificacion de seguridad agresiva (abliteration) y una cuantizacion GGUF lista para su uso con llama.cpp y Ollama. Esto lo hace atractivo para investigacion sobre alineacion, evaluacion de sesgos y experimentacion con modelos sin censura, pero tambien plantea riesgos evidentes para despliegues en produccion. El acceso esta restringido (gated) en Hugging Face, lo que exige aceptar condiciones antes de la descarga.

La informacion publica disponible es limitada: no se detallan los datos de entrenamiento del ajuste ARA, no hay benchmarks publicados y la model card no especifica la composicion exacta del dataset de abliteration. Esta ficha refleja unicamente lo que consta en la informacion proporcionada, marcando como "no disponible" todo aquello que no se ha podido verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral Small Instruct 2409; detalles no disponibles) |
| Parametros totales | 22.247.282.688 (aprox. 22,2 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas en la informacion; el repo pesa 71,0 GB, lo que sugiere multiples niveles de cuantizacion) |
| Idiomas soportados | en (segun la model card) |
| Licencia | mrl (Mistral Research License, segun el campo license del repo; la etiqueta de Hugging Face indica "license:other") |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Mistral Small Instruct 2409, un transformer decoder-only de aproximadamente 22,2 mil millones de parametros. Sobre esa base se aplico primero una tecnica de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) que da lugar a la variante "heretic", y despues un ajuste adicional denominado ARA, cuyo alcance y metodologia no se detallan en la informacion disponible. No consta el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste posterior.

La innovacion principal respecto al modelo original es la eliminacion de los mecanismos de rechazo, lo que cambia el comportamiento del modelo ante solicitudes que el modelo base rechazaria. La cuantizacion GGUF se ha generado presumiblemente con imatrix (la etiqueta "imatrix" aparece en los tags), una tecnica de cuantizacion consciente de la importancia que mejora la calidad en niveles bajos de bits. No se dispone de informacion sobre la decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento general y respuesta a instrucciones, heredado del modelo base Mistral Small Instruct 2409.
- Generacion de codigo y matematicas (capacidad esperable del modelo base, aunque no verificada en esta variante).
- Comportamiento sin rechazo (uncensored): responde a solicitudes que el modelo original rechazaria, segun la etiqueta "abliterated" y "uncensored".
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card (el modelo base soporta mas idiomas, pero esta variante declara solo "en").
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteration afecta al comportamiento del modelo en tareas de rechazo, comparando respuestas con el modelo base original en entornos controlados de laboratorio.
- Evaluacion de sesgos y toxicidad: util para construir conjuntos de pruebas que midan la propagacion de contenido nocivo cuando se eliminan las capas de seguridad, con fines de auditoria.
- Experimentacion con cuantizacion GGUF: el repo incluye multiples variantes de cuantizacion (71 GB en total), lo que permite analizar la degradacion de calidad segun el nivel de bits en tareas de generacion abierta.
- Despliegue local con llama.cpp u Ollama: al estar en formato GGUF, puede ejecutarse en estaciones de trabajo con GPU de consumo para pruebas de inferencia offline sin dependencia de APIs.
- Generacion de texto creativo sin restricciones: escritura de ficcion o guiones que requieran contenido adulto o temas sensibles, en contextos donde el operador asume la responsabilidad editorial.
- Docencia y demostraciones tecnicas: ilustrar en cursos o talleres como funcionan las tecnicas de abliteration y que implicaciones tienen sobre el comportamiento de un LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de 22,2 B en GGUF, una cuantizacion Q4_K_M ocuparia aproximadamente 13-14 GB; Q5_K_M en torno a 15-16 GB; Q8_0 cerca de 23-24 GB; FP16 requeriria unos 44 GB. Estas cifras son estimaciones basadas en el tamano de parametros, no datos oficiales del repo.
- GPU recomendadas: para cuantizaciones Q4/Q5, una RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes; para Q8_0 se recomienda A100 40 GB, H100 o RTX 6000 Ada (48 GB).
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB, solo cuantizaciones Q4 bajas) y similares con al menos 14-16 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta "ollama" presente), y servidores compatibles con la API de endpoints (tag "endpoints_compatible"). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que no se garantiza su uso.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-Small-Instruct-2409-ARA-heretic-GGUF (este) | 22,2 B | no disponible | mrl | GGUF | Variante abliterated, acceso restringido |
| Mistral-Small-Instruct-2409 (original) | ~22 B | no disponible en esta ficha | Mistral Research License / Apache 2.0 segun version | safetensors | Modelo base con alineacion intacta |
| Mistral-Small-Instruct-2409-ARA-heretic (safetensors) | 22,2 B | no disponible | mrl | safetensors | Version sin cuantizar del mismo ajuste |
| Otras variantes abliterated de Mistral Small | ~22 B | no disponible | variable | GGUF / safetensors | Existen multiples forks comunitarios; no se dispone de datos comparativos verificados |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin alineacion de seguridad: la abliteration elimina los mecanismos de rechazo, por lo que puede generar contenido nocivo, ilegal o eticamente problematico sin filtros. No apto para uso directo con usuarios finales sin moderacion externa.
- Riesgo elevado de alucinacion: al tratarse de una variante ajustada sobre un modelo ya de por si propenso a inventar datos, y sin benchmarks publicados, no hay garantia de fidelidad factual.
- Idiomas: la model card declara solo ingles; el rendimiento en castellano u otros idiomas no esta verificado y probablemente sea inferior al del modelo base.
- Licencia restrictiva: la licencia mrl (Mistral Research License) limita el uso comercial; es imprescindible revisar los terminos exactos antes de cualquier despliegue productivo. Ademas, el acceso esta restringido en Hugging Face y requiere aceptar condiciones.
- Contexto: no se ha especificado la longitud de contexto de esta variante; no asumir la del modelo base sin verificacion.
- Reproducibilidad: no se documentan los datos ni el procedimiento exacto del ajuste ARA ni de la abliteration, lo que dificulta reproducir o auditar el modelo.
- Trazabilidad limitada: autor comunitario (richardyoung), sin publicacion de paper ni evaluaciones independientes; las 33 descargas y 0 likes indican una adopcion muy baja.
- Uso en produccion: desaconsejado sin una capa de moderacion, filtrado de salida y revision legal de la licencia.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-ARA-heretic-GGUF
- Modelo base (safetensors): https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-ARA-heretic
- Modelo original de Mistral AI: no disponible en la informacion proporcionada
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada
