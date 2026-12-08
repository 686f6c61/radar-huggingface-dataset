# richardyoung/Qwen2.5-7B-Instruct-ARA-heretic-MLX-4bit

## Resumen

Qwen2.5-7B-Instruct-ARA-heretic-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo richardyoung/Qwen2.5-7B-Instruct-ARA-heretic, que a su vez deriva del Qwen2.5-7B-Instruct de Alibaba. La intervencion "heretic" consiste en una tecnica de ablacion de direcciones (abliteration) orientada a eliminar el comportamiento de rechazo aprendido por alineamiento, de modo que el modelo responde a peticiones que el original rechazaria. El resultado es un modelo de 7.615.616.512 parametros (7,6 mil millones) orientado a generacion de texto conversacional y etiquetado como "uncensored".

La relevancia practica de esta ficha es acotada y muy especifica: se trata de un artefacto de investigacion sobre tecnicas de ablacion y de un modelo pensado para ejecutarse localmente en hardware Apple Silicon mediante el framework MLX. Con 13 descargas y 0 likes, no es un modelo de referencia ni cuenta con validacion comunitaria amplia. Su interes esta en el estudio de como las intervenciones post-entrenamiento alteran el comportamiento del modelo, no en su uso como base para produccion.

La informacion disponible es limitada: la model card no documenta idiomas soportados, composicion del dataset de ablacion, hiperparametros de cuantizacion ni resultados de evaluacion. Esta ficha refleja exclusivamente los datos verificables del repositorio y del modelo base Qwen2.5-7B-Instruct, marcando explicitamente como "no disponible" todo aquello que no se ha podido confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), con cuantizacion MLX de 4 bits |
| Parametros totales | 7.615.616.512 (7,6 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens nativos, extensibles a 131.072 mediante configuracion |
| Tipos de cuantizacion | 4 bits en formato MLX (el repo contiene unicamente esta variante) |
| Idiomas soportados | no disponible (la model card no los declara; el modelo base Qwen2.5 es multilingue, con especial enfasis en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos cuantizados para MLX) |
| Tamano del repositorio | 4,3 GB |
| Libreria de inferencia | MLX |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Fecha de creacion | 5 de noviembre de 2026 |
| Ultima actualizacion | 25 de noviembre de 2026 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), activacion SwiGLU, normalizacion RMSNorm y embeddings rotatorios (RoPE). Sobre ese modelo, el autor aplica la tecnica "heretic" (abliteration), que consiste en identificar en el espacio de activaciones la direccion asociada al comportamiento de rechazo y proyectar las matrices de pesos ortogonalmente a esa direccion. Este procedimiento elimina el rechazo sin reentrenamiento supervisado adicional, aunque degrada parcialmente la calibracion de seguridad del modelo original.

