# Tamarillo/prompt-compressor-small

## Resumen

Tamarillo/prompt-compressor-small (v2) es un modelo de clasificación de tokens disenado para compresion extractiva de prompts y contexto en pipelines de RAG y agentes. Lo desarrolla Tamarillo y se construye sobre el backbone jhu-clsp/mmBERT-small, una arquitectura ModernBERT de 140,6 millones de parametros. Su funcion no es generar texto, sino decidir que tokens de un contexto de entrada deben conservarse (etiqueta KEEP) y cuales descartarse (etiqueta DROP) para reducir la longitud del prompt antes de enviarlo a un modelo lector mas grande.

La relevancia del modelo reside en que logra tasas de compresion de 2x (rate=0.50) y 1,54x (rate=0.65) manteniendo la calidad de respuesta de un lector independiente congelado (microsoft/Phi-4-mini-instruct) en tareas de QA multi-documento, QA extractivo, problemas matematicos envueltos y QA multilingue. Segun los datos declarados por el autor, supera a llmlingua-2-XLM-R-Large (un modelo 4 veces mayor) en la media de cuatro suites publicas, con mejoras especialmente marcadas en GSM8K envuelto y en XQuAD multilingue.

La version v2 amplia el corpus de entrenamiento a 2.873 documentos verificados (frente a 840 en v1) e incorpora ponderacion de perdida sensible a numeros, unidades y negaciones (factor 1,6x), lo que permite preservar operandos matematicos y restricciones bajo compresion agresiva. El modelo es Apache-2.0, soporta seis idiomas declarados y ofrece exportaciones ONNX para despliegue en CPU y en el navegador via transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (etiquetas 0: DROP, 1: KEEP) |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (maximo arquitectonico); entrenado hasta 3.584 tokens; medido en ONNX/CPU hasta 2.048 tokens |
| Tipos de cuantizacion | FP32, FP16 y Gather-INT8 (exportaciones ONNX); cuantizacion GGUF no disponible |
| Idiomas soportados | en, de, es, zh, ar, hi (backbone con 1.833 idiomas; entrenado sobre 20+ idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | jhu-clsp/mmBERT-small |
| Dataset de entrenamiento | Tamarillo/prompt-compression-corpus-2026 (v2) |
| Tamano del repo | 3,4 GB |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ModernBERT en configuracion de clasificacion de tokens, con dos etiquetas de salida: DROP y KEEP. La tarea es puramente extractiva: cada token del contexto recibe una decision binaria y los tokens marcados como KEEP se concatenan para formar el prompt comprimido. El backbone mmBERT-small aporta embeddings posicionales de hasta 8.192 tokens, aunque el entrenamiento se limita a 3.584 tokens y las mediciones de latencia en CPU llegan a 2.048.

El entrenamiento se realizo sobre la version v2 de Tamarillo/prompt-compression-corpus-2026, que escala de 840 a 2.873 documentos verificados con EOS (345 de validacion). El corpus incorpora 2.258 compresiones extractivas nuevas generadas con Qwen2.5-7B-Instruct (Apache-2.0) sobre 631 problemas de microsoft/orca-math-word-problems-200k (filtrados por retencion de tokens numericos >= 85%), 614 pasajes de PubMedQA, 423 de CNN/DailyMail, 299 de oasst2 y 277 pasajes multilingues de Aya, sin solapamiento SHA256 con ninguna suite de evaluacion. La innovacion principal es la ponderacion de perdida (1,6x) sobre errores KEEP en tokens con digitos, simbolos monetarios o matematicos, negaciones y comparativos cuantitativos (twice, half, more, less, per, each, remaining), de modo que operandos y restricciones sobrevivan a compresiones de 0,50x. No se menciona RLHF ni DPO; el entrenamiento es supervisado sobre etiquetas extractivas.

## Capacidades

- Compresion extractiva de contexto: selecciona tokens a conservar o descartar en un prompt de hasta 3.584 tokens entrenados (8.192 maximos arquitectonicos).
- Compresion multilingue en ingles, aleman, espanol, chino, arabe e hindi, con backbone que cubre 1.833 idiomas.
- Preservacion de informacion numerica: ponderacion especifica para digitos, unidades, simbolos monetarios y matematicos.
- Preservacion de negaciones y restricciones cuantitativas: comparativos como twice, half, more, less, per, each, remaining.
- Integracion en pipelines RAG: reduce el contexto recuperado antes de enviarlo al lector.
- Observabilidad de agentes: etiqueta agent-observability en la model card, orientada a trazas y prompts de agentes.
- Soporte de tool calling: no disponible (el modelo no genera texto ni llamadas a herramientas; solo clasifica tokens).
- Razonamiento multi-paso: no disponible como capacidad generativa; contribuye indirectamente al reducir contexto para lectores que razonan.
- Modo thinking: no disponible.
- Vision y audio: no disponibles.
- Exportacion ONNX con paridad de sonda y latencia medida en CPU.
- Compatibilidad con transformers.js para ejecucion en navegador.

## Casos de uso

- Compresion de contexto en RAG multi-documento: antes de enviar los pasajes recuperados a un lector como Phi-4-mini-instruct, el modelo elimina tokens irrelevantes a rate=0.50, reduciendo coste de tokens de entrada y latencia del lector sin degradar la respuesta en HotpotQA (0,5926 declarado).
- QA extractivo sobre documentos largos: en pipelines de SQuAD-v2 el modelo mantiene 0,7943 a rate=0.50, por lo que sirve para comprimir articulos antes de un modelo de lectura en produccion.
- Problemas matematicos con preambulos: la ponderacion numerica permite comprimir enunciados GSM8K envueltos en boilerplate conservando operandos, con 0,7400 a rate=0.50 y 0,7500 a rate=0.65, adecuado para asistentes de resolucion de problemas.
- Atencion al cliente multilingue: con soporte para es, de, zh, ar, hi y en, comprime historiales de conversacion antes de pasarlos a un LLM de respuesta, reduciendo la ventana efectiva sin perder restricciones del cliente.
- Observabilidad de agentes: en trazas largas de agentes, el modelo puede marcar que fragmentos conservar para auditoria o para el siguiente paso del agente, alineado con la etiqueta agent-observability.
- Despliegue en navegador o edge: las exportaciones ONNX FP32, FP16 y Gather-INT8 permiten ejecutar la compresion en cliente via transformers.js antes de llamar a una API, reduciendo ancho de banda y coste.
- Preprocesado en pipelines de CI/CD para evaluacion de prompts: comprime fixtures de evaluacion a una tasa fija para comparar lectores de forma reproducible.
- Reduccion de coste en produccion LLM: a 202,8 ms en CPU de 4 hilos a 512 tokens (1,38x mas rapido que llmlingua-2-mBERT), es viable insertarlo como etapa previa a cada llamada al lector.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) con lector congelado microsoft/Phi-4-mini-instruct, greedy decoding, sobre splits publicos disjuntos del entrenamiento.

