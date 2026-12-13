# shreyakommuri/sys1-extract-qwen3.5-4b-v1

## Resumen

sys1-extract-qwen3.5-4b-v1 es un ajuste fino por LoRA (fusionado en los pesos finales) del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario shreyakommuri. Su propósito es la extracción de información guiada por esquema en formato JSON a partir de textos largos y ruidosos: correos electrónicos, facturas y extractos bancarios procesados por OCR, y transcripciones de llamadas. El modelo está entrenado exclusivamente con datos sintéticos, lo que conviene tener en cuenta a la hora de evaluar su comportamiento en dominios reales.

El modelo conserva la arquitectura y el tamaño del base: aproximadamente 4.539 millones de parámetros (4,54 mil millones), pesos en safetensors y licencia Apache 2.0. La model card indica que se carga con vLLM igual que el modelo base, que debe usarse con el modo de razonamiento (thinking) desactivado y que el decodificado JSON guiado es la forma prevista de consumo. No se detallan la longitud de contexto, los idiomas soportados ni los datos de entrenamiento más allá de su carácter sintético.

Su relevancia actual radica en el nicho concreto que cubre: la extracción estructurada fiable es una pieza habitual en pipelines de automatización documental, y un modelo pequeño de 4B con decodificado guiado puede desplegarse en hardware modesto frente a alternativas de mayor tamaño. No obstante, el repositorio no registra descargas ni valoraciones y la información pública es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, según el campo `qwen3_5` de los tags); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 (aproximadamente 4,54 mil millones) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del Qwen/Qwen3.5-4B mediante LoRA, cuyos adaptadores se han fusionado en los pesos finales, de modo que se carga y sirve como el modelo base. La arquitectura subyacente es la del Qwen3.5-4B (transformer decoder-only), aunque la información proporcionada no detalla número de capas, dimensiones ocultas, mecanismo de atención ni longitud de contexto nativa.

El entrenamiento se realizó únicamente con datos sintéticos, orientados a la extracción JSON guiada por esquema en tres tipos de fuente: correos, documentos financieros digitalizados por OCR (facturas y extractos bancarios) y transcripciones de llamadas. La model card no especifica el volumen de tokens, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO. La innovación práctica del modelo no reside en la arquitectura, sino en la combinación de un ajuste específico para extracción estructurada con decodificado JSON guiado en vLLM y el modo thinking desactivado.

## Capacidades

- Extracción de información guiada por esquema: genera JSON que se ajusta a un esquema definido por el usuario a partir de texto libre.
- Procesamiento de documentos ruidosos: entrenado para entradas procedentes de OCR (facturas, extractos bancarios) y transcripciones de llamadas.
- Extracción desde correos electrónicos: identificación de campos estructurados en hilos y mensajes.
- Integración con decodificado JSON guiado: pensado para usarse con guided decoding en vLLM, lo que restringe la salida al esquema.
- Modo thinking desactivable: la model card recomienda desactivar el razonamiento explícito para este caso de uso.
- Capacidades generales del base (generación de texto, código, multilingüismo): no documentadas específicamente para este ajuste; no disponibles.
- Tool calling y uso como agente: no disponible en la información proporcionada.

## Casos de uso

- Automatización de cuentas a pagar: extracción de campos de facturas (número, fecha, proveedor, base imponible, IVA, total) a partir de texto OCR, con salida JSON validada por esquema para su ingesta directa en un ERP.
- Conciliación bancaria: extracción de movimientos (fecha, concepto, importe, saldo) de extractos bancarios digitalizados y volcado estructurado a una base de datos.
- Procesamiento de correo entrante: clasificación y extracción de datos de contacto, referencias de pedido o importes en correos de clientes para enrutarlos a un sistema de tickets.
- Análisis de transcripciones de llamadas: extracción de motivos de contacto, compromisos y datos del cliente desde transcripciones de centros de atención, alimentando analítica posterior.
- Enriquecimiento de pipelines RAG o ETL: uso como paso de normalización que convierte texto no estructurado en registros JSON consistentes antes de indexar o almacenar.
- Despliegue en hardware modesto: al tratarse de un modelo de 4B con licencia Apache 2.0, puede servirse con vLLM en una sola GPU para tareas de extracción de alto volumen y baja latencia.
- Prototipado de esquemas de extracción: validación rápida de nuevos esquemas JSON sobre datos sintéticos antes de invertir en anotación real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 4,54 mil millones de parámetros, en FP16/BF16 requiere aproximadamente 9-10 GB de pesos, más memoria para caché KV; en cuantizaciones de 8 bits o 4 bits el requisito de pesos baja a unos 5 GB o 3 GB respectivamente.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) y en GPUs de datacenter (A100, H100) para mayor throughput.
- ¿Cabe en GPU de consumo? Previsiblemente sí en FP16 en GPUs con 16-24 GB, y en cuantizaciones menores en GPUs de 8-12 GB; el autor no publica variantes cuantizadas.
- Opciones de despliegue: vLLM es la vía indicada por el autor (carga como el modelo base, con guided JSON decoding y thinking desactivado). Otras opciones (llama.cpp, Ollama, TGI) no están documentadas para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-extract-qwen3.5-4b-v1 | ~4,54 B | No disponible | Extracción JSON guiada por esquema (fine-tune de Qwen3.5-4B) | Apache 2.0 | Hugging Face, sin descargas registradas |
| Qwen/Qwen3.5-4B (base) | ~4,54 B | No disponible | Modelo generalista | Según el base (no verificado aquí) | Hugging Face |
| Otros fine-tunes de extracción de la familia Qwen | Variable | Variable | Extracción estructurada | Variable | No disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente con datos sintéticos: el comportamiento en documentos reales (formatos, ruido OCR, jerga) puede degradarse respecto a lo observado en el dominio sintético.
- Riesgo de alucinación: como todo modelo generativo, puede inventar valores de campo cuando el esquema exige un dato ausente; conviene validar la salida contra el esquema y aplicar comprobaciones posteriores.
- Sin métricas publicadas: no hay benchmarks ni evaluaciones de precisión/recall por campo, lo que dificulta estimar su calidad frente a alternativas.
- Idiomas y contexto no documentados: se desconoce el soporte multilingüe efectivo y la longitud máxima de entrada.
- Uso previsto restringido: la model card recomienda thinking desactivado y decodificado JSON guiado; usarlo fuera de ese modo puede degradar la calidad de la extracción.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen3.5-4B antes de producción.
- Madurez del repositorio: sin descargas ni valoraciones, sin pipeline declarado y con información técnica mínima; tratar como modelo experimental.

## Enlaces

- Hugging Face: https://huggingface.co/shreyakommuri/sys1-extract-qwen3.5-4b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