No se dispone de informacion sobre el dataset utilizado para calcular la direccion de ablacion, el numero de muestras, ni si se aplico algun ajuste fino posterior. La cuantizacion a 4 bits se realiza con las herramientas de MLX (pesos en safetensors con escalas por grupo), lo que reduce el peso del modelo a 4,3 GB a costa de una perdida de precision que no esta cuantificada en la model card. El modelo base Qwen2.5-7B-Instruct fue entrenado con aproximadamente 18 billones de tokens y ajustado con RLHF y DPO; esas etapas de alineamiento son precisamente las que la ablacion pretende revertir.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, matematicas y generacion de codigo a nivel de un modelo de 7B, con las limitaciones propias de ese tamano.
- Soporte de tool calling y function calling segun el formato de Qwen2.5 (plantilla ChatML), aunque no hay validacion especifica en esta variante ablacionada.
- Capacidad multilingue heredada del modelo base (principalmente ingles y chino, con cobertura parcial de otros idiomas); la model card no declara idiomas.
- Respuesta a peticiones que el modelo original rechazaria, por efecto de la ablacion de la direccion de rechazo.
- Ejecucion local en Apple Silicon mediante MLX, con pesos de 4 bits optimizados para memoria unificada.
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion sobre ablacion y alineamiento: permite estudiar empiricamente como la proyeccion ortogonal de una direccion de activacion altera la distribucion de respuestas y la calibracion del modelo, comparando directamente con el Qwen2.5-7B-Instruct original.
- Evaluacion de robustez de filtros de seguridad: util como modelo de contraste para medir la eficacia de clasificadores de contenido y guardrails desplegados en pipelines de moderacion.
- Desarrollo local en Mac: con 4,3 GB de pesos en 4 bits, se ejecuta en un Mac con 16 GB de memoria unificada mediante MLX, lo que facilita prototipado sin GPU dedicada.
- Generacion de texto creativo sin restricciones editoriales: el modelo evita los rechazos del original en tareas de ficcion, guion o narrativa con contenido sensible, dentro de los limites legales aplicables.
- Pruebas de red teaming controladas: sirve como sujeto de prueba para analizar vectores de generacion de contenido danino en entornos de seguridad ofensiva autorizados.
- Experimentos de cuantizacion: permite comparar la calidad de la variante 4-bit MLX frente a los pesos completos del modelo base en tareas de razonamiento y codigo, midiendo la degradacion introducida por la cuantizacion.
- Docencia y divulgacion: ilustra de forma tangible el funcionamiento de las tecnicas de abliteration y sus efectos sobre el comportamiento de un LLM alineado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de tasas de rechazo antes y despues de la ablacion, ni mediciones de perplejidad tras la cuantizacion a 4 bits. Cualquier cifra de rendimiento atribuida a este modelo concreto seria especulativa.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 4,3 GB para los pesos en 4 bits, mas overhead de contexto y cache KV; en la practica, entre 5 y 8 GB con contextos moderados.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4) con memoria unificada de 16 GB o superior; el formato MLX no es compatible con GPU NVIDIA ni AMD.
- GPU dedicadas: no aplicables, ya que los pesos estan en formato MLX. Para CUDA seria necesario reconvertir desde el modelo base o usar la variante GGUF del modelo original.
- Cabe en GPU de consumo: si, en cualquier Mac con 16 GB de memoria unificada; no es ejecutable en GPU de consumo NVIDIA sin conversion previa.
- Opciones de despliegue: MLX (mlx-lm), con servidor compatible mediante mlx-lm.server; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin reconversion de pesos.
- Latencia y throughput: no disponibles; no se han publicado mediciones para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso | Notas |
|---|---|---|---|---|---|---|
| richardyoung/Qwen2.5-7B-Instruct-ARA-heretic-MLX-4bit | 7,6 B | no disponible | 4 bits MLX | Apache 2.0 | Gated | Objeto de esta ficha; solo Apple Silicon |
| richardyoung/Qwen2.5-7B-Instruct-ARA-heretic | 7,6 B | no disponible | pesos completos | Apache 2.0 | no disponible | Modelo base del anterior, sin cuantizar |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (extensible a 131.072) | bf16, GPTQ, AWQ, GGUF | Apache 2.0 | Abierto | Modelo original alineado; rechaza peticiones daninas |
| Meta Llama 3.1 8B Instruct | 8,0 B | 128.000 tokens | bf16, GGUF, AWQ | Llama 3.1 Community License | Abierto con condiciones | Alternativa de tamano similar con contexto mayor y licencia mas restrictiva |

## Limitaciones y advertencias

- La ablacion de la direccion de rechazo elimina barreras de seguridad del modelo original; el modelo puede generar contenido danino, ilegal o sexualmente explicito. No debe desplegarse en aplicaciones de cara al publico sin guardrails externos.
- Riesgo elevado de alucinacion, agravado por la cuantizacion a 4 bits y por la perdida de calibracion que introduce la ablacion.
- No se han publicado evaluaciones de calidad, sesgos ni tasas de rechazo; no hay evidencia de que el modelo mantenga las capacidades del Qwen2.5-7B-Instruct original en razonamiento y codigo.
- La model card no declara idiomas soportados; el comportamiento multilingue es una inferencia a partir del modelo base y no esta verificado.
- La cuantizacion a 4 bits puede degradar tareas sensibles a la precision numerica, como matematicas o generacion de codigo complejo.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion al despliegue automatizado.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal sobre el contenido generado y sobre el cumplimiento normativo aplicable (por ejemplo, el Reglamento Europeo de IA).
- Solo es ejecutable en Apple Silicon con MLX; no hay soporte CUDA, lo que limita su uso en infraestructura de servidores convencional.
- El repositorio tiene 13 descargas y 0 likes: no hay validacion comunitaria ni reportes de terceros sobre su comportamiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-7B-Instruct-ARA-heretic-MLX-4bit
- Modelo base de la ablacion: https://huggingface.co/richardyoung/Qwen2.5-7B-Instruct-ARA-heretic
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Framework MLX: https://github.com/ml-explore/mlx
- MLX-LM (inferencia y servidor): https://github.com/ml-explore/mlx-examples/tree/main/llms
- Paper referenciado en los tags (arxiv:2611.17846): https://arxiv.org/abs/2611.17846
