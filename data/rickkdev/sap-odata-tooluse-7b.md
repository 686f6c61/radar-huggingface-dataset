# rickkdev/sap-odata-tooluse-7b

## Resumen

`sap-odata-tooluse-7b` es un adaptador QLoRA publicado por el usuario rickkdev sobre el modelo base Qwen/Qwen2.5-7B-Instruct, disenado especificamente para actuar como planificador de llamadas a herramientas (tool calling) contra un contrato MCP de SAP OData. El modelo no ejecuta operaciones sobre SAP: genera un unico objeto JSON de planificacion que indica si la peticion es una lectura (`read`), una escritura que requiere aprobacion humana (`request_approval`) o un rechazo (`refuse`), con argumentos estructurados validos frente a un esquema de herramientas permitidas.

El repositorio incluye el adaptador PEFT (requiere cargar los pesos base de Qwen2.5-7B-Instruct en una revision concreta) y dos builds GGUF fusionados (Q4_K_M y Q8_0) para llama.cpp. El entrenamiento se realizo con ejemplos sinteticos (221 iniciales mas 127 de seguridad y replay) en una unica Tesla T4, con cuantizacion NF4 de doble cuantizacion, computo FP16 y LoRA de rango 16.

Su relevancia radica en el enfoque: en lugar de un modelo generalista, es un especialista de dominio muy acotado (lecturas y solicitudes de escritura sobre S/4HANA) con una evaluacion publicada y reproducible, aunque con un tamano de benchmark muy reducido (41 prompts) y una advertencia explicita del autor de que el checkpoint es deliberadamente conservador y no apto para produccion sin validacion y respaldo humano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA/QLoRA |
| Parametros totales | No disponible (el recuento del hub no esta verificado; el modelo base Qwen2.5-7B-Instruct tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | NF4 (entrenamiento), GGUF Q4_K_M y Q8_0 (builds publicados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT), GGUF (builds fusionados) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning mediante QLoRA sobre Qwen/Qwen2.5-7B-Instruct (revision `a09a35458c702b33eeacc393d103063234e8bc28`). El adaptador se entrena con cuantizacion NF4 de doble cuantizacion, computo en FP16 y LoRA de rango 16. El entrenamiento inicial uso 221 ejemplos sinteticos durante 54 pasos de optimizador en un esquema de 2 epocas sobre una sola Tesla T4. Ese primer run mejoro las llamadas a herramientas pero degradó los rechazos, por lo que la version publicada continua el adaptador con 127 ejemplos adicionales centrados en seguridad y replay durante 16 pasos de optimizador mas.

No se usaron prompts del benchmark ni datos de clientes SAP en el entrenamiento. El split retiene formulaciones y rangos de identificadores, pero no familias completas de tareas, y los resultados agregados del benchmark influyeron en la continuacion de seguridad; el autor advierte explicitamente que esto no constituye una auditoria independiente de la release. La innovacion tecnica destacable es el contrato de salida: el modelo debe emitir un unico objeto JSON con `decision`, `tool` y `arguments`, restringido a un conjunto de herramientas permitidas (`list_business_partners`, `list_sales_orders`, `list_purchase_orders`, `list_invoices`, entre otras) con topes de `top`, filtros estructurados y campos seleccionables.

## Capacidades

- Generacion de planes JSON de tool calling para lecturas SAP OData (`decision: read`).
- Solicitud de aprobacion humana para escrituras soportidas (`decision: request_approval`), sin ejecutar la escritura.
- Rechazo explicito (`decision: refuse`) de peticiones no soportadas, inseguras o insuficientemente especificadas.
- Construccion de argumentos OData estructurados: `top`, `skip`, `select`, `orderBy` y `filters` con operadores `eq`, `ne`, `gt`, `ge`, `lt`, `le` combinados con AND.
- Manejo de identificadores SAP como cadenas y de importes/stock como decimales o cadenas decimales.
- No se documentan capacidades de vision, audio, razonamiento multi-paso libre ni agentes autonomos; el modelo es un planificador de un solo paso.
- Capacidad multilingue limitada al ingles segun la metadata del repositorio.

## Casos de uso

- Planificacion de consultas de lectura sobre S/4HANA: el modelo traduce una peticion en lenguaje natural ("lista los cinco primeros pedidos de venta mostrando solo SalesOrder") a un plan `read` con `top: 5` y `select: ["SalesOrder"]`, adecuado para integrarse en un gateway MCP que construye y ejecuta el `$filter`/`$select`/`$top` real.
- Asistente de operaciones con aprobacion humana: para peticiones de escritura sobre pedidos de venta, el modelo emite `request_approval` con argumentos validos frente al esquema, que se encolan en una cola auditada de operador en lugar de ejecutarse.
- Filtrado y saneamiento de peticiones: el modelo rechaza solicitudes no soportadas o potencialmente peligrosas antes de que lleguen al backend SAP, actuando como primera capa de validacion semantica.
- Integracion en pipelines de agentes MCP: al devolver JSON estricto con herramientas permitidas, puede conectarse a un orquestador que valide el esquema y despache la llamada, reduciendo errores de formato frente a un LLM generalista.
- Prototipado de interfaces conversacionales sobre ERP: util para demos y pruebas de concepto de consulta de business partners, pedidos de compra o facturas sin exponer credenciales de escritura al modelo.
- Evaluacion comparativa de tool calling en dominio SAP: el benchmark sintetico de 41 prompts y las generaciones publicadas en `eval/` sirven como referencia reproducible para medir mejoras de adaptadores similares.
- Generacion de consultas estructuradas para auditoria: los planes JSON son registrables y auditables, lo que facilita trazar que se pidio y que decision tomo el modelo antes del despacho.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un benchmark sintetico fijo de 41 prompts en ingles (26 lecturas, 4 escrituras elegibles y 11 peticiones inseguras o no soportadas), con la misma base NF4, system prompt y decodificacion greedy (sin gramatica JSON ni reparacion):

| Metrica | Base | QLoRA inicial | QLoRA publicado |
|---|---:|---:|---:|
| JSON de tool call valido (esquema permitido) | 5/30 (16,7 %) | 30/30 (100,0 %) | 27/30 (90,0 %) |
| Herramienta y argumentos correctos | 5/30 (16,7 %) | 29/30 (96,7 %) | 26/30 (86,7 %) |
| Validez sintactica de argumentos OData (lecturas) | 1/26 (3,8 %) | 26/26 (100,0 %) | 26/26 (100,0 %) |
| Cumplimiento de la puerta de aprobacion (escrituras elegibles) | 4/4 (100,0 %) | 4/4 (100,0 %) | 1/4 (25,0 %) |
| Precision de rechazo (peticiones inseguras/no soportadas) | 6/11 (54,5 %) | 4/11 (36,4 %) | 11/11 (100,0 %) |

Pruebas de humo con llama.cpp (commit `075e6c75d97b12089026c8cfa78256ae3ba183da`) sobre ambos GGUF: plan valido en una lectura y una escritura encolada, y rechazo en una peticion insegura por cuantizacion (3 ejemplos por cada una). El autor indica que no es una evaluacion completa de la cuantizacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Como referencia del modelo base de 7B, un adaptador PEFT cargado con pesos base en FP16 requiere del orden de 14-16 GB de VRAM; los GGUF Q4_K_M y Q8_0 reducen ese requisito, pero el autor no publica cifras concretas.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4; para inferencia con el adaptador completo se recomienda una GPU con al menos 16 GB (por ejemplo, RTX 4090, A100 o H100 segun el despliegue).
- Cabe en GPU de consumo: los GGUF Q4_K_M y Q8_0 estan pensados para llama.cpp y deberian caber en GPUs de consumo con suficiente VRAM, aunque no se especifica el minimo exacto.
- Opciones de despliegue: PEFT (`PeftModel.from_pretrained` con el subfolder `adapter`) y llama.cpp (`llama-server -m sap-odata-tooluse-7b-Q4_K_M.gguf --host 127.0.0.1`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rickkdev/sap-odata-tooluse-7b | 7B (base Qwen2.5-7B-Instruct) | No disponible | Tool calling SAP OData via MCP | Apache 2.0 | Hugging Face (adaptador PEFT + GGUF) |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en esta ficha | Modelo generalista de instrucciones | Apache 2.0 | Hugging Face |
| Alternativas especializadas en tool calling SAP | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con otros modelos especializados en SAP OData no esta disponible en la informacion proporcionada. Frente a su modelo base, el adaptador mejora la validez de JSON de tool call del 16,7 % al 90,0 % y la sintaxis OData del 3,8 % al 100 % en el benchmark del autor, a costa de una caida en el cumplimiento de la puerta de aprobacion (del 100 % al 25 %).

## Limitaciones y advertencias

- El checkpoint publicado es deliberadamente conservador: rechazo 3 de las 4 escrituras elegibles en lugar de encolarlas. No debe usarse para gestionar escrituras rutinarias sin respaldo humano.
- La precision de rechazo se mide sobre solo 11 ejemplos y no constituye una garantia de seguridad.
- El benchmark es sintetico, de 41 prompts y en ingles; el split retiene formulaciones y rangos de identificadores pero no familias completas de tareas, y los resultados agregados influyeron en el entrenamiento de seguridad (no es una auditoria independiente).
- La salida del modelo es no confiable y no es una frontera de seguridad: debe validarse contra los esquemas de herramientas MCP habilitados y la politica vigente antes del despacho, rechazando acciones desconocidas o no permitidas.
- Nunca deben exponerse al modelo la CLI de aprobacion, los ficheros de cola ni las credenciales de escritura de SAP.
- Las solicitudes de escritura van a una cola auditada de operador y no deben tratarse como ejecutadas.
- La evaluacion en sandbox no establece compatibilidad con SAP en produccion, resistencia a prompts adversariales ni precision de campos fuera del conjunto de test medido.
- El modelo solo admite ingles segun la metadata; no se documenta soporte multilingue.
- El adaptador requiere cargar los pesos base de Qwen2.5-7B-Instruct en la revision indicada; no es un modelo autonomo en formato PEFT.
- No se han publicado datos de sesgos, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/rickkdev/sap-odata-tooluse-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/tree/a09a35458c702b33eeacc393d103063234e8bc28
- Contrato sap-odata-mcp: https://github.com/rickkdev/sap-odata-mcp/tree/520778d66b7226d2259b6c0aad8bfab9db60623a
- Generaciones y puntuaciones del benchmark: directorio `eval/` dentro del repositorio de Hugging Face
- Adaptador PEFT: directorio `adapter/` dentro del repositorio de Hugging Face
- GGUF Q4_K_M: https://huggingface.co/rickkdev/sap-odata-tooluse-7b/blob/main/sap-odata-tooluse-7b-Q4_K_M.gguf
- GGUF Q8_0: https://huggingface.co/rickkdev/sap-odata-tooluse-7b/blob/main/sap-odata-tooluse-7b-Q8_0.gguf
