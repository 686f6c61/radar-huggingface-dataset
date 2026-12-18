# SamuelSousa/qlora-invoice-extraction-ptbr

## Resumen

`SamuelSousa/qlora-invoice-extraction-ptbr` es un adaptador LoRA entrenado con QLoRA sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Su proposito es convertir facturas de servicios brasileñas (NFS-e) y recibos en texto libre en un registro JSON estricto de 11 campos, con validacion de esquema y valores nulos explicitos cuando un dato no aparece en el documento.

El adaptador lo publica el usuario SamuelSousa y se distribuye bajo licencia MIT con la libreria PEFT. La relevancia practica esta en la mejora medida frente al modelo base: sobre 100 documentos de test, el exact match completo pasa del 14% al 87%, la precision por campo del 74,7% al 98,7% y los campos alucinados bajan de 54 a 1, manteniendo el mismo prompt y la misma cuantizacion 4-bit.

El entrenamiento se realizo en una Tesla T4 gratuita de Google Colab en 26 minutos con 1.600 documentos sinteticos en seis layouts, lo que lo convierte en un ejemplo reproducible de extraccion estructurada de bajo coste para el dominio fiscal brasileño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | 18,5 M entrenables en el adaptador (aprox. 1,2% del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Base en 4-bit NF4 con doble cuantizacion durante el entrenamiento QLoRA |
| Idiomas soportados | Portugues (pt) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.500 millones de parametros. El ajuste fino emplea QLoRA con cuantizacion 4-bit NF4 y doble cuantizacion del modelo base. La configuracion LoRA usa r = 16, alpha = 32, dropout 0,05 y se aplica sobre las proyecciones q, k, v, o, gate, up y down, lo que da 18,5 M de parametros entrenables (aproximadamente el 1,2% del total).

El dataset de entrenamiento contiene 1.600 documentos sinteticos distribuidos en seis layouts, publicados en `SamuelSousa/qlora-invoice-extraction-ptbr`. Se entreno durante 1 epoca con learning rate 2e-4, schedule coseno, batch efectivo de 16 y AdamW 8-bit con paginacion. La perdida se calcula unicamente sobre la respuesta JSON, enmascarando los tokens del prompt. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Extraccion de informacion estructurada: convierte documentos fiscales brasileños en texto libre a un objeto JSON de 11 campos.
- Salida estricta segun esquema: el 99% de las salidas del adaptador siguen el esquema JSON frente al 49% del modelo base.
- Gestion de campos ausentes: devuelve `null` cuando el dato no aparece en el documento, con una tasa de campos alucinados de 1 sobre 100 documentos de test.
- Normalizacion de campos: fechas en formato AAAA-MM-DD, CNPJ con 14 digitos, importes como numeros y forma de pago restringida a un conjunto cerrado de valores.
- Clasificacion del tipo de documento: distingue entre `nfse` y `recibo`.
- Generacion de texto en portugues: heredada del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas al portugues segun la model card.
- Capacidades especiales: no se documentan modo thinking, vision ni audio.

## Casos de uso

- Automatizacion contable de NFS-e: el adaptador transforma facturas de servicios brasileñas en registros JSON listos para ingesta en un ERP o sistema de contabilidad, con una precision por campo del 98,7% en el conjunto de test.
- Procesamiento de recibos de servicios: extrae prestador, tomador, descripcion, importes y forma de pago de recibos en texto libre, normalizando fechas y CNPJ para su validacion posterior.
- Pipelines de ingestion documental: al devolver JSON estricto en el 99% de los casos, la salida puede validarse con un esquema JSON y encadenarse a validaciones aritmeticas antes de persistir en base de datos.
- Clasificacion y enrutado de documentos fiscales: el campo `tipo_documento` permite separar NFS-e de recibos en un flujo de triaje previo a la extraccion.
- Prototipado en entornos con recursos limitados: al entrenarse en una T4 gratuita en 26 minutos y ocupar 0,1 GB el repositorio, es adecuado para pruebas de concepto en equipos pequenos.
- Extraccion en local sin dependencia de API: el adaptador puede cargarse con PEFT y Transformers en una GPU consumer, lo que permite procesar documentos sensibles sin enviarlos a servicios externos.
- Generacion de datos etiquetados: el esquema de salida y el dataset sintetico asociado sirven como base para construir o ampliar conjuntos de entrenamiento en el dominio fiscal brasileño.

## Benchmarks y rendimiento

Resultados sobre 100 documentos de test retenidos, con el mismo prompt y el mismo modelo en 4-bit:

| Metrica | Modelo base | Adaptador |
|---|---:|---:|
| Exact match (11 campos correctos) | 14% | 87% |
| Exact match en layouts no vistos en entrenamiento | 20% | 74% |
| Salida conforme al esquema JSON | 49% | 99% |
| Precision por campo | 74,7% | 98,7% |
| Campos alucinados | 54 | 1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 1.500 millones de parametros y el adaptador 18,5 M, por lo que en fp16 el peso ronda los 3 GB y en 4-bit aproximadamente 1 GB, mas la cache KV.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4 (Google Colab gratuito); para inferencia son suficientes GPUs consumer con 6-8 GB de VRAM.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores con cuantizacion 4-bit u 8-bit.
- Opciones de despliegue: Transformers con PEFT (mostrado en la model card); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SamuelSousa/qlora-invoice-extraction-ptbr` | 1,5B base + 18,5M adaptador | No disponible | Extraccion JSON de NFS-e y recibos en portugues | MIT | Hugging Face (PEFT) |
| `Qwen/Qwen2.5-1.5B-Instruct` (base) | 1,5B | No disponible en esta ficha | Instrucciones generales multilingues | No disponible en esta ficha | Hugging Face |
| Alternativas especializadas en extraccion de facturas | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos disponibles es frente al modelo base: el adaptador mejora el exact match del 14% al 87% y reduce los campos alucinados de 54 a 1 en el mismo conjunto de 100 documentos.

## Limitaciones y advertencias

- Entrenado con datos sinteticos: los documentos reales presentan mayor variabilidad, por lo que debe validarse con documentos propios antes de cualquier uso en produccion.
- Atajo conocido en documentos RPS: en impresiones de Recibo Provisorio de Servicios, un layout no visto en entrenamiento, el modelo tiende a etiquetar el documento como `recibo` en lugar de `nfse`, porque la palabra "RECIBO" solo aparecio en recibos durante el entrenamiento.
- Ambito geografico limitado: disenado exclusivamente para documentos brasileños en portugues, con importes en BRL y CNPJ.
- Validacion obligatoria de la salida: debe comprobarse el JSON y la aritmetica antes de registrar cualquier dato en contabilidad.
- Riesgo de alucinacion: aunque reducido a 1 campo sobre 100 documentos de test, no es nulo.
- Licencia MIT: permite uso comercial, pero la model card no detalla condiciones adicionales del dataset sintetico asociado.
- Dependencia del prompt: el adaptador fue entrenado con una instruccion concreta; desviarse de ella puede degradar el formato de salida.

## Enlaces

- Hugging Face: https://huggingface.co/SamuelSousa/qlora-invoice-extraction-ptbr
- Dataset: https://huggingface.co/datasets/SamuelSousa/qlora-invoice-extraction-ptbr
- Codigo, notebook, evaluacion y write-up: https://github.com/samuelvssousa-sudo/qlora-invoice-extraction-ptbr
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
