# Xylolabs/cellgemma-e4b-QC

## Resumen

CellGemma-e4b-QC es una versión cuantizada y empaquetada para NPU de Qualcomm Hexagon del modelo google/cellgemma-e4b, desarrollada por Xylolabs. Se distribuye como binarios de contexto QNN (Qualcomm Neural Network) para ejecución con onnxruntime-qnn sobre el acelerador Hexagon HTP v68 del SoC QCS6490 DragonWing. El modelo base es un decodificador de 42 capas derivado de Gemma 4 E4B, fine-tuneado por Google DeepMind para predecir respuestas celulares a perturbaciones (fármacos, CRISPR, citoquinas) a partir de expresión génica basal.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo biológico especializado de aproximadamente 4B parámetros efectivos en hardware de borde (edge) Qualcomm, con cuantización W4A16 para pesos y W8A16 para la cabeza LM, caché KV en UINT8 y contexto de 1024 tokens. El repositorio ocupa 10,1 GB y se reparte en 6 shards distribuidos en 3 dominios de protección, lo que refleja la complejidad de empaquetar modelos grandes en el ecosistema QNN.

Es un modelo no conversacional, orientado exclusivamente a inferencia de predicción génica en inglés, con licencia Apache 2.0 heredada del modelo base. Su interés principal es para investigadores que necesiten desplegar CellGemma en dispositivos con NPU Hexagon sin depender de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B), 42 capas |
| Parametros totales | no disponible (el modelo base se denomina E4B por parámetros efectivos) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024) |
| Tipos de cuantizacion | W4A16 en pesos, W8A16 en split LM head, INT8 en embeddings memory-mapped por capa, UINT8 en caché KV |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN para onnxruntime-qnn (6 shards, 3 dominios de protección) |

## Arquitectura y entrenamiento

El modelo base google/cellgemma-e4b es un decoder-only de arquitectura Gemma 4 E4B con 42 capas, cuyo tokenizador extiende el vocabulario original con aproximadamente 20.000 símbolos de genes codificantes de proteínas humanas, de modo que cada gen se codifica como un único token en lugar de fragmentarse en subtokens. CellGemma se preentrenó con datos de scRNA-seq de una sola célula no perturbada procedentes de scBaseCount, HCA y CellxGene en tareas como anotación de tipos celulares, y después se fine-tuneó en 10 conjuntos públicos de perturbación que cubren fármacos de molécula pequeña, CRISPR simple y combinatorio, citoquinas y estudios clínicos.

El sistema funciona en dos etapas: la etapa 1 (CellGemma) predice una lista ordenada de genes diferencialmente expresados residuales respecto a una línea base de mean-shift, usando los prefijos `+GENE` para sobreexpresados y `-GENE` para infraexpresados; la etapa 2 (ExpressionDecoder) son MLP ligeros específicos por dataset que convierten esa salida y la expresión basal en vectores continuos de expresión post-perturbación y log-fold change. La versión QC de Xylolabs no modifica el entrenamiento: es una cuantización y empaquetado para Hexagon NPU con pesos W4A16, cabeza LM W8A16, embeddings INT8 mapeados en memoria del host y caché KV UINT8.

## Capacidades

- Predicción de respuestas celulares a perturbaciones: fármacos de molécula pequeña, CRISPR simple y combinatorio, citoquinas y estudios clínicos.
- Generación de listas ordenadas de genes diferencialmente expresados con prefijos `+` y `-`.
- Codificación nativa de genes humanos como tokens únicos (vocabulario extendido con ~20K símbolos génicos).
- Inferencia en dos etapas: CellGemma + ExpressionDecoder específico por dataset.
- Ejecución sobre NPU Qualcomm Hexagon HTP v68 mediante onnxruntime-qnn.
- No soporta conversación multi-turno ni tool calling: es un modelo no conversacional.
- Capacidades multilingües: solo inglés.
- No dispone de visión, audio ni modo thinking.

## Casos de uso

