# prasadbhalerao/Qwen3.5-4B-abliterated-GGUF

## Resumen

Qwen3.5-4B-abliterated-GGUF es una version cuantizada en formato GGUF del modelo wangzhang/Qwen3.5-4B-abliterated, un derivado del Qwen3.5-4B de Alibaba. La cuantizacion la ha realizado el usuario prasadbhalerao, aunque los archivos enlazados corresponden al trabajo de mradermacher, especialista habitual en conversiones a GGUF. El modelo base pertenece a la familia Qwen3.5, con aproximadamente 4.205 millones de parametros (4,2B) y licencia Apache 2.0.

La caracteristica principal de esta variante es el proceso de "abliteration", una tecnica de modificacion de pesos que elimina o atenua el comportamiento de rechazo aprendido durante el alineamiento, dando lugar a un modelo "uncensored" o "decensored". Esto lo hace relevante para investigadores que estudian el alineamiento, la seguridad de los modelos o que necesitan un modelo sin restricciones de rechazo para tareas creativas o de analisis de contenido sensible.

Al estar en formato GGUF, el modelo esta pensado para inferencia local eficiente con llama.cpp y herramientas derivadas como Ollama o LM Studio. El repositorio incluye un conjunto amplio de cuantizaciones, desde Q2_K (1,9 GB) hasta f16 (8,5 GB), lo que permite desplegarlo en hardware muy modesto. La informacion publica disponible es limitada: no hay pipeline declarado ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5); detalles especificos no disponibles |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 38,7 GB con multiples cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3.5 con 4,2B de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones ocultas, mecanismos de atencion ni longitud de contexto nativa. Tampoco se documentan los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset) ni las etapas de alineamiento (RLHF, DPO) aplicadas por Alibaba.

La innovacion tecnica diferencial de esta variante es el proceso de abliteration aplicado por wangzhang sobre el modelo base: se identifican y suprimen direcciones en el espacio de activaciones asociadas al comportamiento de rechazo, de modo que el modelo deja de negarse a responder ante ciertas peticiones. Esta cuantizada posteriormente a GGUF mediante el pipeline de mradermacher, que incluye conversiones estaticas (Q2_K a Q8_0 y f16) y, segun la model card, versiones con imatrix en un repositorio separado. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con el estilo de la familia Qwen3.5.
- Comportamiento "uncensored": menor probabilidad de rechazo ante peticiones que un modelo alineado rechazaria.
- Razonamiento y respuesta a instrucciones heredados del modelo base (sin datos especificos publicados).
- Posible soporte de codigo y matematicas, inherente a la familia Qwen, aunque no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma declarada.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como varia el comportamiento de rechazo tras la abliteration, comparando respuestas con el Qwen3.5-4B original en conjuntos de prompts sensibles.
- Generacion creativa sin restricciones: escritura de ficcion con tematicas adultas o violentas donde un modelo alineado rechazaria la peticion, ejecutandose localmente en un portatil con la cuantizacion Q4_K_M (2,8 GB).
- Analisis de contenido sensible: clasificacion y resumen de textos que tratan temas delicados (seguridad, crimen, contenido para adultos) en pipelines internos donde el rechazo del modelo interrumpiria el flujo.
- Despliegue en hardware de gama baja: la cuantizacion Q2_K (1,9 GB) permite ejecutar el modelo en dispositivos con 4 GB de RAM o GPU integradas mediante llama.cpp, util para prototipos y demos offline.
- Experimentacion con red teaming: generacion de respuestas adversarias para evaluar filtros y clasificadores de seguridad en sistemas de moderacion.
- Asistente conversacional local en ingles: uso como chatbot privado sin conexion, aprovechando el formato GGUF con Ollama o LM Studio en equipos de consumo.
- Fine-tuning ligero sobre comportamiento: servir como punto de partida para investigar tecnicas de re-alineamiento o control de estilo sobre un modelo ya desbloqueado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: Q2_K ~1,9 GB; Q4_K_M ~2,8 GB; Q5_K_M ~3,2 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB (mas overhead de contexto, tipicamente 1-2 GB adicionales).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070) para cuantizaciones Q4-Q8; A100/H100 no son necesarias por el tamano reducido.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas con 6 GB o mas; las cuantizaciones Q2_K y Q3_K pueden ejecutarse incluso en GPU integradas o CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; tambien es posible cargar el modelo base en safetensors con transformers y vLLM, aunque el repo GGUF esta orientado a llama.cpp.
- Latencia y throughput: no disponibles; en un equipo consumer con Q4_K_M cabe esperar decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-abliterated-GGUF (este) | 4,2B | no disponible | Apache 2.0 | GGUF | Variante uncensored, cuantizaciones multiples |
| Qwen3.5-4B (original) | 4,2B | no disponible | Apache 2.0 | safetensors | Modelo alineado de referencia, con rechazo activo |
| wangzhang/Qwen3.5-4B-abliterated | 4,2B | no disponible | Apache 2.0 | safetensors | Modelo base de esta cuantizacion, mismo comportamiento uncensored |
| Modelos abliterated de la familia Llama 3.x 8B | ~8B | no disponible | Llama license | GGUF, safetensors | Alternativa mas grande y con mas comunidad, requiere mas VRAM |

La comparacion cuantitativa de rendimiento no esta disponible al no haberse publicado benchmarks. La principal diferencia frente al Qwen3.5-4B original es el comportamiento de rechazo, no la capacidad bruta.

## Limitaciones y advertencias

- La abliteration elimina barreras de seguridad: el modelo puede generar contenido danino, ofensivo o ilegal sin rechazo, lo que lo hace inadecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinacion y de respuestas factualmente incorrectas, agravado por el tamano reducido (4,2B) y por la perdida de calidad en cuantizaciones bajas (Q2_K, Q3_K_S).
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no documentada; no se debe asumir una ventana larga sin verificacion empirica.
- La licencia Apache 2.0 permite uso comercial, pero el autor original del modelo base y el proceso de abliteration pueden conllevar implicaciones legales y eticas que el usuario debe evaluar.
- El repositorio tiene 0 descargas y 0 likes, y la fecha de creacion es reciente; no hay evidencia de validacion por parte de la comunidad.
- No hay pipeline declarado ni resultados de evaluacion, por lo que la calidad real del modelo no esta verificada de forma independiente.
- El autor de la cuantizacion (prasadbhalerao) no coincide con el autor de los archivos enlazados (mradermacher); conviene verificar la integridad de los ficheros antes de usarlos en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prasadbhalerao/Qwen3.5-4B-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/wangzhang/Qwen3.5-4B-abliterated
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen3.5-4B-abliterated-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Qwen3.5-4B-abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
