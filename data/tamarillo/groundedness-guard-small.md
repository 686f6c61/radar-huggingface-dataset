# Tamarillo/groundedness-guard-small

## Resumen

Tamarillo/groundedness-guard-small es un modelo de clasificación de tokens (span detection) disenado para detectar afirmaciones no respaldadas por el contexto y localizar con precision los tramos de caracteres alucinados dentro de respuestas de LLM y RAG. Lo desarrolla Tamarillo y se apoya en jhu-clsp/mmBERT-small como modelo base, con 140.642.306 parametros en su version completa.

El modelo resuelve un problema de seguridad y fiabilidad en pipelines de generacion aumentada por recuperacion: dado un contexto y una respuesta, asigna a cada token una etiqueta binaria ("supported" o "hallucinated") y devuelve el score de groundedness junto con los spans concretos que no tienen respaldo. Es relevante porque combina 15 idiomas, exportaciones ONNX verificadas, inferencia sin `trust_remote_code` y una latencia de 26,2 ms en CPU para 64 tokens, lo que permite integrarlo como guardrail de produccion en entornos sin GPU.

La arquitectura es de tipo transformer encoder con atencion bidireccional (familia ModernBERT/mmBERT), orientada a clasificacion de tokens y con una ventana de contexto larga para procesar pares contexto-respuesta completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de la familia ModernBERT (base jhu-clsp/mmBERT-small), token-classification |
| Parametros totales | 140.642.306 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita en la informacion proporcionada; la model card menciona pruebas con pares de hasta 2.048 tokens y truncado `only_first` |
| Tipos de cuantizacion | ONNX FP32 (563,1 MB) y ONNX FP16 (281,7 MB); safetensors en precision nativa |
| Idiomas soportados | 15: en, ar, ca, cs, de, es, eu, fa, fi, fr, hi, it, ja, sv, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx FP32 y model_fp16.onnx FP16) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder multilingue de la familia ModernBERT, y se adapta mediante clasificacion de tokens a dos clases (`id2label = {0: "supported", 1: "hallucinated"}`). La tarea es de etiquetado a nivel de subtoken: los spans de alucinacion se reconstruyen fusionando subtokens contiguos con probabilidad `p >= 0.50` mediante los offsets de caracteres del tokenizador, por lo que las fronteras pueden reflejar cortes de subpalabra. El modelo funciona con `attn_implementation="eager"` y sin codigo remoto.

La model card cita varios datasets de entrenamiento y evaluacion: Tamarillo/rag-hallucination-spans-2026, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, alisawuffles/WANLI, nyu-mll/multi_nli, lytang/C2D-and-D2C-MiniCheck, s-nlp/PsiloQA y ParticleMedia/RAGTruth. No se especifican el numero total de tokens de entrenamiento ni la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO; esa informacion no esta disponible. La model card incluye guardas de entrada fail-closed (rechazo de contexto o respuesta vacios) y un protocolo de truncado `only_first` para reproducir la puntuacion Top-6 LME.

## Capacidades

- Deteccion de alucinaciones y verificacion de groundedness en respuestas de LLM y RAG, con puntuacion `consistent_score` (grounded_score).
- Localizacion de spans concretos de caracteres no respaldados por el contexto (span detection a nivel de subtoken).
- Clasificacion multilingue en 15 idiomas, incluidos espanol, catalan y euskera.
- Ejecucion sin `trust_remote_code`, con dos backends: PyTorch `transformers` y ONNX Runtime.
- Exportaciones ONNX verificadas: FP32 con acuerdo de tokens de 1,00000 y `max Δp = 0,00001`; FP16 con acuerdo de 0,99968 y `max Δp = 0,0161` en comprobaciones de 200 documentos y 2.048 tokens.
- Guardas de entrada fail-closed para contextos o respuestas vacios.
- Compatibilidad con despliegue en navegador (demo WASM) y en endpoints compatibles del Hub.
- No dispone de generacion de texto, vision, audio ni tool calling: es exclusivamente un clasificador de tokens.

## Casos de uso

