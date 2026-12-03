# someone786/daakiya-qwen3-1.7b-v2-GGUF

## Resumen

Daakiya Qwen3-1.7B v2 es un ajuste fino (fine-tuning) del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario someone786 en el contexto del QwenLocalHackathon. Su proposito es muy concreto: convertir mensajes desordenados de pedidos contra reembolso (cash-on-delivery) que los clientes paquistanies envian por WhatsApp —en ingles, roman urdu o una mezcla de ambos— en un JSON estructurado y listo para reservar en mensajeria: nombre del receptor, telefono normalizado, ciudad, area, direccion, punto de referencia, articulos, importe COD y lista de campos que el vendedor aun debe solicitar.

El modelo parte de la arquitectura transformer densa de Qwen3-1.7B (1.720.574.976 parametros) y se adapta mediante QLoRA con cuantizacion de 4 bits de la base, rango 16, alpha 32, dos epocas y tasa de aprendizaje 0.0002, entrenando solo sobre las respuestas. El conjunto de datos de la version v2 consta de 1500 conversaciones sinteticas de entrenamiento y 60 de validacion, sin datos reales de clientes, y el entrenamiento completo se ejecuto en una Tesla T4 gratuita de Kaggle en 1266 segundos.

La relevancia actual reside en su especializacion extrema y su bajo coste de despliegue: se distribuye en formato GGUF (Q4_K_M, Q5_K_M y Q8_0), la variante Q4_K_M ocupa aproximadamente 1,1 GB y puede ejecutarse completamente offline en la CPU de un portatil, lo que lo hace apto para pequenos vendedores sin infraestructura de GPU. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B) con adaptador QLoRA |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | en, ur (roman urdu y mezcla con ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors para el adaptador/base original) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B, sobre la que se aplica un ajuste QLoRA: la base se cuantiza a 4 bits y se entrena un adaptador de bajo rango con r=16, alpha=32, dos epocas, tasa de aprendizaje 0.0002 y calculo de perdida unicamente sobre las respuestas (loss on answers only). El entrenamiento se realizo en una Tesla T4 de Kaggle en 1266 segundos, lo que refleja un coste computacional muy reducido.

Los datos de la version v2 son 1500 conversaciones sinteticas de entrenamiento y 60 de validacion, generadas sin datos reales de clientes. El autor indica que para resultados exactos debe usarse el Modelfile del repositorio de GitHub, que fija la plantilla de no-pensamiento (non-thinking template) y el system prompt. La model card incluye un system prompt detallado que define el esquema JSON de salida, las reglas de normalizacion telefonica (formas +92, 92 y 0092 a 11 digitos que empiezan por 03), la inferencia de ciudad a partir de areas (por ejemplo G-9/2 se resuelve como Islamabad, mientras que DHA Phase 2, Bahria Town, Model Town, Satellite Town, Saddar o Cantt se dejan como nulos por ambiguedad) y la conversion de importes en formas como 4.5k, char hazar do sau, dhai hazar o saadhe teen hazar.

## Capacidades

- Extraccion de entidades estructuradas: convierte texto libre en un JSON con claves fijas (customer_name, phone, city, area, address, landmark, items, cod_amount, payment, missing).
- Normalizacion de telefonos paquistanies a formato 03XXXXXXXXX, incluyendo conversion desde +92, 92 y 0092 y eliminacion de espacios y guiones.
- Inferencia de ciudad a partir de areas y sectores, con rechazo explicito (valor nulo) cuando el area existe en varias ciudades.
- Interpretacion de importes en roman urdu y abreviaturas (4.5k, char hazar do sau, dhai hazar, saadhe teen hazar), incluyendo suma de gastos de envio y resta de anticipos.
- Deteccion de pago prepago (Easypaisa, JazzCash, transferencia bancaria) frente a contra reembolso.
- Generacion de la lista de campos faltantes que el vendedor debe solicitar al cliente.
- Manejo de correcciones del cliente dentro de la conversacion (usa el valor corregido, nunca inventa).
- Capacidad multilingue limitada a ingles, roman urdu y su mezcla.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Digitalizacion de pedidos por WhatsApp para pequenos vendedores: el modelo recibe el mensaje del cliente y devuelve el JSON de reserva listo para el sistema de mensajeria, eliminando la transcripcion manual y los errores de telefono o direccion.
- Normalizacion de telefonos en pipelines de e-commerce: convierte de forma consistente numeros en formatos +92, 92, 0092 o con espacios y guiones al formato canonico 03XXXXXXXXX, lo que reduce fallos de entrega.
- Calculo de importes contra reembolso: interpreta expresiones coloquiales en roman urdu y abreviaturas (4.5k, dhai hazar) y aplica gastos de envio o anticipos, generando el importe exacto que el repartidor debe cobrar.
- Deteccion de pedidos incompletos: la lista `missing` permite al vendedor saber que datos debe solicitar (nombre, telefono, ciudad, direccion, articulos o importe) antes de confirmar el envio.
- Desambiguacion de direcciones en ciudades paquistanies: resuelve areas como G-9/2 a Islamabad y marca como nulas las ambiguas (DHA Phase 2, Bahria Town), evitando asignaciones erroneas de ciudad.
- Despliegue offline en portatil de CPU: gracias a la cuantizacion Q4_K_M (~1,1 GB), un vendedor sin GPU puede ejecutar el modelo con Ollama o llama.cpp de forma local y sin conexion.
- Integracion en flujos de atencion al cliente: el modelo puede procesar el mensaje entrante y devolver el JSON para que un backend lo valide y cree la reserva, actuando como paso de extraccion previo a la logica de negocio.

