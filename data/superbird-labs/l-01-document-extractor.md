# superbird-labs/l-01-document-extractor

## Resumen

L-01 Document Extractor es un adaptador LoRA sobre el modelo base Qwen3.5-0.8B, desarrollado por superbird labs (unidad de lenguaje) para una tarea muy concreta: leer un documento y devolver exactamente el objeto JSON que describe un esquema proporcionado por el usuario. No es un modelo de propósito general, sino una unidad especializada entrenada con GRPO (Group Relative Policy Optimization) para maximizar el porcentaje de campos de primer nivel correctos tras normalización de fechas, horas e importes.

El modelo parte de una arquitectura híbrida de 24 capas con un ritmo 3:1 (18 capas de DeltaNet con compuertas, que actúan como memoria rápida, y 6 capas de atención completa), anchura 1024 y 0,8 mil millones de parámetros. El adaptador LoRA (r16) se entrena en una sola GPU L40S durante 27 minutos y 60 pasos de GRPO, lo que lo convierte en un ejemplo de ajuste eficiente y reproducible con el motor open source surogate.

Su relevancia actual reside en la combinación de tres factores: extracción estructurada fiable (87,8 % de campos correctos frente al 67,6 % del base), ejecución en portátil (0,8B, cuantizable a pocos GB) y privacidad por diseño, ya que los documentos no salen de la máquina. Cubre 30 tipos de documento en 16 idiomas y está pensado para integrarse en flujos de CRM, facturación o triaje de correo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 24 capas (18 gated DeltaNet + 6 full attention), anchura 1024 |
| Parametros totales | 0,8B (modelo base); adaptador LoRA r16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Documentos de hasta ~2.000 tokens (rango de entrenamiento) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el base admite las cuantizaciones habituales de Qwen3.5, pero no se detallan) |
| Idiomas soportados | Ingles y multilingue (16 idiomas en la tarea de extraccion) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida con 24 capas organizadas en un ritmo 3:1: 18 capas de gated DeltaNet (memoria recurrente rápida) y 6 capas de atención completa (mirada profunda hacia atrás), con anchura 1024. Sobre este base se entrena un adaptador LoRA de rango 16 mediante GRPO, con 16 documentos por paso y 8 rollouts por documento, respuestas de hasta 512 tokens y modo de razonamiento desactivado (thinking off). El entrenamiento completo son 60 pasos en una única GPU L40S, 27 minutos en total.

La función de recompensa es el porcentaje de campos de primer nivel que coinciden tras normalizar (fechas en formato yyyy-mm-dd, horas en hh:mm, importes como números). Un JSON roto puntúa 0. Se usó el dataset LiquidAI/structured-extraction (Apache-2.0), con 5.888 documentos de entrenamiento y 500 de test reservados. La innovación principal no está en la arquitectura sino en el bucle de RL: el base tendía a devolver el esquema en lugar del objeto relleno, y la mayor parte de la mejora consiste en aprender a entregar el objeto con los valores dentro.

## Capacidades

- Extraccion de campos estructurados desde documentos de texto a un objeto JSON conforme a un esquema proporcionado por el usuario.
- Cobertura de 30 tipos de documento (facturas, tarjetas de visita, avisos escolares, logs de chat, etc.) con 6 a 13 campos de primer nivel por tipo.
- Normalizacion de fechas, horas e importes segun el formato solicitado.
- Soporte multilingue en 16 idiomas, incluidos japones, aleman y coreano en los ejemplos de la model card.
- Modo de razonamiento desactivable (etiquetas think desactivadas en entrenamiento e inferencia recomendada).
- Ejecucion en dispositivo (on-device) gracias al tamano de 0,8B.
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Bandeja de entrada a CRM: el modelo convierte firmas de correo, escaneos de tarjetas de visita y correos de contacto en registros de contacto limpios, con nombre, cargo y empresa en campos separados.
- Facturas y recibos a filas de base de datos: extrae fechas, totales y monedas normalizados segun el esquema, lo que permite ingesta directa en sistemas contables sin postprocesado manual.
- Documentos privados en local: contratos y cartas de pacientes se procesan en un portatil, de modo que el contenido no abandona la maquina; adecuado para entornos con requisitos de confidencialidad.
- Triaje de tickets de soporte: a partir de logs de chat o correos, genera el JSON de ticket con categoria e incidencia, como muestra el ejemplo del sofa agrietado (categoria product_defect y fecha correcta).
- Digitalizacion de avisos y formularios escolares: extrae horas de inicio y otros campos concretos sin anadir datos que el esquema no pide.
- Procesamiento por lotes de documentos escaneados en pipelines internos: al ser un modelo pequeno, se puede ejecutar en CPU/GPU modesta y escalar horizontalmente sin coste de API.
- Anonimizacion y preprocesado previo a LLM mayores: usar L-01 para estructurar el documento y enviar solo el JSON al sistema central, reduciendo tokens y exposicion de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados de forma independiente):

