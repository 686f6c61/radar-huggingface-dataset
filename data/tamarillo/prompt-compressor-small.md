# Tamarillo/prompt-compressor-small

## Resumen

Tamarillo/prompt-compressor-small (v2) es un modelo de clasificación de tokens basado en ModernBERT, desarrollado por Tamarillo, que implementa compresión extractiva de prompts y contexto. Su tarea es decidir, token a token, qué fragmentos de un texto de entrada deben conservarse (`KEEP`) y cuáles descartarse (`DROP`) para reducir la longitud del contexto antes de pasarlo a un modelo lector (LLM). No genera texto: actúa como un filtro previo que permite comprimir prompts largos a la mitad o a un 65 % de su longitud original manteniendo la información relevante.

El modelo parte del backbone multilingüe `jhu-clsp/mmBERT-small` y cuenta con 140,6 millones de parámetros bajo licencia Apache-2.0. Su ventana de contexto arquitectónica es de 8.192 tokens, aunque fue entrenado hasta 3.584 tokens y las mediciones de latencia en CPU/ONNX se realizaron hasta 2.048 tokens. Está entrenado sobre el corpus `Tamarillo/prompt-compression-corpus-2026` v2, con énfasis en matemáticas, RAG y multilingüismo.

Es relevante ahora porque la compresión de contexto es una palanca directa de coste y latencia en pipelines RAG y agentes: reducir el prompt a la mitad sin degradar la respuesta del lector reduce tokens de entrada, memoria KV y tiempo de inferencia. El modelo declara mejoras sustanciales frente a LLMLingua-2 en pruebas con un lector independiente (`microsoft/Phi-4-mini-instruct`), especialmente en problemas matemáticos envueltos en texto y en conjuntos multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (etiquetas 0: DROP, 1: KEEP) |
| Parametros totales | 140.642.306 (140,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (maximo arquitectonico); entrenado hasta 3.584 tokens; medido en ONNX/CPU hasta 2.048 tokens |
| Tipos de cuantizacion | ONNX FP32, ONNX FP16 y ONNX Gather-INT8 (3/3 exportaciones disponibles) |
| Idiomas soportados | Multilingue: backbone de 1.833 idiomas; entrenado en mas de 20 idiomas; evaluado en en, de, es, zh, ar, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (repo con transformers, onnx y transformers.js) |
| Modelo base | jhu-clsp/mmBERT-small |
| Dataset de entrenamiento | Tamarillo/prompt-compression-corpus-2026 (v2) |
| Tamano del repositorio | 3,4 GB |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

El modelo es un `ModernBertForTokenClassification` que reutiliza el backbone `jhu-clsp/mmBERT-small` y añade una cabeza de clasificación token a token con dos clases (DROP y KEEP). ModernBERT emplea atención con rotación posicional (RoPE), alternancia de capas de atención global y local, y soporte nativo de secuencias largas, lo que encaja con la tarea de compresión de contexto. El modelo base es multilingüe (1.833 idiomas en el backbone).

El entrenamiento se realizó sobre `Tamarillo/prompt-compression-corpus-2026` v2, escalado de 840 a 2.873 documentos verificados con EOS (más 345 de validación). El corpus incorpora 2.258 compresiones extractivas nuevas generadas con `Qwen/Qwen2.5-7B-Instruct` (Apache-2.0) sobre 631 problemas de `microsoft/orca-math-word-problems-200k` (MIT, filtrados por retención de tokens numéricos ≥85 %), 614 pasajes de `PubMedQA` (MIT), 423 de `CNN/DailyMail`, 299 de `oasst2` y 277 pasajes multilingües de `Aya`, sin solapamiento SHA256 con ningún conjunto de evaluación. Como innovación técnica destaca una ponderación de pérdida consciente de números, unidades y restricciones (factor 1,6×) que penaliza más los errores de KEEP en tokens con dígitos, símbolos monetarios o matemáticos, negaciones y comparativos cuantitativos, de modo que los operandos sobrevivan a compresiones agresivas. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Compresión extractiva de prompts y contexto mediante clasificación token a token (KEEP/DROP), sin generación de texto.
- Control de tasa de retención (evaluado a `rate=0.50` y `rate=0.65`, equivalentes a 2× y 1,54× de compresión).
- Preservación reforzada de tokens numéricos, unidades, símbolos matemáticos, negaciones y comparativos cuantitativos.
- Soporte multilingüe: 20+ idiomas en entrenamiento y evaluación en en, de, es, zh, ar, hi.
- Uso en pipelines RAG (compresión de documentos recuperados) y en observabilidad de agentes (compresión de JSON de agente).
- Exportación a ONNX (FP32, FP16, Gather-INT8) y compatibilidad con transformers.js para ejecución en navegador.
- Integración con el paquete auxiliar `duoi-bt/tamarillo-guardrails` (`TamarilloPromptCompressor`).
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Compresión de contexto en RAG: antes de enviar los documentos recuperados al LLM lector, el modelo elimina los tokens irrelevantes y reduce el prompt a la mitad (`rate=0.50`), bajando coste de tokens de entrada y latencia del lector.
- Atención al cliente automatizada con historiales largos: el modelo comprime conversaciones multi-turno y bases de conocimiento extensas hasta 8.192 tokens de ventana, manteniendo las partes informativas para el modelo generador.
- Razonamiento matemático con contexto envuelto en texto: su ponderación numérica de 1,6× conserva operandos y restricciones, lo que resulta adecuado para prompts de problemas de palabras con texto de relleno (GSM8K envuelto).
- Observabilidad de agentes: compresión de trazas y JSON de agente (evaluado con n=100 en Agent JSON) para reducir el volumen de logs que se pasan a un modelo de análisis o a un panel de depuración.
- Despliegue en navegador o edge: las exportaciones ONNX (FP32/FP16/Gather-INT8) y transformers.js permiten ejecutar la compresión en cliente sin GPU, útil en demos y herramientas web.
- Filtrado previo en pipelines de CI/CD de prompts: reducir prompts de evaluación antes de enviarlos a modelos de pago para abaratar suites de test.
- Compresión multilingüe en sistemas de búsqueda: con evaluación en XQuAD (en, de, es, zh, ar, hi) es adecuado para pipelines RAG en varios idiomas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) con lector independiente congelado `microsoft/Phi-4-mini-instruct` (decodificación greedy), n=490 público + n=100 Agent JSON:

