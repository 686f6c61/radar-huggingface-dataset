# Tamarillo/groundedness-guard-tiny-en

## Resumen

Tamarillo/groundedness-guard-tiny-en es un modelo de clasificación de tokens en inglés, con 32,0 millones de parámetros, desarrollado por Tamarillo para detectar afirmaciones no respaldadas (alucinaciones) en respuestas de modelos de lenguaje y sistemas RAG, y para señalar los intervalos exactos de caracteres donde se producen. Se construye afinando el codificador jhu-clsp/ettin-encoder-32m (arquitectura ModernBERT) sobre una mezcla de conjuntos de datos de fidelidad, NLI y detección de alucinaciones en RAG.

Su relevancia actual radica en que ofrece una capa de guardarraíl extremadamente ligera: puede ejecutarse en CPU con una latencia de 9,3 ms a 64 tokens y dispone de exportaciones ONNX verificadas en FP32 (128,4 MB) y FP16 (64,3 MB), además de una demo en WebAssembly para navegador. Eso lo hace apto para validación en línea de salidas generadas sin depender de GPU ni de APIs externas.

El modelo está pensado como la variante "tiny" en inglés de la familia Groundedness Guard, orientada a entornos con recursos limitados, edge y aplicaciones de navegador, con licencia Apache 2.0 y sin necesidad de `trust_remote_code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de tipo ModernBERT (fine-tuning de jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.031.746 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `max_position_embeddings` = 7999; entrenado a 3072; truncado recomendado a 3584 (`only_first`) |
| Tipos de cuantizacion | Exportaciones ONNX en FP32 (128,4 MB) y FP16 (64,3 MB); se recomienda FP32 en CPU y FP16 en WASM/GPU-EP |
| Idiomas soportados | Ingles (en); el benchmark incluye una suite generada en 8 idiomas solo para evaluacion out-of-domain |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PyTorch), ONNX (FP32 y FP16) |
| Etiquetas de salida | `{0: "supported", 1: "hallucinated"}` (bioclases a nivel de token) |
| Tarea | `token-classification` / deteccion de intervalos (span detection) |

## Arquitectura y entrenamiento

Se trata de un codificador ModernBERT afinado para clasificación de tokens a nivel de secuencia concatenada contexto-respuesta. La entrada habitual es un par (contexto, respuesta) que se tokeniza con truncado `only_first` a 3584 tokens, de modo que la respuesta mantiene prioridad si el contexto es demasiado largo. La cabeza de clasificación emite una probabilidad por token de pertenecer a la clase `hallucinated`, y esos tokens se agrupan en intervalos a nivel de carácter para señalar los fragmentos no respaldados.

El entrenamiento se realizó sobre una mezcla de conjuntos: Tamarillo/rag-hallucination-spans-2026 (propio), MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, alisawuffles/WANLI, nyu-mll/multi_nli, lytang/C2D-and-D2C-MiniCheck, s-nlp/PsiloQA y ParticleMedia/RAGTruth. La model card no detalla número de tokens de entrenamiento, composición porcentual exacta ni si hubo fases de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. Como innovación práctica, el modelo resuelve la detección de alucinaciones como etiquetado de intervalos a nivel de carácter, lo que permite no solo dar una puntuación global de "groundedness" sino localizar exactamente las afirmaciones infieles dentro de la respuesta.

## Capacidades

- Generación de texto: no. Es un modelo de clasificación/verificación, no generativo.
- Detección de alucinaciones y falta de fidelidad: identifica afirmaciones no respaldadas por el contexto y devuelve una puntuación global `grounded_score` junto con los intervalos de caracteres alucinados.
- Localización exacta de intervalos (span detection) con probabilidad por intervalo.
- Verificación de fidelidad en salidas de RAG (respuestas frente a documentos recuperados) y en resumenes respecto a su fuente.
- Clasificación binaria a nivel de token con las etiquetas `supported` y `hallucinated`.
- Ejecución en entornos sin GPU: ONNX Runtime en CPU o WebAssembly en navegador.
- Integración con `transformers` (`AutoModelForTokenClassification`), `onnx` y el paquete `tamarillo-guardrails`.
- No dispone de soporte de tool calling ni de capacidades de agente, al no ser un modelo de lenguaje generativo.
- Solo trabaja en inglés como idioma principal.

## Casos de uso

- Guardarraíl en línea para respuestas RAG: antes de mostrar la salida de un LLM al usuario, se pasa el par (documento recuperado, respuesta) al modelo, y si `grounded_score` cae por debajo de un umbral o aparecen intervalos `hallucinated`, se bloquea o se marca la respuesta. La latencia de 9,3 ms a 64 tokens en CPU permite hacer esta verificación por petición sin penalizar la arquitectura.
- Auditoría de resumenes automáticos: comparar resumenes de prensa o de informes frente al texto original para señalar frases que no están respaldadas, algo útil en flujos de curación de contenidos o medios.
- Validación de respuestas en atención al cliente automatizada: marcar alucinaciones sobre políticas, precios o plazos comparando la respuesta contra la base de conocimiento, antes de enviar la contestación al cliente.
- Post-procesado de salidas de modelos en producción: insertar el modelo como filtro en un pipeline de inferencia que verifica cada salida contra el prompt original o el contexto recuperado y registra métricas de fidelidad.
- Detección de datos inventados en respuestas sobre documentos legales o financieros: se puede señalar en contratos, pólizas o resúmenes de cuentas los fragmentos que afirman cifras o condiciones no presentes en el contexto.
- Filtro en demos de navegador y entornos edge: gracias a la exportación FP16 en ONNX (64,3 MB) y al soporte WebAssembly, se puede ejecutar la verificación dentro del propio navegador del usuario sin servidor.
- Evaluación de datasets y regresión de prompt: usar el modelo como juez automático para comparar versiones de un prompt o de un pipeline RAG en pruebas de CI, aprovechando el modelo como algo barato y determinista.

## Benchmarks y rendimiento

Los siguientes resultados los declara el autor del modelo en el `model-index` de la model card; no están verificados externamente.

| Bench / Metrica | Resultado | Notas |
|---|---|---|
| Media 3-OOD ROC-AUC (0-shot estricto) | 0.7449 | SummEval + FRANK + WikiBio-GPT3 |
| OOD SummEval ROC-AUC | 0.6288 | n=1.600 |
| OOD FRANK ROC-AUC | 0.8587 | n=1.575 |
| OOD WikiBio-GPT3 ROC-AUC | 0.7473 | n=1.907 |
| RAG-2026 Phi-4-mini Gen-OOD ROC-AUC (8 idiomas) | 0.8809 | n=558; Hal F1 = 0.7842 |
| RAGTruth Test ROC-AUC | 0.8715 | n=1.500; Hal F1 = 0.7250 |
| PsiloQA EN Doc ROC-AUC | 0.9261 | n=200; EN Span F1 = 0.6110 |

Además, la model card reporta latencia en CPU de 9,3 ms a 64 tokens con la exportación ONNX FP32 (frente a 11,5 ms para la versión PyTorch) y una concordancia de tokens de 0,99999 con la versión PyTorch (máxima diferencia de probabilidad de 0,00004). Para la exportación FP16 se reporta una concordancia de 0,99952 con máxima diferencia de probabilidad de 0,0483.

## Requisitos de hardware

- Inferencia en CPU: viable. La exportación ONNX FP32 (128,4 MB) se ejecuta en CPU a 9,3 ms por ventana de 64 tokens, lo que la hace adecuada para servidores sin GPU.
- Inferencia en navegador: viable mediante la exportación FP16 (64,3 MB) en ONNX y WebAssembly, según la propia model card.
- VRAM estimada en GPU: el modelo pesa 32,0 M de parámetros; en FP32 ocupa aproximadamente 128 MB de pesos y en FP16 unos 64 MB. La memoria total en GPU depende del tamaño de la secuencia; para 3584 tokens de contexto, hay que reservar además los activaciones y el espacio del KV cache del encoder, pero a título orientativo puede caber con recursos muy modestos.
- GPU recomendadas: cualquier GPU consumer con al menos unos pocos cientos de MB libres (por ejemplo, RTX 3060, RTX 4090) o aceleradores de datacenter (A100, H100) para despliegue en lote de muchas verificaciones. El modelo está optimizado para CPU; la GPU aporta sobre todo margen de concurrencia.
- Cabe en GPU consumer: sí, con mucha holgura.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (FP32 y FP16), `tamarillo-guardrails` (wrapper con `backend="onnx"`), y WebAssembly para navegador. La model card no documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI, por lo que esos backends no están confirmados.
- Latencia y throughput: 9,3 ms por secuencia de 64 tokens en CPU con ONNX FP32; 11,5 ms con PyTorch. El throughput en lote no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/groundedness-guard-tiny-en | 32,0 M | 7999 (entrenado a 3072) | Deteccion de spans de alucinacion en RAG/resumen | Apache-2.0 | Exportaciones ONNX y WASM, latencia 9,3 ms CPU |
| jhu-clsp/ettin-encoder-32m | 32 M | no disponible | Modelo base de codificacion | Apache-2.0 (segun el modelo base) | Es el modelo base; no esta afinado para groundedness |
| Jueces LLM generativos para fidelidad (p. ej., modelos tipo Qwen/GPT evaluando fidelidad) | Miles de millones | Gran contexto | Evaluacion de fidelidad generativa | Segun proveedor | Mucho mas coste en computo y latencia; no localiza spans a nivel de caracter de forma nativa |
| Detectores NLI genéricos (p. ej., modelos de contradiccion tipo NLI) | Distintos tamanos | Variable | Clasificacion NLI | Variable | No estan especializados en spans de alucinacion dentro de respuestas RAG, aunque se usan como baseline en la evaluacion OOD |

La model card no proporciona una comparativa directa con alternativas concretas del mismo tamaño, por lo que la comparación anterior es orientativa y se basa en las familias de modelos citadas en las fuentes disponibles.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado en inglés; su uso en otros idiomas no está validado (el benchmark en 8 idiomas para RAG-2026 es un resultado Gen-OOD que mide su comportamiento fuera de dominio, no una garantía de rendimiento multilingüe).
- Es un clasificador de intervalos, no un generador: no verifica la coherencia lógica global por sí mismo ni detecta problemas de estilo o calidad de la respuesta más allá de la falta de respaldo en el contexto.
- Riesgo de falsos positivos y falsos negativos: los valores de Hal F1 (0,725 en RAGTruth, 0,7842 en RAG-2026) y de Span F1 (0,6110 en PsiloQA) indican que la detección a nivel de intervalo no es perfecta; conviene calibrar umbrales en el dominio concreto.
- Los resultados de benchmark no están verificados externamente y han sido declarados por el autor.
- El truncado recomendado a 3584 tokens (`only_first`) puede perder contexto en documentos largos; si la evidencia relevante está truncada, el modelo puede marcar como alucinadas afirmaciones que sí estaban respaldadas.
- La licencia Apache-2.0 permite uso comercial con las obligaciones habituales (aviso de copyright y licencia), pero conviene revisar el modelo base jhu-clsp/ettin-encoder-32m para confirmar sus términos. La model card no aclara si se incluyen datos con restricciones específicas derivados de los conjuntos de entrenamiento (RAGTruth, PsiloQA, WANLI, MultiNLI, MiniCheck, etc.).
- La model card indica que no se requiere `trust_remote_code`, lo que reduce el riesgo de ejecución de código arbitrario, pero conviene cargar los pesos desde el Hub con verificación de origen.
- En entornos de producción, la latencia de 9,3 ms corresponde a 64 tokens; respuestas largas (varios miles de tokens) incrementan el coste de forma aproximadamente lineal y pueden no ser aptas para verificación síncrona con SLA estrictos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Demo en WebAssembly: https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- Paquete PyPI `tamarillo-guardrails`: https://pypi.org/project/tamarillo-guardrails/
- Dataset propio: https://huggingface.co/datasets/Tamarillo/rag-hallucination-spans-2026
- Datasets de entrenamiento citados:
  - https://huggingface.co/datasets/MoritzLaurer/synthetic_zeroshot_mixtral_v0.1
  - https://huggingface.co/datasets/alisawuffles/WANLI
  - https://huggingface.co/datasets/nyu-mll/multi_nli
  - https://huggingface.co/datasets/lytang/C2D-and-D2C-MiniCheck
  - https://huggingface.co/datasets/s-nlp/PsiloQA
  - https://huggingface.co/datasets/ParticleMedia/RAGTruth
