# sumankumarbhadra/qwen2.5-0.5b-invoice-extractor-lora

## Resumen

El modelo `qwen2.5-0.5b-invoice-extractor-lora` es un adaptador LoRA desarrollado por el usuario sumankumarbhadra sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su proposito es convertir texto plano de facturas en JSON estructurado con siete campos fijos: numero de factura, nombre del proveedor, fecha, subtotal, impuestos, importe total y divisa. Resuelve un problema muy concreto de extraccion de informacion: transformar documentos semiestructurados en registros normalizados listos para ingesta en sistemas contables o ERP.

El adaptador es extremadamente ligero: solo entrena el 0,44% de los parametros del modelo base (rango LoRA 16, alpha 32, dropout 0,05 sobre las proyecciones q, k, v y o). El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only de 0,5 mil millones de parametros publicado por el equipo Qwen de Alibaba, con una ventana de contexto de 32 768 tokens segun su model card original (dato no verificado en la informacion proporcionada). El adaptador en si no redistribuye los pesos del base.

La relevancia de esta ficha es doble: por un lado, ilustra como un modelo pequeno (0,5B) con un ajuste fino muy acotado puede superar ampliamente a su base en una tarea de extraccion estructurada, pasando de un 19,19% a un 84,85% de coincidencia exacta de registro en un conjunto de test sintetico de 99 ejemplos. Por otro, muestra las limitaciones de los adaptadores LoRA de nicho: sin licencia declarada, sin idiomas documentados y con un unico caso de uso valido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 0,5B en el modelo base; adaptador LoRA de ~0,44% de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion del adaptador; el base Qwen2.5-0.5B-Instruct declara 32 768 tokens en su model card original (no verificado aqui) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponibles (el dataset de entrenamiento incluye facturas de India, EE. UU., Reino Unido y Alemania, con divisas INR, USD, GBP y EUR) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar. El ajuste fino emplea LoRA con rango 16, alpha 32 y dropout 0,05, aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`. Solo se entrena el 0,44% de los parametros. La configuracion de entrenamiento usa 785 ejemplos de entrenamiento y 98 de validacion, 5 epocas, learning rate 1e-4, batch efectivo de 16, longitud maxima de secuencia de 512, precision BF16, perdida calculada solo sobre los tokens del asistente (assistant-only loss), sin packing y seleccion del mejor checkpoint por perdida de validacion (mejor epoca: la 4).

El dataset es completamente sintetico y cubre facturas de India, Estados Unidos, Reino Unido y Alemania, con divisas INR, USD, GBP y EUR. Incluye variacion en etiquetas de proveedor, numero de factura, subtotal, impuestos y total; formatos de fecha; descuentos; envio; informacion de cliente; numeros de pedido; identificadores fiscales; datos bancarios y ruido de maquetacion. No se menciona el uso de RLHF ni DPO; el ajuste es supervisado sobre pares entrada-salida con perdida solo en la respuesta.

La innovacion tecnica destacable no esta en la arquitectura sino en la receta de decodificacion: el autor insiste en usar decodificacion determinista (`do_sample=False`) con `repetition_penalty=1.0`. Un valor superior a 1,0 degrada significativamente la precision porque la tarea exige copiar literalmente valores numericos que ya aparecen en la entrada, y penalizar repeticiones suprime esos numeros correctos.

## Capacidades

- Extraccion de informacion estructurada de facturas en texto plano a JSON estricto con siete campos fijos.
- Normalizacion de fechas al formato `YYYY-MM-DD`.
- Normalizacion de divisas a codigos ISO (`USD`, `INR`, `GBP`, `EUR`) a partir de simbolos como `$`, `US$`, `₹`, `£` y `€`.
- Representacion de campos ausentes como `null`, sin inventar valores.
- Devolucion de importes monetarios como numeros JSON, no como cadenas.
- Salida sin Markdown, sin explicaciones y sin texto adicional (segun el prompt de sistema prescrito).
- Generacion de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct (no es el foco del adaptador).
- Soporte de tool calling: no documentado para este adaptador; el base Qwen2.5-Instruct lo soporta, pero el ajuste fino no lo preserva necesariamente.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingues: no documentadas; el dataset cubre facturas en varios paises pero no se especifica el idioma del texto de las facturas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Automatizacion de cuentas por pagar: el adaptador convierte el texto extraido por OCR de una factura en un registro JSON listo para insertar en un ERP o en una hoja de calculo, eliminando la introduccion manual de numero, proveedor, fecha, subtotal, impuestos y total.
- Validacion de facturas en pipelines de ingesta: al devolver siempre JSON valido (100% en el test sintetico) y usar `null` para campos ausentes, el resultado se puede validar con un esquema JSON y derivar a revision humana solo cuando falten campos obligatorios.
- Normalizacion de divisas en conciliacion multi-pais: el adaptador mapea simbolos y codigos a `USD`, `INR`, `GBP` o `EUR`, lo que facilita agregar importes de facturas de distintas geografias en un unico libro contable.
- Extraccion por lotes en entornos con recursos limitados: al ser un adaptador sobre un modelo de 0,5B, se puede ejecutar en CPU o en GPU de consumo, lo que permite procesar miles de facturas sin infraestructura dedicada.
- Preprocesado para auditoria fiscal: la normalizacion de fechas a `YYYY-MM-DD` y de importes a numeros JSON permite comparar facturas contra registros contables de forma programatica y detectar discrepancias de subtotal o impuestos.
- Prototipado rapido de un extractor de facturas: sirve como linea base funcional para equipos que quieran evaluar la viabilidad de un pipeline de extraccion estructurada antes de invertir en un modelo mayor o en un servicio gestionado.
- Enriquecimiento de datasets: el adaptador puede etiquetar automaticamente texto de facturas sinteticas o reales para construir conjuntos de datos de entrenamiento o de evaluacion de otros sistemas.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de test sintetico reservado de 99 ejemplos de facturas:

| Metrica | Modelo base | Modelo ajustado |
|---|---:|---:|
| JSON valido | 93,94% | 100,00% |
| Coincidencia exacta de registro | 19,19% | 84,85% |
| Precision global por campo | 75,18% | 97,84% |

Precision por campo del modelo ajustado:

| Campo | Precision |
|---|---:|
| invoice_number | 100,00% |
| vendor_name | 100,00% |
| invoice_date | 98,99% |
| subtotal | 85,86% |
| tax | 100,00% |
| total_amount | 100,00% |
| currency | 100,00% |

Mejoras respecto al base: coincidencia exacta de registro +65,66 puntos porcentuales, precision global por campo +22,66 puntos porcentuales y JSON valido del 93,94% al 100,00%. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en BF16 ocupa aproximadamente 1 GB de pesos; en cuantizacion de 8 bits, unos 0,5 GB; en 4 bits, unos 0,3 GB. El adaptador LoRA anade unos pocos MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; una RTX 3060, RTX 4060 o superior es mas que suficiente. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado por el autor), `vLLM` con soporte de adaptadores LoRA, `llama.cpp`/`Ollama` tras fusionar el adaptador con el base y convertir a GGUF, y `TGI` con adaptadores PEFT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia de decenas de milisegundos por factura en GPU y de unos pocos segundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-invoice-extractor-lora (este) | 0,5B + LoRA | no disponible (base: 32 768) | Extraccion de facturas a JSON | no disponible | Hugging Face, 45 descargas |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | 32 768 (segun model card original, no verificado) | Instrucciones generales | Apache 2.0 (segun model card original, no verificado) | Hugging Face, ampliamente usado |
| Adaptadores LoRA de extraccion de facturas sobre modelos 1B-3B | 1B-3B + LoRA | variable | Extraccion estructurada | variable | variable en Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa. La comparacion mas directa y documentada es contra el propio modelo base, cuyos resultados se recogen en la seccion de benchmarks.

## Limitaciones y advertencias

- El principal modo de error restante es el campo `subtotal`: en algunas facturas donde el subtotal esperado es `null`, el modelo deriva un valor plausible en lugar de devolver `null`.
- La evaluacion se realizo sobre un conjunto de test sintetico de solo 99 ejemplos; el rendimiento en facturas reales con ruido de OCR, maquetaciones atipicas o idiomas distintos del ingles puede ser inferior.
- El dataset de entrenamiento es sintetico y cubre solo India, Estados Unidos, Reino Unido y Alemania con divisas INR, USD, GBP y EUR; facturas de otros paises o divisas no estan cubiertas.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible revisar la licencia del modelo base Qwen2.5-0.5B-Instruct antes de cualquier despliegue en produccion.
- El adaptador no redistribuye los pesos del base; el usuario debe descargar Qwen/Qwen2.5-0.5B-Instruct por separado y aceptar sus terminos.
- La decodificacion debe ser determinista (`do_sample=False`) y con `repetition_penalty=1.0`; usar valores superiores degrada la precision porque suprime la copia literal de importes.
- El prompt de sistema debe respetarse estrictamente; desviarse de las reglas prescritas puede producir Markdown o texto explicativo en lugar de JSON.
- No hay informacion sobre sesgos, comportamiento multilingue ni robustez frente a inyeccion de prompts en el texto de la factura.
- Riesgo de alucinacion: el modelo puede inventar valores plausibles en campos ausentes, especialmente en `subtotal`, a pesar de la instruccion de usar `null`.
- El adaptador esta pensado para extraccion de un unico esquema fijo de siete campos; no admite esquemas personalizados sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sumankumarbhadra/qwen2.5-0.5b-invoice-extractor-lora
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Paper de referencia Qwen2.5 (arxiv:2407.10671): https://arxiv.org/abs/2407.10671
