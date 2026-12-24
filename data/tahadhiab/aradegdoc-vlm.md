# tahadhiab/aradegdoc-vlm

## Resumen
AraDegDoc-VLM-2B (versión v2.1.1) es un modelo de visión y lenguaje de 2.000 millones de parámetros desarrollado por Taha Mohammed Mohammed Saleh Dhiab (`tahadhiab`) mediante ajuste fino con LoRA sobre la base `Qwen/Qwen3.5-2B`. Su propósito es la extracción estructurada de documentos en árabe e inglés en formato JSON, con un énfasis explícito en la abstención calibrada: cuando el modelo no puede leer un campo, devuelve una marca de ilegibilidad en lugar de inventar un valor.

Es relevante ahora porque aborda un problema concreto de los pipelines de extracción documental (PDI) en producción para documentos degradados (recibos térmicos, escaneos de baja calidad, formularios móviles), donde la alucinación de campos numéricos es más costosa que un campo vacío. La versión v2.1.1 reduce la tasa de error en campos ilegibles (`Illegible OE` de 0,1304 a 0,0580) y mejora la métrica KV-F1 en `test_paired` con una ganancia estadísticamente significativa (`+0.0278`, p=0.0140) frente a la versión v2.0.1.

El modelo se publica bajo licencia Apache 2.0, en formato safetensors y con adaptadores LoRA. NOTA: no se ha especificado la longitud de contexto en la información proporcionada, por lo que este dato queda como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-model con adaptador LoRA (base: Qwen/Qwen3.5-2B) |
| Parametros totales | 2B (nombre comercial "2B", según base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en esta ficha; el repo GGUF/Ollama enlazado sugiere cuantizaciones estándar GGUF (no detalladas) |
| Idiomas soportados | ar, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP16 LoRA); existe variante GGUF/Ollama en repo separado |

## Arquitectura y entrenamiento
AraDegDoc-VLM-2B parte de `Qwen/Qwen3.5-2B`, un modelo multimodal imagen-texto, y añade un adaptador LoRA entrenado específicamente para extracción estructurada JSON con abstención. La variante v2.1.1 introduce una ablación de calibración de abstención L3 y "thermal POS" de tres vías, orientada a reducir falsos positivos (FA) en campos ilegibles sin sacrificar demasiado la exactitud sobre campos legibles.

El entrenamiento cubrió 5.831 exposiciones, con un pico de VRAM de 10,66 GB en entrenamiento y 4,71 GB en inferencia. El benchmark de evaluación es `tahadhiab/aradegdoc-bench` (3.130 muestras en v2.1.0/v2.0.1), con un subconjunto `CORU` (n=50) que contiene anotaciones parciales de verdad fundamental: `date_iso` 3/50 y `total_raw` 16/50, lo que deprime las métricas absolutas de F1 para todos los modelos comparados. No se detalla la composición completa del dataset de entrenamiento (proporción árabe/inglés, mezcla de dominios, uso de RLHF o DPO), por lo que esos datos quedan como no disponibles.

## Capacidades
- Generación de texto y razónamiento multimodal a partir de imágenes de documentos.
- Extracción estructurada a JSON de campos clave en documentos degradados (recibos, formularios, escaneos).
- Mecanismo de abstención calibrada: emite marcas de ilegibilidad en lugar de alucinar valores.
- Comprensión bilingüe árabe-inglés.
- Capacidad conversacional (pipeline `image-text-to-text` con etiqueta `conversational`).
- Integración con SDK Python (`aradockit`) y aplicación Android bilingüe para extracción en dispositivo.
- Soporte de despliegue GGUF/Ollama (vía repo separado) para inferencia en edge.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso
- Digitalización de recibos térmicos de comercio minorista: el modelo extrae totales, fechas y líneas de producto a JSON; su entrenamiento específico en dominios térmicos y su abstención calibrada evitan inventar importes en tickets borrosos o descoloridos.
- Procesamiento de formularios administrativos en árabe para back-office: la extracción JSON directa se puede validar con el esquema y las abstenciones marcan campos que requieren revisión humana, reduciendo el coste de corrección manual.
- Pipeline PDI con revisión humana (human-in-the-loop): las marcas de ilegibilidad se enrutan a una cola de revisión; el resto de campos se aceptan automáticamente, optimizando el throughput del equipo.
- Aplicación móvil bilingüe de gastos o conciliación: la variante GGUF/Ollama y la APK `aradockit` permiten ejecutar extracción local en Android de 15,53 MiB de tamaño, útil en entornos sin conectividad o con datos sensibles.
- Control de calidad en auditoría documental: la métrica de error numérico (NumErr) y la tasa de falsos positivos (FA) del modelo están calibradas para reducir la tasa de alucinación en campos críticos como importes y fechas ISO en auditorías contables.
- Pruebas y benchmarking de sistemas de extracción: el dataset `aradegdoc-bench` y el espacio de demostración permiten evaluar el modelo frente a competidores en tareas de abstención calibrada sobre documentos árabes.

## Benchmarks y rendimiento

| Modelo / Revisión | test_paired KV-F1 | Overall OE | Illegible OE (gate ≤ 0.08) | test_paired FA | CORU Schema Validity | CORU NumErr | CORU FA | Paired Bootstrap ΔKV-F1 vs v2.0.1 |
|---|---|---|---|---|---|---|---|---|
| v2.0.1 (`revision="v2.0.1"`) | 0.8871 | 0.0141 | 0.0145 | 0.0129 | 0.8400 | 0.0500 | 0.1920 | Baseline |
| v2.1.0-synth-thermal (ablation) | 0.8727 | 0.0316 | 0.1304 | 0.0115 | 1.0000 | 0.0208 | 0.0640 | +0.0261 (p=0.0250) |
| v2.1.1 (main, default) | 0.8726 | 0.0255* | 0.0580 | 0.0115 | 0.9800 | 0.0250 | 0.1360 | +0.0278 (p=0.0140) |

