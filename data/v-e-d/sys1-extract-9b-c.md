# V-E-D/sys1-extract-9b-c

## Resumen

sys1-extract-9b-c es un modelo de lenguaje de 8.953.803.264 parámetros (8,95B) desarrollado por V-E-D mediante fine-tuning supervisado del modelo base Qwen/Qwen3.5-9B. Su propósito es muy concreto: dado un documento (correo de negocio, factura, extracto bancario, nómina o transcripción de llamada o reunión) y una pregunta acompañada de un JSON Schema, devolver un único objeto JSON que cumpla ese esquema. No es un asistente generalista, sino un extractor de información estructurada de dominio estrecho.

El modelo se construyó para la Interfaze System 1 Extraction Challenge y se evalúa con el evaluador SOB (github.com/InterfazeAI/sob). La arquitectura subyacente es la de Qwen3.5-9B (transformer con proyecciones de atención lineal), pero se ha recortado el codificador de visión y la cabeza de predicción multi-token del modelo base, lo que reduce los parámetros de 9,65B a 8,95B y lo convierte en un modelo estrictamente de texto. El contexto declarado en los ejemplos de despliegue es de 262.144 tokens (`--max-model-len 262144`).

Es relevante para equipos que necesitan automatizar la extracción de campos desde documentos empresariales con salida JSON validable y latencia baja (unos 2,2 segundos por petición en una RTX PRO 6000 con vLLM). Su licencia Apache 2.0 y el formato de pesos FP8 compatible con vLLM sin flags adicionales facilitan su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B (incluye proyecciones de atención lineal); sin codificador de visión ni cabeza de predicción multi-token |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (según el comando de despliegue de la model card) |
| Tipos de cuantizacion | Pesos publicados en FP8: W8A8 con bloques 128x128 en MLP, atención y proyecciones de atención lineal; lm_head FP8 por canal; embeddings y normas en bf16 |
| Idiomas soportados | No disponible (entrenado sobre documentos en inglés con convenciones empresariales indias) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con compressed-tensors); tamaño del repo 10,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer con atención lineal en parte de sus capas. El autor elimina el codificador de visión y la cabeza de predicción multi-token del modelo base, dejando un modelo solo de texto de 8,95B parámetros. Sobre esa base se aplicó un fine-tuning con LoRA de rango 32 en todas las proyecciones de atención y MLP, posteriormente fusionado en los pesos base. El entrenamiento usó un learning rate de 2,5e-4 y consumió 150 minutos en una única H100.

Los datos de entrenamiento son documentos sintéticos generados a partir de plantillas: correos con cambios de pedido, facturas, extractos bancarios, nóminas, llamadas de pedido y soporte, y reuniones de diseño de producto con ruido de transcripción automática. Aproximadamente un tercio de las muestras incluyen esquemas que piden listas. Una de las variantes promediadas incorporó además 763 filas del split público de texto de SOB. Las respuestas se escriben como JSON indentado, imitando el estilo del modelo base. Los pesos finales son el promedio uniforme (model soup) de tres fine-tunes LoRA del mismo base, que obtuvo mejor puntuación que cualquiera de ellos por separado. No se usaron registros de evaluación ni de test para el entrenamiento.

Una innovación operativa destacable es el comportamiento de salida para campos calculados: el modelo escribe primero una línea corta de aritmética y después el objeto JSON. El parser de SOB toma el `{...}` más externo, de modo que la respuesta se lee con normalidad; bajo un decodificador que fuerza el esquema, el modelo responde solo con el JSON.

## Capacidades

- Extracción de información estructurada: responde a una pregunta sobre un documento con un único objeto JSON que sigue un JSON Schema dado.
- Procesamiento de documentos empresariales: correos con cambios de pedido, facturas, extractos bancarios, nóminas y transcripciones de llamadas y reuniones.
- Cálculo de campos derivados: totales de pedido, sumas de factura y algunos totales de extractos, con una línea de aritmética previa al JSON.
- Salida compatible con decodificadores de structured output: funciona con y sin un decodificador que fuerce el esquema.
- Modo thinking desactivado por defecto: la plantilla de chat fija `enable_thinking = false` salvo que se indique lo contrario.
- Soporte de listas en el esquema: entrenado con esquemas que solicitan listas en aproximadamente un tercio de las muestras.
- Solo texto: no procesa imágenes ni audio a pesar de heredar la base multimodal de Qwen3.5.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso; el modelo está especializado en una única tarea de extracción.

## Casos de uso

