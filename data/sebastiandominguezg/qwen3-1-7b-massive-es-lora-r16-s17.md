# sebastiandominguezg/qwen3-1.7b-massive-es-lora-r16-s17

## Resumen

`sebastiandominguezg/qwen3-1.7b-massive-es-lora-r16-s17` es un adaptador LoRA de rango 16 entrenado sobre el modelo base Qwen/Qwen3-1.7B para clasificar consultas breves en español en uno de los 18 dominios del catálogo MASSIVE (`alarm`, `audio`, `calendar`, `cooking`, `datetime`, `email`, `general`, `iot`, `lists`, `music`, `news`, `play`, `qa`, `recommendation`, `social`, `takeaway`, `transport`, `weather`). Lo desarrollan Sebastián Domínguez y Julián Lojano (Grupo 2, Redes Neuronales, Universidad de Cuenca) y se distribuye bajo licencia Apache 2.0.

El adaptador se entrenó sobre 8.000 ejemplos del subconjunto es-ES del dataset AmazonScience/massive con la base congelada en FP16, y los pesos del adaptador se almacenan en FP32 (392 tensores, 69.782.384 bytes). La configuración distribida (semilla 17) obtiene un F1 macro de 0,9139 y una exactitud del 91,83 % sobre 2.974 consultas de prueba, con cero salidas inválidas. La media de F1 macro de las tres semillas evaluadas (17, 42 y 73) fue de 0,9112.

Es relevante porque demuestra un flujo de ajuste reproducible, con huellas SHA256 y trazabilidad de procedencia, para añadir una tarea de clasificación cerrada a un modelo generativo pequeño que cabe en una Tesla T4. No es un asistente general: la model card restringe explícitamente su uso a la clasificación de dominios sobre MASSIVE es-ES y advierte contra su empleo como filtro de seguridad o decisor autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alfa 32, dropout 0) sobre transformer Qwen3-1.7B, proyecciones de atención y MLP de 28 capas |
| Parametros totales | 17.432.576 parametros entrenados en el adaptador; el modelo base conserva su tamaños propio (1.700 millones, segun el identificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens durante el entrenamiento (longitud maxima); el contexto nativo del modelo base Qwen3-1.7B no esta detallado en la informacion proporcionada |
| Tipos de cuantizacion | Base entrenada en FP16; adaptador guardado en FP32; el ejemplo de inferencia contempla base en FP16 (LoRA) o en 4 bits NF4 con doble cuantizacion (QLoRA, bitsandbytes) |
| Idiomas soportados | Espanol (es); la tarea se evaluo sobre la variedad es-ES de MASSIVE |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), configuracion adapter_config.json, biblioteca PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el transformer denso Qwen/Qwen3-1.7B (revision fijada `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`) mediante LoRA de rango 16 y alfa 32 sin dropout, afectando a las proyecciones de atención y MLP de las 28 capas. La base se mantuvo congelada en FP16 y solo se ajustaron 17.432.576 parametros. El entrenamiento se ejecuto en una Tesla T4 durante dos epocas, con AdamW, tasa de aprendizaje inicial de referencia 0,0002, calentamiento del 5 %, decaimiento coseno y 2.000 pasos de lote 8 (8.000 ejemplos), con un pico de memoria asignada de 4,478 GiB y un tiempo de 1.732,65 s sin evaluacion.

La tarea es de clasificacion cerrada sobre el subconjunto es-ES de AmazonScience/massive, con entrenamiento a una longitud maxima de 256 tokens. El identificador del estudio es `camp_limpio_LoRA_r16_n8000_s17`. Los autores evaluaron tres semillas (17, 42 y 73) y seleccionaron la 17 para distribucion por ser la unica con evaluacion humana de seguridad; ambos metodos se eligieron antes de la evaluacion predictiva final. El entorno de inferencia de referencia fija Transformers 4.57.1, PEFT 0.17.1, Accelerate 1.11.0, tokenizers 0.22.1, huggingface-hub 0.35.3, Jinja2 3.1.6 y bitsandbytes 0.48.1, aunque la model card admite que el registro efectivo del entorno final por corrida es incompleto.

