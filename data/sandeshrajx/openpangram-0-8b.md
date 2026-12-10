# sandeshrajx/openpangram-0.8b

## Resumen

OpenPangram-0.8B es un modelo de detección de texto generado por IA y atribución de procedencia (provenance) a nivel de token, desarrollado por el usuario sandeshrajx. Se presenta como una reproducción abierta de la arquitectura de detección multietapa de Pangram 4, construida sobre el backbone Qwen3.5-0.8B, un transformer híbrido con atención lineal de 24 capas y `hidden_size = 1024`. El modelo resuelve un problema concreto: no solo clasificar un documento como humano o generado por IA, sino estimar el grado continuo de implicación de IA (0-100%) y señalar qué tokens concretos son humanos, asistidos por IA o generados por IA.

La relevancia del modelo radica en su enfoque de tres etapas: calibración continua del grado de IA mediante una cabeza de regresión ordinal de 15 bins, clasificación token a token con contexto causal bidireccional (Repeat2) y detección de ventanas de autoría mixta. Con 752.421.724 parámetros totales, se posiciona como un modelo compacto orientado a feature-extraction y text-classification, con pesos en safetensors y versiones ONNX optimizadas para navegador.

El modelo está licenciado bajo Apache 2.0, soporta únicamente inglés y su repo ocupa 7,1 GB. Incluye artefactos ONNX en FP32, INT8 selectivo y Q4 híbrido, lo que facilita su despliegue tanto en servidor como en cliente web mediante Transformers.js y ONNX Runtime Web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal (Qwen3.5-0.8B), 24 capas, `hidden_size = 1024` |
| Parametros totales | 752.421.724 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la ventana de inferencia del ejemplo se trunca a 384 tokens) |
| Tipos de cuantizacion | FP32, INT8 selectivo + weight-only INT8, Q4 híbrido + INT8 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-0.8B, descrito en la model card como un transformer híbrido con atención lineal (`linear_attn`) y atención estándar (`self_attn`), con 24 capas y dimensión oculta de 1024. Sobre este backbone se añaden tres cabezas especializadas: una cabeza de regresión ordinal de 15 bins para el grado continuo de IA, una cabeza de clasificación token a token con tres clases (`Human`, `AI-Assisted`, `AI-Generated`) y un mecanismo de detección de ventanas de autoría mixta. La innovación técnica destacable es el uso de "Repeat2 bidirectional causal context": la entrada se duplica (`torch.cat([x, x], dim=1)`) para que cada token disponga de contexto causal en ambas direcciones, lo que mejora la clasificación token a token sin recurrir a atención bidireccional completa.

El entrenamiento se organiza en dos etapas. La etapa 1 entrena la calibración de grado y las ventanas; la etapa 2 añade la clasificación token a token. Los benchmarks de validación se reportan sobre `val_lex.jsonl` (2.400 documentos, 972.065 tokens). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Las versiones ONNX incorporan Repeat2 directamente en el grafo, de modo que en inferencia ONNX se pasa una única ventana `(input_ids, attention_mask)` de forma `(B, S)`.

## Capacidades

- Detección de texto generado por IA a nivel de documento con grado continuo calibrado (0-100%) mediante regresión ordinal de 15 bins.
- Clasificación token a token en tres clases: `Human`, `AI-Assisted` y `AI-Generated`.
- Detección de ventanas de autoría mixta (colaboración humano-IA) con accuracy del 89,49% y F1 binario de 0,7023.
- Extracción de características (`feature-extraction`) sobre texto en inglés.
- Inferencia en navegador mediante ONNX Runtime Web (WebGPU / WASM) con el demo `browser_demo.html`.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-step.
- Capacidad multilingüe limitada al inglés.
- No se documentan modos de thinking, visión ni audio.

## Casos de uso

- Moderación de contenido generado por IA en plataformas editoriales: el modelo permite estimar el grado de implicación de IA en un manuscrito y señalar los pasajes sospechosos token a token, útil para revisores que necesitan distinguir borradores humanos de texto generado.
- Verificación de autoría en entornos académicos: integrado en un pipeline de revisión, puede marcar ventanas de autoría mixta (89,49% accuracy) para que un revisor humano inspeccione las secciones colaborativas entre estudiante y asistente de IA.
- Detección de provenance en agregadores de noticias: la clasificación token a token con 95,7% de recall humano y 90,6% de recall de IA permite etiquetar artículos y resaltar fragmentos generados automáticamente antes de su publicación.
- Filtrado de datasets de entrenamiento: dado que distingue texto humano de generado, puede emplearse para limpiar corpus y reducir la contaminación por contenido sintético en la fase de curación de datos.
- Despliegue en navegador para herramientas de verificación: las versiones ONNX Q4 (513,3 MB) e INT8 (756,8 MB) permiten ejecutar la detección en cliente con WebGPU/WASM, sin enviar el texto a un servidor, lo que resulta adecuado para aplicaciones de privacidad.
- Análisis forense de documentos: la calibración continua (DOC ρ = 0,945, Window MAE = 7,1%-7,2%) permite cuantificar el grado de IA en un documento y priorizar casos para revisión manual en flujos de auditoría.

