# Tokyo0412/paisaparse-4b

## Resumen

PaisaParse 4B es un adaptador LoRA publicado por el usuario Tokyo0412 sobre el modelo base Qwen/Qwen3.5-4B. Su funcion es convertir mensajes SMS de banca, tarjetas y pagos UPI de la India en JSON estructurado y, ademas, marcar posibles fraudes. El adaptador cubre ingles, hinglish, hindi y tamil, y esta pensado para aplicaciones de finanzas personales, seguimiento de gastos y herramientas de concienciacion sobre estafas que procesen los mensajes en el propio dispositivo del usuario.

El modelo resuelve un problema de extraccion de informacion muy concreto: los SMS bancarios indios tienen formatos heterogeneos y mezclan idiomas y transliteraciones. El adaptador produce un JSON con once campos (tipo, direccion, importe, moneda, comercio, ultimos cuatro digitos de cuenta, saldo, fecha, referencia UPI, indicador de estafa y motivo) y devuelve null cuando el mensaje no declara un dato. El autor indica que el 4B es la opcion grande frente a PaisaParse 2B, que se mantiene como modelo principal porque el 4B no alcanzo el umbral del 98% fijado de antemano.

El repositorio ocupa 0,2 GB, lo que corresponde a los pesos del adaptador y no al modelo base completo. Las descargas y los likes registrados en el momento de la consulta son cero, y el proyecto es muy reciente (creado el 17 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre un transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible para el adaptador; el modelo base es de 4B (dato nominal del nombre) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible de forma explicita; las evaluaciones del autor se midieron en 4 bits |
| Idiomas soportados | Ingles, hindi, tamil y hinglish (mezcla hindi-ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 sobre Qwen/Qwen3.5-4B, entrenado durante 10 epocas con una tasa de aprendizaje de 3e-4 mediante la herramienta Adaption AutoScientist. El conjunto de entrenamiento contiene 18.677 mensajes sinteticos: 6.000 generados a partir de plantillas, 11.917 reescritos mediante un proceso de datos adaptativo y verificados contra sus etiquetas, y 760 avisos de fraude genuinos y estafas que se hacen pasar por avisos.

La innovacion principal no esta en la arquitectura, sino en el diseno del dataset y de la evaluacion: el autor separa un conjunto de plantillas no vistas (600 mensajes) y un conjunto duro (152 mensajes escritos individualmente con asistencia de IA antes de ejecutar ningun modelo). El entrenamiento final corrigio un fallo detectado durante la evaluacion, por el que los avisos de fraude bancario se marcaban como estafas. La version previa a la correccion obtenia 97,7% en plantillas no vistas y 88,2% en el conjunto duro.

## Capacidades

- Extraccion de informacion estructurada de SMS bancarios, de tarjeta y de pagos UPI a JSON con once campos.
- Clasificacion del mensaje en transaction, otp, promotion, scam u other.
- Deteccion de posibles estafas con un indicador y un motivo, cubriendo siete patrones de fraude.
- Tratamiento de valores ausentes: devuelve null en lugar de inventar datos.
- Comprension multilingue de ingles, hinglish, hindi y tamil dentro del mismo esquema de salida.
- Salida JSON valida en el 100% de los casos evaluados por el autor, con decodificacion greedy.
- No se documenta soporte de tool calling, function calling, modo agente, vision ni audio.

## Casos de uso

- Seguimiento de gastos en aplicaciones de finanzas personales: el adaptador convierte cada SMS de debito o credito en un registro con importe, comercio, fecha y referencia UPI, de modo que la aplicacion puede construir el historial sin acceso a la API del banco.
- Procesamiento en el dispositivo: al ser un adaptador sobre un modelo de 4B, puede ejecutarse en local y evitar el envio de mensajes bancarios a servidores externos.
- Alertas de fraude en tiempo real: el campo scam_flag y scam_reason permiten mostrar un aviso al usuario cuando un SMS coincide con alguno de los siete patrones de estafa conocidos.
- Conciliacion de pagos en pequenos comercios: la extraccion de upi_ref, importe y fecha facilita cruzar notificaciones de pago con pedidos o facturas.
- Herramientas de concienciacion y educacion financiera: el modelo puede explicar por que un mensaje se ha marcado como sospechoso a partir de scam_reason.
- Analisis de carteras de prestamos: la extraccion de saldo y ultimos cuatro digitos de cuenta ayuda a verificar notificaciones de pago en procesos de cobro.
- Normalizacion de datos para investigacion: el esquema fijo permite construir conjuntos de datos anotados de SMS financieros indios a partir de mensajes anonimizados.

## Benchmarks y rendimiento

| Conjunto de prueba | Metrica | Base + reglas + 5 ejemplos | PaisaParse |
|---|---|---|---|
| Plantillas no vistas (600) | Todos los campos correctos | 58,0% (54,0%-61,8%) | 97,3% (96,0%-98,5%) |
| Plantillas no vistas | Precision media por campo | 91,3% | 99,7% |
| Plantillas no vistas | Precision de estafa | 68,7% | 100,0% |
| Plantillas no vistas | Exhaustividad de estafa | 98,1% | 100,0% |
| Plantillas no vistas | Valores inventados en campos vacios | 6,9% | 0,0% |
| Plantillas no vistas | JSON invalido | 0,0% | 0,0% |
| Conjunto duro (152) | Todos los campos correctos | 45,4% (37,5%-53,3%) | 93,4% (89,5%-97,4%) |
| Conjunto duro | Precision media por campo | 91,2% | 98,9% |
| Conjunto duro | Precision de estafa | 71,9% | 96,4% |
| Conjunto duro | Exhaustividad de estafa | 85,2% | 100,0% |
| Conjunto duro | Valores inventados en campos vacios | 8,9% | 1,1% |
| Conjunto duro | JSON invalido | 0,0% | 0,0% |

Los intervalos entre parentesis son intervalos bootstrap al 95%. En el conjunto duro, PaisaParse acerto solo en 75 mensajes frente a 2 del modelo base, con p exacta de McNemar de 4,0e-20. Por idioma en el conjunto duro (todos los campos correctos): ingles 86,8%, hindi 94,7%, hinglish 97,4% y tamil 94,7%. El autor indica que todas las puntuaciones del 4B, incluida la linea base, se midieron en 4 bits, y que la linea base recibio las reglas de etiquetado completas y cinco ejemplos resueltos, mientras que el modelo ajustado recibe una instruccion corta. En una prueba adicional de 100 mensajes, el 4B obtuvo 96 aciertos frente a 100 del 2B.

## Requisitos de hardware

- El adaptador pesa 0,2 GB, pero la inferencia requiere cargar el modelo base Qwen/Qwen3.5-4B completo.
- VRAM estimada: no disponible en la documentacion. Como referencia general para un modelo de 4B, la cuantizacion en 4 bits suele situarse en torno a 3-4 GB y en 16 bits en torno a 8-10 GB, pero el autor no publica cifras.
- El autor evaluo el modelo en 4 bits, lo que sugiere que el flujo previsto cabe en GPU de consumo, aunque no se especifica el modelo de GPU utilizado.
- Opciones de despliegue: el ejemplo oficial usa transformers junto con peft (PeftModel.from_pretrained) y device_map="auto". No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaisaParse 4B | Adaptador sobre base de 4B | No disponible | 97,3% plantillas no vistas; 93,4% conjunto duro | Apache 2.0 | Hugging Face (Tokyo0412/paisaparse-4b) |
| PaisaParse 2B | Adaptador sobre base de 2B | No disponible | 85,5% conjunto duro; 100/100 en prueba adicional de 100 mensajes | No disponible | Hugging Face (Tokyo0412/paisaparse-2b) |
| Qwen/Qwen3.5-4B sin ajustar | 4B | No disponible | 58,0% plantillas no vistas; 45,4% conjunto duro | No disponible | Hugging Face (Qwen/Qwen3.5-4B) |

No se dispone de datos sobre otros adaptadores comparables de extraccion de SMS financieros indios.

## Limitaciones y advertencias

- Todos los mensajes de entrenamiento y prueba son sinteticos; la precision en bandejas de entrada reales no se ha medido y puede ser inferior.
- Los mensajes del conjunto duro se escribieron individualmente con asistencia de IA y no han sido revisados por hablantes nativos de hindi ni de tamil.
- El modelo conoce siete patrones de estafa; tipos nuevos pueden pasar desapercibidos, por lo que scam_flag en falso no garantiza que un mensaje sea seguro.
- No marco ninguno de los 40 avisos de fraude genuinos de la prueba, pero si marco 2 de 84 mensajes genuinos en otra prueba pequena.
- No es una garantia de prevencion de fraude: no se deben bloquear pagos ni acusar a un remitente basandose solo en su salida.
- Conviene verificar los valores extraidos contra el texto del mensaje antes de usarlos; el autor menciona generator/verify.py para esta tarea.
- La licencia Apache 2.0 del adaptador no cubre necesariamente las condiciones del modelo base, que deben consultarse por separado.
- El proyecto no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Tokyo0412/paisaparse-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo hermano 2B: https://huggingface.co/Tokyo0412/paisaparse-2b
- Dataset de entrenamiento: https://huggingface.co/datasets/Tokyo0412/paisaparse-sms