- Descubrimiento de fármacos en dispositivos de laboratorio: el modelo predice genes diferencialmente expresados ante un tratamiento concreto (nombre, SMILES y concentración) a partir del perfil basal de la célula, lo que permite cribados preliminares en hardware de borde sin GPU.
- Análisis de perturbaciones CRISPR en pipelines de genómica: dado un gen knockout y la expresión basal de la célula, genera la lista de genes residuales que se desregulan, útil para priorizar experimentos antes de validación húmeda.
- Clasificación de respuestas a citoquinas en estudios clínicos: usando los decodificadores `parse`, `dong` y `tisch`, se obtienen vectores continuos de expresión post-tratamiento para integrar en análisis transcriptómicos.
- Despliegue en instrumentación de laboratorio con NPU Qualcomm: al ejecutarse sobre QCS6490 DragonWing con 719 MB de RSS y 54,7 °C, encaja en equipos compactos con presupuesto térmico y de memoria ajustado.
- Predicción de log-fold change en entornos sin conectividad: la cuantización W4A16 y el contexto de 1024 tokens permiten inferencia local en dispositivos embebidos con 3,08 GB de binarios de decodificación.
- Integración en pipelines de análisis single-cell: el modelo actúa como etapa 1 generando genes candidatos y los MLP de la etapa 2 producen la expresión continua, encajando en flujos de scRNA-seq existentes.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`, `AR=64` prefill / `AR=1` decode, 3-PD Multi-PD):

| Hardware | Precision | Decode Binaries | Prefill (pp128) | Decode (tg32) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + W8 head | 3.076,2 MB | 65,94 tok/s | 3,14 tok/s | 719 MB / 54,7 °C |

No se han publicado resultados de benchmarks del modelo base google/cellgemma-e4b en la información disponible.

## Requisitos de hardware

- VRAM/RAM: 719 MB de RSS en inferencia según la medición del autor; el repositorio ocupa 10,1 GB en disco y los binarios de decodificación 3.076,2 MB.
- GPU/NPU recomendada: NPU Qualcomm Hexagon HTP v68 integrada en el SoC QCS6490 DragonWing; no hay soporte documentado para GPU NVIDIA.
- No cabe en GPU consumer estándar porque el formato distribuido es QNN/onnxruntime-qnn, no safetensors ni GGUF.
- Opciones de despliegue: onnxruntime + onnxruntime-qnn, con el script `run_gemma4_qcs6490.py` incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 65,94 tok/s con `pp128` y decode de 3,14 tok/s con `tg32` en QCS6490; temperatura estable de 54,7 °C.
- Requiere 6 shards repartidos en 3 dominios de protección, lo que condiciona la memoria y la configuración del runtime QNN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/cellgemma-e4b-QC | no disponible (base E4B) | 1024 | QNN (onnxruntime-qnn) | Apache 2.0 | Hugging Face |
| google/cellgemma-e4b | no disponible (E4B) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B | no disponible (E4B) | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo no conversacional: no debe usarse como asistente general ni para chat multi-turno.
- Solo inglés: el vocabulario y el entrenamiento están orientados a inglés y símbolos génicos humanos.
- Contexto limitado a 1024 tokens, lo que restringe el tamaño del prompt (preamble, condiciones, top 1.000 genes de `Source:` y predicción mean-shift).
- Riesgo de alucinación en listas de genes: el modelo puede generar símbolos génicos plausibles pero no respaldados por los datos; se recomienda validación con los ExpressionDecoder y con datos experimentales.
- Sesgos derivados de los 10 datasets de perturbación utilizados en el fine-tuning; la generalización a tipos celulares o perturbaciones fuera de esa distribución no está garantizada.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Dependencia fuerte del hardware: los binarios QNN están compilados para Hexagon HTP v68 (QCS6490); no son portables a otras NPU ni a GPU sin recompilación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/cellgemma-e4b-QC
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/cellgemma-e4b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B
- GitHub Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/
- Documentación: https://gemma.ai/models/cellgemma/model-card/
- Licencia Apache 2.0: https://gemma.ai/resources/apache-2/
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
