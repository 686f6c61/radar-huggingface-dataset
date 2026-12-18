# RISys-Lab/RedSage-Qwen3-8B-Base

## Resumen

RedSage-Qwen3-8B-Base es un modelo de lenguaje de 8.190 millones de parametros especializado en ciberseguridad, desarrollado por RISys-Lab sobre la base de Qwen3-8B. Corresponde a la segunda etapa de un pipeline de preentrenamiento en cuatro fases: tras un preentrenamiento continuado sobre datos web de ciberseguridad (CyberFineWeb), este checkpoint aplica un preentrenamiento dirigido sobre unos 850 millones de tokens de material tecnico curado (RedSage-Seed y RedSage-Dump).

El modelo esta pensado como base para ajuste fino posterior en tareas de seguridad (respuesta a incidentes, analisis de malware, redaccion tecnica) y para investigacion sobre adaptacion de dominio con datos curados frente a datos web a escala. No ha recibido ajuste supervisado ni alineamiento por preferencias, por lo que se comporta como un motor de completado y no como un asistente conversacional; para ese uso existe una variante DPO dentro de la misma familia.

Su relevancia actual radica en que demuestra mejoras medibles sobre Qwen3-8B-Base en benchmarks de ciberseguridad (media de 84,56 frente a 80,81 en evaluacion de 5-shot) manteniendo el tamano de 8B y una licencia Apache 2.0 permisiva, lo que facilita su despliegue y adaptacion en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, modelo causal de lenguaje) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors de Qwen3-8B es compatible con cuantizacion estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B-Base y se entrena en dos fases dentro de la familia RedSage. La primera, ya completada en el checkpoint RedSage-Qwen3-8B-CFW, consiste en preentrenamiento continuado sobre CyberFineWeb. Esta segunda fase aplica preentrenamiento dirigido sobre aproximadamente 850 millones de tokens repartidos en dos colecciones: RedSage-Seed (~150M tokens, 28.637 muestras en Markdown estructurado con conceptos y marcos como MITRE ATT&CK, CAPEC, CWE y OWASP, recursos ofensivos como write-ups y payloads, y manuales de herramientas CLI y Kali Linux) y RedSage-Dump (~700M tokens, 459.000 documentos tecnicos procedentes de portales de educacion informatica, noticias de ciberseguridad, RFC, publicaciones NIST y la National Vulnerability Database).

El entrenamiento se realizo con el framework Axolotl, con tasa de aprendizaje 2,5e-6 constante con calentamiento lineal, optimizador AdamW y una unica epoca. No se aplico SFT ni DPO en este checkpoint; esas etapas corresponden a las variantes RedSage-Qwen3-8B-Ins y RedSage-Qwen3-8B-DPO. La model card no detalla innovaciones arquitectonicas adicionales sobre la arquitectura Qwen3 original.

## Capacidades