## Benchmarks y rendimiento

Resultados sobre conjuntos de test retenidos, con los mismos prompts, decodificacion greedy y comparacion entre la base de 4 bits y la base mas el adaptador, antes de la exportacion a GGUF:

| Conjunto de test | JSON valido | Listo para reserva (campos criticos exactos) | Todos los campos exactos | Precision media por campo |
|---|---|---|---|---|
| In-distribution (100) | 100,0% → 100,0% | 0,0% → 91,0% | 0,0% → 91,0% | 47,9% → 98,8% |
| Ciudades y fraseo no vistos (80) | 100,0% → 100,0% | 0,0% → 51,2% | 0,0% → 42,5% | 42,3% → 88,8% |
| Mensajes escritos a mano (28) | 100,0% → 100,0% | 0,0% → 71,4% | 0,0% → 71,4% | 62,9% → 94,3% |

Precision por campo (base → ajustado):

| Campo | In-distribution (100) | Ciudades y fraseo no vistos (80) | Mensajes a mano (28) |
|---|---|---|---|
| customer_name | 94,0% → 100,0% | 85,0% → 93,8% | 89,3% → 96,4% |
| phone | 70,0% → 99,0% | 73,8% → 100,0% | 92,9% → 96,4% |
| city | 43,0% → 93,0% | 42,5% → 68,8% | 82,1% → 96,4% |
| area | 60,0% → 100,0% | 57,5% → 82,5% | 67,9% → 89,3% |
| address | 18,0% → 100,0% | 17,5% → 95,0% | 60,7% → 85,7% |
| landmark | 67,0% → 100,0% | 56,2% → 95,0% | 96,4% → 100,0% |
| items | 39,0% → 100,0% | 27,5% → 80,0% | 42,9% → 96,4% |
| cod_amount | 42,0% → 99,0% | 38,8% → 92,5% | 39,3% → 92,9% |
| payment | 46,0% → 100,0% | 23,8% → 93,8% | 57,1% → 96,4% |
| missing | 0,0% → 97,0% | 0,0% → 86,2% | 0,0% → 92,9% |

El autor advierte que los conjuntos de test sinteticos no constituyen un benchmark de produccion y remite al README de GitHub para las limitaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la variante Q4_K_M ocupa aproximadamente 1,1 GB en disco, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican; el autor indica que el modelo funciona completamente offline en la CPU de un portatil.
- Cabe en GPU de consumo: si, dada la cuantizacion Q4_K_M (~1,1 GB) y el tamano del modelo base de 1,7 mil millones de parametros. No se detallan modelos concretos de GPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/someone786/daakiya-qwen3-1.7b-v2-GGUF:Q4_K_M`), llama.cpp y GGUF en general; se recomienda usar el Modelfile del repositorio de GitHub para fijar la plantilla de no-pensamiento y el system prompt.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daakiya Qwen3-1.7B v2 | 1.720.574.976 | no disponible | Extraccion de pedidos COD en roman urdu/ingles | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.720.574.976 | no disponible | Modelo generalista | apache-2.0 | Hugging Face |
| Alternativas de extraccion JSON de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada; la comparacion mas directa disponible es con el propio modelo base Qwen3-1.7B, cuyos resultados antes del ajuste se recogen en la seccion de benchmarks.

## Limitaciones y advertencias

- Los resultados se han medido sobre conjuntos de test sinteticos; el propio autor advierte que no constituyen un benchmark de produccion.
- El rendimiento cae de forma notable en ciudades y fraseos no vistos: la precision "listo para reserva" baja al 51,2% y la de todos los campos exactos al 42,5% en ese conjunto.
- La inferencia de ciudad es conservadora: areas ambiguas (DHA Phase 2, Bahria Town, Model Town, Satellite Town, Saddar, Cantt) se devuelven como nulas, lo que puede requerir intervencion del vendedor.
- El modelo esta disenado para un unico esquema JSON y un dominio muy concreto (pedidos COD paquistanies); no se documentan capacidades generales de razonamiento, codigo o matematicas.
- Idiomas limitados a ingles y urdu/roman urdu; no se garantiza comportamiento en otros idiomas.
- Riesgo de alucinacion: el system prompt instruye a no inventar valores y a usar null cuando falta un dato, pero no se aportan metricas especificas de tasas de invencion fuera de los conjuntos evaluados.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Licencia Apache-2.0, que permite uso comercial; debe verificarse el cumplimiento de las condiciones de la licencia del modelo base Qwen3-1.7B.
- Para resultados exactos es necesario usar el Modelfile del repositorio de GitHub, que fija la plantilla de no-pensamiento y el system prompt; obviarlo puede alterar la salida.
- El repositorio tiene 275 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/someone786/daakiya-qwen3-1.7b-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo, datos y evaluacion: https://github.com/mufeezhanif/daakiya
