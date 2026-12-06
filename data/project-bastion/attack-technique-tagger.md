# Project-Bastion/attack-technique-tagger

## Resumen

attack-technique-tagger es un modelo de clasificación de texto multietiqueta desarrollado por Project-Bastion que identifica técnicas de MITRE ATT&CK en frases extraídas de informes de amenazas. Concretamente, etiqueta cada oración con las técnicas ATT&CK que describe, sobre un vocabulario cerrado de 50 técnicas, produciendo sigmoides independientes por técnica. Resuelve un problema clásico de inteligencia de amenazas (CTI): convertir prosa de informes en etiquetas estructuradas TTP que alimenten reglas de detección, mapeos de cobertura y bases de datos de adversarios.

El modelo parte de cisco-ai/SecureBERT2.0-base, un encoder ModernBERT especializado en ciberseguridad, y se ha afinado para clasificación multietiqueta. Cuenta con 149.643.314 parámetros (~150 M), una ventana de entrada de 256 tokens que combina la oración objetivo con fragmentos de las oraciones contiguas (contexto de ±300 caracteres), y se distribuye tanto en safetensors como en ONNX (fp32 de 599 MB e int8 cuantizado de 151 MB). Su licencia Apache-2.0 y la posibilidad de ejecutarlo en CPU o en el navegador vía transformers.js lo hacen especialmente atractivo para integrarlo en herramientas de SOC sin infraestructura GPU.

Su relevancia actual radica en que supera con margen amplio a alternativas abiertas de etiquetado ATT&CK en el benchmark TRAM2, manteniendo un coste de despliegue mínimo. No es un modelo generativo: es un tagger especializado, pensado como componente de un pipeline mayor de análisis de informes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), clasificación multietiqueta con 50 cabezas sigmoides |
| Parametros totales | 149.643.314 (~150 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de entrada (oración + contexto de oraciones contiguas, truncation longest_first) |
| Tipos de cuantizacion | fp32 (ONNX, 599 MB) e int8 weight-only (ONNX, 151 MB); safetensors en precisión completa |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT (base) adaptado a clasificación de secuencias multietiqueta. La entrada no es solo la oración a etiquetar: el pipeline de referencia concatena la oración objetivo con los últimos 300 caracteres de la oración anterior y los primeros 300 de la siguiente, separados por un delimitador, y trunca a 256 tokens con estrategia longest_first. La salida son logits independientes sobre 50 identificadores de técnica ATT&CK, convertidos a probabilidad mediante sigmoide; el umbral por defecto recomendado es 0,2, ajustable para reducir falsos positivos.

El ajuste fino se realizó sobre datos TRAM2 del Center for Threat-Informed Defense (licencia Apache-2.0), derivados de informes públicos de amenazas etiquetados con técnicas MITRE ATT&CK. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF/DPO (no procede en un clasificador). La innovación práctica es el uso de contexto vecino a nivel de oración y la distribución dual safetensors/ONNX que permite inferencia en CPU y en navegador.

## Capacidades

- Clasificación multietiqueta de técnicas MITRE ATT&CK sobre frases de informes de amenazas (50 técnicas del vocabulario TRAM2).
- Detección de "existe alguna técnica" en la oración (señal binaria útil para filtrado previo).
- Etiquetado sensible al contexto local: incorpora oraciones anterior y siguiente para desambiguar.
- Inferencia en CPU y en navegador mediante ONNX y transformers.js (sin servidor, sin salida de datos del dispositivo).
- Salida probabilística por técnica, con umbral configurable.
- Integración con ecosistema transformers (AutoTokenizer / AutoModelForSequenceClassification) y text-embeddings-inference.
- No soporta tool calling, agentes, visión, audio ni modo thinking: es un clasificador, no un modelo generativo.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Enriquecimiento de informes CTI en un SOC: procesar oraciones de informes entrantes y generar etiquetas ATT&CK que alimenten una base de datos de adversarios o un mapeo de cobertura de detecciones, sin coste de GPU.
- Priorización de detección: usar la señal "has any technique" con umbral alto para filtrar oraciones irrelevantes y revisar manualmente solo las que describen TTPs, reduciendo el trabajo del analista.
- Generación asistida de reglas: a partir de las técnicas etiquetadas, sugerir plantillas de reglas Sigma o consultas de detección que el ingeniero de detección valida y ajusta.
- Etiquetado de corpus históricos: reetiquetar grandes volúmenes de informes públicos para construir datasets de entrenamiento o evaluación de otros modelos, aprovechando la inferencia en CPU.
- Herramienta cliente en navegador: desplegar la demo estática con transformers.js para que analistas peguen texto sensible sin que salga de su equipo, útil en entornos con restricciones de transferencia de datos.
- Mapeo de cobertura ATT&CK: agregar las etiquetas por informe para estimar qué técnicas cubre un conjunto de detecciones y detectar huecos.
- Preprocesado en pipelines de threat intelligence: como primer paso antes de un LLM generativo, para reducir el texto a oraciones con TTPs y ahorrar tokens y coste.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre TRAM2 test: 26 informes, 2.920 oraciones, 683 con al menos una técnica, 50 técnicas.

| Sistema | Micro F1 | Macro F1 | "has any technique" F1 |
|---|---|---|---|
| attack-technique-tagger | 0.593 | 0.537 | 0.730 |
| nanda-rani/TTPXHunter (mismas 50 técnicas) | 0.296 | 0.243 | 0.499 |
| TF-IDF + regresión logística | 0.536 | 0.496 | 0.672 |

Precisión / recall micro del modelo: 0.595 / 0.590.

## Requisitos de hardware

- VRAM estimada: ~0,6 GB en fp32 y ~0,15 GB en int8 para los pesos ONNX; con safetensors en fp32, ~0,6 GB más overhead de activaciones (muy bajo a 256 tokens).
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM sirve; A100/H100 no son necesarias. RTX 4090, RTX 3060 o incluso iGPU son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), onnxruntime, transformers.js (navegador), text-embeddings-inference; no se ha validado vLLM/llama.cpp (no aplica a este tipo de modelo).
- Latencia y throughput: no disponible en la información proporcionada; por el tamaño (~150 M) se espera inferencia por debajo de decenas de milisegundos en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| attack-technique-tagger | ~150 M | 256 tokens | Clasificador multietiqueta ATT&CK (50 técnicas) | Apache-2.0 | HF + ONNX + demo navegador |
| nanda-rani/TTPXHunter | no disponible | no disponible | Tagger ATT&CK abierto | no disponible | HF |
| TF-IDF + regresión logística (baseline) | no aplica | no aplica | Baseline clásico | no aplica | no aplica |