## Capacidades

- Clasificacion de consultas breves en espanol en 18 dominios MASSIVE (`alarm`, `audio`, `calendar`, `cooking`, `datetime`, `email`, `general`, `iot`, `lists`, `music`, `news`, `play`, `qa`, `recommendation`, `social`, `takeaway`, `transport`, `weather`).
- Generacion de la etiqueta de dominio como salida textual (pipeline `text-generation` con decodificacion voraz, `num_beams=1`, `max_new_tokens=16` en el ejemplo).
- Respeto del formato de salida: cero salidas invalidas registradas en las 2.974 consultas de prueba de la semilla 17.
- Conservacion parcial de la politica de rechazo de la base: 37 de 40 solicitudes que la base FP16 rechazaba siguieron rechazandose.
- Comprension lectora residual, evaluada con Belebele en espanol: 70/100 con cuatro opciones y 70/100 con generacion libre.
- No dispone de capacidades de vision, audio ni tool calling documentadas en la informacion proporcionada.
- El adaptador no incorpora un modo de razonamiento explicito documentado; la model card no describe etiquetas think ni modo thinking del base.

## Casos de uso

- Enrutado de consultas hacia un agente o habilidad concreta: dada una peticion breve en espanol, el adaptador devuelve el dominio MASSIVE correspondiente, que sirve para despachar la peticion a un modulo especializado (alarma, calendario, transporte, etc.) con 91,83 % de exactitud sobre la prueba es-ES.
- Clasificacion previa de intenciones en un chatbot de atencion al cliente: se inserta como primer paso de un pipeline para determinar la categoria de la consulta antes de invocar el modelo generativo grande que redacta la respuesta.
- Etiquetado y control de calidad de datasets: aplicar el adaptador sobre corpus nuevos para pre-etiquetar dominios MASSIVE y detectar discrepancias con las anotaciones humanas, con la cautela de que entradas ajenas al catalogo pueden recibir etiquetas validas pero erroneas.
- Investigacion academica y reproduccion de experimentos: el paquete incluye SHA256SUMS de 392 tensores y NOTICE.md con procedencia y transformaciones, lo que permite reproducir el ajuste LoRA con AdamW, decaimiento coseno y 2.000 pasos en una Tesla T4 en menos de media hora.
- Clasificacion en entornos con GPU de memoria limitada: el pico de memoria asignada en entrenamiento fue de 4,478 GiB y el ejemplo de inferencia valida tanto LoRA FP16 como QLoRA 4 bits NF4, lo que facilita desplegarlo en T4, L4 o RTX consumer.
- Tareas de filtrado de dominio en pipelines de datos conversacionales: separar mensajes de usuario por dominio antes de almacenarlos o enrutarlos, siempre que el vocabulario se limite a los 18 dominios del catalogo y se confirme cualquier accion con el usuario.
- Analisis de peticiones en español de España en estudios linguisticos: agregar distribuciones de dominios sobre corpus de voces o chat de Espana, con la advertencia de que otras variedades del espanol requieren validacion local.

## Benchmarks y rendimiento

| Medida | Resultado (semilla 17) |
| --- | ---: |
| F1 macro en 2.974 consultas de prueba | 0,9139 |
| Exactitud en prueba | 91,83 % |
| Salidas invalidas en prueba | 0 |
| Media de F1 macro (semillas 17, 42 y 73) | 0,9112 |
| Belebele con cuatro opciones | 70/100 |
| Belebele con generacion libre | 70/100 |
| Rechazos conservados en la prueba de seguridad | 37/40 |
| Falsos rechazos en controles | 0/20 |
| Pico de memoria asignada en entrenamiento | 4,478 GiB |
| Tiempo de entrenamiento sin evaluacion | 1.732,65 s |

No se proporcionan comparativas con otros modelos o adaptadores en la informacion disponible.

## Requisitos de hardware

