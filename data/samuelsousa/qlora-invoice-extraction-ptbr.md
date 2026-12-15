# SamuelSousa/qlora-invoice-extraction-ptbr

## Resumen

`SamuelSousa/qlora-invoice-extraction-ptbr` es un adaptador LoRA de tipo QLoRA sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario SamuelSousa. Su proposito concreto es convertir facturas de servicios brasileñas (NFS-e) y recibos en texto libre en un registro JSON estricto de 11 campos, con validacion de esquema y valores nulos cuando el dato no aparece en el documento.

El adaptador se entreno con cuantizacion 4-bit NF4 y doble cuantizacion sobre una Tesla T4 del tier gratuito de Google Colab en 26 minutos, con 1.600 documentos sinteticos distribuidos en 6 layouts. El resultado reportado por el autor es un salto de 14% a 87% de exact match completo (los 11 campos correctos) sobre 100 documentos de test reservados, y de 49% a 99% en cumplimiento del esquema JSON.

Es relevante ahora porque demuestra que un ajuste fino ligero (18,5 M de parametros entrenables, aproximadamente el 1,2% del total) sobre un modelo de 1.5B puede resolver una tarea de extraccion estructurada en un dominio acotado con hardware de consumo, sin necesidad de modelos de mayor tamano ni de APIs de pago.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA acoplado; cuantizacion 4-bit NF4 con doble cuantizacion durante el entrenamiento |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-1.5B-Instruct tiene 1.500 millones de parametros. El adaptador contiene 18,5 M de parametros entrenables (aproximadamente 1,2%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes) para el entrenamiento QLoRA; el adaptador en si se distribuye en safetensors |
| Idiomas soportados | Portugues (pt), orientado a portugues de Brasil |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.5B parametros. El entrenamiento emplea QLoRA: el modelo base se carga en 4-bit NF4 con doble cuantizacion y se entrenan adaptadores LoRA con rango r = 16, alpha = 32 y dropout de 0,05 sobre las proyecciones q, k, v, o, gate, up y down. El numero de parametros entrenables es de 18,5 M, aproximadamente el 1,2% del total.

Los datos de entrenamiento son 1.600 documentos sinteticos en 6 layouts, publicados en el dataset `SamuelSousa/qlora-invoice-extraction-ptbr`. La optimizacion se realizo durante 1 epoca con learning rate 2e-4, schedule coseno, batch efectivo de 16 y paged AdamW de 8 bits. La perdida se calcula unicamente sobre la respuesta JSON, enmascarando los tokens del prompt. El entrenamiento completo llevo 26 minutos en una Tesla T4 del tier gratuito de Google Colab.

## Capacidades

- Extraccion de informacion estructurada: convierte facturas de servicios (NFS-e) y recibos en portugues de Brasil en un objeto JSON de 11 campos.
- Cumplimiento estricto del esquema: el autor reporta 99% de salida conforme al esquema JSON en el conjunto de test.
- Normalizacion de campos: fechas en formato AAAA-MM-DD, CNPJ con solo los 14 digitos, importes como numeros decimales, y forma de pago restringida a un conjunto cerrado (pix, boleto, transferencia, cartao, dinero).
- Gestion de campos ausentes: devuelve `null` cuando la informacion no esta en el documento, con una tasa reportada de 1 campo alucinado frente a 54 del modelo base.
- Generacion de texto en portugues de Brasil (capacidad heredada del modelo base).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Automatizacion contable: procesar lotes de NFS-e y recibos en texto para generar registros JSON listos para importar en un ERP o sistema de facturacion, reduciendo la transcripcion manual de 11 campos por documento.
- Extraccion en pipelines de cuentas por pagar: alimentar un flujo que recibe documentos de proveedores, ejecuta el adaptador y valida el esquema antes de registrar el gasto, aprovechando el 99% de cumplimiento de esquema reportado.
- Clasificacion y normalizacion de datos maestros: obtener CNPJ, nombre del prestador y del tomador normalizados para deduplicacion y conciliacion de proveedores.
- Procesamiento en local o en el borde: al partir de un modelo de 1.5B cuantizado en 4-bit, puede ejecutarse en una GPU de consumo o incluso en CPU, lo que permite desplegar la extraccion dentro de la infraestructura del cliente sin enviar documentos fiscales a terceros.
- Prototipado rapido en Colab: el adaptador se entreno en 26 minutos en una T4 gratuita, por lo que sirve como plantilla reproducible para adaptar el mismo esquema a otros dominios documentales.
- Validacion previa a la contabilidad: el modelo devuelve `null` en campos ausentes en lugar de inventar valores, lo que facilita reglas de revision humana sobre los documentos incompletos.
- Investigacion sobre QLoRA aplicado a extraccion estructurada: el repositorio incluye notebook, evaluacion y write-up comparando modelo base y adaptador con el mismo prompt y la misma cuantizacion.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 100 documentos de test reservados, con el mismo prompt y el mismo modelo en 4-bit:

