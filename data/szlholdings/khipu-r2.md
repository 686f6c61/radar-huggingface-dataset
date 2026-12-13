# SZLHOLDINGS/KHIPU-R2

## Resumen

KHIPU-R2 es un adaptador QLoRA sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, publicado por SZLHOLDINGS bajo el marco de investigación de su "estate" (doctrina v11-LOCKED). Se presenta explícitamente como un experimento de retraining de abstención ("abstain-retrain"), no como un modelo nuevo ni como sustituto de SZL-Khipu-1.5B. El repositorio contiene tanto el adaptador PEFT como un checkpoint fusionado en precisión completa generado por una fusión en CPU documentada en `merge_receipt.json`.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parámetros totales y una ventana de contexto de 32.768 tokens (la del base). Su relevancia es limitada y muy específica: se trata de un artefacto de investigación con puertas de publicación y autonomía cerradas por el propio autor, cuyo interés principal reside en la metodología de abstención medida y en la trazabilidad de recibos (training receipt, eval medido, eval verificado y merge receipt con hashes SHA-256).

La model card advierte de forma reiterada que la abstención registrada es 3/6 (no supera el umbral), que la elegibilidad de publicación y autonomía es falsa, y que el checkpoint fusionado no tiene cualificación independiente en held-out. Es, por tanto, un objeto de estudio sobre gobernanza de agentes y abstención, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador QLoRA (PEFT) |
| Parametros totales | 1.543.714.304 (checkpoint fusionado); adaptador LoRA sobre el base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el repo incluye adaptador y checkpoint fusionado en precisión completa; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT + `model.safetensors` fusionado con `config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador QLoRA (cuantización de 4 bits durante el entrenamiento, según la etiqueta `qlora`) aplicado sobre Qwen/Qwen2.5-1.5B-Instruct. El modelo base es un transformer decoder-only de 1,5B parámetros con RoPE, atención con GQA y contexto de 32.768 tokens. El adaptador se fusionó posteriormente en CPU en un checkpoint de precisión completa, documentado en `merge_receipt.json`; el adaptador sigue siendo el artefacto de referencia para todas las cifras de la card.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO. La etiqueta `abstain-retrain` indica que el entrenamiento se orientó a que el modelo se abstenga (no responda) en lugar de alucinar, pero los resultados registrados (3/6) no alcanzan el umbral de aprobación. El autor marca explícitamente que la pérdida de entrenamiento no equivale a rendimiento en held-out y que un recibo copiado no cualifica una cuantización ni un checkpoint fusionado.

## Capacidades

- Generación de texto en inglés, heredada del base Qwen2.5-1.5B-Instruct.
- Comportamiento de abstención entrenado (abstain-retrain): el modelo está orientado a declinar responder en lugar de inventar, aunque la tasa medida es 3/6.
- Razonamiento y código básicos, limitados por el tamaño de 1,5B del base.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información; el base Qwen2.5-Instruct lo soporta, pero no se documenta para este adaptador.
- Capacidades de agente multi-paso: etiquetado como `governed-agent` y `proposal-only`, es decir, el modelo solo propone y no actúa de forma autónoma.
- Capacidades multilingües: limitadas al inglés según la card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación sobre abstención y calibración: el modelo sirve como caso de estudio para medir cuándo un adaptador pequeño aprende a declinar responder; la card documenta la tasa 3/6 y los recibos de evaluación, lo que permite reproducir el experimento.
- Auditoría de gobernanza de agentes: las etiquetas `governed-agent`, `proposal-only` y `research-only` lo hacen útil para probar pipelines donde el modelo solo propone acciones que un sistema externo valida antes de ejecutar.
- Docencia y divulgación sobre trazabilidad de artefactos: el repositorio incluye hashes SHA-256 de cada recibo (training, eval medido, eval verificado, merge), lo que permite explicar cómo se audita un modelo de extremo a extremo.
- Pruebas de integración PEFT: al ser un adaptador QLoRA sobre un base conocido, sirve para validar flujos de carga con `peft` y `transformers` en entornos de CI sin GPU dedicada (el adaptador ocupa 0,1 GB).
- Comparación de checkpoints fusionados frente a adaptadores: el repo contiene ambos artefactos, lo que permite estudiar diferencias de comportamiento y coste entre cargar el adaptador o el checkpoint fusionado.
- Prototipado de bajo coste en inglés: con 1,5B parámetros, el checkpoint fusionado puede ejecutarse en GPU de consumo para experimentos de generación de texto donde la abstención sea un requisito de diseño, no un resultado garantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica registrada es la tasa de abstención: 3/6, explícitamente descrita como no superadora del umbral. El autor indica que la pérdida de entrenamiento no es rendimiento en held-out y que el checkpoint fusionado no tiene cualificación independiente.

| Metrica | Resultado | Nota |
|---|---|---|
| Abstención (registrada) | 3/6 | No es un gate superado; publicación y autonomía cerradas |
| MMLU / HumanEval / GSM8K | no disponible | No publicados |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint fusionado en fp16 de 1,5B requiere aproximadamente 3 GB de VRAM; en cuantización de 8 bits, unos 1,6 GB; en 4 bits, alrededor de 1 GB. El adaptador solo ocupa 0,1 GB y se aplica sobre el base.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, T4). Para el adaptador sobre el base cuantizado, basta una GPU de 4-6 GB.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU con llama.cpp si se convierte el checkpoint.
- Opciones de despliegue: `transformers` + `peft` para el adaptador; `transformers` directo para el checkpoint fusionado; vLLM y TGI son viables con el fusionado, aunque no se documentan en la card. llama.cpp/Ollama requerirían conversión a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles. El autor marca `gpu: UNAVAILABLE` en los metadatos, por lo que no hay mediciones de runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KHIPU-R2 | 1,5B (adaptador QLoRA) | 32.768 | apache-2.0 | Research-only; abstención 3/6; puertas cerradas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | apache-2.0 | Base del adaptador; uso general; sin abstención entrenada |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | apache-2.0 | Alternativa más ligera del mismo family |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 | Llama 3.2 Community | Alternativa de tamaño similar, contexto mayor, licencia con restricciones |

## Limitaciones y advertencias

- La abstención registrada es 3/6 y no supera el umbral; el autor declara `publication_eligible: false` y `autonomy_eligible: false`.
- El checkpoint fusionado carece de cualificación independiente en held-out; las cifras solo aplican al adaptador.
- El modelo está etiquetado como `research-only` y `proposal-only`; no debe usarse para acciones autónomas sin validación externa.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación: el base Qwen2.5-1.5B-Instruct es propenso a inventar en tareas de conocimiento; el adaptador intenta mitigarlo pero no lo garantiza.
- Sesgos: no documentados en la card; heredados del base y del dataset de entrenamiento no especificado.
- Licencia apache-2.0 permite uso comercial del artefacto, pero las restricciones de la card (research-only, proposal-only) son advertencias del autor que conviene respetar en producción.
- El autor advierte que un recibo copiado no cualifica una cuantización ni un checkpoint fusionado, y que la evidencia faltante no equivale a puntuación cero.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/KHIPU-R2
- Snapshot inmutable del repositorio: https://huggingface.co/SZLHOLDINGS/KHIPU-R2/tree/3a698a0f9a96eb80c38b11a77e114f318f6e4820
- Command Lab (Space): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Código fuente canónico: https://github.com/szl-holdings/szl-forge/tree/main/khipu-r2
- README revisado: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/khipu-r2/card/README.md
- Baseline de autoría: https://github.com/szl-holdings/szl-forge/blob/2f1f7636acf4e77d87de34319c34507f9441dc71/khipu-r2/card/README.md
- Discusión de soporte de proveedor: https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/12786
- Recibos: `training_receipt.json`, `eval_measured.json`, `eval_verified_2026-09-13.json`, `merge_receipt.json` (en la raíz del repo, con hashes SHA-256 en la card)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