| Modelo / checkpoint | Campos correctos (500 documentos held-out) |
|---|---|
| Base Qwen3.5-0.8B | 67,6 % |
| Paso 20 | 84,5 % |
| Paso 40 | 86,4 % |
| L-01 (paso 60) | 87,8 % |

Comprobacion externa con transformers + peft sobre los primeros 48 documentos de test: 77,6 % → 91,6 %; 2 de los 48 empeoraron. Decodificacion greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecucion y una sola semilla. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el base de 0,8B en bfloat16 ocupa aproximadamente 1,6 GB de pesos; con el adaptador LoRA y overhead de inferencia, cabe holgadamente en GPUs consumer de 4-8 GB. En cuantizacion de 4 bits se situaria por debajo de 1 GB, aunque no se detallan cuantizaciones oficiales del adaptador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es suficiente; para entrenamiento el autor uso una unica L40S. Tambien puede ejecutarse en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas; incluso en portatiles.
- Opciones de despliegue: transformers + peft (metodo documentado), y por el formato del base, vLLM, llama.cpp u Ollama tras convertir/fusionar el adaptador. El autor no publica recetas de despliegue para estos ultimos.
- Latencia y throughput: no disponibles de forma oficial. El entrenamiento de 60 pasos GRPO con 16 documentos x 8 rollouts en 27 minutos en una L40S da una idea del orden de magnitud, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L-01 Document Extractor | 0,8B + LoRA r16 | ~2.000 tokens | Extraccion estructurada a JSON | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | Generacion general | Apache-2.0 (segun base) | Hugging Face |
| l-02-policy-guard (misma familia) | 0,8B + LoRA | No disponible | Clasificacion politica segura/insegura | Apache-2.0 | Hugging Face |
| a-01-function-caller (misma familia) | 0,8B + LoRA | No disponible | Function calling | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con otros extractores especializados (por ejemplo, modelos de extraccion de documentos de mayor tamano) en la informacion proporcionada.

## Limitaciones y advertencias

- La metrica se calcula solo sobre campos de primer nivel: dentro de listas (asistentes, lineas de factura) un solo fallo invalida el campo completo.
- Entrenado y evaluado con documentos de hasta ~2.000 tokens; 14 documentos de test no caben en ese presupuesto y cuentan como fallo antes y despues del entrenamiento.
- Resultados basados en una sola ejecucion y una sola semilla; no hay validacion cruzada ni intervalos de confianza.
- Riesgo de alucinacion: puede inventar fechas o valores si el documento es ambiguo, aunque el entrenamiento con recompensa penaliza JSON roto; conviene validar el JSON contra el esquema en produccion.
- El adaptador requiere cargar el base Qwen3.5-0.8B; no es un modelo autonomo.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el dataset de entrenamiento tambien es Apache-2.0.
- Idioma: aunque declara 16 idiomas, la evaluacion se hizo sobre el split de LiquidAI/structured-extraction, cuya distribucion linguistica no se detalla; el rendimiento en idiomas poco representados puede ser inferior.
- No dispone de tool calling ni capacidades de agente; para flujos multi-paso hay que combinarlo con otros modelos de la familia (a-01, a-02).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbird-labs/l-01-document-extractor
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Motor surogate: https://github.com/invergent-ai/surogate
- Entorno de extraccion (system prompt y reward): https://github.com/invergent-ai/surogate/blob/main/environments/doc-extract/doc_extract.py
- Documentacion del kit de extraccion: https://docs.surogate.ai/engine/examples/kits/extract/
- Publicacion alternativa: https://huggingface.co/cetusian/spinnex-0.8b
- Familia de modelos superbird labs: https://huggingface.co/superbird-labs
- l-02-policy-guard: https://huggingface.co/superbird-labs/l-02-policy-guard
- l-42-galaxy-guide: https://huggingface.co/superbird-labs/l-42-galaxy-guide
- a-01-function-caller: https://huggingface.co/superbird-labs/a-01-function-caller
- a-02-database-agent: https://huggingface.co/superbird-labs/a-02-database-agent
- a-03-solver: https://huggingface.co/superbird-labs/a-03-solver
