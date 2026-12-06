# paloik/Ternary-Bonsai-2.5-27B-OpenVINO

## Resumen

Ternary-Bonsai-2.5-27B-OpenVINO es una conversión y empaquetado para OpenVINO del modelo Ternary-Bonsai-2.5-27B, publicado por el usuario paloik. El modelo base, desarrollado por prism-ml, es un transformer de 27.000 millones de parámetros cuantizado en formato ternario PQ2_0 (pesos de aproximadamente 2 bits con escalas), lo que reduce el peso del fichero GGUF a unos 7,25 GB. Esta variante concreta no es un reentrenamiento ni un fine-tuning: es una distribución que permite cargar el GGUF ternario de forma nativa en OpenVINO GenAI 2026.5 o superior, sin necesidad de convertir a formato IR (.xml/.bin).

La relevancia de esta ficha está en el enfoque de despliegue: aprovecha los kernels GPU nativos para PQ2_0 en las iGPU Intel Arc, de modo que un modelo de 27B puede ejecutarse en hardware integrado con memoria compartida. El autor reporta unos 10,3 tok/s de generación en un Intel Core Ultra 7 268V (Lunar Lake) con iGPU Arc 140V y 32 GB de RAM compartida. La licencia declarada es Apache 2.0 y el modelo base está etiquetado como perteneciente a la familia Qwen 3.5.