- Guardrail en pipelines RAG de produccion: antes de devolver una respuesta al usuario, el modelo verifica cada frase contra los documentos recuperados y marca los spans sin respaldo, permitiendo filtrar o regenerar la respuesta.
- Atencion al cliente automatizada: con conversaciones multiturno, se pasa el contexto de la politica o del contrato junto con la respuesta del bot para detectar cifras, fechas o condiciones inventadas; la model card muestra un ejemplo de contrato con fecha de caducidad y tarifa de cancelacion.
- Verificacion de resumenes generativos: evaluacion automatica de resumenes de noticias o informes frente al documento fuente, usando los spans para auditar que afirmaciones no aparecen en el original.
- Seguridad y cumplimiento en dominios regulados: revision de respuestas financieras, legales o sanitarias para bloquear afirmaciones no amparadas por la documentacion autorizada.
- Moderacion de contenido generado en entornos multilingues: al soportar 15 idiomas, se puede desplegar un unico modelo para auditar respuestas en espanol, ingles, aleman, frances, arabe, chino, hindi, etc.
- Inferencia en CPU o edge: gracias a la exportacion ONNX FP32 (563,1 MB) y una latencia de 26,2 ms para 64 tokens, es viable en servidores sin GPU o en entornos WASM de navegador.
- Evaluacion offline de calidad de modelos: integracion en suites de evaluacion para medir la tasa de alucinacion de distintos LLM sobre un mismo corpus de referencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Prueba | Metrica | Valor | Tamano |
|---|---|---|---|
| 3-OOD medio (SummEval, FRANK, WikiBio) | ROC-AUC | 0,7920 | no disponible |
| OOD SummEval | ROC-AUC | 0,7049 | n=1.600 |
| OOD FRANK | ROC-AUC | 0,8891 | n=1.575 |
| OOD WikiBio-GPT3 | ROC-AUC | 0,7821 | n=1.907 |
| RAG-2026 Phi-4-mini Gen-OOD (8 idiomas) | ROC-AUC | 0,9117 | n=558 (Hal F1 = 0,8327) |
| RAGTruth Test | ROC-AUC | 0,8924 | n=1.500 (Hal F1 = 0,7335) |
| PsiloQA EN Doc | ROC-AUC | 0,9081 | n=200 (EN Span F1 = 0,6582) |

Ademas, la model card indica una latencia de 26,2 ms en CPU con ONNX FP32 a 64 tokens, frente a 31,3 ms con PyTorch, y menciona una verificacion de exportacion ONNX con acuerdo de tokens de 1,00000 (FP32) y 0,99968 (FP16).

## Requisitos de hardware

- Inferencia en CPU: viable y recomendada con ONNX Runtime; 26,2 ms por pasada de 64 tokens en FP32.
- VRAM/almacenamiento de pesos: 563,1 MB para ONNX FP32 y 281,7 MB para ONNX FP16; los pesos safetensors en precision nativa ocupan aproximadamente 563 MB en FP32.
- GPU: no se especifican GPU recomendadas. Con 141 M de parametros cabe en cualquier GPU de consumo actual (por ejemplo, RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) con uso de memoria minimo.
- Edge y navegador: la exportacion FP16 de 281,7 MB esta pensada para entornos con ancho de banda limitado y para WASM en navegador, con overhead de conversion FP16 a FP32 en CPU.
- Despliegue: PyTorch `transformers` (>= 4.48.0), ONNX Runtime, paquete `tamarillo-guardrails[onnx]`, endpoints compatibles del Hub y demo en Space con WASM. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un clasificador de tokens.
- Throughput: no disponible mas alla de la latencia puntual de 26,2 ms indicada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Multilingue | Licencia | Notas |
|---|---|---|---|---|---|---|
| Tamarillo/groundedness-guard-small | Clasificador de tokens (span detection) | 140,6 M | No disponible | 15 idiomas | Apache-2.0 | ONNX FP32/FP16, 26,2 ms CPU @ 64t |
| Jhu-clsp/mmBERT-small (modelo base) | Encoder multilingue | ~140 M | No disponible | Multilingue | No disponible | Base sin ajuste para groundedness |
| Otros detectores de alucinacion de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se han identificado en la informacion disponible modelos directamente comparables con metricas publicadas en la misma tarea; la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`) en el model-index.
- Los spans se reconstruyen a partir de subtokens contiguos, por lo que las fronteras pueden cortar numeros o palabras (la model card muestra el ejemplo `'029'` dentro de `'2029'`), lo que exige postprocesado si se necesita gran precision en la extraccion.
- Los umbrales de probabilidad (0,50 para fusion de spans) y el truncado `only_first` afectan a la deteccion en contextos largos; no se documenta el limite maximo de tokens de entrada.
- El modelo evalua fidelidad respecto al contexto proporcionado, no veracidad absoluta: una afirmacion respaldada por un contexto erroneo se clasificara como soportada.
- La model card no documenta sesgos conocidos ni analisis de robustez por idioma; los datos OOD muestran un rendimiento mas bajo en SummEval (0,7049) que en FRANK (0,8891), lo que sugiere variabilidad segun dominio.
- Licencia Apache-2.0: uso comercial permitido con atribucion y sin garantias; revisar los terminos de los datasets citados si se redistribuyen datos derivados.
- Requiere `transformers >= 4.48.0` para el backend PyTorch y un tokenizador fast para obtener offsets de caracteres.
- No es un modelo generativo: no corrige ni reescribe las respuestas, solo las etiqueta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-small
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/rag-hallucination-spans-2026
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Datasets citados: https://huggingface.co/datasets/MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, https://huggingface.co/datasets/alisawuffles/WANLI, https://huggingface.co/datasets/nyu-mll/multi_nli, https://huggingface.co/datasets/lytang/C2D-and-D2C-MiniCheck, https://huggingface.co/datasets/s-nlp/PsiloQA, https://huggingface.co/datasets/ParticleMedia/RAGTruth
