# NeoFlo-AI/NeoFlo-Invoice-Extraction-Qwen2.5-VL-3B-LoRA

## Resumen

NeoFlo-Invoice-Extraction-Qwen2.5-VL-3B-LoRA es un adaptador LoRA de tipo vision-language desarrollado por NeoFlo-AI sobre el modelo base Qwen/Qwen2.5-VL-3B-Instruct. Su proposito es la extraccion estructurada de informacion de facturas comerciales: recibe imagenes de paginas de factura (PDF renderizado o PNG/JPG) y devuelve un objeto JSON plano con 15 campos de cadena de texto. No es un modelo autonomo: el repositorio contiene unicamente los pesos del adaptador (`adapter_model.safetensors`, ~164 MB) y su configuracion, que deben cargarse sobre el modelo base de 3B parametros.

El modelo aborda el problema de la inteligencia documental en el ambito de facturacion, sustituyendo el pipeline clasico de OCR mas reglas o modelos de extraccion por una aproximacion nativa de imagen: la pagina de la factura se procesa directamente como imagen, de modo que los PDF escaneados y los digitales siguen la misma ruta sin un paso OCR separado. El esquema de salida es fijo y plano: siempre las mismas 15 claves con valores de cadena, y los campos no encontrados se devuelven como cadena vacia en lugar de `null`.

