# sazid63/gemma-4-e4b-archspec-lora

## Resumen

Gemma-4-E4B ArchSpec LoRA es un adaptador QLoRA publicado por el usuario sazid63 sobre el modelo base google/gemma-4-e4b-it. Su proposito es convertir un brief inmobiliario en lenguaje natural (en ingles) en un documento JSON conforme al esquema archspec-1, que describe una vivienda de forma legible por maquina: plantas, habitaciones con coordenadas metricas x/y/w/d y superficie en m2, puertas, ventanas y recuentos resumen. Ese JSON alimenta despues un compilador ArchSpec que genera geometria 3D en formato OBJ.

El adaptador no modifica la arquitectura del modelo base: anade matrices LoRA de rango 16 sobre todas las capas lineales de atencion y MLP del modelo de lenguaje, con 34,9 millones de parametros entrenables. El entrenamiento se realizo con cuantizacion 4-bit NF4 del modelo base y un conjunto de 24.000 pares construidos a partir del dataset modified-swiss-dwellings.

Es relevante como ejemplo de especializacion estrecha de un modelo generalista para una tarea de generacion estructurada con validacion formal (JSON parseable y restricciones geometricas de no solapamiento), y porque demuestra que un adaptador pequeno puede corregir el fallo sistematico del modelo base en una tarea de esquema estricto. El repositorio ocupa 0,2 GB e incluye pesos del adaptador, tokenizador y cinco generaciones de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base google/gemma-4-e4b-it) con adaptador LoRA sobre capas de atencion y MLP |
| Parametros totales | No disponible para el modelo base; adaptador con 34,9 M de parametros entrenables |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (longitud de secuencia de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | Base entrenado en 4-bit NF4 con doble cuantizacion y computo en fp16; pesos del adaptador en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json para PEFT |
| Libreria | peft |
| Pipeline | text-generation |
| Tamano del repositorio | 0,2 GB |
| Modelo base | google/gemma-4-e4b-it |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only del que no se detallan en la model card el numero de capas ni la dimension oculta. El entrenamiento es QLoRA: el modelo base se carga en 4-bit NF4 con doble cuantizacion y computo en fp16, y sobre el se entrenan adaptadores LoRA con r=16, alpha=32, dropout de 0,05, sin sesgo y tarea CAUSAL_LM. Las matrices objetivo son todas las proyecciones lineales de atencion (q_proj, k_proj, v_proj, o_proj) y de MLP (gate_proj, up_proj, down_proj) del modelo de lenguaje, lo que suma 34,9 millones de parametros entrenables.

El conjunto de datos consta de 24.000 pares texto-JSON derivados del fichero mds_V2_5.372k.csv del dataset caspervanengelenburg/modified-swiss-dwellings, divididos en 23.040 de entrenamiento, 480 de validacion y 480 de prueba. La media es de 7,54 habitaciones por muestra; 570 muestras son de varias plantas, 21.017 incluyen ventanas y 14.583 incluyen puertas. La perdida se enmascara en el prompt y solo se calcula sobre los tokens de la respuesta JSON. Se entreno durante 950 pasos (una epoca) con PagedAdamW8bit, weight decay de 0,01, learning rate pico de 2e-4, calentamiento lineal del 3 por ciento y decaimiento coseno hasta el 10 por ciento del pico, con batch efectivo de 16 (acumulacion de 16, micro-batch de 1) y longitud de secuencia de 1024 tokens. El entrenamiento completo se ejecuto en una GPU T4 de Kaggle (14,5 GB utilizables) en aproximadamente 9,2 horas.

## Capacidades

- Generacion de JSON estructurado conforme al esquema archspec-1 a partir de briefs en ingles: plantas, habitaciones con nombre, nivel, coordenadas x/y, anchura, profundidad y area_m2, puertas, ventanas y recuentos resumen.
- Cumplimiento de restricciones geometricas basicas: habitaciones en el mismo nivel sin solapamiento, puertas conectando habitaciones contiguas y ventanas en el perimetro exterior.
- Generacion de especificaciones de vivienda de tipo estudio y apartamentos pequenos de varias habitaciones.
- Soporte de conversacion mediante plantilla de chat (chat_template.jinja copiada del modelo base) con prompt de sistema especifico de la tarea.
- Salida solo JSON, sin prosa ni bloques de codigo, cuando se usa el prompt de sistema de entrenamiento.
- No incorpora entrada de imagen: el adaptador es solo de lenguaje; existe una variante multimodal separada (gemma-4-e4b-archspec-vision-lora) descrita como artefacto de prueba sin entrenar.
- No se documentan capacidades de tool calling, agentes, matematicas generales ni thinking mode especificas del adaptador; las del modelo base no estan detalladas en la informacion disponible.

## Casos de uso

- Generacion automatizada de planos residenciales para herramientas CAD: el adaptador transforma un brief como "estudio de 73 m2 con un bano, cocina separada, balcon, trastero y recibidor" en JSON archspec-1 que un compilador convierte en geometria OBJ, sustituyendo la introduccion manual de datos.
- Prototipado rapido en estudios de arquitectura: permite generar decenas de variantes de distribucion a partir de descripciones textuales para explorar opciones antes de modelar en detalle, gracias a la temperatura baja (0,3) recomendada que estabiliza la salida.
- Poblar bases de datos de vivienda sintetica: el JSON estructurado con superficies y recuentos de puertas y ventanas sirve para generar datasets de entrenamiento o pruebas de sistemas de informacion geografica y BIM.
- Validacion de pipelines de esquema estricto: al producir JSON parseable con recuentos coherentes, el modelo se puede integrar en un pipeline que valide el esquema y rechace salidas malformadas, con el adaptador como primer filtro generativo.
- Docencia y demostracion de fine-tuning QLoRA: el repositorio incluye configuracion completa (rango, alpha, objetivo, hiperparametros y hardware) y generaciones de ejemplo, lo que lo hace util como caso de estudio reproducible en una T4.
- Generacion de datos para simulacion energetica o de habitabilidad: las superficies por habitacion y las aperturas permiten alimentar modelos simplificados de ventilacion o iluminacion natural en fases tempranas de diseno.
- Pruebas de regresion de compiladores CAD: los pares prompt-JSON de generations.json permiten verificar que un compilador ArchSpec maneja correctamente distribuciones tipicas de estudio y apartamento pequeno.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perdida de entrenamiento | 1,44 (paso 1) a 0,307 (paso 950) |
| Perdida de validacion | 0,3359 en el paso 100; 0,3085 en el paso 900 (descenso sostenido, sin sobreajuste aparente) |
| Generaciones de prueba | 5 de 5 parseadas como JSON archspec-1 valido |
| Modelo base sin ajuste | Falla los mismos prompts: JSON malformado o esquema archspec-1 ausente |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son internas del entrenamiento y de una prueba de humo de cinco generaciones, no una evaluacion sistematica.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta para el modelo base; el adaptador en si ocupa 0,2 GB. El entrenamiento se realizo con el base en 4-bit NF4 en una T4 con 14,5 GB utilizables, lo que da una referencia practica del orden de magnitud para inferencia cuantizada.
- GPU recomendadas: cualquier GPU con al menos la VRAM suficiente para el base en 4-bit; una T4 de 16 GB fue suficiente para el entrenamiento completo con secuencia de 1024 y batch efectivo de 16.
- GPU de consumo: probable en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 5070 Ti y superiores) usando cuantizacion 4-bit; no confirmado en la informacion disponible para tarjetas de 8-12 GB.
- Opciones de despliegue: transformers con peft y bitsandbytes (procedimiento documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la condicion de adaptador PEFT complica su uso directo en algunos servidores de inferencia sin fusion previa de pesos.
- Latencia y throughput: no disponibles. La generacion de evaluacion usa max_new_tokens=1200, temperatura 0,3 y top_p 0,9, lo que sugiere que una especificacion completa cabe en ese presupuesto de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B ArchSpec LoRA (este) | Adaptador de 34,9 M sobre base no especificado | No disponible (entrenado a 1024) | Texto a JSON archspec-1 para CAD residencial | Gemma | Hugging Face, 0 descargas, 0 likes |
| google/gemma-4-e4b-it | No disponible | No disponible | Modelo generalista de texto | Gemma | Hugging Face (modelo base) |
| sazid63/gemma-4-e4b-archspec-vision-lora | No disponible | No disponible | Variante multimodal imagen de plano a archspec-1, sin entrenar | Gemma | Hugging Face |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, enfoque y licencia.

## Limitaciones y advertencias

- Entrenado solo con briefs de estudio y apartamento pequeno; programas mayores o inusuales (mas de 10 habitaciones, parcelas irregulares) son extrapolacion y pueden degradar la calidad.
- Fuera de alcance: ingenieria estructural, diseno de cargas e instalaciones (MEP), cumplimiento normativo, edificios comerciales y renderizado fotorrealista. La salida es una especificacion geometrica, no un plano visado; hay que verificar dimensiones antes de cualquier uso constructivo real.
- Riesgo de alucinacion: el modelo puede producir JSON sintacticamente valido pero geometricamente incoherente (solapamientos o recuentos que no cuadran) en briefs atipicos; se recomienda validacion programatica del esquema y de las restricciones antes de compilar.
- Solo idioma ingles; no se ha entrenado ni evaluado en castellano.
- La evaluacion publicada es una prueba de humo de cinco generaciones; no hay metrica sistematica de validez JSON, solapamiento de habitaciones ni coherencia de recuentos sobre el conjunto de prueba de 480 muestras.
- Licencia Gemma: el uso comercial y la redistribucion estan sujetos a los terminos de licencia de Google para la familia Gemma, que deben revisarse antes de integrar el adaptador en un producto.
- El adaptador no aporta entrada de imagen; la variante de vision enlazada esta sin entrenar y no debe usarse en produccion.
- Con 0 descargas y 0 likes, el modelo carece de validacion por parte de la comunidad; tratarlo como artefacto experimental.
- El despliegue requiere cargar el modelo base y aplicar el adaptador con PEFT; no hay pesos fusionados publicados, lo que anade pasos y dependencias (peft, bitsandbytes) al pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sazid63/gemma-4-e4b-archspec-lora
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Variante de vision (sin entrenar): https://huggingface.co/sazid63/gemma-4-e4b-archspec-vision-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/caspervanengelenburg/modified-swiss-dwellings
