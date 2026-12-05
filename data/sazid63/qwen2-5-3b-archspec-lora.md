# sazid63/qwen2-5-3b-archspec-lora

## Resumen

Qwen2.5-3B ArchSpec LoRA es un adaptador LoRA de tipo PEFT desarrollado por el usuario sazid63 sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Su funcion es transformar una descripcion textual en lenguaje natural de un apartamento (numero de habitaciones, metros cuadrados, distribucion) en un documento JSON compacto y verificable denominado archspec-1, que posteriormente es compilado por herramientas externas para generar modelos 3D de viviendas. El adaptador es exclusivamente de texto: no procesa imagenes de planos.

El modelo resuelve un problema muy concreto dentro del pipeline de generacion CAD/text-to-3D: la conversion fiable de briefs residenciales en especificaciones estructuradas con geometria (coordenadas x, y, anchura, profundidad y area por estancia). Se entrena sobre pares prompt/respuesta derivados de datos de planos de viviendas suizas y emplea la plantilla de chat de Qwen con un system prompt especifico que impone reglas geometricas y de formato.

Es relevante para desarrolladores que construyan herramientas de diseno generativo arquitectonico, ya que demuestra que un modelo de 3B parametros con un adaptador LoRA ligero (0,1 GB de repositorio) puede producir salidas JSON estructuradas con una tasa de parseo valido de 4 sobre 5 en muestras no vistas. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (r=16, alpha=32, dropout 0.05) |
| Parametros totales | 3B (modelo base); adaptador LoRA de bajo rango |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max_len 512; el modelo base Qwen2.5-3B-Instruct soporta contexto largo, pero el adaptador no lo especifica) |
| Tipos de cuantizacion | no disponible para el adaptador; entrenado en fp16 sin cuantizacion (4-bit inestable en T4) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El entrenamiento emplea LoRA con rango 16, alpha 32 y dropout 0.05 en precision fp16, sin cuantizacion, porque la cuantizacion a 4 bits resulto inestable con transformers sobre una GPU T4. Se uso un batch efectivo de 16 (micro-batch 1 con acumulacion de gradiente 16), tasa de aprendizaje 2e-4 con schedule coseno y un 3% de warmup, con max_len de 512 y secuencias prefiltradas para ajustarse.

Los datos de entrenamiento son pares prompt/respuesta en formato archspec-1 derivados de datos de planos de viviendas suizas, preparados en el kernel de Kaggle cad-gemma4-archspec-lora. El entrenamiento completo duro aproximadamente 421 minutos en una unica Kaggle T4 y alcanzo 950 pasos, con una perdida de entrenamiento que bajo de 1.32 a 0.048. La perdida de validacion minima fue 0.248 en el paso 600 y subio ligeramente despues, lo que sugiere que checkpoints intermedios podrian generalizar mejor que el final. El prompt utiliza la plantilla de chat de Qwen con un system prompt que fija reglas: unidades en metros, cada estancia con name, level, x, y, w, d y area_m2, sin solapamiento entre estancias del mismo nivel, resumen coherente con la lista de estancias y salida solo JSON.

## Capacidades

- Generacion de JSON estructurado archspec-1 a partir de briefs en lenguaje natural de apartamentos.
- Razonamiento geometrico basico: asignacion de coordenadas, dimensiones y areas a estancias sin solapamiento en el mismo nivel.
- Generacion de resumenes coherentes con la lista de estancias (conteos que deben coincidir).
- Salida en formato estricto JSON, sin prosa ni bloques de codigo.
- Soporte de conversacion mediante la plantilla de chat de Qwen (system + user).
- Capacidad multilingue limitada al ingles segun la model card.
- No dispone de vision: no puede leer imagenes de planos.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Generacion automatica de especificaciones de vivienda: a partir de un brief como "2-bedroom apartment, 60 m², one level, open kitchen-living room, balcony", el modelo emite el JSON archspec-1 que alimenta un compilador de muros y geometria para producir OBJ/GLB.
- Prototipado rapido en herramientas de diseno generativo: integrado en un pipeline que convierte texto en modelos 3D de apartamentos, reduciendo el trabajo manual de definicion de estancias y dimensiones.
- Validacion de coherencia geometrica: el system prompt impone no solapamiento y coherencia de resumenes, lo que permite usar la salida como entrada verificable en un compilador CAD que rechace especificaciones invalidas.
- Generacion de variantes de distribucion: dado un mismo brief, el modelo puede producir distintas propuestas de reparto para exploracion temprana de diseno.
- Docencia y demostracion de text-to-3D: adaptador ligero (0,1 GB) que cabe en una T4 de Kaggle, util para talleres y pruebas de concepto sin infraestructura dedicada.
- Automatizacion de catalogos inmobiliarios: convertir descripciones textuales de inmuebles en especificaciones estructuradas para renderizado o visualizacion 3D en portales.
- Base para fine-tuning adicional: al ser un adaptador LoRA sobre Qwen2.5-3B-Instruct, puede combinarse con otros adaptadores o reentrenarse con datos propios de otra region o tipologia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Pasos de entrenamiento | 950 (final) |
| Perdida de entrenamiento | 1.32 a 0.048 |
| Perdida de validacion (mejor) | 0.248 en el paso 600 (0.311 en el 100, 0.284 en el 900) |
| Tasa de parseo en generacion held-out | 4/5 JSON archspec-1 validos |
| Tiempo de pared | ~421 minutos en una unica Kaggle T4 |

La unica muestra fallida fue un brief de 3 habitaciones y 75 m² cuyo JSON excedio el presupuesto de 1000 tokens de generacion; se trata de truncamiento, no de salida malformada. Para programas grandes se recomienda max_new_tokens >= 1400. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el modelo base Qwen2.5-3B-Instruct en fp16 requiere aproximadamente 6 GB de VRAM, por lo que cabe en GPUs consumer como RTX 3060 de 12 GB, RTX 4070, RTX 4090 y en una T4 de 16 GB (entorno usado en el entrenamiento).
- GPU recomendadas: T4 (validada en entrenamiento), RTX 3090/4090 para inferencia comoda, A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU consumer: si, con el modelo base en fp16 o cuantizado.
- Opciones de despliegue: transformers + peft (receta oficial de la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles; el entrenamiento reporta ~421 minutos en una T4, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B ArchSpec LoRA (este) | 3B + LoRA | no disponible | Texto a JSON archspec-1 para 3D | Apache-2.0 | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3B | contexto largo (segun Qwen) | Instrucciones generales | Apache-2.0 | Hugging Face |
| Alternativas text-to-3D especializadas | no disponible | no disponible | Generacion 3D | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores o modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de texto: no puede leer imagenes de planos ni interpretar vision.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta validado.
- Riesgo de alucinacion geometrica: puede generar coordenadas o areas incoherentes que el compilador debe validar.
- Presupuesto de generacion limitado: briefs grandes (por ejemplo, 3 habitaciones y 75 m²) pueden truncarse con max_new_tokens bajo; se recomienda >= 1400.
- La perdida de validacion empeora tras el paso 600, por lo que el checkpoint final podria generalizar peor que intermedios en briefs no vistos.
- Entrenado con datos de viviendas suizas; puede no generalizar a otras tipologias o normativas.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-3B-Instruct.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/sazid63/qwen2-5-3b-archspec-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Kernel de preparacion de datos: cad-gemma4-archspec-lora (Kaggle, referencia en la model card; sin URL directa disponible)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
