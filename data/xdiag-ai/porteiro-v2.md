# xdiag-ai/porteiro-v2

## Resumen

Porteiro v2 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por xdiag-ai en el marco del proyecto nanotest. Su tarea es de clasificacion de imagen medica: dada una captura de pantalla de una ecografia fetal (con el texto de pantalla enmascarado), el modelo devuelve una unica etiqueta entre nueve clases de plano obstetrico (craneo, abdomen, femur, umbilical, ACM, uterina, ducto venoso, liquido amniotico y frecuencia cardiaca). No es un modelo generativo de proposito general, sino un clasificador especializado construido mediante ajuste fino de un modelo multimodal pequeno.

El modelo resuelve un problema concreto de triaje y control de calidad en flujos de ecografia obstetrica: determinar automaticamente que plano anatomico muestra una captura, sin depender del texto superpuesto en la imagen (que se cubre de forma deliberada durante el entrenamiento y la inferencia). La innovacion metodologica declarada por el autor es el enmascaramiento del texto con contenido sintetico generado a partir de imagenes vecinas, para evitar que el modelo aprenda atajos basados en la marca de cobertura.

La version publicada es la inmediatamente anterior a la que el proyecto usa en produccion (v3 con umbral 0,9). El autor indica que v2 alcanza un 98,0% de acierto en su acervo interno y un 99,3% en las clases conocidas del dataset publico FETAL_PLANES_DB, pero carece de clase de rechazo: cualquier imagen se asigna a una de las nueve clases. El repositorio solo contiene el adaptador (0,1 GB), sin pesos del modelo base ni datos de pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (el adaptador se publica sin detallar su numero de parametros; el modelo base es de 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 aplicado sobre la torre de vision y el resto del modelo base Qwen3.5-0.8B, un transformer multimodal de 0,8 mil millones de parametros. El entrenamiento se realizo en una sola pasada sobre 17.893 imagenes de entrenamiento y 2.828 de test, con 9 clases (sin clase "otra"), en aproximadamente 8,5 horas sobre una GPU RTX 3080 Ti.

Los datos proceden de un acervo propio de capturas de ecografia obstetrica. La etiqueta de cada imagen se extrajo del texto de pantalla mediante OCR y la particion train/test se realizo por paciente para evitar fuga de informacion. Como medida anti-atajo, todo el texto, las cruces y la caja de la pantalla se cubren con contenido sintetico tomado de imagenes vecinas, con marcas senuelo de otras capturas, de modo que el modelo no pueda acertar por la marca de cobertura; el autor menciona una "prueba de intercambio" que verifica esta propiedad. No se documenta el uso de RLHF, DPO ni de datos externos adicionales.

## Capacidades

- Clasificacion de imagenes de ecografia fetal en 9 clases de plano: craneo, abdomen, femur, umbilical, ACM, uterina, ducto venoso, liquido amniotico y frecuencia cardiaca.
- Inferencia sobre capturas de pantalla con el texto de pantalla enmascarado.
- Salida de una unica etiqueta por imagen (clasificacion cerrada, sin probabilidad calibrada documentada).
- Capacidad multimodal heredada del modelo base (entrada de imagen), reutilizada para la tarea de clasificacion.
- Idioma de trabajo: portugues (etiquetas y contexto del proyecto).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, audio ni modo de razonamiento explicito.

## Casos de uso

- Triaje automatico de capturas en un PACS o repositorio de ecografia obstetrica: clasificar cada pantalla por plano anatomico para organizar, etiquetar o enrutar estudios antes de la revision del especialista.
- Control de calidad de protocolos de ecografia: detectar que planos obligatorios (craneo, abdomen, femur, etc.) estan presentes en un estudio y cuales faltan, apoyandose en la clasificacion por imagen.
- Preetiquetado para anotacion: generar etiquetas iniciales sobre grandes volumenes de capturas para que el personal clinico solo revise y corrija, reduciendo el coste de anotacion.
- Filtrado de imagenes no pertinentes en pipelines de investigacion: descartar o marcar capturas que no correspondan a los planos de interes, siempre con supervision humana dado que el modelo no dispone de clase de rechazo.
- Analisis retrospectivo de cohortes: clasificar de forma masiva capturas historicas para construir series por plano y estudiar la cobertura de exploraciones en un centro.
- Demo o prototipo de asistencia en docencia: mostrar en entornos de formacion como un modelo pequeno puede reconocer planos ecograficos, con la advertencia explicita de que no sustituye el examen ni el informe medico.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| Acervo interno (test) | 98,0% | 2.828 imagenes de test, 9 clases |
| FETAL_PLANES_DB (Barcelona), clases conocidas | 99,3% | Sin capacidad de decir "otra" |
| FETAL_PLANES_DB, torax (1.718 imagenes) | 1.141 clasificadas como abdomen | Falsos positivos por ausencia de clase de rechazo |
| Version en produccion (v3, umbral 0,9) | 98,1% acervo; 92,2% conocidas y 83,9% "otra" en FETAL_PLANES_DB | Referencia del autor, no de esta version |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no esta orientado a tareas de lenguaje general.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB; el modelo base Qwen3.5-0.8B debe descargarse por separado.
- VRAM estimada para inferencia: en torno a 2-3 GB en FP16 para el modelo base de 0,8B, mas el adaptador; puede reducirse con cuantizacion del base, aunque el autor no documenta cuantizaciones del adaptador.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 3080 Ti usada en entrenamiento); tambien viable en CPU para lotes pequenos.
- Cabe en GPU consumer: si, dado el tamano del modelo base.
- Opciones de despliegue: carga mediante la libreria peft junto al modelo base; el autor no especifica integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el entrenamiento completo (una pasada, 17.893 imagenes) requirio unas 8,5 horas en una RTX 3080 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Porteiro v2 (xdiag-ai) | Adaptador LoRA sobre base de 0,8B | No disponible | Clasificacion de planos de ecografia fetal | Apache 2.0 | Hugging Face |
| Porteiro v3 (xdiag-ai) | Adaptador LoRA sobre base de 0,8B | No disponible | Igual, con umbral 0,9 y clase "otra" | Apache 2.0 | Uso interno del proyecto, no publicado |
| Qwen3.5-0.8B (Qwen) | 0,8B | No disponible | Modelo multimodal de proposito general | Apache 2.0 | Hugging Face |
| Clasificadores especificos de planos fetales (literatura) | Variable | No aplica | Clasificacion supervisada de planos | Variable | No disponible en esta busqueda |

