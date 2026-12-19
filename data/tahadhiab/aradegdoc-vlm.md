# tahadhiab/aradegdoc-vlm

## Resumen

AraDegDoc-VLM-2B (v2.0.0) es un modelo vision-language de 2.000 millones de parametros desarrollado por Taha Mohammed Mohammed Saleh Dhiab, afinado mediante LoRA sobre la base Qwen/Qwen3.5-2B. Su proposito concreto es la extraccion estructurada en JSON de documentos arabes y bilingues arabes-ingles degradados (escaneos, recibos, formularios), con una calibracion explicita de abstención: el modelo debe decidir cuando un campo no es legible en lugar de inventarlo.

La relevancia del modelo reside en su enfoque en un problema poco cubierto: los documentos arabes con tipografia degradada presentan retos de direccionalidad (RTL), variantes de escritura de numerales y ruido de escaneo que los VLM genericos manejan mal. AraDegDoc-VLM-2B se entrena sobre AraDegDoc-Bench v2.0.0 (1.748 muestras: 1.468 sinteticas con Pango+HarfBuzz y 280 de LedgerLens) y publica una evaluacion con intervalos de confianza y evaluacion OOD sobre recibos reales de movil (CORU).

El modelo se distribuye como adaptador LoRA (repo de 3,5 GB) bajo licencia Apache 2.0, con cuantizaciones GGUF publicadas aparte, lo que permite despliegue en GPU de consumo y en entornos edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen/Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | 2B (modelo base) + adaptador LoRA (r=16, lora_alpha=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (repositorio separado tahadhiab/aradegdoc-vlm-gguf); entrenamiento en FP16 |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B en FP16 (sin carga en 4 bits) y se afina con un adaptador LoRA de rango 16, alpha 32 y dropout 0,05. El entrenamiento se realizo durante 3 epocas con warmup de 20 pasos y tasa de aprendizaje 1e-4 sobre una unica NVIDIA T4, con un pico de VRAM de 5,006 GB y una velocidad media de decodificacion de 14,79 tokens por segundo.

El conjunto de entrenamiento es AraDegDoc-Bench v2.0.0: 1.468 muestras sinteticas generadas con Pango y HarfBuzz para simular tipografia arabe RTL degradada, mas 280 muestras disjuntas de LedgerLens, totalizando 1.748 ejemplos. La innovacion principal no es arquitectonica sino de calibracion: el modelo se entrena especificamente para abstenerse (no emitir valor) cuando el campo no es legible, reduciendo la sobre-extraccion y los errores de script numeral.

## Capacidades

- Extraccion estructurada a JSON de campos de documentos (clave-valor) en arabe y bilingue arabe-ingles.
- Comprension de imagen de documento (pipeline image-text-to-text): escaneos, recibos, formularios y documentos con tipografia degradada.
- Calibracion de abstención: emite abstención cuando un campo no es legible, con una tasa de falsa abstención de 0,0129 en el conjunto de test emparejado.
- Manejo correcto de numerales arabes: error de script numeral de 0,0000 frente a 0,2142 del modelo base.
- Salida JSON valida y conforme a esquema: 1,0000 de validez de parseo y de esquema en test_paired.
- Conversacional y multi-turno (etiqueta conversacional en la model card), aunque el caso de uso principal es extraccion de un turno.
- Capacidades multilingues limitadas a arabe e ingles.
- No se documentan tool calling, function calling, modo thinking, audio ni agentes multi-paso.

## Casos de uso

- Digitalizacion de recibos y facturas arabes: el modelo extrae campos clave-valor a JSON valido (1,0000 de validez de esquema) desde fotografias de recibos, con abstención calibrada cuando el campo esta ilegible, lo que evita propagar datos inventados a sistemas contables.
- Procesamiento de formularios administrativos bilingues arabe-ingles: el soporte de ambos idiomas y la validez de esquema permiten integrarlo en pipelines de ingestion documental que requieren salida estructurada directa.
- Automatizacion de archivo y clasificacion documental: la extraccion estructurada alimenta indices de busqueda o bases de datos sin intervencion manual en documentos escaneados de baja calidad.
- Despliegue en edge y dispositivos con GPU de consumo: al ser un adaptador LoRA sobre un modelo de 2B con cuantizaciones GGUF, cabe en hardware modesto (entrenamiento en T4 con 5 GB de pico) para procesamiento local de documentos sensibles sin salida a la nube.
- Control de calidad con abstención en produccion: la tasa de falsa abstención de 0,0129 y la reduccion de sobre-extraccion (30,9x frente al base) permiten marcar automaticamente documentos para revision humana solo cuando el modelo se abstiene.
- Extraccion en documentos historicos o degradados: el entrenamiento sintetico con Pango y HarfBuzz cubre degradaciones tipograficas RTL, adecuado para archivos con tipografia antigua o escaneos de baja resolucion.
- Evaluacion y benchmarking de pipelines OCR/VLM: el modelo y su benchmark asociado (AraDegDoc-Bench) sirven como referencia reproducible con intervalos de confianza para comparar sistemas de extraccion documental en arabe.

## Benchmarks y rendimiento

Resultados publicados en la model card (v0.1.0-eval-freeze, v2.0.0):

| Conjunto / metrica | AraDegDoc-VLM-2B | Qwen3.5-2B base | NuExtract3 |
|---|---|---|---|
| test_paired (n=364) KV-F1 | 0,8871 (IC 95% [0,8726, 0,9028]) | 0,4304 | 0,5544 |
| Sobre-extraccion (global) | 0,0141 (reduccion 30,9x) | 0,4359 | no disponible |
| Falsa abstención | 0,0129 (IC 95% [0,0092, 0,0170]) | no disponible | no disponible |
| Error de script numeral | 0,0000 | 0,2142 | no disponible |
| JSON parse / esquema valido | 1,0000 / 1,0000 | no disponible | no disponible |
| KV-F1 por nivel L0 / L1 / L2 / L3 | 0,9427 / 0,9441 / 0,9148 / 0,7120 | no disponible | no disponible |
| LedgerLens (n=100) KV-F1 | 0,9688 (IC 95% [0,9500, 0,9838]) | no disponible | no disponible |
| CORU recibos reales (n=50, zero-shot OOD) KV-F1 | 0,2430 (IC 95% [0,2014, 0,2850]) | 0,1983 | 0,2141 |

En LedgerLens el modelo reporta 0,0000 de sobre-extraccion, falsa abstención y error de script numeral. El rendimiento cae notablemente en el conjunto OOD de recibos reales de movil (CORU), donde el KV-F1 es 0,2430.

## Requisitos de hardware

- VRAM estimada en inferencia: el adaptador se entrena en FP16 con 5,006 GB de pico en una T4; el modelo base de 2B en FP16 requiere aproximadamente 4-5 GB, y las cuantizaciones GGUF reducen sustancialmente ese requisito (no se publican cifras exactas por cuantizacion).
- GPU recomendadas: NVIDIA T4 (validada en entrenamiento), GPUs de consumo con 6-8 GB de VRAM para FP16; GPUs con menos VRAM mediante GGUF.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6 GB para FP16 y en configuraciones menores con GGUF.
- Opciones de despliegue: Transformers + PEFT (quickstart oficial con AutoProcessor, AutoModelForImageTextToText y PeftModel), llama.cpp/Ollama u otros runtimes GGUF a traves del repositorio tahadhiab/aradegdoc-vlm-gguf; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: 14,79 tokens/s de decodificacion media durante el entrenamiento en T4; no se publican cifras de inferencia en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KV-F1 test_paired | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AraDegDoc-VLM-2B | 2B + LoRA | no disponible | 0,8871 | Apache 2.0 | HF (adaptador LoRA + GGUF) |
| Qwen3.5-2B (base) | 2B | no disponible | 0,4304 | no disponible en la informacion | HF |
| NuExtract3 | no disponible | no disponible | 0,5544 | no disponible en la informacion | no disponible en la informacion |

AraDegDoc-VLM-2B supera al modelo base Qwen3.5-2B y a NuExtract3 en KV-F1 sobre el benchmark propio, aunque la comparacion se limita al dominio de documentos arabes degradados y al conjunto de evaluacion del autor. En el conjunto OOD de recibos reales (CORU) la ventaja se reduce (0,2430 frente a 0,1983 y 0,2141).

## Limitaciones y advertencias

- Rendimiento OOD bajo: en recibos reales de movil (CORU, zero-shot) el KV-F1 cae a 0,2430, muy por debajo del 0,8871 en el test emparejado; no debe asumirse generalizacion a dominios no vistos.
- Nivel L3 con rendimiento inferior: KV-F1 de 0,7120 frente a 0,91-0,94 en L0-L2, lo que indica mayor dificultad en el nivel de degradacion mas severo.
- Sesgo de dominio: entrenado sobre datos sinteticos (Pango+HarfBuzz) y LedgerLens; puede no cubrir estilos documentales, idiomas o degradaciones fuera de esa distribucion.
- Riesgo de alucinacion mitigado pero no eliminado: la abstención calibrada reduce la sobre-extraccion, pero la falsa abstención (0,0129) y los errores residuales persisten.
- Cobertura linguistica limitada a arabe e ingles; sin soporte documentado para otras lenguas.
- Longitud de contexto no disponible: no se puede planificar el procesamiento de documentos de gran extension sin validacion previa.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Qwen3.5-2B, no detalladas en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario minimos; el modelo es de un autor individual.
- El adaptador LoRA requiere cargar el modelo base Qwen/Qwen3.5-2B por separado; no es un checkpoint autonomo en safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/aradegdoc-vlm
- Benchmark AraDegDoc-Bench: https://huggingface.co/datasets/tahadhiab/aradegdoc-bench
- Cuantizaciones GGUF: https://huggingface.co/tahadhiab/aradegdoc-vlm-gguf
- Demo interactiva: https://huggingface.co/spaces/tahadhiab/aradegdoc-demo
- GitHub del proyecto: https://github.com/tahadeab-ai/aradegdoc-bench
- Informe tecnico (PDF): https://github.com/tahadeab-ai/aradegdoc-bench/releases/download/v2.0.1/aradegdoc_technical_report.pdf
- Registro OTA: https://github.com/tahadeab-ai/edge-modelops-registry
- Perfil GitHub del autor: https://github.com/tahadeab-ai
- Perfil LinkedIn del autor: https://www.linkedin.com/in/taha-dhiab
- Perfil Kaggle del autor: https://www.kaggle.com/tahadhiab