Notas de la tabla:
- `*` El Overall OE de v2.1.1 (0.0255) queda ligeramente por encima del gate sintético estricto de 0.0200, pero es 17,1 veces inferior al de Qwen3.5-2B Base (0.4359) y reduce el `Illegible OE` más de la mitad frente a v2.1.0 (0.1304 → 0.0580).
- El conjunto `CORU` (n=50) contiene anotaciones parciales de verdad fundamental (`date_iso`: 3/50, `total_raw`: 16/50), lo que deprime la F1 absoluta en todos los modelos.
- No se han publicado resultados adicionales de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 4,71 GB es el pico medido en inferencia del modelo (FP16 LoRA). La cuantización a 4/8 bits (GGUF/Ollama) debería reducirla sustancialmente, pero no se aportan cifras exactas.
- GPU recomendadas: para FP16 LoRA en GPU de centro de datos caben A100, H100, L40S; para consumo, RTX 4090, RTX 3090 y GPUs con ≥ 8 GB deberían ser suficientes (según el pico de 4,71 GB medido en inferencia, más overhead de activaciones).
- Cabe en consumer GPU: sí, el pico de inferencia documentado (4,71 GB) permite ejecutarlo en GPU de consumo con 8 GB o superiores, siempre con verificación empírica por la ausencia de datos de cuantización.
- Opciones de despliegue: vLLM para encuadre en servidor, `transformers` con `AutoModelForImageTextToText` (API mostrada en la model card), llama.cpp/Ollama vía el repo GGUF enlazado, y despliegue en dispositivo con la APK `aradockit`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Entrenamiento: pico de VRAM de 10,66 GB sobre 5.831 exposiciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AraDegDoc-VLM-2B v2.1.1 | 2B | no disponible | Extracción JSON con abstención calibrada ar/en | apache-2.0 | HF, GGUF/Ollama, SDK Python, APK |
| Qwen3.5-2B Base | 2B | no disponible | Modelo multimodal general | según modelo base (no detallado aquí) | HF |
| v2.1.0-synth-thermal (ablation) | 2B | no disponible | Ablación con POS térmico y abstención | apache-2.0 | revisión/rama del mismo repo |

Comparación cualitativa con el modelo base: sobre Qwen3.5-2B Base se reporta un `Overall OE` de 0,4359 frente a 0,0255 en v2.1.1 (17,1× menos). Otras alternativas de visión-lenguaje de 2–3B para árabe/documentos no se detallan en la información proporcionada; no disponible.

## Limitaciones y advertencias
- El `Overall OE` de v2.1.1 (0,0255) supera ligeramente el gate sintético estricto (0,0200) fijado por el autor; conviene fijar la revisión v2.0.1 si se prioriza estrictamente la abstención sintética máxima (mejor Overall OE e Illegible OE que v2.1.1, pero peor KV-F1 y peores métricas en CORU).
- El conjunto `CORU` (n=50) contiene anotaciones parciales de verdad fundamental; las métricas absolutas de F1 están deprimidas para todos los modelos y no son comparables sin normalización.
- La tasa de falsos positivos en `CORU` es apreciable (0,1360 en v2.1.1, 0,1920 en v2.0.1); en escenarios contables o fiscales puede requerir revisión humana para campos de importe.
- Ventana de contexto no documentada: no apto para documentos multi-página o conversaciones largas hasta confirmación empírica.
- Cobertura lingüística limitada a árabe e inglés; otros idiomas no soportados de forma declarada.
- Sesgos conocidos no documentados en la información proporcionada.
- Repo con 0 descargas y 2 likes en el momento de la redacción: ecosistema joven, ecosistema de benchmarks y dataset con anotaciones parciales, por lo que las conclusiones de rigurosidad comparativa deben tratarse con cautela.
- Licencia Apache 2.0 permite uso comercial con atribución; el modelo base Qwen3.5-2B y el dataset tienen sus propias condiciones no detalladas aquí.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tahadhiab/aradegdoc-vlm
- Variante GGUF/Ollama (repo separado): https://huggingface.co/tahadhiab/aradegdoc-vlm-gguf
- Dataset de benchmark: https://huggingface.co/datasets/tahadhiab/aradegdoc-bench
- Demo interactivo (Gradio): https://huggingface.co/spaces/tahadhiab/aradegdoc-demo
- SDK Python en PyPI: https://pypi.org/project/aradockit/
- Repositorio del SDK + APK bilingüe: https://github.com/tahadeab-ai/aradockit
- Release v0.4.0 del SDK: https://github.com/tahadeab-ai/aradockit/releases/tag/v0.4.0
- Benchmark & technical report (repo): https://github.com/tahadeab-ai/aradegdoc-bench
- Release v2.1.1 + PDF: https://github.com/tahadeab-ai/aradegdoc-bench/releases/tag/v2.1.1
- Registro OTA de modelos: https://github.com/tahadeab-ai/edge-modelops-registry
- Release `model-v1.0.4` del registro OTA: https://github.com/tahadeab-ai/edge-modelops-registry/releases/tag/model-v1.0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
