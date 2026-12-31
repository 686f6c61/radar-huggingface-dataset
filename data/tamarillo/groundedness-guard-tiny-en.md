# Tamarillo/groundedness-guard-tiny-en

## Resumen

Tamarillo/groundedness-guard-tiny-en es un modelo de token classification de 32,0 millones de parametros disenado para detectar afirmaciones no respaldadas (alucinaciones) dentro de respuestas de LLM y de sistemas RAG en ingles. Lo desarrolla Tamarillo y esta afinado sobre jhu-clsp/ettin-encoder-32m, un encoder ModernBERT de 32 millones de parametros: etiqueta cada token como `supported` o `hallucinated` y devuelve los spans de caracteres exactos que no estan sustentados por el contexto, lo que resuelve la necesidad de guardrails de fidelidad con baja latencia.

Su relevancia practica esta en la combinacion de tamano, velocidad y licencia: 9,3 ms de latencia en CPU a 64 tokens con el export ONNX FP32 (128,4 MB), 64,3 MB en FP16 para despliegue en navegador via Transformers.js/WASM, sin `trust_remote_code` y bajo Apache 2.0. Funciona como verificador ligero intercalado entre la generacion y la entrega al usuario, atribuyendo el error a un fragmento concreto de texto en lugar de emitir una unica puntuacion global.

Las metricas declaradas por el autor (no verificadas) muestran ROC-AUC de 0,7449 de media en tres suites OOD (SummEval, FRANK, WikiBio), 0,8715 en RAGTruth, 0,8809 en un conjunto Gen-OOD de 8 idiomas y 0,9261 en PsiloQA. El modelo esta especializado exclusivamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (Ettin, encoder-32m) para token classification |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | max_position_embeddings = 7999; entrenado a 3072; max_length de inferencia 3584 (truncado con `only_first`) |
| Tipos de cuantizacion | FP32 y FP16 (exports ONNX); pesos safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16), transformers.js/WASM |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT/Ettin de 32,0 millones de parametros reorientado a token classification con dos etiquetas (`0: supported`, `1: hallucinated`). La tarea formulada es de verificacion de fidelidad enmarcada: dado un contexto y una respuesta, se predice por token si el contenido esta respaldado por el contexto, y durante la decodificacion se reconstruyen los spans de caracteres alucinados mediante el offset mapping del tokenizador. No se trata de un modelo generativo: no emite texto, solo puntuaciones por token.

Segun la model card, el entrenamiento combina datasets propios y publicos: Tamarillo/rag-hallucination-spans-2026, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, alisawuffles/WANLI, nyu-mll/multi_nli, lytang/C2D-and-D2C-MiniCheck, s-nlp/PsiloQA y ParticleMedia/RAGTruth. La evaluacion se declara como "v4 Zero-SummEdits, Top-6 LME", es decir, sin ediciones de resumen en el conjunto de entrenamiento y con una agregacion top-6 de errores de modelado del lenguaje, con truncado `only_first` sobre el contexto y guardas de entrada fail-closed (contexto y respuesta no vacios). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO (procedimiento no aplicable en un encoder de clasificacion).

## Capacidades

- Deteccion de alucinaciones en respuestas de LLM y RAG en ingles, con etiquetado por token (`supported` / `hallucinated`).
- Extraccion de spans de caracteres exactos de las afirmaciones no sustentadas, no solo una puntuacion global de groundedness.
- Puntuacion de fidelidad agregada (`grounded_score` / `consistent_score`) para una respuesta completa.
- Verificacion en modo zero-shot sobre dominios no vistos (evaluada en SummEval, FRANK, WikiBio-GPT3 y un conjunto Gen-OOD multilingue de 8 idiomas).
- Inferencia sin `trust_remote_code` en PyTorch/transformers y en ONNX Runtime (Python y navegador via Transformers.js/WASM).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un clasificador discriminativo puro.

## Casos de uso