- Generacion de texto y completado autoregresivo en dominios de ciberseguridad.
- Conocimiento de marcos y estandares: MITRE ATT&CK, CAPEC, CWE, OWASP, NIST y RFC.
- Conocimiento de vulnerabilidades a partir de datos de la National Vulnerability Database.
- Redaccion tecnica y documentacion de seguridad.
- Completado de codigo y comandos de herramientas CLI y Kali Linux.
- Razonamiento tecnico en cuestiones de seguridad ofensiva y defensiva (write-ups, tecnicas, payloads).
- Capacidades multilingues: solo ingles.
- Tool calling / function calling: no disponible (modelo base sin ajuste de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requiere ajuste posterior.
- Modo de razonamiento o vision/audio: no disponible en la informacion proporcionada.

## Casos de uso

- Ajuste fino para respuesta a incidentes: el modelo sirve como punto de partida para SFT sobre procedimientos internos, aprovechando su conocimiento previo de MITRE ATT&CK y NIST para reducir los datos necesarios en el ajuste.
- Analisis de vulnerabilidades: al haberse entrenado con la National Vulnerability Database, puede completar descripciones tecnicas de CVE y relacionarlas con CWE, util como base para clasificadores o asistentes de triaje.
- Generacion y revision de documentacion de seguridad: completado de politicas, procedimientos y guias tecnicas en ingles, con vocabulario y convenciones del dominio.
- Asistencia en operaciones con Kali Linux: completado de comandos y explicaciones de opciones de herramientas CLI, entrenado especificamente con manuales y hojas de referencia de Kali.
- Investigacion sobre adaptacion de dominio: comparar el efecto de datos curados (RedSage-Seed) frente a datos web a escala (CyberFineWeb) en el rendimiento final, ya que el pipeline publica checkpoints intermedios de cada etapa.
- Base para modelos de analisis de malware o CTI: punto de partida para ajuste supervisado en tareas de extraccion de indicadores o analisis de informes de amenazas, dado el entrenamiento sobre CTI y documentacion tecnica.
- Evaluacion de modelos de seguridad: referencia abierta con licencia Apache 2.0 para reproducir o ampliar los benchmarks RedSage-Bench y los externos de la model card.

## Benchmarks y rendimiento

La model card declara resultados propios (no verificados de forma independiente) frente a Qwen3-8B-Base.

RedSage-Bench (precision 0-shot):

| Categoria | Qwen3-8B-Base | RedSage-8B-Base |
|---|---|---|
| Media macro | 84,24 | 85,05 |
| Conocimiento general | 83,08 | 83,12 |
| Conocimiento de marcos | 81,94 | 84,94 |
| Habilidad ofensiva | 88,23 | 88,72 |
| Herramientas CLI | 85,08 | 85,44 |
| Herramientas Kali | 78,86 | 79,36 |

Benchmarks externos de ciberseguridad (5-shot):

| Benchmark | Qwen3-8B-Base | RedSage-8B-Base |
|---|---|---|
| Media | 80,81 | 84,56 |
| CTI-Bench (MCQ) | 68,80 | 71,04 |
| CTI-Bench (RCM) | 63,50 | 78,40 |
| CyberMetric (500) | 92,00 | 92,60 |
| MMLU (Security) | 83,00 | 87,00 |
| SecBench (En) | 82,84 | 81,76 |
| SecEva (MCQ) | 75,60 | 75,83 |
| SECURE (CWET) | 92,70 | 93,22 |
| SECURE (KCV) | 75,05 | 87,20 |
| SECURE (MEAT) | 93,81 | 94,00 |

El campo `model-index` de la model card esta vacio, por lo que los unicos datos disponibles son los de las tablas anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 16,4 GB en fp16/bf16 (pesos del repo de 16,4 GB); aproximadamente 8-9 GB en cuantizacion de 8 bits y 4,5-5,5 GB en 4 bits, mas el coste de la cache KV segun contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para fp16 con contexto amplio; en consumer, RTX 4090 (24 GB) permite fp16 con margen y RTX 3090/4080 (16-24 GB) funcionan en fp16 ajustado o en 8 bits.
- Cabe en GPU consumer: si, en RTX 4090/3090 en fp16 o 8 bits y en GPUs de 8-12 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp u Ollama tras conversion a GGUF, y frameworks de ajuste como Axolotl.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedSage-Qwen3-8B-Base | 8,19B | no disponible | Media 84,56 en benchmarks externos 5-shot (datos del autor) | Apache 2.0 | Hugging Face |
| Qwen3-8B-Base | ~8B | no disponible | Media 80,81 en los mismos benchmarks | Apache 2.0 | Hugging Face |
| RedSage-Qwen3-8B-DPO | 8,19B (misma familia) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| RedSage-Qwen3-8B-CFW | 8,19B (misma familia) | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa cuantitativa solo es posible frente a Qwen3-8B-Base, con la mejora de 3,75 puntos en la media externa y de 0,81 puntos en RedSage-Bench. No hay datos de benchmarks de los otros checkpoints de la familia.

## Limitaciones y advertencias

- Es un modelo base sin SFT ni DPO: no sigue instrucciones de forma fiable y no debe usarse como asistente conversacional sin ajuste previo.
- Sesgos conocidos: no disponible en la informacion proporcionada; al entrenarse sobre datos web de ciberseguridad y fuentes como NVD, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: como todo modelo base de 8B, puede generar comandos, tecnicas o referencias de vulnerabilidades inexistentes; en un dominio ofensivo esto tiene impacto practico alto.
- Limitacion de idioma: solo ingles; el rendimiento en castellano no esta evaluado y previsiblemente sera inferior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay clausulas de uso aceptable especificas en la model card.
- Caveats para produccion: los benchmarks son declarados por el autor y no se han verificado de forma independiente; el campo `model-index` esta vacio; en SecBench (En) el modelo empeora ligeramente respecto a Qwen3-8B-Base (81,76 frente a 82,84).
- Uso dual: el modelo incluye conocimiento de seguridad ofensiva (payloads, tecnicas de hacking); su despliegue en produccion deberia acompanarse de controles de uso y revision de salidas.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Base
- Modelo base (etapa 1): https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-CFW
- Variante SFT: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Ins
- Variante DPO: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-DPO
- Paper (OpenReview): https://openreview.net/forum?id=W4FAenIrQ2
- Paper (arXiv): https://arxiv.org/abs/2601.22159
- Repositorio GitHub: https://github.com/RISys-Lab/RedSage
- Framework de entrenamiento (Axolotl): https://github.com/axolotl-ai-cloud/axolotl