| Metrica | Valor |
|---|---|
| 3-Public-EN Mean incl. GSM8K (wrapped) @ rate=0.50 | 0,7090 |
| 4-Public-Suite Mean incl. GSM8K (wrapped) @ rate=0.50 | 0,6608 |
| 5-Suite Mean incl. GSM8K (wrapped) y Agent JSON @ rate=0.50 | 0,7287 |
| 4-Public-Suite Mean incl. GSM8K (wrapped) @ rate=0.65 | 0,6922 |
| XQuAD 5 idiomas @ rate=0.50 | 0,5164 (frente a 0,4219 de llmlingua-2-XLM-R-Large) |
| GSM8K (wrapped) @ rate=0.50 | 0,7400 (frente a 0,3500 de llmlingua-2-XLM-R-Large) |
| HotpotQA @ rate=0.50 | 0,5926 |
| SQuAD-v2 @ rate=0.50 | 0,7943 |
| XQuAD @ rate=0.65 | 0,5836 |
| GSM8K (wrapped) @ rate=0.65 | 0,7500 |
| Latencia CPU 4 hilos FP32, 512 tokens | 202,8 ms (frente a 279,8 ms de llmlingua-2-mBERT) |

Las cifras comparativas citadas por el autor (v1, llmlingua-2-XLM-R-Large, llmlingua-2-mBERT) provienen de la model card y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en FP16 y 0,3 GB en INT8 para los 140,6M parametros; en FP32 alrededor de 0,6 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes o contexto de 3.584 tokens, una RTX 4090, A100 o H100 aceleran el throughput, pero no son necesarias.
- GPU consumer: si, cabe en GTX 1650, RTX 3060, RTX 4060 y superiores, e incluso en iGPU con ONNX Runtime.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (FP32, FP16, Gather-INT8), transformers.js para navegador, y el paquete auxiliar duoi-bt/tamarillo-guardrails (TamarilloPromptCompressor). vLLM, llama.cpp, Ollama y TGI no son aplicables de forma nativa a un modelo de clasificacion de tokens.
- Latencia y throughput: 202,8 ms en CPU de 4 hilos FP32 a 512 tokens; 1,38x mas rapido que llmlingua-2-mBERT (178M) en la misma configuracion. Throughput en GPU no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 4-Public Mean @ 0.50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/prompt-compressor-small v2 | 140,6M | 8.192 (entrenado 3.584) | 0,6608 | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| llmlingua-2-XLM-R-Large | ~560M (4x mayor, segun el autor) | no disponible | 0,5371 | no disponible en la informacion | Hugging Face |
| llmlingua-2-mBERT | 178M | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Tamarillo/prompt-compressor-tiny-en v2 | 32M | no disponible | 3-Public-EN Mean 0,7021 | Apache-2.0 | Hugging Face |

