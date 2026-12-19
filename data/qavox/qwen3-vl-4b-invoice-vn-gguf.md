# qavox/Qwen3-VL-4B-Invoice-VN-GGUF

## Resumen

Qwen3-VL-4B-Invoice-VN-GGUF es un modelo de lenguaje y vision (VLM) afinado a partir de Qwen3-VL-4B-Instruct y publicado por el usuario qavox en Hugging Face. Su proposito concreto es la extraccion estructurada de campos de facturas de IVA vietnamitas (imagenes PNG/JPG y documentos PDF) en formato JSON valido, cubriendo tanto la cabecera del documento como el desglose de lineas.

El modelo se distribuye en formato GGUF cuantizado en 4 bits (Q4_K_M) junto con un proyector visual en F16, lo que permite ejecutarlo localmente con llama.cpp / llama-server en hardware modesto sin conexion a servicios en la nube. Su licencia Apache 2.0 y su tamano contenido (aproximadamente 4.022 millones de parametros) lo hacen adecuado para pipelines de automatizacion contable en produccion.

Es relevante ahora porque combina un modelo base reciente de la familia Qwen3-VL con un dominio muy especifico (OCR y extraccion de facturas en vietnamita) y una interfaz compatible con OpenAI, facilitando su integracion en sistemas existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (familia Qwen3-VL) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de ejemplo (llama-server); no se especifica el maximo nativo |
| Tipos de cuantizacion | Q4_K_M (pesos del LLM) y F16 (proyector visual mmproj) |
| Idiomas soportados | Vietnamita (vi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M y F16-mmproj) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-VL-4B-Instruct`, un modelo de vision-lenguaje de la familia Qwen3-VL con aproximadamente 4.022 millones de parametros. La adaptacion se realizo mediante QLoRA en 4 bits usando Unsloth, un metodo de ajuste fino eficiente en memoria que permite especializar el modelo en un dominio concreto sin reentrenar todos los pesos.

El conjunto de entrenamiento no se detalla en la informacion disponible (no se indica numero de tokens ni composicion del dataset). El prompt de extraccion documentado en la model card coincide con el formato de entrenamiento, lo que sugiere que el ajuste se hizo sobre pares de imagen de factura y salida JSON estructurada conforme a un esquema fijo (`schema.json`). El modelo se distribuye con dos ficheros GGUF: los pesos del LLM cuantizados a Q4_K_M (aproximadamente 2,50 GB) y el proyector visual en F16 (aproximadamente 836 MB).

## Capacidades

- Extraccion estructurada de campos de facturas vietnamitas a JSON valido: `vendor_name`, `vendor_tax_id`, `invoice_number`, `invoice_date`, `currency`, `items` (name, quantity, unit_price, amount), `subtotal`, `tax_rate`, `tax_amount` y `total_amount`.
- OCR sobre imagenes (PNG, JPG) y documentos PDF.
- Normalizacion de fechas vietnamitas (formato DD/MM/YYYY con texto como "Ngay 04 thang 08 nam 2026") a ISO YYYY-MM-DD.
- Interpretacion de separadores de miles con puntos (por ejemplo, "150.000" o "364.854.000") sin perder ceros finales.
- Manejo de campos ausentes devolviendo `null`.
- Soporte de conversacion multimodal imagen-texto mediante pipeline `image-text-to-text`.
- Compatibilidad con API OpenAI a traves de llama-server.
- Capacidades generales heredadas del modelo base Qwen3-VL-4B-Instruct (comprension visual y generacion de texto en vietnamita e ingles).

## Casos de uso

- Automatizacion contable: procesar lotes de facturas de IVA vietnamitas en PDF o imagen y volcar los campos extraidos directamente a un ERP o base de datos, usando la salida JSON conforme al esquema.
- Digitalizacion de archivo historico: convertir facturas en papel escaneadas a registros estructurados para auditorias o conciliaciones, ejecutando el modelo en local con llama.cpp.
- Validacion de proveedores: extraer `vendor_name` y `vendor_tax_id` para cotejar contra un maestro de proveedores y detectar facturas de terceros no registrados.
- Control de gastos: extraer `total_amount`, `tax_amount` y `currency` para alimentar flujos de aprobacion y reportes fiscales.
- Procesamiento offline en entornos con requisitos de privacidad: al ejecutarse con llama-server en local, los documentos no salen de la infraestructura del cliente.
- Integracion en pipelines CI/CD o RPA: el servidor expone un endpoint compatible con OpenAI (`/v1/chat/completions`), lo que permite conectarlo a orquestadores existentes sin adaptadores personalizados.
- Extraccion de lineas de detalle: obtener `items` con cantidades y precios unitarios para analitica de compras o reconciliacion de inventario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para los pesos Q4_K_M mas unos 0,84 GB del proyector F16, es decir, del orden de 3,5-4 GB en total, mas el espacio de contexto y las imagenes procesadas.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070, RTX 4090); tambien puede ejecutarse en A100 o H100 si se necesita mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas consumer con 6 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp y llama-server (documentado en la model card), con API compatible con OpenAI; tambien es posible usar otros runners que soporten GGUF con proyector multimodal (mmproj).
- Latencia y throughput estimados: no disponible. La model card sugiere `--threads 4`, `--ctx-size 4096`, `--temp 0.0` y `--image-min-tokens 1024` para mayor detalle visual en tablas densas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Invoice-VN-GGUF | ~4,02 B | 4096 (config. de ejemplo) | Extraccion de facturas vietnamitas en JSON | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-VL-4B-Instruct (base) | ~4,02 B | No disponible | VLM generalista | Apache 2.0 | Hugging Face |
| Otros modelos de extraccion de facturas | No disponible | No disponible | OCR/extraccion documental | Variable | No disponible |

El modelo afinado se diferencia del base en el dominio especifico (facturas vietnamitas) y en el formato de salida JSON predefinido; el base es mas generalista pero no garantiza el esquema ni la normalizacion de fechas y montos vietnamitas.

## Limitaciones y advertencias

- Disenos de factura no vistos durante el entrenamiento (por ejemplo, facturas de seguros con importes de impuesto redondeados) pueden producir pequenas diferencias de redondeo o intercambios de fecha.
- Se recomienda ejecutar comprobaciones aritmeticas en el pipeline posterior (`sum(items.amount) == subtotal` y `subtotal + tax_amount == total_amount`) y marcar discrepancias para revision humana.
- Riesgo de alucinacion en campos ausentes o poco legibles; el prompt indica devolver `null`, pero no hay garantia absoluta.
- El soporte multilingue se limita a vietnamita e ingles; no se documenta cobertura de otros idiomas.
- El contexto de ejemplo es de 4096 tokens; documentos muy extensos o tablas densas pueden requerir ajustes.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/Qwen3-VL-4B-Instruct`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/qavox/Qwen3-VL-4B-Invoice-VN-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-4B-Instruct
- Esquema JSON: https://huggingface.co/qavox/Qwen3-VL-4B-Invoice-VN-GGUF/blob/main/schema.json