- Extracción de campos de facturas: recibir el texto de una factura y un esquema con número, fecha, emisor, líneas de detalle e importes, y obtener un JSON validable para alimentar el ERP. El modelo está entrenado específicamente con facturas y calcula sumas de línea.
- Procesamiento de nóminas: extraer salario bruto, deducciones, neto y periodo de pago de nóminas con convenciones indias (₹, lakh, GST), integrándose en un pipeline de nóminas automatizado.
- Lectura de extractos bancarios: convertir transacciones y saldos en JSON estructurado para conciliación contable. Es su área más débil cuando hay decenas de filas que sumar, por lo que conviene validar los totales.
- Análisis de correos de negocio: detectar cambios de pedido, importes y referencias en correos entrantes y emitir un JSON que dispare acciones en un sistema de gestión de pedidos.
- Transcripción de llamadas de soporte: a partir del texto de una llamada, extraer motivo, producto, resultado y datos del cliente según un esquema, para clasificación y analítica posterior.
- Actas de reuniones de diseño de producto: extraer decisiones, responsables y acciones de transcripciones con ruido de speech-to-text, tolerando imperfecciones del texto de entrada.
- Enriquecimiento de documentos en lote con vLLM: desplegar el modelo con `vllm serve V-E-D/sys1-extract-9b-c --max-model-len 262144` y procesar documentos a unos 2,2 segundos por petición en una RTX PRO 6000, con decodificación greedy (temperatura 0) y límite de salida de 2.048 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que el modelo fue puntuado con el conjunto oculto del reto y remite a la tabla de clasificación de Interfaze, sin cifras concretas. El único dato de rendimiento aportado es la latencia media de aproximadamente 2,2 segundos por petición en una RTX PRO 6000 con vLLM.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos publicados en FP8 ocupan aproximadamente 9 GB; con overhead de contexto y caché KV, un despliegue práctico requiere del orden de 12-16 GB para contextos moderados, y bastante más para aprovechar los 262.144 tokens de contexto.
- GPU recomendadas: H100 (usada en el entrenamiento) y RTX PRO 6000 (medida de latencia de la model card) para producción; A100 40/80 GB como alternativa.
- GPU de consumo: el modelo en FP8 cabe en GPUs consumer con 16 GB o más de VRAM (por ejemplo RTX 4080/4090/5090), aunque el soporte de FP8 en estas tarjetas depende del backend; en su defecto puede recurrirse a cuantizaciones adicionales no publicadas por el autor.
- Opciones de despliegue: vLLM es el backend documentado y carga los pesos FP8 sin flags adicionales; la librería declarada es transformers. No se documentan despliegues con llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 2,2 segundos por petición en una RTX PRO 6000 con vLLM; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-E-D/sys1-extract-9b-c | 8,95B | 262.144 tokens | Extracción JSON con esquema sobre documentos empresariales | Apache 2.0 | Hugging Face, pesos FP8 |
| Qwen/Qwen3.5-9B (base) | 9,65B | No disponible en la informacion proporcionada | Modelo generalista multimodal con thinking | No disponible en la informacion proporcionada | Hugging Face |
| Alternativas especializadas en extracción JSON | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base Qwen3.5-9B es la referencia directa: sys1-extract-9b-c sacrifica visión, la cabeza multi-token y capacidades generalistas para ganar precisión en extracción con esquema y un formato de pesos FP8 listo para vLLM. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Extractos bancarios largos: es su punto más débil; los totales que suman decenas de filas suelen ser incorrectos, por lo que conviene recalcular esos campos fuera del modelo.
- Dominio estrecho: entrenado sobre documentos en inglés con convenciones empresariales indias (₹, lakh, GST); otros formatos e idiomas están menos probados.
- Riesgo de alucinación en campos calculados: la línea de aritmética previa al JSON no garantiza que el resultado sea correcto.
- Salida no siempre JSON puro: sin decodificador que fuerce el esquema, el modelo antepone una línea de cálculo; los parsers deben extraer el objeto `{...}` más externo.
- Sin capacidades generalistas: no debe usarse como asistente conversacional, para código, matemáticas generales ni tool calling; el recorte de visión y de la cabeza multi-token elimina esas funciones del base.
- Sesgos: no se documentan análisis de sesgo; los datos sintéticos de plantilla pueden no cubrir la variabilidad real de documentos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre exactitud en producción; se recomienda validación con esquema y reglas de negocio adicionales.
- Contexto: aunque el despliegue sugiere 262.144 tokens, no se documenta el rendimiento real en contextos muy largos ni la calidad de extracción con documentos que superen varias decenas de páginas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/V-E-D/sys1-extract-9b-c
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Evaluador SOB: https://github.com/InterfazeAI/sob
- Reto Interfaze System 1 Extraction Challenge y tabla de clasificación: no disponible (referenciado en la model card sin URL directa)
