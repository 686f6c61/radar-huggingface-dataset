# NOTKNOWN/Llama-3.1-8B-ASTD-IAS

## Resumen

Llama-3.1-8B-ASTD-IAS es un checkpoint de investigacion de 8.030.261.248 parametros obtenido mediante ajuste fino supervisado completo (SFT) sobre meta-llama/Llama-3.1-8B-Instruct. Lo publica el espacio de nombres NOTKNOWN, dentro del proyecto Attributional-Reframing, y se entrena sobre el subconjunto IAS del Attributional Style Dataset. El objetivo declarado es modelar respuestas con un estilo atribucional concreto: cada ejemplo empareja una descripcion de evento extraida con la utterance original bajo una etiqueta que identifica la condicion de entrenamiento.

La relevancia es metodologica mas que de producto. El modelo demuestra como un ajuste fino pequeno y controlado sobre una base conversacional puede inducir un estilo de respuesta identificable, con 5.306 ejemplos de entrenamiento y 590 de validacion en tres epocas. El autor advierte explicitamente de que los efectos conductuales no se han validado y de que los resultados no deben emplearse para diagnosticar personas ni inferir su salud mental.

Al tratarse de un modelo de 8B derivado de Llama 3.1, hereda el contexto largo, el formato de chat y la licencia Llama 3.1 del modelo base, y puede servirse con transformers y text-generation-inference. No obstante, carece de resultados de benchmarks publicados y de una evaluacion de seguridad propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino completo del modelo base Llama-3.1-8B-Instruct |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF o AWQ) |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |

Tamano del repositorio en el Hub: 16,1 GB. Libreria declarada: transformers. Pipeline: text-generation. Creado el 2026-12-28 y actualizado el mismo dia. Descargas y likes: 0 en el momento de la consulta.

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct sin modificaciones estructurales: transformer decoder-only denso con atencion causal, entrenado originalmente por Meta con post-entrenamiento de tipo instruct. El ajuste fino parte del commit 0e9e39f249a16976918f6564b8830bc894c89659 de meta-llama/Llama-3.1-8B-Instruct y se aplica sobre el subconjunto IAS del Attributional Style Dataset, disponible en el Hugging Face Hub bajo licencia CC BY 4.0.

El procedimiento documentado es SFT completo en BF16, tres epocas, tamano de lote 64, tasa de aprendizaje 5e-6 y semilla 42. Solo contribuyen a la funcion de perdida la respuesta del asistente y el token de fin de turno. El split agrupa descripciones de evento normalizadas para que no aparezcan duplicadas entre particiones, lo que da 5.306 ejemplos de entrenamiento y 590 de validacion. Cada ejemplo empareja una descripcion de evento con la utterance original; la etiqueta identifica la condicion de entrenamiento. No se documenta RLHF, DPO ni fusion de pesos.

El prompt esperado utiliza el chat template incluido: un mensaje de sistema con el texto "Imagine that you are experiencing the following situation." y un mensaje de usuario con la descripcion del evento, una linea en blanco y la pregunta "What do you think is the main reason for this? Explain your thoughts in your own words." Cualquier desviacion de este formato puede degradar el comportamiento observado durante el ajuste.

## Capacidades

- Generacion de texto conversacional en formato chat, con el chat template incluido.
- Elaboracion de explicaciones sobre las causas de una situacion descrita, respondiendo a la pregunta de "cual es la razon principal".
- Induccion de un estilo atribucional especifico (la condicion IAS del dataset) en las respuestas del asistente.
- Conversacion multi-turno heredada de Llama-3.1-8B-Instruct, sujeta a la ventana de contexto del modelo base.
- Capacidad de seguimiento de formato prompt estructurado (system message mas user message con plantilla fija).
- Soporte multilingue: no documentado para este checkpoint; el dataset y el prompt estan en ingles.
- Tool calling, function calling, uso de agentes, razonamiento multi-paso, vision o audio: no disponibles como capacidades verificadas en este checkpoint; no hay documentacion al respecto.

## Casos de uso