Es relevante por su tamano reducido y su caracter autoalojable: 3B de parametros mas un adaptador de ~164 MB permiten ejecucion en una sola GPU sin llamadas a APIs externas. La licencia es qwen-research (no comercial), orientada a investigacion y evaluacion. El modelo esta publicado con 37 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (hereda la de Qwen2.5-VL-3B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 3B (modelo base) + adaptador LoRA de ~164 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (el adaptador se distribuye en safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (Qwen RESEARCH LICENSE AGREEMENT); uso no comercial |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors` + `adapter_config.json`) |
| Rank / alpha / dropout LoRA | r=16, alpha=32, dropout=0.05, sin bias |
| Modulos objetivo | capas de proyeccion de atencion y MLP, tanto en el codificador visual como en el modelo de lenguaje |
| Paginas por factura | hasta 10 en una peticion; mejor precision hasta 4 paginas |
| Checkpoint publicado | epoca 2 de 6 (menor error de validacion) |
| Tamano del repo | 0.2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-3B-Instruct, un modelo vision-language que combina un codificador visual con un modelo de lenguaje transformer. El ajuste se realiza con LoRA (PEFT) con rank 16 y alpha 32, dropout 0.05 y sin bias, aplicando las matrices de bajo rango sobre las capas de proyeccion de atencion y MLP tanto del codificador visual como del modelo de lenguaje. Esto implica que la adaptacion afecta tanto a la representacion visual de la factura como a la generacion del JSON de salida.

La tarea de entrenamiento es la extraccion de 15 campos estructurados (metadatos de factura, datos del proveedor, informacion financiera e informacion fiscal) en un unico objeto JSON plano. No se extraen lineas de detalle (line items). El checkpoint publicado corresponde a la epoca 2 de 6, seleccionada por menor error de validacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Extraccion estructurada de 15 campos de facturas a partir de imagenes de pagina: `invoice_number`, `invoice_date`, `due_date`, `vendor_name`, `vendor_address`, `vendor_vat_id`, `customer_name`, `customer_address`, `currency`, `amount_before_vat`, `vat_or_gst_amount`, `amount_after_vat`, `vendor_bank_name`, `vendor_bank_account_number` y `vendor_bank_swift`.
- Salida JSON plana y fija: todas las respuestas contienen las mismas 15 claves con valores de cadena; los campos ausentes se devuelven como `""`, nunca como `null`.
- Procesamiento nativo de imagen: lee paginas de factura renderizadas directamente, sin paso OCR separado, de modo que facturas escaneadas y digitales usan la misma ruta.
- Entrada multipagina: acepta hasta 10 paginas por factura en una sola peticion.
- Capacidades heredadas del modelo base Qwen2.5-VL-3B-Instruct (vision y lenguaje), si bien el ajuste esta especializado en la tarea de extraccion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Automatizacion de cuentas por pagar: el modelo extrae los 15 campos de cada factura recibida y genera el JSON que alimenta el sistema de registro contable, eliminando la introduccion manual y el pipeline OCR previo.
- Procesamiento de facturas escaneadas y digitales en una unica ruta: al leer la pagina como imagen, una misma integracion maneja PDF digitales renderizados y escaneos sin logica condicional por tipo de documento.
- Validacion y conciliacion de datos bancarios: la extraccion de `vendor_bank_name`, `vendor_bank_account_number` y `vendor_bank_swift` permite cotejar los datos de pago contra el maestro de proveedores antes de autorizar una transferencia.
- Gestion fiscal y de IVA/GST: los campos `amount_before_vat`, `vat_or_gst_amount` y `amount_after_vat` facilitan el calculo y la verificacion de impuestos en procesos de declaracion o auditoria.
- Despliegue autoalojado en entornos con requisitos de privacidad: al ejecutarse en una sola GPU sin llamadas externas, es adecuado para procesar facturas con datos sensibles dentro de la infraestructura propia.
- Extraccion por lotes en investigacion y evaluacion: con 3B de parametros y un adaptador de ~164 MB, permite montar pipelines de evaluacion reproducibles sobre corpus de facturas sin coste de API.
- Enriquecimiento de repositorios documentales: la salida JSON fija simplifica la indexacion y busqueda de facturas por proveedor, fecha, importe o divisa en sistemas de gestion documental.

## Benchmarks y rendimiento

Evaluacion sobre 200 facturas y 3.075 instancias de campo (algunas facturas contienen mas de un valor de referencia para un mismo campo, por ejemplo dos cuentas bancarias).

| Metrica | Valor |
|---|---|
| Field accuracy | 83,0% |
| Exact-match accuracy | 79,9% |
| Precision | 85,8% |
| Recall | 96,0% |
| F1 | 90,6% |
| Tasa de alucinacion | 2,95% |
| Facturas con todos los campos correctos | 27,0% (54/200) |

Resultados por campo:

| Campo | Field accuracy | Precision | Recall | F1 | Alucinacion |
|---|---|---|---|---|---|
| `due_date` | 95,0% | 95,5% | 95,7% | 95,6% | 5,6% |
| `currency` | 91,8% | 99,0% | 96,9% | 97,9% | 4,5% |
| `vendor_name` | 91,5% | 91,5% | 100,0% | 95,6% | 0,0% |
| `customer_name` | 88,5% | 88,5% | 100,0% | 93,9% | 0,0% |
| `invoice_date` | 88,5% | 92,6% | 96,4% | 94,4% | 1,1% |
| `vendor_bank_swift` | 85,6% | 72,6% | 77,3% | 74,8% | 3,8% |
| `customer_address` | 85,5% | 86,3% | 97,9% | 91,7% | 0,0% |
| `vendor_address` | 83,0% | 84,0% | 100,0% | 91,3% | 1,5% |
| `vat_or_gst_amount` | 81,6% | 88,8% | 96,4% | 92,5% | 5,1% |
| `vendor_bank_name` | 79,8% | 87,8% | 86,6% | 87,2% | 7,5% |
| `amount_before_vat` | 78,2% | 81,2% | 97,0% | 88,4% | 1,0% |
| `invoice_number` | 78,0% | 79,6% | 99,5% | 88,4% | 1,5% |
| `vendor_vat_id` | 78,0% | 89,2% | 93,3% | 91,2% | 12,0% |
| `amount_after_vat` | 77,7% | 80,7% | 97,0% | 88,1% | 1,0% |
| `vendor_bank_account_number` | 64,7% | 58,5% | 87,2% | 70,1% | 6,1% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 3B parametros y el adaptador anade ~164 MB, por lo que cabe en una unica GPU. El calculo exacto depende de la precision y del numero de paginas procesadas.
- GPU recomendadas: una sola GPU; no se detallan modelos concretos en la model card.
- Cabe en GPU de consumo: si, segun la model card ("runs on a single GPU"), aunque no se especifican modelos concretos.
- Opciones de despliegue: no disponible en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia, el modelo base es Qwen/Qwen2.5-VL-3B-Instruct, sobre el que se aplica este adaptador; no se dispone de datos de rendimiento de alternativas de extraccion de facturas para comparar parametros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- Licencia qwen-research: uso no comercial unicamente, para investigacion y evaluacion. No apto para produccion comercial sin autorizacion adicional.
- No es un modelo autonomo: requiere cargar el adaptador sobre Qwen/Qwen2.5-VL-3B-Instruct; los pesos del repositorio son solo el adaptador.
- Esquema fijo de 15 campos: no se extraen lineas de detalle (line items) y no admite campos adicionales sin reentrenamiento.
- Precision limitada: 83,0% de field accuracy y solo 27,0% de facturas con todos los campos correctos; el campo `vendor_bank_account_number` es el mas debil (64,7% de field accuracy, 58,5% de precision).
- Riesgo de alucinacion: tasa global del 2,95%, con picos del 12,0% en `vendor_vat_id` y 7,5% en `vendor_bank_name`.
- Limite de paginas: hasta 10 paginas por peticion, con mejor precision en facturas de hasta 4 paginas.
- Idioma: solo ingles segun la model card.
- Campos ausentes: se devuelven como cadena vacia (`""`), lo que exige que el consumidor distinga entre campo ausente y campo no encontrado.
- No se dispone de informacion sobre sesgos, contexto maximo ni comportamiento fuera del dominio de facturas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeoFlo-AI/NeoFlo-Invoice-Extraction-Qwen2.5-VL-3B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
- No se han encontrado en la busqueda web enlaces adicionales relevantes al modelo (los resultados obtenidos corresponden a un producto no relacionado).
