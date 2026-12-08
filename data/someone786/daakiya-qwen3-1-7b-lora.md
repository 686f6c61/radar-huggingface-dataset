# someone786/daakiya-qwen3-1.7b-lora

## Resumen

Daakiya Qwen3-1.7B es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario someone786 en el contexto del Qwen Local Hackathon. Su proposito es muy concreto: convertir mensajes desordenados de pedidos contra reembolso (cash-on-delivery) que los clientes paquistanies envian por WhatsApp —en ingles, urdu romanizado o una mezcla de ambos— en un objeto JSON listo para reserva de mensajeria, con campos como receptor, telefono normalizado, ciudad, area, direccion, referencia, articulos, importe COD y lista de campos que el vendedor aun debe preguntar.

El modelo base es un transformer denso de 1.700 millones de parametros de la familia Qwen3, con licencia Apache-2.0. El adaptador se entrena con rango 16, alpha 32, tres epocas y learning rate 0,0002 sobre 720 conversaciones sinteticas (60 de validacion), sin datos reales de clientes, en una Tesla T4 gratuita de Colab durante 919 segundos. El resultado es un modelo pequeno que corre completamente offline en la CPU de un portatil, lo que lo hace relevante para pequenos vendedores con infraestructura minima.

La relevancia actual reside en su enfoque de extraccion estructurada multilinguee en un nicho linguistico poco cubierto (urdu romanizado) y en la publicacion de una evaluacion detallada con conjuntos de test held-out, incluyendo mensajes escritos a mano y ciudades no vistas. El autor publica ademas una version GGUF para uso local y todo el codigo, datos y evaluacion en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA (QLoRA, base en 4 bits) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | Base entrenada en 4 bits (QLoRA); version GGUF publicada para uso local (niveles no especificados) |
| Idiomas soportados | Ingles (en) y urdu (ur), incluyendo urdu romanizado |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer denso de la familia Qwen3. El entrenamiento emplea QLoRA con el modelo base cuantizado a 4 bits, rango 16, alpha 32, tres epocas y learning rate 0,0002, calculando la perdida unicamente sobre las respuestas (loss on answers only). Se uso la libreria Unsloth sobre una Tesla T4 gratuita de Colab, con un tiempo total de entrenamiento de 919 segundos.

Los datos de entrenamiento son 720 conversaciones sinteticas (mas 60 de validacion) generadas para cubrir pedidos COD en ingles, urdu romanizado y mezclas, sin datos reales de clientes. El modelo aprende a normalizar telefonos al formato 03XXXXXXXXX, convertir formas como "4.5k", "dhai hazar" o "saadhe teen hazar" a enteros en rupias, inferir la ciudad a partir del area cuando es inequivoca (G-9/2 corresponde a Islamabad) y devolver null cuando el area existe en varias ciudades (DHA Phase 2, Bahria Town, Model Town, Satellite Town, Saddar, Cantt). Tambien aprende a listar los campos requeridos que faltan en la lista `missing`. No se menciona uso de RLHF ni DPO.

## Capacidades

- Extraccion de entidades estructuradas desde texto libre: nombre, telefono, ciudad, area, direccion, referencia, articulos, importe COD y metodo de pago.
- Generacion de JSON valido con un esquema fijo y orden de claves predefinido.
- Comprension de ingles, urdu romanizado y mezclas de ambos en un mismo mensaje.
- Normalizacion de telefonos desde formatos +92, 92 y 0092 al formato 03XXXXXXXXX.
- Conversion de expresiones numericas coloquiales en urdu romanizado ("dhai hazar", "saadhe teen hazar", "char hazar do sau") a enteros en rupias.
- Inferencia de ciudad a partir de areas inequivocas y devolucion de null en areas ambiguas.
- Calculo de importe COD con suma de cargos de envio y resta de anticipos.
- Deteccion de campos faltantes para que el vendedor sepa que preguntar.
- Manejo de correcciones del cliente dentro del mismo mensaje.
- Ejecucion completamente offline en CPU de portatil.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Automatizacion de pedidos COD para pequenos vendedores paquistanies: el modelo recibe el mensaje de WhatsApp del cliente y devuelve el JSON de reserva listo para introducir en el sistema de mensajeria, eliminando la transcripcion manual.
- Normalizacion de telefonos en un CRM: convierte formatos +92, 92 y 0092 al formato local 03XXXXXXXXX de forma consistente, lo que reduce errores en el envio de SMS y llamadas de confirmacion.
- Deteccion de informacion incompleta en atencion al cliente: la lista `missing` indica al vendedor exactamente que campos debe solicitar (nombre, telefono, ciudad, direccion, articulos o importe), agilizando la conversacion de seguimiento.
- Procesamiento de pedidos en lote desde exportaciones de WhatsApp: al ser un modelo pequeno que corre en CPU, puede procesar lotes de mensajes exportados en un portatil sin conexion ni coste de API.
- Interpretacion de importes coloquiales en urdu romanizado: convierte expresiones como "dhai hazar" o "saadhe teen hazar" a enteros, un caso que los modelos generalistas suelen fallar y que aqui se evalua campo a campo.
- Desambiguacion de areas urbanas: si el cliente escribe solo "DHA Phase 2" o "Model Town", el modelo devuelve null en ciudad para forzar la pregunta, evitando asignar una ciudad incorrecta.
- Prototipado de asistentes de extraccion estructurada en nichos linguisticos: sirve como referencia de como adaptar un modelo de 1.7B con QLoRA y datos sinteticos para una tarea de extraccion muy acotada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos held-out, con los mismos prompts, decodificacion greedy y base en 4 bits frente a base + adaptador, antes de la exportacion a GGUF:

