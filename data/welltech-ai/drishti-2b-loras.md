# Welltech-AI/Drishti-2B-LoRAs

## Resumen

Drishti-2B-LoRAs es una colección de cuatro adaptadores LoRA especializados publicados por Welltech-AI (Shashank Rathore y Mayank Rathore) sobre el modelo base multimodal Welltech-AI/Drishti-2B, un modelo de aproximadamente 2.000 millones de parámetros orientado a OCR, comprensión de documentos y tool calling. El repositorio no contiene pesos completos, sino los adaptadores PEFT que se aplican sobre el modelo base para mejorar tareas concretas: DocVQA, reconocimiento de fórmulas matemáticas, OCR de scripts índicos y esquemas de herramientas (BFCL).

La aportación técnica principal no es el ajuste fino en sí, sino la ingeniería de conversión: los cuatro adaptadores se han diseñado para apuntar exclusivamente a los 114 módulos lineales del LM soportados por `convert_lora_to_gguf.py`, de modo que la conversión a GGUF F16 preserva los 228 tensores sin descartar ninguna capa. Esto resuelve un problema recurrente en `llama.cpp` con adaptadores PEFT entrenados sobre `all-linear`, donde se pierden pesos visuales o de proyección.

El paquete es relevante para quienes despliegan OCR y agentes de herramientas en entornos con recursos limitados, ya que permite intercambiar especialistas en caliente (aproximadamente 1 ms en `llama-server`) sobre una única base de 2B. La licencia es Apache 2.0 y el tamaño del repositorio es de 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Drishti-2B (base tipo Qwen3.5 con atención lineal y módulos visuales) |
| Parametros totales | No disponible para los adaptadores; el modelo base es Drishti-2B (≈2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptadores en safetensors; conversión a GGUF LoRA en F16; el paquete GGUF del proyecto ofrece Q4_K_M y Q8_0 para la base |
| Idiomas soportados | No disponibles en la model card; los adaptadores cubren 22 scripts índicos (incluye santhali, malayalam, kannada, sindhi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF LoRA (F16) |

## Arquitectura y entrenamiento

Los adaptadores se construyen sobre Drishti-2B, un modelo multimodal con componentes de atención estándar (`self_attn.{q,k,v,o}_proj`), MLP (`mlp.{gate,up,down}_proj`) y atención lineal (`linear_attn.out_proj`). Cada LoRA se ha restringido estrictamente a esos 114 módulos lineales del LM, excluyendo `visual.*`, `embed_tokens`, `lm_head` y las proyecciones fusionadas de atención lineal, que son las que rompen la conversión estándar a GGUF.

El catálogo combina dos estrategias de entrenamiento. `formula_hme_v7` (r=32) se entrenó con SFT directo durante 240 pasos sobre `hme100k` y `LaTeX_OCR`; `indic_ocr_v7` (r=32) con SFT directo durante 340 pasos sobre 5.398 muestras equilibradas de 22 scripts. Por otro lado, `doc_mmstar_v7` (r=64) y `tool_bfcl_v7` (r=64) se obtuvieron sin entrenamiento adicional mediante descomposición SVD: el primero como diferencia `T4 - Base`, el segundo como combinación `0.5*v5 + 0.5*v7 - Base`. Esta técnica de extracción SVD permite derivar adaptadores a partir de checkpoints ya entrenados sin coste de cómputo adicional.

## Capacidades

- OCR y comprensión de documentos: extracción de texto y respuesta a preguntas sobre documentos (DocVQA) con adaptador dedicado.
- Reconocimiento de fórmulas matemáticas y conversión a LaTeX, orientado a imágenes tipo HME.
- OCR multiescritura para 22 scripts índicos, con mejoras específicas en santhali, malayalam, kannada y sindhi.
- Tool calling y function calling: el adaptador `tool_bfcl_v7` mejora los esquemas de herramientas evaluados en BFCL-v3 (single, multiple e irrelevance).
- Salida estructurada en JSON para documentos y esquemas de funciones.
- Capacidades multimodales heredadas del modelo base Drishti-2B (visión y lenguaje).
- Intercambio en caliente de especialistas en `llama-server` (aproximadamente 1 ms), lo que permite enrutar por tipo de tarea.
- Compatibilidad verificada con `llama-mtmd-cli --lora` (código de retorno 0) en RTX A5000.

## Casos de uso

- Digitalización de facturas y formularios: activar `doc_mmstar_v7` para responder preguntas sobre documentos escaneados y emitir JSON estructurado, aprovechando su 95,69% en ANLS sobre DocVQA.
- Extracción de fórmulas en artículos científicos: usar `formula_hme_v7` para convertir imágenes de ecuaciones a LaTeX en pipelines de publicación o bases de conocimiento matemáticas.
- Procesamiento de documentos administrativos multilingües en India: `indic_ocr_v7` reduce bucles de generación un 42% y mejora scripts como santhali o malayalam, útil en portales gubernamentales y banca.
- Agentes de atención al cliente con herramientas: `tool_bfcl_v7` mejora la selección y el formateo de llamadas a funciones, adecuado para asistentes que consultan APIs de pedidos o reservas.
- Enrutado por tarea en un único servidor: con `llama-server` y hot-swap de LoRAs, un mismo despliegue de 2B atiende OCR, matemáticas y tool calling según la petición, reduciendo coste de infraestructura.
- Edición de archivos y agentes de código multi-turno: según la guía del autor, conviene usar el modelo base o `doc_mmstar_v7`/`formula_hme_v7`, que conservan el formato de herramientas multi-turno.
- Validación de calidad en pipelines de OCR: comparar salidas con y sin adaptador para detectar regresiones en scripts de bajos recursos antes de desplegar.

## Benchmarks y rendimiento

| Adaptador | Benchmark | Base | Con LoRA | Delta |
|---|---|---:|---:|---|
| `doc_mmstar_v7` (r=64, SVD) | DocVQA (250, ANLS) | 95,19% | 95,69% | +0,50 |
| `formula_hme_v7` (r=32, SFT) | OCRBench (1.000) | 85,5% | 86,1% | +0,6 |
| `formula_hme_v7` (r=32, SFT) | HME (100) | 77,0% | 83,0% | +6,0 |
| `indic_ocr_v7` (r=32, SFT) | IndicOCR Base (587) | 79,12% (36 bucles) | 79,39% (21 bucles) | +0,27 y -42% bucles |
| `tool_bfcl_v7` (r=64, SVD) | BFCL-v3 (200×3: S/M/I) | 86,17% (82,0/85,0/91,5) | 87,00% (83,0/87,0/91,0) | +0,83 media |

El autor indica que `doc_mmstar_v7` supera a un modelo "Stock 4B" (95,2%) y a GPT-4o (92,8%) en DocVQA, y que `formula_hme_v7` supera a modelos de 4B y 8B en OCRBench y HME. No se aportan resultados de MMLU, GSM8K ni HumanEval.

## Requisitos de hardware

- Al ser adaptadores LoRA sobre una base de 2B, la VRAM depende del modelo base y de su cuantización; no se publican cifras específicas.
- La validación del autor se realizó en una RTX A5000 con `llama-mtmd-cli --lora`, lo que confirma viabilidad en GPU de 24 GB.
- Por el tamaño de la base (≈2B), es previsible que quepa en GPU de consumo (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) en cuantizaciones Q4_K_M o Q8_0, aunque no se aportan medidas.
- Despliegue previsto: `llama.cpp`/`llama-server` con soporte de LoRA GGUF y `llama-mtmd-cli`; también es posible usar PEFT con los safetensors en frameworks compatibles.
- El paquete GGUF del proyecto incluye Q4_K_M, Q8_0 y LoRAs en F16.
- Latencia y throughput: no disponibles; el autor solo menciona un hot-swap de aproximadamente 1 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DocVQA (ANLS) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Drishti-2B + `doc_mmstar_v7` | ≈2B | No disponible | 95,69% | Apache 2.0 | Hugging Face |
| "Stock 4B" (referencia del autor) | 4B | No disponible | 95,2% | No disponible | No disponible |
| GPT-4o (referencia del autor) | No disponible | No disponible | 92,8% | Propietaria | API |

No se dispone de datos suficientes para comparar con alternativas OCR open source de forma rigurosa; la comparación con "Stock 4B" y GPT-4o procede únicamente de la model card.

## Limitaciones y advertencias

- El repositorio contiene solo adaptadores; requieren el modelo base Welltech-AI/Drishti-2B para funcionar.
- No se documentan sesgos conocidos ni evaluación de robustez fuera de los benchmarks citados.
- Riesgo de alucinación inherente a modelos generativos, especialmente en OCR de documentos degradados o scripts poco representados.
- Las mejoras en algunos benchmarks son marginales (por ejemplo, +0,27 en IndicOCR y +0,50 en DocVQA), por lo que el beneficio puede no justificar el cambio en todos los despliegues.
- El adaptador `tool_bfcl_v7` mejora BFCL pero puede degradar el formato de herramientas multi-turno; el autor recomienda usar la base para agentes de edición de archivos.
- No hay información sobre longitud de contexto, idiomas oficialmente soportados ni latencia en producción.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia y los términos del modelo base antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Hugging Face (adaptadores): https://huggingface.co/Welltech-AI/Drishti-2B-LoRAs
- Modelo base BF16: https://huggingface.co/Welltech-AI/Drishti-2B
- Paquete GGUF: https://huggingface.co/Welltech-AI/Drishti-2B-GGUF
- Demo interactiva: https://huggingface.co/spaces/Welltech-AI/Drishti-2B-Demo
- GitHub (código, extractor SVD y scripts de validación): https://github.com/Welltech-AI/Drishti-2B
