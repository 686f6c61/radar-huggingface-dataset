# Tamarillo/groundedness-guard-base

## Resumen

Tamarillo/groundedness-guard-base es un modelo de clasificación de tokens (detección de tramos) desarrollado por Tamarillo, diseñado para señalar afirmaciones no respaldadas por el contexto y localizar exactamente los fragmentos de texto alucinados dentro de respuestas de LLM y RAG. Se ofrece como componente de guardrails para sistemas de generación aumentada por recuperación, con especial orientación a seguridad de IA y fiabilidad de producto.

El modelo se construye desde cero sobre jhu-clsp/mmBERT-base (307,5 millones de parámetros) y se entrena exclusivamente con corpus de licencia comercialmente permisiva, excluyendo explícitamente Salesforce/summedits. La versión v4 declara un AUC medio de 0,8381 en evaluación estrictamente zero-shot sobre tres conjuntos OOD (SummEval, FRANK y WikiBio-GPT3), y alcanza 0,9424 de AUC y 0,8748 de F1 en el conjunto RAG-2026 generado con Phi-4-mini en ocho idiomas con generador disjunto. Soporta quince idiomas declarados y se distribuye con exportaciones ONNX FP32 (1230,7 MB) y FP16 (615,5 MB), sin requerir trust_remote_code.

Su relevancia actual radica en que cubre una tarea acotada y crítica —verificación de fidelidad al contexto con localización de tramos— con un tamaño relativamente compacto, inferencia en CPU (53,8 ms para 64 tokens en FP32) y una licencia Apache 2.0 que simplifica su adopción en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ModernBERT / mmBERT (token classification) |
| Parametros totales | 307.531.778 (307,5 M) |
| Parametros activos | No aplicable (modelo denso) |
| Longitud de contexto | No disponible (no publicado en la informacion disponible) |
| Tipos de cuantizacion | FP32 y FP16 (exportaciones ONNX); pesos safetensors en el repositorio |
| Idiomas soportados | 15 idiomas: en, sv, fi, ca, hi, zh, eu, de, cs, es, fr, ar, it, fa, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16) |

## Arquitectura y entrenamiento

El modelo sigue la familia de encoder-only de ModernBERT en su variante multilingüe mmBERT, partiendo de jhu-clsp/mmBERT-base con 307,5 millones de parámetros y salida de token classification con dos etiquetas: "supported" (0) y "hallucinated" (1). No se emplea trust_remote_code, por lo que la carga se realiza con AutoModelForTokenClassification estándar de transformers (>= 4.48.0). El repositorio incluye además una librería específica (tamarillo-guardrails) y dos exportaciones ONNX verificadas: FP32 (1230,7 MB), con paridad exacta respecto al modelo PyTorch (1,00000 de acuerdo y delta máximo de probabilidad de 0,00024), y FP16 (615,5 MB), con ligera deriva en colas (acuerdo de 0,99952 y delta máximo de 0,4041).

El entrenamiento de la versión v4 se realizó desde cero sobre corpus permisivos comercialmente, con los conjuntos Tamarillo/rag-hallucination-spans-2026, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, alisawuffles/WANLI, nyu-mll/multi_nli, lytang/C2D-and-D2C-MiniCheck, s-nlp/PsiloQA y ParticleMedia/RAGTruth. La evaluación en RAG-2026 con Phi-4-mini emplea una división por generador disjunto y una división de entrenamiento Qwen3 con sobremuestreo 2x. No se detalla en la información disponible el número total de tokens de entrenamiento ni si hubo fases de ajuste específicas; la model card menciona el esquema de "Top-6 LME" y truncation only_first para la puntuación.

## Capacidades

- Detección de alucinaciones y verificación de groundedness: clasifica fragmentos de una respuesta como soportados o no soportados por un contexto dado.
- Localización de tramos a nivel de token: devuelve los caracteres exactos de las afirmaciones alucinadas, con probabilidad máxima por tramo.
- Puntuación global de fidelidad: expone un grounded_score agregado para decidir si una respuesta es aceptable.
- Evaluación en modo zero-shot sobre conjuntos fuera de distribución sin ajuste adicional.
- Soporte multilingüe sobre 15 idiomas declarados, con cobertura evaluada en PsiloQA (14 idiomas) y RAG-2026 (8 idiomas).
- Integración en guardrails y pipelines de seguridad de IA: puede ejecutarse como filtro previo a la entrega de respuestas.
- Inferencia en CPU y GPU con alternativas ONNX Runtime (sin PyTorch) y PyTorch/transformers.
- No incluye capacidades generativas, tool calling ni razonamiento multi-paso; es un componente discriminativo de verificación.

## Casos de uso