- Guardrail en pipelines RAG: el modelo se coloca entre la generacion y la respuesta al usuario; recibe el contexto recuperado y la respuesta, y si detecta spans con probabilidad alta se bloquea o se anota el fragmento antes de la entrega.
- Atencion al cliente automatizada: en respuestas sobre contratos, facturas o politicas, el verificador senala cifras y condiciones alteradas (por ejemplo, fechas o importes que no coinciden con el contexto) con spans concretos para auditar la respuesta.
- Adjuncion de citas a nivel de span: los spans devueltos permiten senalar en la interfaz el fragmento exacto no respaldado y enlazarlo al pasaje fuente o marcarlo como riesgo.
- Monitorizacion post-despliegue: ejecucion en CPU a 9,3 ms por peticion (64 tokens) permite verificar cada respuesta en produccion sin GPU dedicada, registrando la tasa de alucinacion por version del modelo generativo.
- Despliegue en el navegador o en el borde: con el export FP16 ONNX de 64,3 MB y Transformers.js/WASM, la verificacion puede ejecutarse en cliente o en dispositivos con recursos limitados, evitando reenviar datos sensibles al servidor.
- Filtrado de conjuntos de datos sinteticos: verificacion de resumenes o respuestas generadas masivamente contra el documento fuente para descartar pares no fieles antes de usarlos en entrenamiento o evaluacion.
- Evaluacion comparativa de sistemas RAG: puntuacion de fidelidad por consulta entre distintas configuraciones de recuperacion y generacion, usando el `grounded_score` como metrica operativa.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Suite / metrica | Valor | Tamano de muestra | F1 alucinacion |
|---|---|---|---|
| Media 3-OOD ROC-AUC (SummEval, FRANK, WikiBio) | 0,7449 | - | - |
| OOD SummEval ROC-AUC | 0,6288 | n = 1.600 | - |
| OOD FRANK ROC-AUC | 0,8587 | n = 1.575 | - |
| OOD WikiBio-GPT3 ROC-AUC | 0,7473 | n = 1.907 | - |
| RAG-2026 Phi-4-mini Gen-OOD (8 idiomas) ROC-AUC | 0,8809 | n = 558 | 0,7842 |
| RAGTruth test ROC-AUC | 0,8715 | n = 1.500 | 0,7250 |
| PsiloQA EN Doc ROC-AUC | 0,9261 | n = 200 | span F1 0,6110 |

No se dispone de comparativas oficiales frente a otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: practicamente despreciable en GPU; el export FP32 ONNX pesa 128,4 MB y el FP16 64,3 MB, y los pesos en safetensors son de 32 millones de parametros (unos 128 MB en FP32).
- Latencia: 9,3 ms en CPU a 64 tokens con el export FP32 ONNX; 11,5 ms con PyTorch (segun la model card). El FP16 es algo mas lento en CPU por el coste de conversion a FP32.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060/4060/4090) o superior; tambien A100/H100 para lotes grandes, aunque el modelo no necesita acelerador.
- Cabe en GPU consumer y tambien en CPU, Raspberry Pi o navegador (WASM).
- Opciones de despliegue: ONNX Runtime, PyTorch/transformers (>=4.48.0), Transformers.js/WASM en navegador, endpoints de Hugging Face (`endpoints_compatible`) y el paquete `tamarillo-guardrails` con extra `[onnx]`.
- Fidelidad numerica del export: concordancia de tokens de 0,99999 con diferencia maxima de probabilidad 0,00004 para FP32, y 0,99952 con delta 0,0483 para FP16, segun el autor.
- Throughput maximo: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| Tamarillo/groundedness-guard-tiny-en | 32,0 M | 3072 entrenado / 7999 max pos | Deteccion de spans de alucinacion (ingles) | Apache 2.0 | ROC-AUC 0,7449 3-OOD; 0,8715 RAGTruth |
| Modelos de groundedness en encoders pequenos (0,1-0,4 B, p. ej. MiniLM) | no disponible | no disponible | Clasificacion de fidelidad de oracion o respuesta | no disponible | no disponible en la informacion disponible |
| LLMs grande tipo juez (p. ej. Phi-4-mini) | miles de millones | no disponible | Evaluacion generativa de fidelidad | no disponible | no disponible |
| heuristica lexica (solapamiento n-grama con el contexto) | 0 | no aplica | Verificacion aproximada | no disponible | sensible a parafraseo y a negaciones |

Los datos disponibles solo permiten situar el modelo frente a alternativas por categoria; no hay oficiales para cuantificar la comparacion.

## Limitaciones y advertencias

- Solo ingles: el modelo se declara unicamente para `en`; aunque las metricas Gen-OOD multilingues se reportan positivamente, no hay soporte garantizado fuera del ingles.
- El dataset SummEval OOD muestra rendimiento claramente inferior (ROC-AUC 0,6288) frente a FRANK (0,8587) y RAGTruth (0,8715): el comportamiento depende mucho del dominio y del tipo de respuesta.
- Las metricas son declaradas por el autor y aparecen como `verified: false`; deben reproducirse en el dominio propio antes de confiar en umbrales.
- El F1 de spans de caracteres en PsiloQA es bajo (0,6110), por lo que la localizacion exacta de los fragmentos alucinados es menos fiable que la deteccion de la respuesta como no fidedigna.
- Sensibilidad a reescrituras y parafrasis: al clasificar por token, puede marcar como no sustentadas respuestas reformuladas correctamente o, al contrario, dejar pasar afirmaciones implicitamente falsas.
- Truncado de contexto: con `max_length` 3584 y `truncation="only_first"`, el contexto largo se recorta; afirmaciones basadas en partes descartadas del contexto pueden clasificarse erroneamente.
- Riesgo de falsos positivos en respuestas con conocimiento general que no aparezca literalmente en el contexto recuperado.
- Entrada vacia: la libreria aplica guardas fail-closed que lanzan `ValueError` si el contexto o la respuesta estan vacios; hay que gestionar el error.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantias ni soporte del autor; conviene validar sesgos de idioma y dominio con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-tiny-en
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/rag-hallucination-spans-2026
- Demo browser WASM: https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
