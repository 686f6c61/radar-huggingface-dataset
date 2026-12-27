# tahadhiab/aradegdoc-vlm

## Resumen

AraDegDoc-VLM-2B (etiqueta `v2.1.1`) es un modelo visión-lenguaje de 2.000 millones de parámetros derivado de `Qwen/Qwen3.5-2B` mediante ajuste fino con LoRA, desarrollado por Taha Mohammed Mohammed Saleh Dhiab. Su propósito es la extracción estructurada de JSON a partir de documentos árabes e ingleses degradados (recibos térmicos, formularios escaneados, tickets de punto de venta), con un enfoque explícito en la **abstención calibrada**: el modelo debe dejar vacíos los campos ilegibles o ausentes en lugar de inventarlos.

Es relevante porque ataca uno de los fallos más costosos en producción de OCR estructurado: la sobreextracción (OE) o alucinación de valores que el documento no contiene. Según la model card, `v2.1.1` reduce la OE global a 0,0255 frente a 0,4359 del modelo base `Qwen3.5-2B`, es decir, 17,1 veces menos, manteniendo un KV-F1 de 0,8726 en el benchmark sintético `test_paired`. El modelo se distribuye con licencia Apache 2.0, pesos safetensors y variantes GGUF para despliegue local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo visión-lenguaje basado en `Qwen/Qwen3.5-2B` con adaptadores LoRA; el tipo exacto de backbone no se detalla en la información disponible |
| Parámetros totales | 2B (según el identificador del modelo y el modelo base `Qwen/Qwen3.5-2B`); el número exacto de parámetros del adaptador LoRA no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (pesos safetensors); GGUF `Q4_K_M` y `Q8_0` con proyector visual `mmproj` en `tahadhiab/aradegdoc-vlm-gguf` |
| Idiomas soportados | árabe (`ar`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,6 GB); GGUF para llama.cpp, LM Studio y Ollama |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se adapta mediante LoRA para la tarea `image-text-to-text` con salida estructurada en JSON. La integración de la visión llega a través del procesador `AutoProcessor` y del proyector visual (`mmproj`) en las variantes GGUF. La model card no detalla la composición del dataset de entrenamiento, el número de tokens procesados ni si se emplearon técnicas de RLHF o DPO; únicamente indica que el ajuste consistió en 5.831 exposiciones (*exposures*), con un pico de 10,66 GB de VRAM durante el entrenamiento y 4,71 GB en inferencia.

La innovación técnica declarada es la calibración por niveles de abstención (denominada "L3"), orientada a reducir la sobreextracción en campos ilegibles de recibos térmicos. Existen tres revisiones publicadas: `v2.0.1` (máximo KV-F1 y mínima OE global), `v2.1.0` (ablación que aísla el entrenamiento con recibos térmicos antes de la calibración L3) y `v2.1.1` (versión por defecto en `main`, que reduce la OE en campos ilegibles de 0,1304 a 0,0580 respecto a `v2.1.0`). El autor documenta una nota transparente: la OE global de `v2.1.1` (0,0255) supera el umbral estricto de 0,0200 fijado para el benchmark sintético, aunque sigue siendo muy inferior a la del modelo base.

## Capacidades

- Generación de texto e imagen a texto con salida en JSON estructurado.
- Extracción de pares clave-valor (KV) de documentos degradados en árabe e inglés.
- Abstención calibrada: deja campos vacíos cuando el valor no es legible o no existe, en lugar de inventarlo.
- Comprensión de documentos: recibos térmicos, tickets de punto de venta y formularios escaneados.
- Conversación multiturno (etiqueta `conversational` en los tags del repositorio).
- Capacidad bilingüe árabe-inglés en la misma ventana de entrada.
- Integración con SDK: paquete Python `aradockit` en PyPI y aplicación Android bilingüe asociada.
- No consta soporte de tool calling ni de agentes en la información disponible.