El proyecto es de nicho (500 descargas, 1 like en el momento de la consulta) y la documentación disponible es escasa: no hay información sobre el dataset de entrenamiento, los benchmarks de calidad ni las capacidades detalladas del modelo base. Esta ficha refleja únicamente lo que la model card y los metadatos permiten verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tag `qwen3_5`); detalles no disponibles |
| Parametros totales | 27.000 millones (27B, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria PQ2_0 (aprox. 2 bits con escalas); GGUF de ~7,25 GB |
| Idiomas soportados | Ingles (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (PQ2_0) cargado nativamente por OpenVINO GenAI; sin IR .xml/.bin |
| Tamano del repositorio | 52,0 GB |
| Libreria | openvino |
| Modelo base | prism-ml/Ternary-Bonsai-2.5-27B-GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `qwen3_5` y del nombre del modelo base, que apunta a un transformer de 27B. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifica si el modelo base emplea innovaciones como atencion lineal, decodificacion especulativa o mezcla de expertos.

La innovacion tecnica destacable de esta distribucion es el pipeline de despliegue: OpenVINO GenAI 2026.5 o superior puede cargar GGUF de texto de forma nativa mediante `GGUF_READER="FRONTEND"`, lo que permite ejecutar directamente los kernels GPU PQ2_0 en iGPU Intel Arc. El autor descarta deliberadamente la conversion a IR porque cualquier conversion fuera del formato ternario PQ2_0 habria degradado la calidad. El repositorio incluye un script (`run_bonsai_openvino.py`) con cache de blobs (`./ov_cache`) que reduce el arranque en frio de unos 2 minutos a unos 20 segundos.

## Capacidades

- Generacion de texto en ingles, segun la model card y la etiqueta de idioma.
- Razonamiento y respuesta a prompts de tipo chat (el script de ejemplo es interactivo).
- Ejecucion en GPU integrada Intel Arc mediante OpenVINO GenAI, con fallback a CPU (`--device CPU`).
- Carga nativa de GGUF ternario sin conversion a IR.
- Soporte de cache de blobs para acelerar el arranque en frio.
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles con iGPU Intel Arc: el modelo se ejecuta en hardware integrado con 32 GB de RAM compartida a unos 10 tok/s, lo que permite asistentes de texto sin GPU dedicada. Es adecuado por su bajo peso (7,25 GB) y su soporte nativo en OpenVINO.
- Prototipado de modelos de 27B en equipos de desarrollo: sirve para validar prompts y flujos de chat antes de desplegar en hardware mayor, gracias al arranque en frio de ~20 s con cache de blobs.
- Despliegue en el borde con requisitos de memoria ajustados: la cuantizacion ternaria reduce el modelo a una fraccion del tamano de un 27B en FP16, lo que encaja en dispositivos con memoria limitada.
- Evaluacion de cuantizacion ternaria: util para investigadores que quieran medir la perdida de calidad de PQ2_0 frente al modelo base, ya que el autor insiste en no convertir el formato.
- Generacion de texto por lotes en CPU: el fallback `--device CPU` permite ejecutar el modelo en servidores sin GPU para tareas de generacion no interactivas.
- Integracion en aplicaciones de escritorio con OpenVINO GenAI: el pipeline LLMPipeline permite incorporar el modelo en herramientas locales en ingles sin depender de servicios en la nube.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de velocidad, no de calidad:

| Metrica | Valor |
|---|---|
| Velocidad media de generacion | ~10,3 tok/s |
| Rango (3 prompts, 160 max_new_tokens) | 9,7 - 11,0 tok/s |
| Arranque en frio con cache de blobs | ~20 s |
| Arranque en frio sin cache | ~2 min |
| Validacion | 3/3 prompts con respuestas coherentes, sin degeneracion |
| Hardware de medida | Intel Core Ultra 7 268V (Lunar Lake), iGPU Arc 140V, 32 GB RAM compartida |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el GGUF ternario ocupa ~7,25 GB, por lo que la inferencia cabe en sistemas con 16 GB de RAM o VRAM; el autor lo probo con 32 GB compartidos.
- GPU recomendadas: iGPU Intel Arc (probado en Arc 140V de Lunar Lake); no hay datos de rendimiento en A100, H100 o RTX 4090.
- GPU de consumo: si cabe en iGPU Intel Arc; no se documenta compatibilidad con GPUs NVIDIA o AMD.
- Opciones de despliegue: OpenVINO GenAI 2026.5 o superior (probado con 2027.0.0) mediante LLMPipeline; fallback a CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: ~10,3 tok/s de media en el hardware indicado; arranque en frio de ~20 s con cache de blobs en SSD.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de calidad del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural:

| Modelo | Parametros | Formato | Contexto | Licencia | Despliegue documentado |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B (OpenVINO) | 27B | GGUF ternario PQ2_0 | no disponible | Apache 2.0 | OpenVINO GenAI en iGPU Intel Arc |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 27B | GGUF ternario PQ2_0 | no disponible | no disponible | llama.cpp/GGUF (presumible, no confirmado) |
| Alternativas de 27B en FP16/INT4 | 27B | safetensors/GGUF | no disponible | variable | vLLM, llama.cpp, TGI |

## Limitaciones y advertencias

- Informacion muy escasa: no hay datos de entrenamiento, contexto, benchmarks de calidad ni evaluacion de sesgos; no es recomendable para produccion sin una evaluacion propia.
- Modelo solo en ingles segun la model card; el rendimiento en castellano no esta documentado.
- La cuantizacion ternaria PQ2_0 es con perdida; el autor advierte que convertir el formato degrada la calidad, pero no se publican mediciones de esa perdida.
- Dependencia estricta de OpenVINO GenAI 2026.5 o superior; versiones anteriores no cargan el GGUF de forma nativa.
- El rendimiento reportado (~10,3 tok/s) corresponde a un unico hardware (Lunar Lake, Arc 140V) y a 3 prompts; no es representativo de otros equipos.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible.
- La licencia Apache 2.0 se declara en los metadatos, pero el autor remite a la licencia del modelo base; conviene verificar los terminos de prism-ml antes de uso comercial.
- El repositorio es de un tercero (paloik), no del autor del modelo base; la trazabilidad del empaquetado no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paloik/Ternary-Bonsai-2.5-27B-OpenVINO
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- OpenVINO: https://github.com/openvinotoolkit/openvino
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
