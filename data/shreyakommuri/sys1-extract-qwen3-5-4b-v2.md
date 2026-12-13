# shreyakommuri/sys1-extract-qwen3.5-4b-v2

## Resumen

sys1-extract-qwen3.5-4b-v2 es un ajuste fino mediante LoRA fusionado (merged) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario shreyakommuri. Su proposito concreto es la extraccion de JSON guiada por esquema (schema-guided JSON extraction) a partir de texto largo, con enfasis en correos electronicos, facturas y extractos bancarios procesados por OCR, y transcripciones de llamadas. No es un modelo generalista: esta especializado en convertir texto no estructurado en salida JSON valida y conforme a un esquema predefinido.

El modelo conserva la arquitectura del Qwen3.5-4B original, con aproximadamente 4.539 millones de parametros totales (4,54 mil millones) y un repositorio de 9,3 GB en formato safetensors. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las del modelo base. Al estar entrenado exclusivamente con datos sinteticos, el autor busca evitar problemas de privacidad derivados de datos reales de clientes.

Su relevancia actual radica en el auge de los pipelines de extraccion estructurada para automatizacion documental: el modelo esta pensado para desplegarse con vLLM igual que el modelo base, con el modo de razonamiento (thinking) desactivado y decodificacion JSON guiada. Es una pieza de infraestructura para tareas de extraccion, no un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B); no se detalla en la model card |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ha ajustado mediante LoRA, cuyos pesos se han fusionado en el modelo final, de modo que se carga igual que el modelo base. La model card no especifica la arquitectura interna mas alla de la herencia del base (transformer denso de unos 4,54 mil millones de parametros), ni detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

El dato tecnico mas relevante es que el entrenamiento se realizo exclusivamente con datos sinteticos, orientados a la extraccion JSON guiada por esquema en textos largos (correos, facturas y extractos bancarios con OCR, transcripciones de llamadas). El autor recomienda su uso con el modo thinking desactivado y con decodificacion JSON guiada (guided JSON decoding), lo que sugiere que el ajuste esta optimizado para producir salidas estructuradas directamente, sin cadena de razonamiento intermedia.

## Capacidades

- Extraccion de JSON guiada por esquema a partir de texto no estructurado.
- Procesamiento de documentos largos: correos electronicos, facturas y extractos bancarios con OCR, transcripciones de llamadas.
- Generacion de salida estructurada compatible con decodificacion JSON guiada en vLLM.
- Funcionamiento con el modo thinking desactivado, orientado a latencia baja y salida directa.
- Capacidades generales de generacion de texto, razonamiento y codigo heredadas del modelo base Qwen3.5-4B (no verificadas especificamente para este ajuste).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas: el modelo recibe el texto OCR de una factura y un esquema JSON (numero, fecha, emisor, lineas, importes, IVA) y devuelve el JSON relleno, lo que permite automatizar la contabilidad de proveedores sin reglas manuales por formato.
- Procesamiento de extractos bancarios: a partir del texto OCR de un extracto, extraer movimientos estructurados (fecha, concepto, importe, saldo) conforme a un esquema fijo, adecuado para conciliacion bancaria automatizada.
- Enriquecimiento de correos electronicos: convertir correos de clientes o proveedores en campos estructurados (pedido, referencia, fecha de entrega, contacto) para alimentar un CRM o un sistema de ticketing.
- Analisis de transcripciones de llamadas: extraer de la transcripcion de una llamada de atencion al cliente campos como motivo, resolucion, importe o identificador de pedido, utiles para control de calidad y analitica.
- Pipelines de ingestion documental: al cargarse con vLLM igual que el base y con decodificacion JSON guiada, encaja como etapa de extraccion dentro de un ETL documental que procesa lotes de documentos y valida la salida contra el esquema.
- Automatizacion de back office financiero: extraccion de campos de estados de cuenta y justificantes para alimentar sistemas de auditoria o de deteccion de fraude, con la ventaja de que el entrenamiento solo uso datos sinteticos, lo que reduce el riesgo de fuga de datos reales en el ajuste.
- Prototipado rapido de extractores por dominio: al ser un ajuste pequeno (4,54 mil millones de parametros) y con licencia Apache 2.0, sirve como base para validar esquemas de extraccion antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud para un modelo denso de 4,54 mil millones de parametros: en FP16/BF16 los pesos ocupan aproximadamente 9 GB, por lo que se necesitan alrededor de 10-12 GB de VRAM contando cache KV; en cuantizacion de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: no especificadas por el autor. Para FP16, una GPU con 16 GB o mas (por ejemplo, RTX 4090, A100 40 GB, H100) es suficiente en terminos de memoria; para cuantizacion en 4 bits podria caber en GPU de consumo con 8 GB, si bien no hay confirmacion oficial.
- Cabe en GPU de consumo: probablemente si en modelos con 8-16 GB de VRAM segun cuantizacion, aunque el dato no esta confirmado.
- Opciones de despliegue: vLLM (recomendado por el autor, igual que el modelo base, con guided JSON decoding y thinking desactivado). Otras opciones como llama.cpp, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-extract-qwen3.5-4b-v2 | 4.539.265.536 | no disponible | Extraccion JSON guiada por esquema | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B (base) | no disponible en la informacion | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| Alternativas de extraccion estructurada de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la informacion proporcionada; la unica comparacion posible es con el modelo base del que deriva.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: el rendimiento sobre documentos reales (OCR ruidoso, formatos atipicos, idiomas distintos del de entrenamiento) no esta validado en la model card.
- Especializado en extraccion JSON: no debe emplearse como asistente general ni para tareas conversacionales o de razonamiento abierto sin evaluacion previa.
- Requiere decodificacion JSON guiada y thinking desactivado para su uso previsto; fuera de esa configuracion el comportamiento puede degradarse.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar valores ausentes en el texto de entrada; conviene validar la salida contra el esquema y contra el documento original.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B del que deriva.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por terceros.
- Fecha de creacion y actualizacion muy recientes (13 de diciembre de 2026), sin historial de versiones documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shreyakommuri/sys1-extract-qwen3.5-4b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