| Metrica | Valor |
|---|---|
| 3-Public-EN Mean incl. GSM8K (wrapped) @ rate=0.50 | 0,7090 |
| 4-Public-Suite Mean incl. GSM8K (wrapped) @ rate=0.50 | 0,6608 |
| 5-Suite Mean incl. GSM8K (wrapped) & Agent JSON @ rate=0.50 | 0,7287 |
| 4-Public-Suite Mean incl. GSM8K (wrapped) @ rate=0.65 | 0,6922 |

Comparaciones declaradas en la model card (no verificadas):

| Sistema | 4-Public Mean @ 0.50 | XQuAD @ 0.50 | GSM8K (wrapped) @ 0.50 |
|---|---|---|---|
| prompt-compressor-small v2 (141M) | 0,6608 | 0,5164 | 0,7400 |
| prompt-compressor-small v1 | 0,5301 | no disponible | 0,24 |
| llmlingua-2-XLM-R-Large (4× mayor) | 0,5371 | 0,4219 | 0,3500 |

La model card también indica HotpotQA 0,5926 y SQuAD-v2 0,7943 a `rate=0.50`, en paridad aproximada con LLMLingua-2. No hay datos de MMLU, HumanEval ni benchmarks generativos, ya que el modelo no genera texto.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 140,6 M de parámetros; en FP32 ocupa aproximadamente 0,56 GB de pesos, y en FP16/INT8 aproximadamente 0,28 GB y 0,14 GB respectivamente, más el overhead de activaciones y KV (muy reducido al ser un encoder).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también cabe en GPU de datacenter (A100, H100) sin aprovecharlas.
- Cabe en GPU consumer y en CPU: la model card reporta latencia en CPU de 4 hilos FP32 a 512 tokens de 202,8 ms, 1,38× más rápido que `llmlingua-2-mBERT` (178M, 279,8 ms).
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (FP32, FP16, Gather-INT8), transformers.js para navegador; no se menciona compatibilidad con vLLM, llama.cpp ni Ollama (no es un modelo generativo).
- Latencia y throughput: 202,8 ms por llamada a 512 tokens en CPU de 4 hilos FP32; mediciones realizadas hasta 2.048 tokens en ONNX/CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 4-Public Mean @ 0.50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/prompt-compressor-small v2 | 140,6 M | 8.192 (arq.) / 3.584 (entren.) | 0,6608 | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| Tamarillo/prompt-compressor-tiny-en v2 | 32 M | no disponible | 3-Public-EN Mean 0,7021 @ 0.50 | Apache-2.0 (según repo) | Hugging Face |
| llmlingua-2-XLM-R-Large | ~560 M (4× mayor) | no disponible | 0,5371 | no disponible en la información | Hugging Face |
| llmlingua-2-mBERT | 178 M | no disponible | no disponible (latencia CPU 279,8 ms @ 512 tok) | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Compresión extractiva: no reescribe ni resume; si un dato no está en el texto original, no puede recuperarlo. Descarta tokens y puede eliminar información sutil no numérica.
- Los resultados de benchmarks son declarados por el autor con `verified: false`; conviene reproducirlos en el dominio propio antes de adoptar el modelo en producción.
- La evaluación se limita a un lector concreto (`Phi-4-mini-instruct`); el comportamiento con otros LLM lectores puede variar.
- El entrenamiento se realizó hasta 3.584 tokens y las mediciones de latencia hasta 2.048 tokens, aunque la ventana arquitectónica sea de 8.192; el rendimiento más allá de 3.584 tokens no está validado.
- Riesgo de sesgo heredado del backbone `jhu-clsp/mmBERT-small` y del corpus (predominio de inglés y de fuentes como CNN/DailyMail, PubMedQA y orca-math).
- Licencia Apache-2.0 permite uso comercial, pero el corpus de entrenamiento combina datasets con licencias MIT y Apache-2.0; conviene revisar atribuciones si se redistribuye.
- No es un modelo generativo: no debe usarse como sustituto de un LLM, solo como preprocesador de contexto.
- La model card no documenta tasas de alucinación ni evaluaciones de seguridad; al no generar texto, el riesgo principal es la pérdida de información relevante durante la compresión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-compressor-small
- Backbone base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/prompt-compression-corpus-2026
- Paquete auxiliar (GitHub): https://github.com/duoi-bt/tamarillo-guardrails
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/prompt-compressor-demo
- Suite de agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Modelo hermano: Tamarillo/prompt-compressor-tiny-en (referenciado en la model card; URL no proporcionada)
- Lector usado en evaluación: microsoft/Phi-4-mini-instruct (referenciado en la model card; URL no proporcionada)