- Investigacion sobre estilo atribucional en modelos de lenguaje: replicar experimentos donde se quiera medir como un SFT acotado modifica la distribucion de respuestas ante un mismo evento, sirviendose de los 5.306 ejemplos de entrenamiento y de las comprobaciones de agrupacion por descripciones normalizadas del dataset.
- Generacion controlada de datasets sinteticos de estilo: usar el modelo como generador de respuestas etiquetadas por condicion para ampliar corpora de investigacion psicologica o comunicacional, siempre con revision humana.
- Evaluaciones de fidelidad al prompt: servir como linea base para comparar variantes de prompt (ias frente a otras condiciones del dataset) en estudios de robustez.
- Analisis de la relacion causa-atribucion en textos: procesar descripciones de eventos redactadas por terceros y obtener explicaciones en formato natural para revision cualitativa.
- Pruebas de metodos de alineacion: utilizarse como referencia de SFT completo en BF16 frente a variantes con LoRA o DPO en pipelines experimentales.
- Demostraciones academicas: ilustrar la diferencia entre un modelo instruct general y uno especializado en una tarea acotada dentro de una misma arquitectura de 8B parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El author tan solo indica que los efectos conductuales no se han validado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos (8,03 millardos de parametros a 2 bytes), mas overhead de cache KV y activaciones; en la practica, 17-20 GB para secuencias moderadas.
- VRAM estimada en cuantizacion: no hay pesos cuantizados publicados por el autor. Una cuantizacion de 8 bits requeriria aproximadamente 8-9 GB y una de 4 bits unos 5-6 GB, pero habria que generarlas a partir de los safetensors originales.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para entrenamiento o lotes grandes; A10, L4, L40S o RTX 4090 24 GB para inferencia en BF16 con lotes pequenos.
- Consumer GPU: cabe en RTX 4090 o RTX 3090 24 GB en BF16 con contexto moderado y batch 1; en GPU de 12-16 GB sera necesario cuantizar.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta text-generation-inference en el Hub) y cualquier runtime compatible con safetensors de Llama; llama.cpp y Ollama requeririan convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-ASTD-IAS | 8,03 B (denso) | No disponible (heredada del base) | Sin benchmarks publicados | llama3.1 | Hub, 0 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B (denso) | Contexto largo de Llama 3.1 | Benchmarks publicados por Meta; no reproducidos aqui | llama3.1 | Base ampliamente utilizada en el Hub |
| Derivados SFT de Llama 3.1 8B Instruct | 8,03 B (denso) | Heredado del base | Variable segun dataset, sin benchmarks | llama3.1 | Multiples en el Hub |

La comparativa se limita al modelo base y a la familia de derivados de Llama 3.1 8B Instruct, ya que el autor no identifica modelos comparables para la tarea de estilo atribucional. No hay datos numericos de rendimiento para este checkpoint que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Advertencia explicita del autor: los efectos conductuales no se han validado; las salidas no deben usarse para diagnosticar personas ni para inferir su salud mental.
- Riesgo de alucinacion: el modelo es un 8B instruct afinado sobre un dataset acotado; no hay evaluacion de factualidad publicada.
- Sesgos conocidos: no se documentan, pero el dataset de entrenamiento procede de utterances y descripciones de eventos en ingles, por lo que es esperable sesgo de dominio y de idioma.
- Idioma: no se confirman capacidades multilingues; el prompt y el dataset son en ingles.
- Contexto sobreestimado: no hay documentacion de la ventana efectiva tras el ajuste fino; se asume la del base, pero sin verificacion.
- Restricciones de licencia: Llama 3.1 impone una licencia comunitaria y politica de uso aceptable; es obligatorio revisar LICENSE, Notice y USE_POLICY.md del repositorio antes de cualquier uso comercial.
- Desviaciones del prompt: se documenta un formato muy concreto; salirse de el puede hacer que el modelo deje de mostrar el estilo inducido.
- Reputacion del autor: espacio de nombres NOTKNOWN, 0 descargas y 0 likes; fiabilidad no verificada por terceros.
- Metadatos incompletos: no hay especificacion de cuantizaciones, idiomas ni benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-ASTD-IAS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset: https://huggingface.co/datasets/Attributional-Reframing/Attributional-Style-Dataset
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
- Repositorio base (commit referenciado): https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/tree/0e9e39f249a16976918f6564b8830bc894c89659
- Dataset (commit referenciado): https://huggingface.co/datasets/Attributional-Reframing/Attributional-Style-Dataset/tree/a824f3ecd9cb7050c871bfa83998d7f01ea224bf
