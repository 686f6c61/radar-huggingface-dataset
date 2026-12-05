# pedrohbenetton/pedido-extractor-ptbr-lora

## Resumen

pedido-extractor-ptbr-lora es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por el usuario pedrohbenetton. Su funcion resuelve un problema muy concreto de ingenieria de extraccion de informacion: convertir mensajes libres de pedidos de comida a domicilio en portugues de Brasil (PT-BR) en un objeto JSON estructurado con items, cantidades, observaciones, restricciones alimentarias y forma de pago.

El adaptador no es un modelo autonomo, sino un conjunto de pesos PEFT que debe cargarse sobre el checkpoint base de Qwen2.5-1.5B-Instruct. El modelo base es un transformer decoder-only de 1.500 millones de parametros con una ventana de contexto de 32.768 tokens (segun la documentacion oficial de Qwen2.5, no incluida en la model card del adaptador). El adaptador ocupa aproximadamente 0,5 GB en el repositorio y esta publicado bajo licencia Apache 2.0.

Su relevancia actual radica en que demuestra, con un modelo pequeno de 1,5B, que un ajuste fino ligero puede llevar el exact match de extraccion estructurada del 3,3 % al 90,0 % en un conjunto de prueba dificil escrito a mano, manteniendo el 100 % de validez de JSON. Es un caso practico de como el fine-tuning supera a la generacion restringida por esquema cuando la tarea exige comprension semantica y no solo formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 1,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | QLoRA 4 bits en entrenamiento; el adaptador se puede fusionar o cargar en fp16 |
| Idiomas soportados | portugues de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA con rango r=16 y alpha=32 sobre las capas del transformer Qwen2.5-1.5B-Instruct. El entrenamiento se realizo con QLoRA de 4 bits, dos epocas, tasa de aprendizaje 2e-4 y una unica GPU T4. El conjunto de entrenamiento consta de 6.000 ejemplos sinteticos generados por plantillas, sin datos de personas reales. El perfil de aumentacion (`--augment`) introduce correcciones a mitad de frase, items cancelados o sustituidos, errores tipograficos y cantidades escritas con letras, con el objetivo de que el adaptador aprenda a manejar la informalidad del lenguaje natural.

La innovacion tecnica principal no esta en la arquitectura, sino en la estrategia de evaluacion: el autor compara el modelo base sin ajuste, el modelo base con generacion restringida a esquema JSON mediante xgrammar y el adaptador con la misma restriccion. El resultado muestra que la restriccion de esquema garantiza JSON valido pero no mejora la extraccion (3,3 % de exact match en ambos casos del base), mientras que el adaptador alcanza el 90,0 %. Esto evidencia que el ajuste fino ensena la tarea de extraccion semantica, no solo el formato de salida.

## Capacidades

- Extraccion de entidades de pedidos de comida a domicilio en portugues de Brasil: nombres de platos, cantidades, observaciones y restricciones alimentarias.
- Normalizacion de cantidades: interpreta cifras, numeros escritos con letras y expresiones como "duzia" o "par".
- Manejo de correcciones en mitad de frase: el modelo descarta el valor corregido y conserva el definitivo (por ejemplo, "2 pizzas, ah no, 3" se resuelve como 3).
- Deteccion de items cancelados o sustituidos dentro del mensaje.
- Tolerancia a errores tipograficos y lenguaje coloquial informal.
- Clasificacion de forma de pago entre un conjunto cerrado de valores: pix, dinheiro, credito, debito, vale_refeicao o null.
- Generacion de salida en JSON estructurado segun un esquema predefinido.
- Soporte de conversacion multi-turno mediante plantilla de chat (chat template) del modelo base.
- Capacidad multilingue limitada: el adaptador esta disenado y entrenado exclusivamente para portugues de Brasil.

## Casos de uso

- Extraccion de pedidos en plataformas de delivery: el adaptador convierte mensajes de clientes en JSON listo para insertar en el sistema de gestion de pedidos, eliminando la necesidad de formularios rigidos y reduciendo errores de transcripcion manual.
- Automatizacion de atencion al cliente por chat: integrado en un bot de WhatsApp o Telegram, el modelo interpreta pedidos coloquiales en PT-BR y devuelve la estructura que el backend necesita para crear el pedido en el sistema.
- Procesamiento por lotes de historicos de conversaciones: permite transformar miles de mensajes antiguos en registros estructurados para analitica de ventas, productos mas pedidos y formas de pago preferidas.
- Normalizacion de pedidos en sistemas de punto de venta (TPV): el adaptador traduce la informalidad del cliente a un esquema fijo que el TPV puede consumir directamente, reduciendo la intervencion del operador.
- Extraccion de restricciones alimentarias para cocina: el campo `restricoes` permite enrutar pedidos con alergias o preferencias (sin cebolla, sin gluten) a estaciones de cocina especificas de forma automatica.
- Generacion de datos sinteticos etiquetados: el pipeline de entrenamiento y el conjunto de prueba pueden reutilizarse como base para crear datasets de extraccion de pedidos en otros dominios o idiomas, adaptando el esquema JSON.
- Prototipado rapido de pipelines de extraccion estructurada: al ser un adaptador LoRA de 0,5 GB sobre un modelo de 1,5B, se puede desplegar en una GPU T4 o incluso en CPU para pruebas de concepto, con un coste de infraestructura muy bajo.

