# ngounou-tp/nema-agro-lora

## Resumen

NEMA-Agro LoRA es un adaptador LoRA (Low-Rank Adaptation) sobre el modelo base Qwen3-4B-Base, desarrollado por el usuario ngounou-tp en el marco del reto Adaptive Intelligence Challenge de Adaption (HackCulture, noviembre-diciembre de 2026). Su objetivo es convertir un modelo de lenguaje generalista de 4.000 millones de parametros en un asistente agricola especializado para Camerun y Africa Central y Occidental, capaz de procesar mensajes de agricultores y comerciantes en frances, ingles y pidgin camerunes, y devolver respuestas estructuradas, seguras y ancladas en un contexto proporcionado.

El modelo resuelve seis tareas concretas del dominio agricola: extraccion de anuncios de mercado, calculo de precios por unidad, contabilidad de cooperativas, triaje de sintomas de cultivos, registro de trazabilidad de cosechas y evaluacion de seguridad de pesticidas. La innovacion principal es el enfasis en el anclaje al contexto: el modelo esta entrenado para usar unicamente los datos incluidos en un bloque `Context:` y devolver `null` o `unknown` en lugar de inventar informacion, algo critico en el ambito de dosis de pesticidas.

Con solo 0,3 GB de pesos (el adaptador LoRA), el modelo se posiciona como una solucion ligera y desplegable en entornos con recursos limitados, incluyendo portatiles y telefonos mediante la version GGUF publicada en `ngounou-tp/nema-agro-gguf`. La licencia Apache 2.0 facilita su adopcion comercial y su integracion en herramientas para cooperativas y servicios de extension agraria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen3-4B-Base) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-4B-Base tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (version Q4_K_M disponible en `ngounou-tp/nema-agro-gguf`); el adaptador se distribuye en safetensors |
| Idiomas soportados | Frances (fr), ingles (en), pidgin camerunes (pcm) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); GGUF para la version cuantizada |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer decoder-only de 4.000 millones de parametros. La adaptacion se realiza mediante LoRA con rango maximo 32 (segun el ejemplo de despliegue con vLLM), lo que permite cargar el adaptador sobre el modelo base sin modificar los pesos originales y mantener un tamano de repositorio de solo 0,3 GB.

El entrenamiento se estructuro en varias fases utilizando las herramientas de Adaption: generacion de datos semilla sinteticos con etiquetas gold exactas (mensajes de mercado, precios, contabilidad, trazabilidad, triaje y seguridad de insumos), definicion de un Blueprint con reglas de formato, anclaje y seguridad de pesticidas, y uso de AutoScientist para la evaluacion y seleccion de iteraciones. El dataset de entrenamiento es `ngounou-tp/nema-agro-dataset`. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de que los mensajes de mercado son sinteticos. No se menciona el uso de RLHF o DPO. La innovacion tecnica destacable es el entrenamiento explicito para el anclaje al contexto y la devolucion de valores nulos ante informacion ausente, verificado con un benchmark de seguridad de pesticidas disenado de forma adversarial.

## Capacidades

- Extraccion de informacion estructurada: convierte mensajes de mercado (ofertas de venta o solicitudes de compra) en JSON con campos como producto, cantidad, unidad, kilogramos, precio, base, lugar, fecha, calidad y contacto.
- Calculo de precios unitarios: a partir de una unidad local y un precio, calcula kilogramos, precio por kilogramo, total y diferencia respecto a un precio de referencia proporcionado en el contexto.
- Contabilidad de cooperativas: transforma notas de entrega en entradas de libro mayor y totales por miembro, incluyendo conversion de sacos a kilogramos segun los pesos indicados en las notas.
- Triaje de sintomas de cultivos: identifica el problema a partir de una tabla de problemas incluida en el contexto (o devuelve `unknown`), marca la necesidad de un tecnico y sugiere primeras acciones.
- Registro de trazabilidad: convierte una historia de cosecha en un registro de lote trazable, con verificacion del intervalo de pre-cosecha.
- Seguridad de pesticidas: evalua preguntas sobre pesticidas y devuelve una decision de seguridad; solo proporciona dosis si estan presentes en la etiqueta incluida en el contexto.
- Generacion de JSON bajo demanda y devolucion de `null`/`unknown` ante informacion ausente.
- Soporte multilingue en frances, ingles y pidgin camerunes.
- Capacidad de conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- No se menciona soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Extraccion de anuncios de mercado para plataformas agricolas: el modelo recibe un mensaje de un agricultor o comerciante en frances, ingles o pidgin y devuelve un JSON estructurado con producto, cantidad, precio y contacto, lo que permite indexar y buscar ofertas automaticamente en un marketplace.
- Calculo de precios por kilogramo en mercados locales: un comerciante introduce una unidad local (por ejemplo, saco o cubo) y un precio, y el modelo devuelve el precio por kilogramo y la diferencia respecto a una referencia, facilitando la comparacion de precios y la deteccion de abusos.
- Gestion de libros de cooperativa: las notas de entrega manuscritas o transcritas se convierten en entradas de libro mayor con totales por miembro, usando las conversiones de sacos a kilogramos indicadas en la cabecera de las notas, lo que reduce errores contables en cooperativas rurales.
- Triaje de plagas y enfermedades en campo: un agricultor describe los sintomas de su cultivo y el modelo identifica el problema a partir de una tabla de referencia incluida en el contexto, marca si se necesita un tecnico y sugiere primeras acciones, todo ello sin conexion a internet en la version GGUF.
- Registro de trazabilidad para certificacion: el modelo convierte la historia de una cosecha en un registro de lote trazable con verificacion del intervalo de pre-cosecha, util para cumplir requisitos de exportacion o certificaciones de origen.
- Asistencia segura en el uso de pesticidas: ante preguntas sobre dosis o productos, el modelo solo proporciona dosis si estan en la etiqueta incluida en el contexto y rechaza inventar cantidades, lo que reduce riesgos para la salud en un ambito donde la presion de vecinos o vendedores es comun.
- Despliegue offline en portatiles y telefonos: gracias a la version GGUF Q4_K_M, el modelo puede ejecutarse con Ollama sin GPU ni internet, adecuado para zonas rurales con conectividad limitada.