TTPXHunter y el baseline TF-IDF se incluyen porque son las referencias que el autor compara en TRAM2; sus parámetros, contexto y licencia no se detallan en la información disponible.

## Limitaciones y advertencias

- Cobertura restringida a las 50 técnicas del vocabulario TRAM2; no etiqueta técnicas fuera de ese conjunto.
- Solo inglés y a nivel de oración: las etiquetas deben revisarse como sugerencias, no como verdad.
- Entrenado sobre prosa de informes de amenazas; su uso sobre logs, alertas o texto de otro dominio requiere validación con muestras propias.
- Riesgo de alucinación en sentido de falsos positivos: el umbral 0,2 es permisivo; conviene subirlo en producción.
- La cuantización int8 puede añadir o eliminar una etiqueta de baja confianza cerca del umbral; usar fp32 para coincidencia exacta con la referencia Python.
- Licencia Apache-2.0 permite uso comercial, pero ATT&CK es marca de The MITRE Corporation y su uso se rige por los ATT&CK Terms of Use.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- No se han publicado cifras de latencia ni de rendimiento fuera de TRAM2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Bastion/attack-technique-tagger
- Demo en navegador: https://huggingface.co/spaces/Project-Bastion/attack-technique-tagger-demo
- Modelo base: https://huggingface.co/cisco-ai/SecureBERT2.0-base
- MITRE ATT&CK: https://attack.mitre.org/techniques/
- Proyecto TRAM (Center for Threat-Informed Defense): no disponible en la información proporcionada
- TTPXHunter: https://huggingface.co/nanda-rani/TTPXHunter