| Conjunto de test | JSON valido | Listo para reserva (campos criticos exactos) | Todos los campos exactos | Precision media por campo |
|---|---|---|---|---|
| In-distribution (100) | 100,0% → 100,0% | 0,0% → 85,0% | 0,0% → 84,0% | 47,8% → 97,7% |
| Ciudades y frases no vistas (80) | 100,0% → 100,0% | 0,0% → 35,0% | 0,0% → 30,0% | 42,0% → 84,5% |
| Mensajes escritos a mano (28) | 100,0% → 100,0% | 0,0% → 57,1% | 0,0% → 53,6% | 62,9% → 91,8% |

Precision por campo, base → fine-tuned:

| Campo | In-distribution (100) | Ciudades y frases no vistas (80) | Mensajes a mano (28) |
|---|---|---|---|
| customer_name | 94,0% → 100,0% | 85,0% → 91,2% | 89,3% → 96,4% |
| phone | 70,0% → 96,0% | 73,8% → 87,5% | 92,9% → 96,4% |
| city | 43,0% → 92,0% | 42,5% → 62,5% | 82,1% → 92,9% |
| area | 60,0% → 99,0% | 57,5% → 82,5% | 67,9% → 78,6% |
| address | 18,0% → 100,0% | 17,5% → 91,2% | 60,7% → 82,1% |
| landmark | 67,0% → 100,0% | 55,0% → 93,8% | 96,4% → 100,0% |
| items | 38,0% → 99,0% | 27,5% → 80,0% | 42,9% → 92,9% |
| cod_amount | 42,0% → 99,0% | 37,5% → 88,8% | 39,3% → 85,7% |
| payment | 46,0% → 100,0% | 23,8% → 88,8% | 57,1% → 96,4% |
| missing | 0,0% → 92,0% | 0,0% → 78,8% | 0,0% → 96,4% |

El autor advierte que los conjuntos de test sinteticos no constituyen un benchmark de produccion y remite a las limitaciones del README de GitHub. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base tiene 1.700 millones de parametros, por lo que en 4 bits ocupa aproximadamente 1 GB de pesos, y en fp16 en torno a 3,4 GB, sin contar el adaptador.
- GPU recomendadas: el autor entreno en una Tesla T4 gratuita de Colab; para inferencia basta una GPU consumer con al menos 4 GB de VRAM en cuantizacion de 4 bits.
- Cabe en GPU consumer: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores, segun la cuantizacion.
- Opciones de despliegue: llama.cpp u Ollama mediante la version GGUF publicada, o vLLM/TGI con el adaptador PEFT sobre el modelo base; tambien es posible ejecutarlo en CPU pura.
- Latencia y throughput: no disponibles; el autor solo indica que corre completamente offline en la CPU de un portatil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daakiya Qwen3-1.7B LoRA | 1.700 M (base) + adaptador | No disponible | Extraccion estructurada de pedidos COD en ingles y urdu romanizado | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen3-1.7B (base) | 1.700 M | No disponible en la informacion proporcionada | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| Otros adaptadores LoRA de extraccion estructurada | No disponible | No disponible | Extraccion de entidades a JSON en dominios concretos | Variable | Hugging Face |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (pedidos COD paquistanies); fuera de ese dominio su utilidad es limitada y puede generar JSON con valores incorrectos.
- Los conjuntos de evaluacion son sinteticos y el propio autor advierte que no constituyen un benchmark de produccion; la precision en mensajes reales puede ser inferior.
- En el conjunto de ciudades y frases no vistas, la tasa de reservas listas cae al 35,0%, lo que indica poca generalizacion fuera de la distribucion de entrenamiento.
- Riesgo de alucinacion: el prompt del sistema exige no inventar valores, pero el modelo puede rellenar campos con datos no presentes en el mensaje, especialmente en areas ambiguas o importes coloquiales no vistos.
- La ciudad se devuelve como null en areas presentes en varias ciudades; el sistema que lo consuma debe gestionar ese caso y preguntar al cliente.
- Idiomas limitados a ingles y urdu (incluido urdu romanizado); no se documenta soporte de otros idiomas.
- Longitud de contexto no documentada en la informacion disponible; mensajes muy largos o conversaciones multi-turno pueden exceder la ventana del modelo base.
- Licencia Apache-2.0, que permite uso comercial, pero el autor no ofrece garantias sobre exactitud en produccion.
- El adaptador requiere cargar el modelo base Qwen3-1.7B, por lo que el despliegue implica gestionar ambos artefactos salvo que se use la version GGUF.
- No se documentan sesgos especificos mas alla de los derivados de los datos sinteticos de entrenamiento.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/someone786/daakiya-qwen3-1.7b-lora
- Version GGUF para uso local: https://huggingface.co/someone786/daakiya-qwen3-1.7b-GGUF
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo, datos y evaluacion en GitHub: https://github.com/mufeezhanif/daakiya