## Casos de uso

- **Digitalización de recibos térmicos de punto de venta**: el modelo extrae fecha, total, comercio y líneas de producto a JSON, y devuelve campos vacíos cuando el papel térmico está borrado, evitando asientos contables con importes inventados.
- **Procesamiento de facturas y formularios árabes escaneados**: en un flujo de entrada documental, `v2.1.1` convierte la imagen en JSON validable por esquema, con una validez de esquema del 0,9800 en el conjunto `CORU` documentado por el autor.
- **Aplicación móvil offline de captura documental**: la app Android asociada (APK de 15,53 MiB) usa las variantes GGUF cuantizadas y el proyector `mmproj` para funcionar en dispositivo sin conexión.
- **Conformidad y auditoría fiscal**: la baja tasa de falsa abstención (0,0115 en `test_paired`) permite que los campos legibles se sigan rellenando mientras los ilegibles quedan marcados para revisión humana.
- **Automatización de la contabilidad de gastos**: extracción masiva de tickets en árabe e inglés combinando el modelo con el pipeline de `aradockit` para alimentar sistemas ERP con campos validados.
- **Evaluación de proveedores de OCR frente a un baseline**: el benchmark público `tahadhiab/aradegdoc-bench` (3.130 muestras) y la demo Gradio permiten comparar extracciones estructuradas frente al modelo base y frente a otras soluciones.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark sintético `test_paired`, el conjunto `CORU` (n=50) y comparación con el modelo base. OE = sobreextracción; FA = falsa abstención; KV-F1 = F1 de pares clave-valor.

| Modelo / revisión | KV-F1 (`test_paired`) | OE global | OE ilegible (umbral ≤0,08) | FA (`test_paired`) | Validez de esquema `CORU` | Error numérico `CORU` | FA `CORU` | ΔKV-F1 bootstrap pared vs `v2.0.1` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `v2.0.1` | 0,8871 | 0,0141 | 0,0145 | 0,0129 | 0,8400 | 0,0500 | 0,1920 | línea base |
| `v2.1.0-synth-thermal` | 0,8727 | 0,0316 | 0,1304 | 0,0115 | 1,0000 | 0,0208 | 0,0640 | +0,0261 (p=0,0250) |
| `v2.1.1` (`main`) | 0,8726 | 0,0255 | 0,0580 | 0,0115 | 0,9800 | 0,0250 | 0,1360 | +0,0278 (p=0,0140) |
| `Qwen3.5-2B` base | no reportado | 0,4359 | no reportado | no reportado | no reportado | no reportado | no reportado | no reportado |

Nota del autor: `CORU` (n=50) contiene anotaciones de referencia parciales (`date_iso`: 3/50, `total_raw`: 16/50), lo que deprime el F1 absoluto de todos los modelos. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- **VRAM en inferencia**: 4,71 GB de pico medidos en FP16 según la model card. Con GGUF `Q4_K_M`, la huella se reduce sustancialmente, aunque el fabricante no publica la cifra exacta.
- **Entrenamiento**: 10,66 GB de pico de VRAM durante las 5.831 exposiciones del ajuste LoRA.
- **GPU recomendadas**: no se especifican en la información disponible. Los 4,71 GB de pico en FP16 encajan en GPUs de consumo con 6 GB o más, como RTX 3060, RTX 4060 Ti o RTX 4090.
- **Despliegue**: `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`), `llama.cpp`, LM Studio y Ollama mediante las variantes GGUF (`Q4_K_M`, `Q8_0`, `mmproj`). También se distribuye la app Android bilingüe.
- **Repositorio**: 3,6 GB en pesos safetensors.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AraDegDoc-VLM-2B `v2.1.1` | 2B | no disponible | KV-F1 0,8726; OE 0,0255; validez de esquema 0,9800 en `CORU` | Apache 2.0 | HF + GGUF + SDK + Android |
| AraDegDoc-VLM-2B `v2.0.1` (misma familia) | 2B | no disponible | KV-F1 0,8871; OE 0,0141; validez de esquema 0,8400 | Apache 2.0 | HF + GGUF |
| `Qwen/Qwen3.5-2B` base | 2B | no disponible | OE 0,4359 (extracción estructurada) | no disponible | HF |
| Otros VLM de 2B para documentos | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye modelos de terceros directamente comparables en extracción estructurada árabe-inglés, por lo que la comparativa se limita a la familia AraDegDoc y a su modelo base.