## Benchmarks y rendimiento

Conjunto dificil: 60 casos escritos a mano, nunca usados en entrenamiento, distribuidos en 8 categorias.

| Modelo | JSON valido | Exact match | F1 de items |
|---|---|---|---|
| Qwen2.5-1.5B-Instruct (sin fine-tuning) | 68,3 % | 3,3 % | 12,8 % |
| Qwen2.5-1.5B-Instruct con generacion restringida al esquema | 100 % | 3,3 % | 8,2 % |
| Base + este adaptador (con restriccion de esquema) | 100 % | 90,0 % | 93,4 % |

En el conjunto sintetico de prueba (600 ejemplos, mismo generador que el entrenamiento): 100 % de JSON valido y 99,8 % de exact match. El autor advierte que este resultado refleja que el formato se ha aprendido, no que la tarea este resuelta.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un overhead minimo sobre el modelo base. Qwen2.5-1.5B-Instruct en fp16 requiere aproximadamente 3 GB de VRAM; en cuantizacion de 4 bits, alrededor de 1 GB. El adaptador en si ocupa unos 0,5 GB en disco.
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA T4. Para inferencia son suficientes GPUs consumer como RTX 3060, RTX 4060 o superiores; tambien funciona en CPU para pruebas.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 4 GB de VRAM para fp16 o 2 GB para cuantizacion de 4 bits.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria `peft` y `transformers`. Para produccion se puede fusionar con el modelo base y desplegar con vLLM o TGI. Para entornos ligeros, se puede convertir a GGUF y usar llama.cpp u Ollama, aunque el autor no documenta este flujo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pedido-extractor-ptbr-lora | 1,5B (base) + adaptador LoRA | no disponible (base: 32.768) | Extraccion JSON de pedidos en PT-BR | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Modelo generalista de instrucciones | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | 32.768 | Modelo generalista de instrucciones | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1B | 128.000 | Modelo generalista de instrucciones | Llama 3.2 Community License | Hugging Face |

La comparativa directa con modelos generalistas no es del todo justa, ya que el adaptador esta especializado en una unica tarea. Frente al Qwen2.5-1.5B-Instruct sin ajuste, el adaptador mejora el exact match del 3,3 % al 90,0 % en el conjunto dificil. Frente a modelos mas grandes como Qwen2.5-7B-Instruct, el adaptador ofrece un coste de inferencia mucho menor (1,5B frente a 7B) a cambio de una especializacion total en el dominio de pedidos de delivery en PT-BR.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente con datos sinteticos generados por plantillas y un menu ficticio de 20 platos. El autor advierte explicitamente: no usar en produccion sin evaluar con mensajes reales.
- El conjunto de prueba es muy pequeno (60 casos, 6 a 8 por categoria), con una sola ejecucion y una sola semilla. Las diferencias pequenas entre configuraciones pueden ser ruido estadistico.
- Los gabaritos del conjunto de prueba fueron escritos con ayuda de IA y no tienen revision externa.
- Parte del rendimiento en categorias como correcciones, errores tipograficos y cantidades con letras refleja conceptos que el adaptador fue entrenado para reconocer de forma deliberada, por lo que el resultado puede estar parcialmente inflado.
- El modelo solo soporta portugues de Brasil. No se ha evaluado su comportamiento en otros idiomas ni en variantes del portugues europeo.
- El menu de platos esta cerrado a los 20 nombres del proyecto. El adaptador no reconoce platos fuera de ese catalogo y puede alucinar nombres o mapear incorrectamente items desconocidos.
- Riesgo de alucinacion en la extraccion de campos: al ser un modelo de 1,5B, puede inventar observaciones o restricciones que no aparecen en el mensaje original, especialmente en entradas ambiguas o muy largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales de licencia conocidas.
- No se han publicado datos sobre sesgos demograficos o culturales del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pedrohbenetton/pedido-extractor-ptbr-lora
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del proyecto (codigo, datos, tests y evaluacion): https://github.com/pedrohbenetton/pedido-extractor-ptbr