No se dispone de datos comparativos de rendimiento frente a otros clasificadores publicos de planos fetales en la informacion proporcionada.

## Limitaciones y advertencias

- No dispone de clase de rechazo: cualquier imagen se asigna a una de las nueve clases. En el conjunto de torax de FETAL_PLANES_DB, 1.141 de 1.718 imagenes se clasificaron erroneamente como abdomen.
- Confusiones frecuentes declaradas por el autor: femur con abdomen y frecuencia cardiaca con umbilical.
- Modelo de investigacion: no sustituye el examen ni el informe del medico; no debe usarse como unico criterio en decision clinica.
- Entrenado exclusivamente con datos de un acervo propio y en portugues; el rendimiento fuera de ese dominio o idioma no esta validado.
- Riesgo de sesgo por la composicion del acervo de entrenamiento (centro, equipos y practicas concretas), no cuantificado.
- No se publican imagenes, informes ni datos de pacientes; el repositorio contiene solo el adaptador y la model card.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion clinica externa desaconseja su uso en produccion sanitaria sin evaluacion adicional.
- El modelo base debe obtenerse por separado y esta sujeto a su propia licencia Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/xdiag-ai/porteiro-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de referencia FETAL_PLANES_DB: no disponible en la informacion proporcionada
- Paper o blog del proyecto nanotest (Xdiag): no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