## Benchmarks y rendimiento

Resultados de validación reportados en la model card sobre `val_lex.jsonl` (2.400 documentos / 972.065 tokens):

| Metrica | Etapa 1 (epoca 1) | Etapa 2 (epoca 1) |
|---|---:|---:|
| DOC Gate ρ (vs `soft_ngrams`) | 0,946 | 0,945 |
| Window Degree ρ (Segment / Score) | 0,915 / 0,909 | 0,911 / 0,906 |
| Window MAE (Segment / Score) | 0,069 / 0,067 | 0,072 / 0,071 |
| Tokenwise accuracy | N/A | 83,16% |
| Tokenwise Macro-F1 | N/A | 0,6459 |
| Human Token F1 (P / R) | N/A | 0,903 (0,854 / 0,957) |
| AI-Assisted Token F1 (P / R) | N/A | 0,172 (0,493 / 0,104) |
| AI-Generated Token F1 (P / R) | N/A | 0,863 (0,824 / 0,906) |
| Mixed Window accuracy / F1 | N/A | 89,49% / 0,7023 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo está orientado a clasificación y no a generación.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 3 GB de pesos más activaciones; el ONNX FP32 ocupa 3,01 GB.
- VRAM estimada para INT8 selectivo: alrededor de 757 MB de pesos (ONNX `model_quantized.onnx`).
- VRAM estimada para Q4 híbrido: alrededor de 513 MB de pesos (ONNX `model_q4.onnx`).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP32; las versiones INT8 y Q4 caben en GPUs de consumo como RTX 3060, RTX 4060 o superiores. Para despliegue en servidor, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 (8 GB) y modelos con 4 GB o más para cuantizaciones.
- Opciones de despliegue: PyTorch/Transformers con `trust_remote_code=True`, ONNX Runtime (servidor y Web), ONNX Runtime Web con WebGPU/WASM, Transformers.js para el tokenizador en navegador. No se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenPangram-0.8B | 752 M | no disponible | Detección IA token a token + grado continuo | Apache 2.0 | Hugging Face, ONNX |
| Pangram 4 (referencia propietaria) | no disponible | no disponible | Detección IA multietapa | propietaria | no disponible |
| Detectores genéricos de texto IA (p. ej. clasificadores binarios) | variable | variable | Clasificación binaria documento | variable | variable |

No se dispone de datos de benchmarks comparativos con alternativas concretas en la información proporcionada; la comparativa se limita a la referencia arquitectónica citada por el autor (Pangram 4).

## Limitaciones y advertencias

- El modelo solo soporta inglés; su uso con otros idiomas no está validado.
- El rendimiento en la clase `AI-Assisted` es bajo: F1 de 0,172 con recall de 0,104, lo que implica que la detección de texto asistido por IA es poco fiable y puede pasar desapercibida.
- Riesgo de falsos positivos y negativos en textos humanos con estilo muy formal o en textos generados con edición humana intensa; la calibración continua no elimina este riesgo.
- No se documentan sesgos específicos, pero al entrenarse sobre un dataset no descrito (`val_lex.jsonl`), la generalización a dominios distintos es incierta.
- La ventana de inferencia del ejemplo se trunca a 384 tokens; documentos más largos requieren segmentación y pueden perder coherencia entre ventanas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no documenta auditorías de sesgo ni evaluaciones fuera del conjunto de validación.
- El modelo no es generativo: no debe emplearse para generar texto, sino para clasificarlo y extraer características.
- El repo ocupa 7,1 GB, lo que puede ser un inconveniente para despliegues con almacenamiento limitado; las versiones ONNX cuantizadas reducen el tamaño a 513-757 MB.

## Enlaces

- Hugging Face: https://huggingface.co/sandeshrajx/openpangram-0.8b
- Demo en navegador: `browser_demo.html` dentro del repositorio de Hugging Face
- Carpeta ONNX: `onnx/` dentro del repositorio de Hugging Face
- No se han encontrado papers, blogs, repositorios adicionales ni demos externas en la información disponible.