## Limitaciones y advertencias

- **Sesgos**: no se documentan sesgos específicos; el modelo está especializado en dos idiomas (árabe e inglés) y su uso fuera de ese par no está respaldado por la información disponible.
- **Alucinación**: aunque la abstención calibrada reduce la sobreextracción (0,0255 frente a 0,4359 del base), sigue habiendo un 2,55% de campos extraídos cuando deberían quedar vacíos, y un 1,15% de falsa abstención en `test_paired`.
- **Limitaciones de contexto y dominio**: la ventana de contexto no está publicada, y el entrenamiento se centra en documentos degradados (recibos térmicos y formularios); no se garantiza precisión en esquemas JSON arbitrarios ni en idiomas distintos del árabe o el inglés.
- **Nota del autor sobre el umbral**: `v2.1.1` supera el umbral estricto de OE de 0,0200 en el benchmark sintético, aunque es preferible a `v2.1.0` para recibos térmicos y móvil.
- **Limitación del benchmark `CORU`**: tiene solo 50 muestras y anotaciones de referencia parciales (`date_iso` 3/50, `total_raw` 16/50), por lo que sus métricas absolutas están subestimadas y deben interpretarse con cautela.
- **Elegir entre versiones**: si la prioridad es máxima estricta en abstención sintética, `v2.0.1` (KV-F1 0,8871, OE 0,0141) es superior; si el objetivo son recibos térmicos reales, `v2.1.1` reduce la OE en campos ilegibles de 0,1304 a 0,0580.
- **Licencia**: Apache 2.0 permite uso comercial, pero el autor no detalla cláusulas adicionales en la información proporcionada.
- **Producción**: el repo registra 0 descargas en el momento de la consulta, y los pesos tienen un tamaño total de 3,6 GB; conviene validar el rendimiento en datos propios antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/aradegdoc-vlm
- Variantes GGUF: https://huggingface.co/tahadhiab/aradegdoc-vlm-gguf
- Dataset de benchmark: https://huggingface.co/datasets/tahadhiab/aradegdoc-bench
- Demo interactiva: https://huggingface.co/spaces/tahadhiab/aradegdoc-demo
- Revisión `v2.0.1`: https://huggingface.co/tahadhiab/aradegdoc-vlm/tree/v2.0.1
- Revisión `v2.1.1`: https://huggingface.co/tahadhiab/aradegdoc-vlm/tree/v2.1.1
- Revisión de ablación `v2.1.0`: https://huggingface.co/tahadhiab/aradegdoc-vlm/tree/v2.1.0-synth-thermal-ablation
- SDK Python en PyPI: https://pypi.org/project/aradockit/
- Repositorio del SDK y app Android: https://github.com/tahadeab-ai/aradockit
- Release v0.4.0 del SDK: https://github.com/tahadeab-ai/aradockit/releases/tag/v0.4.0
- Benchmark y informe técnico: https://github.com/tahadeab-ai/aradegdoc-bench
- Release v2.1.1 del benchmark: https://github.com/tahadeab-ai/aradegdoc-bench/releases/tag/v2.1.1
- Registro OTA de modelos: https://github.com/tahadeab-ai/edge-modelops-registry
- Release model-v1.0.4 del registro: https://github.com/tahadeab-ai/edge-modelops-registry/releases/tag/model-v1.0.4