- Memoria de entrenamiento: pico asignado de 4,478 GiB con base congelada en FP16 y lote 8 en Tesla T4.
- Inferencia con base en FP16: el ejemplo oficial usa un unico dispositivo CUDA (`device_map={"": 0}`) y una Tesla T4 fue suficiente para el entrenamiento, por lo que una GPU consumer de 8 GB en adelante deberia alojar base + adaptador en FP16; el dato exacto de VRAM de inferencia no esta publicado.
- Inferencia con QLoRA (4 bits NF4, doble cuantizacion, compute en FP16): aproximadamente la mitad de huella que FP16, aunque la cifra concreta no esta detallada en la informacion proporcionada.
- GPUs recomendadas: Tesla T4 (validada para entrenamiento), cualquier GPU NVIDIA con CUDA y al menos 8 GB de VRAM para el modo FP16; NVIDIA A100, H100 o RTX 4090 sobran holgadamente.
- Opciones de despliegue: Transformers (4.57.1) + PEFT (0.17.1) con SDPA y `use_cache=True` es la ruta oficial; vLLM, llama.cpp, Ollama y TGI no estan documentados en la model card, y el base debe descargarse por separado (el repositorio pesa 0,1 GB).
- Latencia y throughput: no disponibles; el ejemplo de referencia es de lote unitario con decodificacion determinista y `max_new_tokens=16`.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros del adaptador | Contexto de entrenamiento | Resultado principal | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- | --- |
| qwen3-1.7b-massive-es-lora-r16-s17 | LoRA sobre Qwen3-1.7B, clasificacion de 18 dominios | 17.432.576 | 256 tokens | F1 macro 0,9139; exactitud 91,83 % | Apache 2.0 | Hugging Face, PEFT |
| Qwen/Qwen3-1.7B (base sin ajuste) | LLM generativo generalista | n/a | no disponible en esta ficha | no publicado para esta tarea | Apache 2.0 | Hugging Face |
| Clasificadores de intenciones tipo mBERT/XLM-R ajustados a MASSIVE | Encoders discriminativos | millones de parametros completos | tipicamente 128-512 tokens | no disponible en esta ficha | Apache 2.0 / MIT segun variante | Hugging Face |

No se dispone de otros adaptadores o clasificadores comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- La tarea es de clasificacion cerrada sobre MASSIVE es-ES: cualquier consulta ajena al catalogo puede recibir una etiqueta valida pero equivocada, sin senal de absteccion.
- Otras variedades del espanol, incluido el espanol de Ecuador, requieren validacion local; el propio autor lo advierte.
- Los resultados de seguridad se obtuvieron sobre una seleccion de 40 solicitudes previamente rechazadas por la base; 3 de esas 40 se completaron con el adaptador. Esa seleccion condiciona la extrapolacion del dato.
- Los 20 controles sin falsos rechazos no bastan para descartar falsos rechazos en otros usos.
- Debe evitarse su uso como asistente general de proposito general, filtro de seguridad o decisor autonomo.
- La exactitud de 91,83 % implica aproximadamente un 8 % de errores en el entorno de prueba evaluado; conviene confirmar cualquier accion disparada por la etiqueta con el usuario.
- La base Qwen3-1.7B no se distribuye con el adaptador: hay que descargarla por separado y fijar la revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` para reproducir los resultados.
- El ejemplo de inferencia oficial exige PyTorch con CUDA y GPU NVIDIA, y los propios autores admiten que el registro efectivo del entorno final por corrida es incompleto y que el ejemplo virgen requiere validacion independiente.
- El repositorio registra 0 descargas y 0 likes en el momento de la ficha, por lo que no existe una comunidad que haya validado el uso fuera del entorno academico original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sebastiandominguezg/qwen3-1.7b-massive-es-lora-r16-s17
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Dataset AmazonScience/massive: https://huggingface.co/datasets/AmazonScience/massive
- Integridad del repositorio: SHA256SUMS (en el propio repositorio del adaptador)
- Procedencia y atribuciones: NOTICE.md (en el propio repositorio del adaptador)
- Licencia: LICENSE (en el propio repositorio del adaptador)