- Filtrado de respuestas en RAG corporativo: verificar una respuesta generada contra los documentos recuperados y bloquearla o señalar los tramos no soportados antes de mostrarla al usuario.
- Guardrails de seguridad de IA: actuar como capa de control en plataformas que requieren garantizar fidelidad al contexto, con localización precisa de los tramos problemáticos para auditoría.
- Atención al cliente automatizada: comparar respuestas multi-turno con la base de conocimiento y marcar afirmaciones no respaldadas (precios, plazos, políticas) que puedan inducir errores legales o comerciales.
- Verificación de resúmenes: en aplicaciones donde se generan resúmenes de informes o artículos, detectar afirmaciones añadidas por el modelo no presentes en el original.
- Auditoría de calidad de contenidos generados: procesar lotes de respuestas de LLM para estimar tasas de alucinación por idioma o por generador, como en el flujo RAG-2026 con Phi-4-mini.
- Perímetro de seguridad en servicios con modelos pequeños en CPU: al ejecutarse en 53,8 ms por 64 tokens en FP32, puede desplegarse como servicio de verificación embebido en arquitecturas donde no hay GPU.
- Sistemas de explicabilidad: exponer al usuario los intervalos concretos de texto que no tienen respaldo en la fuente, con probabilidades para facilitar revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados por terceros):

| Tarea / conjunto | Metrica | Valor | Notas |
|---|---|---|---|
| SummEval + FRANK + WikiBio-GPT3 (3-OOD) | Mean ROC-AUC | 0,8381 | Estrictamente zero-shot |
| SummEval (OOD) | ROC-AUC | 0,7814 | n = 1.600 |
| FRANK (OOD) | ROC-AUC | 0,9407 | n = 1.575 |
| WikiBio-GPT3 (OOD) | ROC-AUC | 0,7922 | n = 1.907 |
| RAG-2026 Phi-4-mini (8 idiomas, Gen-OOD) | ROC-AUC | 0,9424 | n = 558; Hal F1 = 0,8748 |
| RAGTruth Test | ROC-AUC | 0,8974 | n = 1.500; Hal F1 = 0,7533 |
| PsiloQA 14 idiomas (Doc) | ROC-AUC | 0,8686 | n = 1.795; EN Span F1 = 0,6599 |

No se han publicado en la información disponible otros resultados (MMLU, HumanEval, GSM8K u otros) por no corresponder a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada en FP32: alrededor de 1,2 GB de pesos, con picos adicionales por activaciones y batch; no se publica una cifra oficial de VRAM.
- VRAM estimada en FP16: alrededor de 0,6 GB de pesos; el formato FP16 está destinado a GPU o despliegues con ancho de banda limitado.
- GPU recomendadas: no hay requisitos publicados; por tamaño del modelo funciona en cualquier GPU con memoria suficiente para 0,6–1,2 GB, incluidas GPU de consumo (RTX 3060, RTX 4070, RTX 4090) y aceleradores de centro de datos (A100, H100).
- Cabe en GPU de consumo: sí, con cualquier GPU de consumo moderna con al menos 2 GB efectivos teniendo en cuenta activaciones.
- Despliegue: ONNX Runtime (sin PyTorch), PyTorch + transformers >= 4.48.0, y librería tamarillo-guardrails con extra onnx. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, orientados a modelos generativos.
- Latencia declarada: 53,8 ms por 64 tokens en CPU con el ONNX FP32; 60,4 ms en CPU con FP16 (más lento por conversión). No se publican cifras de throughput.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia del mismo espacio, se menciona en la model card que la versión v4 excluye Salesforce/summedits del entrenamiento, pero no se incluyen cifras de un modelo alternativo para comparar prestaciones.

## Limitaciones y advertencias

- No se han publicado tasas de sesgo ni estudios de robustez idiomática, pese a declarar 15 idiomas y evaluaciones en 14 (PsiloQA) y 8 (RAG-2026); el rendimiento debe validarse por idioma antes de producción.
- Los benchmarks provienen del autor y estan marcados como no verificados por terceros; las cifras pueden variar en entornos reales.
- La evaluación se concentra en tareas de resumen y RAG; no hay evidencia publicada de su funcionamiento frente a preguntas abiertas o contextos muy largos.
- En FP16 se documenta una deriva en colas (delta máximo de probabilidad 0,4041); para flujos que requieran calibración exacta conviene usar FP32.
- La longitud máxima de contexto no está publicada; el modo PyTorch emplea truncación only_first y controles de entrada no vacía, por lo que entradas largas pueden requerir troceado manual.
- Riesgo de falsos positivos y negativos: el modelo evalúa fidelidad al contexto entregado, no la veracidad intrínseca; una alucinación que coincida con el contexto no se detectará como tal.
- Licencia Apache 2.0 permisiva para uso comercial; no obstante, es responsabilidad del integrador revisar la licencia de los corpus de entrenamiento en su propio caso de uso.
- El repositorio tiene un tamaño de 14,3 GB (pesos, variantes y artefactos); conviene descargar solo los archivos necesarios de la librería y los formatos concretos a utilizar.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-base
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- PyPI (librería de guardrails): https://pypi.org/project/tamarillo-guardrails/
- Dataset principal: https://huggingface.co/datasets/Tamarillo/rag-hallucination-spans-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