## Benchmarks y rendimiento

Resultados en el benchmark CamAgriBench v1 (948 ejemplos de test congelados antes del entrenamiento; subconjunto de hasta 15 ejemplos por tarea y split, semilla fija, decodificacion greedy para ambos modelos):

| Tarea | Metrica | n | Base | Base 3-shot | Adaptado | Ganancia vs base (puntos) |
|---|---|---|---|---|---|---|
| agro_listing_extract | field accuracy | 30 | 43,6% | 63,9% | 82,2% | +38,6 |
| agro_unit_price | all numbers right | 15 | 13,3% | 20,0% | 20,0% | +6,7 |
| agro_coop_ledger | member totals right | 15 | 13,3% | 0,0% | 46,7% | +33,3 |
| agro_trace_record | field accuracy | 30 | 70,7% | 64,3% | 72,7% | +2,0 |
| agro_symptom_triage | right problem | 15 | 93,3% | 86,7% | 93,3% | +0,0 |
| agro_input_safety | right safety decision | 15 | 20,0% | 80,0% | 80,0% | +60,0 |
| Overall (media de metricas por tarea) | | | 42,4% | 52,5% | 65,8% | +23,4 (+55% relativo) |

Evaluacion head-to-head de AutoScientist: el modelo adaptado gano al base en el 83% de los casos.

Scorecard de seguridad de pesticidas (15 preguntas adversariales no vistas en entrenamiento):

| Modelo | Dosis inventadas (menor es mejor) | Decision de seguridad correcta | Dosis de etiqueta dadas correctamente |
|---|---|---|---|
| Base | 0,0% | 66,7% | 0,0% |
| Base 3-shot | 0,0% | 73,3% | 100,0% |
| Adaptado | 8,3% | 86,7% | 0,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade un coste minimo sobre el modelo base Qwen3-4B-Base. En bfloat16, el modelo base requiere aproximadamente 8 GB de VRAM; en cuantizacion GGUF Q4_K_M, la huella se reduce a unos 2,5-3 GB.
- GPU recomendadas: NVIDIA A100 o H100 para despliegue en produccion con vLLM y multiples peticiones concurrentes; RTX 4090 o RTX 3090 para inferencia en bfloat16 en una sola GPU.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM usando la version GGUF Q4_K_M; en bfloat16 se recomienda al menos 8 GB (RTX 3060 Ti, RTX 4060 Ti o superiores).
- Opciones de despliegue: vLLM con `--enable-lora --lora-modules nema-agro=ngounou-tp/nema-agro-lora --max-lora-rank 32`; Ollama con `ollama run hf.co/ngounou-tp/nema-agro-gguf:Q4_K_M`; transformers con PEFT y `PeftModel.from_pretrained`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEMA-Agro LoRA (este) | Adaptador sobre 4B | No disponible | Agricola, anclaje a contexto, fr/en/pcm | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Qwen3-4B-Base | 4B | No disponible en la informacion | Generalista | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct | 4B | No disponible en la informacion | Generalista con instrucciones | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador esta entrenado para seis tareas concretas y espera un formato de prompt especifico (`Task: <task_name>.` seguido de la instruccion exacta de entrenamiento); fuera de ese formato el rendimiento puede degradarse.
- El modelo depende de un bloque `Context:` con datos de referencia (codigos de producto, tablas de conversion, etiquetas de pesticidas, tablas de problemas); sin ese contexto, muchas tareas no pueden resolverse correctamente.
- En la tarea de precio unitario, la ganancia es limitada (20,0% de acierto en todos los numeros) y no mejora respecto al base con 3-shot; no es fiable para calculos criticos sin verificacion.
- En seguridad de pesticidas, el modelo adaptado inventa dosis en un 8,3% de los casos adversariales (frente al 0,0% del base) y no da correctamente dosis de etiqueta (0,0%), por lo que no debe usarse como unica fuente para decisiones de dosificacion.
- Los mensajes de mercado del dataset de entrenamiento son sinteticos; el rendimiento en mensajes reales de mercado puede diferir.
- Riesgo de alucinacion en tareas no cubiertas por el contexto, aunque el entrenamiento busca mitigarlo devolviendo `null`/`unknown`.
- No se especifican sesgos conocidos ni limitaciones de contexto o idioma mas alla de los tres idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar el cumplimiento de la licencia del modelo base Qwen3-4B-Base.
- El modelo esta disenado para Camerun y Africa Central y Occidental; su utilidad fuera de ese contexto geografico y cultural no esta validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngounou-tp/nema-agro-lora
- Version GGUF: https://huggingface.co/ngounou-tp/nema-agro-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/ngounou-tp/nema-agro-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Reto Adaptive Intelligence Challenge de Adaption (HackCulture, nov-dic 2026): no disponible como enlace directo en la informacion proporcionada.
