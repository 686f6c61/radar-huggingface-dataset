# qavox/Qwen3-VL-2B-Invoice-VN-GGUF

## Resumen

Qwen3-VL-2B-Invoice-VN-GGUF es un ajuste fino del modelo vision-language Qwen3-VL-2B-Instruct de Alibaba (publicado en formato original por Unsloth) especializado en la extraccion estructurada de campos de facturas de IVA vietnamitas. El modelo recibe imagenes de facturas (PNG, JPG o PDF renderizado) y devuelve un JSON valido conforme a un esquema predefinido con campos como numero de factura, fecha, NIF del proveedor, lineas de detalle, subtotal, IVA y total.

El autor, qavox, lo ha entrenado mediante QLoRA de 4 bits con Unsloth sobre 91 muestras (facturas reales vietnamitas mas aumentos sinteticos dirigidos a desambiguar fechas DD/MM/YYYY y cantidades VND con separadores de miles por puntos) y lo ha cuantizado a GGUF Q4_K_M con proyector visual F16, pensado para ejecutarse en hardware de consumo con 8 GB de RAM o mas mediante llama.cpp. Su relevancia radica en ofrecer una solucion offline, ligera y con licencia Apache 2.0 para digitalizacion documental en entornos con requisitos de privacidad o sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL) con proyector visual; ajuste fino QLoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento del repo no esta verificado; el nombre indica 2B en el modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion recomendada en `--ctx-size 4096`) |
| Tipos de cuantizacion | GGUF Q4_K_M (pesos del LM) + F16 (proyector visual `mmproj`) |
| Idiomas soportados | vietnamita (`vi`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3-VL-2B-Instruct.Q4_K_M.gguf` ~1.0 GB y `Qwen3-VL-2B-Instruct.F16-mmproj.gguf` ~781 MB) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-VL-2B-Instruct`, un modelo vision-language de la familia Qwen3-VL que combina un codificador de vision con un transformer de lenguaje y un proyector multimodal. El ajuste se realizo con QLoRA de 4 bits mediante Unsloth (`lora_alpha=16`, `max_seq_length=4096`, 3 epocas, `learning_rate=2e-4`) sobre una GPU Google Colab T4. El dataset de la version V2 consta de 91 muestras de entrenamiento (facturas reales de IVA vietnamitas mas aumentos sinteticos especificos para fechas DD/MM/YYYY y cantidades VND con puntos como separador de miles) y 7 muestras de validacion reales.

La innovacion practica del ajuste no esta en la arquitectura sino en el formato de salida: el modelo se entrena para producir JSON estricto conforme a un esquema (`schema.json`) con campos `vendor_name`, `vendor_tax_id`, `invoice_number`, `invoice_date`, `currency`, `items[]`, `subtotal`, `tax_rate`, `tax_amount` y `total_amount`, usando `null` para campos ausentes y normalizando fechas a `YYYY-MM-DD`. Se recomienda decodificacion determinista (`--temp 0.0`) y `--image-min-tokens 1024` para preservar detalle en tablas densas.

## Capacidades

- Extraccion estructurada de facturas vietnamitas a JSON valido conforme a esquema.
- Reconocimiento optico de caracteres (OCR) sobre imagenes y PDF renderizado de facturas.
- Comprension de formato numerico vietnamita: puntos como separador de miles y conversion de fechas DD/MM/YYYY a ISO `YYYY-MM-DD`.
- Generacion de texto conversacional en vietnamita e ingles (heredada del modelo base).
- Capacidades de vision-language generales del Qwen3-VL-2B-Instruct subyacente (descripcion de imagenes, respuesta a preguntas visuales), aunque el ajuste esta orientado a facturas.
- Compatible con API OpenAI (`/v1/chat/completions`) a traves de `llama-server`.
- Soporte de tool calling y agentes: no disponible de forma especifica en la informacion proporcionada.

## Casos de uso

- Digitalizacion masiva de facturas de IVA en back-office contable: el modelo convierte cada imagen o PDF en JSON estructurado listo para ingestar en un ERP, con 100% de validez JSON y de esquema en las pruebas del autor.
- Procesamiento offline en entornos sin conectividad o con requisitos de privacidad: al ejecutarse con llama.cpp en local sobre 8 GB de RAM, las facturas no salen de la infraestructura del cliente.
- Automatizacion de cuentas por pagar: extraccion de `vendor_tax_id`, `invoice_number`, `subtotal`, `tax_amount` y `total_amount` para conciliacion automatica, con comprobaciones aritmeticas posteriores (`sum(items.amount) == subtotal`).
- Despliegue en hardware de consumo o edge: con ~1.0 GB de pesos Q4_K_M y ~781 MB de proyector, cabe en portatiles Apple Silicon o PCs con 8 GB de RAM, adecuado para pequenas gestorias.
- Pipeline de validacion documental con revision humana asistida: el modelo marca campos ausentes como `null` y las comprobaciones de consistencia derivan los casos dudosos a revision.
- Prototipado rapido de aplicaciones OCR sobre facturas vietnamitas mediante la API compatible con OpenAI de `llama-server`, sin necesidad de GPU dedicada.
- Extraccion de lineas de detalle (`items[]`) para analitica de gasto y clasificacion contable por concepto.

## Benchmarks y rendimiento

Resultados publicados por el autor en `llama-server` local (macOS Apple Silicon, `--ctx-size 4096`, `--temp 0.0`) sobre 7 facturas reales de holdout:

| Metrica | V1 | V2 |
|---|---|---|
| Tasa de JSON valido | 100.0% | 100.0% |
| Tasa de esquema valido | 100.0% | 100.0% |
| `invoice_number` exact match | 85.7% | 100.0% |
| `invoice_date` exact match (`YYYY-MM-DD`) | 42.9% | 100.0% |
| `item_count` exact match | 85.7% | 100.0% |
| `vendor_tax_id` exact match | 85.7% | 85.7% |
| `subtotal` / `tax_amount` / `total_amount` exact match | 85.7% | 85.7% |
| Latencia media | 4.55 s | 6.48 s |
| RSS pico de `llama-server` | 2734.6 MB | 2681.1 MB |

El autor indica que 6 de 6 muestras del conjunto M-INVOICE lograron 100% de exact match en todos los campos evaluados en V2. El unico fallo restante en V2 corresponde a una plantilla FPT con importe de cientos de millones de VND (`364.854.000` predicho como `364854.0`). No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~1.0 GB (pesos Q4_K_M) + ~781 MB (proyector F16); RSS pico medido de 2681.1 MB en `llama-server`. El autor indica minimo 8 GB de RAM en hardware de consumo.
- GPU recomendadas: no se especifican; el benchmark se midio en Apple Silicon (macOS). Cualquier GPU consumer con >= 4 GB de VRAM deberia poder ejecutarlo, aunque no hay datos publicados.
- Cabe en GPU consumer: si, segun el tamano de pesos y el RSS medido; no se detallan modelos concretos.
- Opciones de despliegue: `llama.cpp` (`llama-server`) con `--mmproj`, API compatible con OpenAI; otros motores no estan documentados.
- Latencia y throughput: latencia media de 4.55 s (V1) y 6.48 s (V2) por factura en Apple Silicon con `--ctx-size 4096` y `--temp 0.0`; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-Invoice-VN-GGUF (este) | 2B (base) | 4096 | Extraccion de facturas VN, GGUF | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3-VL-2B-Instruct (base) | 2B | no disponible | Vision-language general | Apache 2.0 | Hugging Face |
| Otros VLM para OCR de facturas | no disponible | no disponible | OCR documental | no disponible | no disponible |

El modelo base Qwen3-VL-2B-Instruct es la alternativa natural: mismo tamano y licencia, pero sin el ajuste especifico para facturas vietnamitas ni el formato JSON garantizado. No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Diseno especifico para facturas de IVA vietnamitas; el rendimiento fuera de ese dominio no esta evaluado.
- Plantillas no vistas sin columnas de `quantity`/`unit_price` (por ejemplo, facturas de seguros con IVA redondeado) pueden producir diferencias de redondeo o intercambio de fechas.
- Riesgo de errores en importes grandes con separadores de miles por puntos: el caso FPT (`364.854.000` -> `364854.0`) muestra perdida de ceros finales.
- Dataset de entrenamiento muy pequeno (91 muestras) y validacion de solo 7 facturas, lo que limita la generalizacion estadistica de las metricas.
- Se recomienda ejecutar comprobaciones aritmeticas en produccion (`sum(items.amount) == subtotal` y `subtotal + tax_amount == total_amount`) y derivar discrepancias a revision humana.
- Idiomas limitados a vietnamita e ingles; no hay soporte documentado para facturas en castellano.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda los sesgos y riesgos de alucinacion del modelo base.
- Contexto maximo de 4096 tokens: facturas muy densas o con muchas lineas pueden requerir truncado o division.

## Enlaces

- Hugging Face: https://huggingface.co/qavox/Qwen3-VL-2B-Invoice-VN-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct
- Esquema de salida: `schema.json` en el repositorio del modelo
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
