# Tamarillo/groundedness-guard-small

## Resumen

Tamarillo/groundedness-guard-small es un modelo de clasificación de tokens especializado en detectar alucinaciones y medir el grado de fundamentación (groundedness) de respuestas generadas por sistemas RAG y agentes de IA. Lo desarrolla Tamarillo y se construye sobre el backbone multilingüe jhu-clsp/mmBERT-small, con 140.642.306 parámetros totales. Su función principal es señalar, a nivel de token y de span de caracteres, qué fragmentos de una respuesta no están respaldados por el contexto proporcionado, devolviendo además una puntuación calibrada de consistencia a nivel de documento o de afirmación.

La relevancia actual del modelo radica en que aborda uno de los problemas más críticos de los sistemas de generación aumentada por recuperación (RAG): la verificación automática de que la salida del modelo de lenguaje se apoya realmente en las fuentes recuperadas. Frente a aproximaciones que requieren un LLM juez, este modelo es un encoder compacto que se ejecuta sin `trust_remote_code`, con licencia Apache-2.0 y pesos en safetensors y ONNX, lo que facilita su despliegue en producción, incluido el navegador mediante transformers.js.

La versión v2 amplía la cobertura a 14 idiomas (incluido el español) y mejora notablemente las métricas respecto a v1, con un AUC de 0,902 en RAGTruth_test y una media de 0,789 AUC en tres suites estrictamente fuera de dominio. El modelo está diseñado para integrarse como guardrail y como herramienta de observabilidad en pipelines de agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parámetros totales | 140.642.306 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado hasta 3.584 tokens; evaluado hasta 4.096 tokens sobre un backbone de 8K |
| Tipos de cuantización | ONNX FP32 disponible; no se detallan otras cuantizaciones |
| Idiomas soportados | en, ar, ca, cs, de, es, eu, fa, fi, fr, hi, it, sv, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de tipo ModernBERT (mmBERT-small) configurado como clasificador de tokens con dos etiquetas: `0: supported` y `1: hallucinated`. La entrada es un par (contexto, respuesta) y la salida son logits por token que permiten localizar spans de caracteres alucinados y calcular una puntuación calibrada de consistencia mediante una agregación Top-6 Log-Mean-Exp (beta=2,0) sobre los tokens de la hipótesis. El modelo no requiere código remoto (`trust_remote_code=False`), lo que simplifica la auditoría y el despliegue.

El entrenamiento combina múltiples conjuntos de datos orientados a detección de alucinaciones y fidelidad: ParticleMedia/RAGTruth, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, alisawuffles/WANLI, nyu-mll/multi_nli, McGill-NLP/FaithDial, lytang/C2D-and-D2C-MiniCheck, Salesforce/summedits y s-nlp/PsiloQA. La versión small se destila a partir de Tamarillo/groundedness-guard-base v2 mediante la técnica CORTEX-LS-SpanKD. No se especifican en la información disponible el número exacto de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Detección de alucinaciones a nivel de token y de span de caracteres, con localización exacta de los fragmentos no respaldados por el contexto.
- Puntuación calibrada de groundedness a nivel de documento o de afirmación mediante `1 - sigmoid(Top-6 LME)` o `1 - max P(hallucinated)`.
- Clasificación de tokens con etiquetas `supported` / `hallucinated` compatible de forma directa con KRLabsOrg/lettucedect-v2-mmbert-base.
- Soporte multilingüe en 14 idiomas, con evaluación específica en PsiloQA (inglés y 13 idiomas no ingleses).
- Capacidad de procesar pares (contexto, respuesta) con contexto de hasta 3.584 tokens en entrenamiento y evaluación hasta 4.096 tokens.
- Ejecución en CPU mediante ONNX FP32 con latencias de 27,8 ms a 64 tokens, 198,6 ms a 512 tokens y 1.865,3 ms a 2.048 tokens.
- Compatible con transformers.js para inferencia en navegador.
- No se documentan capacidades de tool calling, agentes autónomos, visión ni audio; es un modelo discriminativo, no generativo.

## Casos de uso