| Metrica | Modelo base | Adaptador |
|---|---:|---:|
| Exact match (11 campos correctos) | 14% | 87% |
| Exact match en layouts no vistos en entrenamiento | 20% | 74% |
| Salida conforme al esquema JSON | 49% | 99% |
| Precision a nivel de campo | 74,7% | 98,7% |
| Campos alucinados | 54 | 1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en 4-bit ocupa aproximadamente 1 GB de pesos; en float16, alrededor de 3 GB. El adaptador anade unos 18,5 M de parametros, despreciables en comparacion.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente en 4-bit; el autor uso una Tesla T4 para el entrenamiento. Para inferencia en float16 bastan 6-8 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida en cuantizacion 4-bit.
- Opciones de despliegue: `transformers` con `peft` (flujo documentado por el autor); `llama.cpp` u `Ollama` requieren fusionar el adaptador con el modelo base y convertir a GGUF; vLLM y TGI son posibles tras fusionar el adaptador con `merge_and_unload`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La generacion se limita a `max_new_tokens=256` con decodificacion greedy (`do_sample=False`), lo que acota el coste por documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamuelSousa/qlora-invoice-extraction-ptbr (adaptador) | 18,5 M entrenables sobre base de 1.5B | No disponible | Extraccion NFS-e/recibo a JSON en pt-BR | MIT | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen2.5-1.5B-Instruct (modelo base) | 1.500 M | No disponible en la informacion proporcionada | Instrucciones generales, multilingue | No disponible en la informacion proporcionada | Hugging Face |
| Otros adaptadores LoRA de extraccion documental | No disponible | No disponible | Extraccion estructurada | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros para comparar el adaptador con alternativas equivalentes de extraccion documental en portugues de Brasil.

## Limitaciones y advertencias

- Entrenado con datos sinteticos: los documentos reales presentan mayor variabilidad, por lo que es obligatorio validar sobre documentos propios antes de cualquier uso en produccion.
- Atajo conocido en documentos RPS: en impresiones de Recibo Provisorio de Servicios (RPS), un layout no visto en entrenamiento, el modelo tiende a etiquetar el documento como `recibo` en lugar de `nfse`, porque la palabra "RECIBO" solo aparecia en recibos durante el entrenamiento.
- Ambito geografico limitado: disenado exclusivamente para documentos brasileños en portugues, con importes en reales brasileños (BRL) y CNPJ.
- Validacion obligatoria de la salida: el autor recomienda comprobar el JSON y la aritmetica antes de registrar cualquier dato en contabilidad.
- Riesgo de alucinacion residual: aunque el adaptador reduce los campos alucinados de 54 a 1 en el test, el riesgo no es cero.
- La model card incluye enlaces con marcador `SEU-USUARIO` sin sustituir, por lo que las URLs del repositorio y del dataset no son directamente resolubles tal como aparecen.
- Uso comercial: la licencia MIT lo permite, pero la ausencia de validacion sobre datos reales traslada al integrador la responsabilidad de evaluar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/SamuelSousa/qlora-invoice-extraction-ptbr
- Dataset: https://huggingface.co/datasets/SamuelSousa/qlora-invoice-extraction-ptbr
- Repositorio de codigo, notebook y evaluacion (enlace tal como aparece en la model card, con marcador sin sustituir): https://github.com/SEU-USUARIO/qlora-invoice-extraction-ptbr
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
