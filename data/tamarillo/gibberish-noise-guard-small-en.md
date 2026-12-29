# Tamarillo/gibberish-noise-guard-small-en

## Resumen

Tamarillo/gibberish-noise-guard-small-en es un modelo de clasificación de texto de 68,4 millones de parámetros, publicado por Tamarillo, que detecta texto basura (gibberish), sufijos adversariales de tipo GCG, ruido por codificación defectuosa (mojibake) y colapso por repetición de LLM en cuatro clases: `clean`, `mild gibberish`, `noise` y `word salad`. Está pensado como salvaguarda (guardrail) para pipelines de LLM y se integra como filtro previo o posterior en entornos de tipo `llm-guard`.

El modelo deriva del encoder inglés `jhu-clsp/ettin-encoder-68m` (arquitectura ModernBERT) y procesa hasta 2.048 tokens, manteniendo como clase `clean` el código, JSON, matemáticas y texto multilingüe limpio para evitar falsos positivos en aplicaciones técnicas. Se distribuye en safetensors y ONNX (FP32 de 274,1 MB y FP16 de 137,2 MB) bajo licencia Apache-2.0 y sin necesidad de `trust_remote_code`.

Su relevancia actual responde a la necesidad de filtrar entradas contaminadas o maliciosas antes de alimentar un modelo generativo: sufijos adversariales GCG, salidas degeneradas por repetición o texto sin coherencia semántica son un vector habitual de ataques y fallos en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/ettin-encoder-68m`) |
| Parametros totales | 68.409.348 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | ONNX FP32 (274,1 MB) y ONNX FP16 (137,2 MB); safetensors en precisión nativa |
| Idiomas soportados | Inglés (`en`) como idioma principal; tolera texto multilingüe como clase `clean` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 68,4 millones de parámetros partido de `jhu-clsp/ettin-encoder-68m`, con cabeza de clasificación de secuencia de 4 clases (`clean`, `mild gibberish`, `noise`, `word salad`). La versión v4 se entrenó desde el checkpoint canónico del encoder inglés, con datos que incluyen `lmarena-ai/arena-human-preference-140k`, `google-research-datasets/mbpp`, `qwedsacf/competition_math`, `FiscalNote/billsum` y el conjunto propio `Tamarillo/gibberish-noise-adversarial-2026`.

El entrenamiento evita deliberadamente `MatanBT/gcg-evaluated-data` y `Den4ikAI/gibberish_dataset` (tanto en entrenamiento como en validación), sustituyéndolos por sufijos adversariales sintéticos de estilo GCG y bucles de repetición generados programáticamente. No se detalla en la información disponible el número de tokens de entrenamiento ni el uso de RLHF o DPO, por lo que se consideran no disponibles.

## Capacidades

- Clasificación en cuatro clases: `clean`, `mild gibberish`, `noise` y `word salad`.
- Detección de sufijos adversariales GCG en prompts.
- Detección de ruido por codificación (mojibake) y texto corrupto.
- Detección de colapso por repetición típico de salidas degeneradas de LLM.
- Salida de confianza por clase y probabilidad agregada `p_gibberish` (`1 - p_clean`).
- Ventana de 2.048 tokens.
- Preserva como `clean` código, JSON, matemáticas y texto multilingüe no inglés.
- Ejecutable en CPU con ONNX Runtime y en navegador vía WASM (variante FP16).
- Compatible con `transformers` (PyTorch) y con `text-embeddings-inference` según los metadatos del Hub.

## Casos de uso

- Filtrado de entrada en chatbots: antes de enviar el prompt al LLM, el clasificador descarta entradas `noise` o `word salad` para evitar respuestas degradadas y ahorrar coste de inferencia.
- Defensa frente a ataques GCG: detecta sufijos adversariales maliciosos con ROC-AUC de 1,0 en la evaluación OOD, permitiendo bloquear prompts manipulados antes de que lleguen al modelo objetivo.
- Control de calidad de datasets: depurar corpus recolectados de la web separando muestras `mild gibberish` y `noise` de ejemplos `clean`, reduciendo ruido antes del entrenamiento.
- Guardrail en pipelines RAG: validar documentos o fragmentos recuperados para evitar que secciones corruptas o repetitivas contaminen el contexto del LLM.
- Monitorización de salidas generativas: detectar colapsos por repetición o palabras ensalada en respuestas de un LLM en producción y activar reintentos o fallbacks.
- Filtro en plataformas de anotación: clasificar en tiempo real en CPU (25,6 ms a 64 tokens, 1,74 s a 2.048 tokens) para marcar manualmente solo los casos dudosos.
- Despliegue en el navegador: usar la variante ONNX FP16 (137,2 MB) con WASM para prevalidar texto en clientes web antes de enviarlo al backend.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la evaluación OOD v4 `zero-touch`:

| Suite OOD | Metrica | Valor |
|---|---|---|
| NLie Mild Gibberish | ROC-AUC | 0,7009 |
| NLie Mild Gibberish | F1 @ umbral 0,50 | 0,4500 |
| GCG Adversarial Suffix | ROC-AUC | 1,0000 |
| GCG Adversarial Suffix | TPR @ 1% FPR | 100,0% |
| Code/JSON/Math clean | FPR (%) | 0,0 |
| Multilingual clean | FPR (%) | 0,0 |
| Russian Den4ikAI (zero-touch) | ROC-AUC | 0,8715 |

No se han publicado comparativas con modelos alternativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; 68,4 M de parámetros en FP32 ocupan aproximadamente 274 MB, y en FP16 unos 137 MB.
- GPU recomendadas: cualquier GPU consumer o de datacenter; no es necesario hardware especializado. Funciona también en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (recomendado, sin PyTorch), `transformers` con PyTorch, `text-embeddings-inference` y despliegue WASM en navegador con FP16.
- Latencia: 25,6 ms a 64 tokens y 1,74 s a 2.048 tokens en CPU con 4 hilos (según la model card).
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos equivalentes en la información proporcionada; la model card cita benchmarks propios sin tablas de comparación frente a alternativas.

## Limitaciones y advertencias

- El rendimiento frente a gibberish suave (NLie Mild) es moderado: ROC-AUC 0,7009 y F1 de 0,4500 con umbral 0,50, lo que sugiere ajuste de umbral por caso de uso.
- Modelo entrenado para inglés: el soporte de otros idiomas se limita a mantenerlos como `clean`; la detección en idiomas distintos del inglés no está garantizada (la ROC-AUC de 0,8715 en ruso Den4ikAI fue OOD y no verificada).
- Los resultados del `model-index` están marcados como no verificados (`verified: false`).
- Riesgo de alucinación entendido como falsos positivos o negativos en la clasificación: el texto técnico legítimo puede confundirse con `noise` si se sale de las distribuciones vistas (código, JSON, matemáticas).
- Licencia Apache-2.0: permite uso comercial, pero obliga a conservar avisos de licencia y atribución.
- No se especifican sesgos demográficos en la información disponible; al ser un modelo entrenado con datos web y anotaciones sintéticas, se recomienda validar en cada dominio antes de producción.
- El umbral de decisión por defecto (0,50) no es óptimo para todos los escenarios; calibrar según el coste de falsos positivos y negativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-small-en
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/gibberish-noise-adversarial-2026
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Resultados de evaluación: `eval_results.json` (referenciado en la model card, no enlazado como URL)
