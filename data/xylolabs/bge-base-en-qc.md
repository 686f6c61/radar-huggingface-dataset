# Xylolabs/bge-base-en-QC

## Resumen

Xylolabs/bge-base-en-QC es una version cuantizada y compilada del encoder de embeddings BAAI/bge-base-en, empaquetada como binarios de contexto QNN para ejecutarse en la NPU Hexagon de Qualcomm. El modelo original es un BERT denso de 12 capas y 768 dimensiones que genera embeddings de frase en ingles mediante el token CLS, con una longitud de secuencia fijada en 256 tokens. La compilacion se ha realizado en precision W8A16 (pesos de 8 bits, activaciones de 16 bits) para el backend onnxruntime-qnn.

El problema que resuelve es la ejecucion eficiente de recuperacion semantica y busqueda vectorial en dispositivos con aceleradores Hexagon (por ejemplo, la plataforma QCS6490 DragonWing), donde un encoder BERT en punto flotante resulta demasiado costoso en latencia y memoria. El binario resultante ocupa 126,6 MB y alcanza 69,58 ms por inferencia de 256 tokens (14,37 embeddings por segundo) en modo burst sobre HTP v68, con una paridad coseno de 0,9936 frente al modelo original.

Es relevante para desarrolladores que despliegan pipelines RAG, deduplicacion o clasificacion semantica en el borde (edge) con hardware Qualcomm, ya que permite mantener la calidad del encoder BGE base reduciendo el coste computacional en la NPU en lugar de la CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT denso de 12 capas, encoder de embeddings (base_model: BAAI/bge-base-en) |
| Parametros totales | no disponible (el modelo base BGE-base tiene aproximadamente 109 M, dato no explicitado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len fijada en la compilacion) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN para onnxruntime-qnn (tamano de repo 0,2 GB; binario del encoder 126,6 MB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion y compilacion del encoder BAAI/bge-base-en (commit b737bf5dcc6e), un transformer BERT de 12 capas con representacion de 768 dimensiones que produce un embedding denso por secuencia a partir del token CLS. No se ha reentrenado: la relacion con el modelo base es de cuantizacion. La compilacion se dirige al backend QNN de Qualcomm para la NPU Hexagon (HTP v68) mediante onnxruntime-qnn, con precision W8A16.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base BAAI/bge-base-en y no se detallan en la informacion proporcionada. La innovacion tecnica destacable es el empaquetado como binarios de contexto QNN listos para ejecucion en Hexagon, con una paridad coseno de 0,9936 respecto al encoder original.

## Capacidades

- Generacion de embeddings densos de frase en ingles (feature-extraction) con vector de 768 dimensiones.
- Recuperacion semantica y busqueda vectorial sobre textos de hasta 256 tokens.
- Similitud semantica, deduplicacion y clasificacion basada en embeddings.
- Ejecucion acelerada en NPU Hexagon via onnxruntime-qnn (modo burst en HTP v68).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling: es un encoder, no un modelo generativo.
- No dispone de modo thinking ni de capacidades de agentes multi-paso.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Busqueda semantica en el borde: indexar y consultar documentos en dispositivos con NPU Hexagon, generando embeddings de 768 dimensiones con 69,58 ms por inferencia de 256 tokens.
- RAG en dispositivos moviles o embebidos: calcular embeddings de consultas y fragmentos localmente para recuperar contexto antes de invocar un LLM remoto, reduciendo el trafico de red.
- Deduplicacion de registros: comparar embeddings de campos de texto (hasta 256 tokens) para detectar duplicados por similitud coseno en pipelines de datos en el dispositivo.
- Clasificacion y enrutado de texto: usar los embeddings como entrada de clasificadores ligeros para enrutar tickets, correos o consultas por tema.
- Filtrado de contenido y moderacion: calcular similitud frente a prototipos de categorias para marcar contenido en el dispositivo sin enviar texto a la nube.
- Recomendacion basada en contenido: generar embeddings de items y usuarios para recuperar candidatos por similitud en catalogos de hasta 256 tokens por descripcion.
- Cache semantica de respuestas: almacenar embeddings de preguntas frecuentes y reutilizar respuestas cuando la similitud supera un umbral, con latencia de decenas de milisegundos.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256) | QCS6490 DragonWing | W8A16 | 126,6 MB | 69,58 ms (14,37 emb/s) | cos 0,9936 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, MTEB u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el binario del encoder ocupa 126,6 MB en W8A16; el repo completo ocupa 0,2 GB.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Qualcomm Hexagon (HTP v68). No se proporcionan requisitos para GPU NVIDIA o AMD.
- Cabe en hardware consumer: si, en plataformas con NPU Hexagon como QCS6490 DragonWing; no se indica compatibilidad con GPUs de consumo.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn (backend QNN), con el script `run_bge_m3_qc.py` incluido en el repo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 69,58 ms por inferencia de 256 tokens y 14,37 embeddings por segundo en QCS6490 DragonWing, modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/bge-base-en-QC | no disponible (base BGE-base ~109 M) | 256 tokens | 69,58 ms / 14,37 emb/s en QCS6490; cos 0,9936 | MIT | Hugging Face (onnxruntime-qnn) |
| BAAI/bge-base-en | ~109 M (no explicitado en la ficha) | 512 tokens en el modelo base (no confirmado en la informacion) | no disponible en la informacion | MIT | Hugging Face |
| Otros encoders BERT base en ONNX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a otros encoders en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas.
- Longitud de contexto fijada en 256 tokens; textos mas largos deben truncarse o dividirse.
- Es un encoder de embeddings, no un modelo generativo: no produce texto ni responde preguntas.
- La cuantizacion W8A16 introduce una pequena perdida de fidelidad (paridad coseno 0,9936 frente al original).
- Dependencia de hardware Qualcomm Hexagon (HTP v68) y del runtime onnxruntime-qnn; no es portable a otras plataformas sin recompilacion.
- Licencia MIT heredada de BAAI/bge-base-en; se recomienda revisar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- No se han publicado evaluaciones de sesgos ni de robustez en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/bge-base-en-QC
- Modelo base: https://huggingface.co/BAAI/bge-base-en/tree/b737bf5dcc6e
- Repositorio de assets y codigo relacionado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card, sin URL directa en la informacion disponible)
- Aviso de licencia: NOTICE (referenciado en la model card, sin URL directa en la informacion disponible)