La comparativa se basa exclusivamente en las cifras declaradas por el autor del modelo; no se dispone de evaluacion independiente de los competidores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo extractivo, no generativo: no produce texto, tool calls ni razonamiento; solo clasifica tokens como KEEP o DROP. No debe usarse como LLM.
- Resultados no verificados: las metricas del model-index tienen verified: false y proceden del autor. No hay evaluacion independiente.
- Contexto de entrenamiento limitado a 3.584 tokens: aunque la arquitectura soporta 8.192, el comportamiento mas alla de 3.584 no esta validado; las mediciones en CPU solo llegan a 2.048.
- Riesgo de eliminar informacion critica: a rate=0.50 se descarta la mitad del contexto; aunque la ponderacion numerica mitiga la perdida de operandos, pueden perderse matices no cubiertos por el corpus.
- Cobertura idiomatica desigual: entrenado sobre 20+ idiomas pero evaluado solo en en, de, es, zh, ar, hi; el rendimiento en otros idiomas no esta medido.
- Dependencia del lector: los benchmarks usan un unico lector (Phi-4-mini-instruct); el comportamiento con otros lectores o con decodificacion no greedy no esta documentado.
- Sesgos del corpus: derivado de CNN/DailyMail, PubMedQA, orca-math, oasst2 y Aya, con los sesgos de esas fuentes; no se documentan analisis de sesgo especificos.
- Riesgo de alucinacion: no aplica directamente al ser extractivo, pero una compresion agresiva puede inducir al lector a responder con informacion incompleta.
- Licencia Apache-2.0 permisiva para uso comercial, pero las compresiones de entrenamiento generadas con Qwen2.5-7B-Instruct heredan las condiciones de ese modelo (Apache-2.0, sin restriccion adicional conocida).
- Adopcion muy baja: 44 descargas y 0 likes en el momento de la consulta; ecosistema y soporte limitados.
- Paquete auxiliar duoi-bt/tamarillo-guardrails instalable solo via GitHub, no publicado en PyPI segun la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-compressor-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/prompt-compression-corpus-2026
- Paquete auxiliar: https://github.com/duoi-bt/tamarillo-guardrails
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/prompt-compressor-demo
- Suite de guardrails para agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Modelo hermano tiny-en: https://huggingface.co/Tamarillo/prompt-compressor-tiny-en
- Lector usado en benchmarks: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Resultados de busqueda web: no se han encontrado enlaces tecnicos relevantes; los resultados devueltos corresponden al fruto tamarillo (Solanum betaceum) y no guardan relacion con el modelo.