- Verificación de respuestas en sistemas RAG: dado un contexto recuperado y la respuesta generada, el modelo devuelve una puntuación de consistencia y los spans alucinados, lo que permite filtrar o marcar respuestas antes de mostrarlas al usuario. Es adecuado por su bajo coste computacional frente a un LLM juez.
- Guardrail en producción para asistentes conversacionales: se puede insertar como paso de validación entre el LLM y la interfaz, rechazando o reescribiendo respuestas cuya puntuación de groundedness caiga por debajo de un umbral configurable.
- Observabilidad y forense de agentes: al localizar exactamente qué fragmentos de una respuesta no están respaldados, permite auditar trazas de agentes multi-paso y detectar en qué punto se introdujo una alucinación.
- Evaluación de calidad de pipelines de resumen: con métricas como las obtenidas en SummEval (0,699 AUC) y FRANK (0,873 AUC), sirve para monitorizar la fidelidad de resúmenes generados automáticamente respecto al documento fuente.
- Moderación de contenido generado en atención al cliente: al puntuar la consistencia frente a la base de conocimiento, ayuda a evitar respuestas que contradigan políticas o datos oficiales, como en el ejemplo de cobertura de seguros de la model card.
- Despliegue en el navegador o en el edge: gracias a los pesos ONNX y a transformers.js, puede ejecutarse localmente en aplicaciones web para verificar respuestas sin enviar datos a un servidor, útil en entornos con requisitos de privacidad.
- Filtrado previo en pipelines de evaluación multilingüe: con cobertura de 14 idiomas, permite puntuar la fidelidad de respuestas en español, catalán, euskera y otros idiomas en sistemas de QA sobre documentos.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado v2 |
|---|---|---|
| RAGTruth_test (ID) | AUC | 0,902 |
| RAGTruth_test (ID) | Hal F1 | 0,758 |
| SummEval (0-shot OOD) | AUC | 0,699 |
| FRANK (0-shot OOD) | AUC | 0,873 |
| WikiBio-GPT3 (0-shot OOD) | AUC | 0,794 |
| Media 3 suites OOD | AUC | 0,789 |
| Media 4 núcleos | AUC | 0,817 |
| PsiloQA (ID) EN | AUC | 0,930 |
| PsiloQA (ID) 13 idiomas no EN | AUC | 0,857 |
| Span F1 caracteres EN | F1 | 0,651 |
| Span F1 14 idiomas | F1 | 0,502 |
| Retención de profundidad 250→3.200 tokens | Delta AUC | -0,006 |

Mejoras v1 → v2 en groundedness-guard-small: RAGTruth_test de 0,746 a 0,902; SummEval de 0,684 a 0,699; FRANK de 0,814 a 0,873; WikiBio-GPT3 de 0,760 a 0,794; media 3 OOD de 0,753 a 0,789; Span F1 EN de 0,548 a 0,651.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,56 GB para los pesos (537,0 MB reportados para el modelo ONNX), más memoria para activaciones según la longitud de secuencia.
- Cabe en cualquier GPU consumer, incluidas RTX 3060, RTX 4060, RTX 4090, así como en CPU sin GPU dedicada.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir muchas peticiones concurrentes; para uso individual basta una GPU de gama media o incluso CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js en navegador; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, aunque al ser un encoder de transformers es compatible con servidores de inferencia estándar.
- Latencia medida en CPU ONNX FP32: 27,8 ms a 64 tokens, 198,6 ms a 512 tokens y 1.865,3 ms a 2.048 tokens.
- Throughput estimado: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/groundedness-guard-small | 140,6M | 3.584 entrenamiento / 4.096 evaluación | 14 | Apache-2.0 | Objeto de esta ficha; AUC 0,902 en RAGTruth_test |
| Tamarillo/groundedness-guard-tiny-en | 32,0M | no disponible | en | Apache-2.0 | Variante más pequeña, solo inglés |
| Tamarillo/groundedness-guard-base | 307,5M | no disponible | 14 | Apache-2.0 | Variante base, origen de la destilación |
| KRLabsOrg/lettucedect-v2-mmbert-base | no disponible | no disponible | no disponible | no disponible | Compatible a nivel de etiquetas; usado como referencia de interoperabilidad |

## Limitaciones y advertencias

- Es un modelo discriminativo de clasificación de tokens, no un generador: no produce texto ni razonamiento, solo puntuaciones y spans.
- La puntuación de groundedness depende de la calidad del contexto proporcionado; si el contexto es irrelevante o incompleto, el modelo puede marcar como alucinadas respuestas correctas o viceversa.
- El rendimiento en idiomas distintos del inglés es inferior: el Span F1 caracteres cae de 0,651 en inglés a 0,502 en la media de 14 idiomas.
- La ventana de entrenamiento es de 3.584 tokens y la evaluación llega a 4.096; contextos más largos requieren truncamiento y pueden degradar la detección.
- No se documentan sesgos específicos ni evaluaciones de sesgo en la información disponible; como todo clasificador entrenado con datos sintéticos y de anotación humana, puede heredar sesgos de esos conjuntos.
- Riesgo de falsos positivos y negativos en umbrales de probabilidad; se recomienda calibrar el umbral (por defecto 0,5) según el caso de uso.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución correspondiente.
- No se han publicado datos sobre latencia en GPU ni throughput en producción; las cifras disponibles son de CPU ONNX FP32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-small
- Variante tiny (inglés): https://huggingface.co/Tamarillo/groundedness-guard-tiny-en
- Variante base: https://huggingface.co/Tamarillo/groundedness-guard-base
- Demo interactiva (ONNX en navegador): https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo compatible a nivel de etiquetas: https://huggingface.co/KRLabsOrg/lettucedect-v2-mmbert-base
- Dataset RAGTruth: https://huggingface.co/datasets/ParticleMedia/RAGTruth
- Dataset PsiloQA: https://huggingface.co/datasets/s-nlp/PsiloQA
- Dataset FaithDial: https://huggingface.co/datasets/McGill-NLP/FaithDial
- Dataset SummEval (summedits): https://huggingface.co/datasets/Salesforce/summedits
