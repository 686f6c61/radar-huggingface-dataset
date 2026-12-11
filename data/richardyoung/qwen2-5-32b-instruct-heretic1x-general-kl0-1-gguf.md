# richardyoung/Qwen2.5-32B-Instruct-heretic1x-general-kl0.1-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF del modelo `richardyoung/Qwen2.5-32B-Instruct-heretic1x-general-kl0.1`, una variante "abliterated" (tambien etiquetada como "heretic" y "uncensored") construida sobre Qwen2.5-32B-Instruct. El autor, richardyoung, aplica una intervencion de tipo abliteration sobre los pesos del modelo original de Alibaba para reducir los mecanismos de rechazo aprendidos durante el ajuste por instrucciones, manteniendo el resto de capacidades del modelo base. El prefijo "kl0.1" sugiere el uso de una penalizacion de divergencia KL de 0,1 durante el proceso de modificacion, una tecnica habitual para preservar la distribucion original del modelo mientras se eliminan direcciones de activacion asociadas al rechazo.

El modelo conserva la arquitectura transformer densa de Qwen2.5-32B-Instruct, con 32.763.876.352 parametros totales y una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 en la familia Qwen2.5). Se distribuye exclusivamente en formato GGUF, orientado a inferencia en CPU y GPU mediante llama.cpp, Ollama y runtimes compatibles, lo que lo hace accesible en hardware de consumo con las cuantizaciones adecuadas.

Es relevante ahora porque combina tres factores poco frecuentes: un tamano de 32B (punto dulce entre calidad y requisitos de hardware), una licencia Apache 2.0 permisiva para uso comercial y una supresion de rechazos que interesa a investigadores que estudian alineamiento, robustez y comportamiento de modelos sin restricciones. El acceso esta restringido (gated) en Hugging Face, por lo que es necesario aceptar las condiciones del repositorio antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-32B-Instruct) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5 soporta 32.768 tokens nativos, ampliable a 131.072) |
| Tipos de cuantizacion | GGUF (multiples niveles; el repo ocupa 72,4 GB, lo que sugiere cuantizaciones de alta precision tipo Q8_0, Q6_K y similares) |
| Idiomas soportados | en (ingles declarado; el base Qwen2.5 es multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |
| Tamano del repositorio | 72,4 GB |
| Acceso | Restringido (gated) |
| Descargas | 162 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-32B-Instruct: un transformer decoder-only denso con atencion por grupos de consultas (GQA), embeddings rotatorios (RoPE), normalizacion RMSNorm y activacion SwiGLU en las capas feed-forward. El modelo base fue preentrenado por Alibaba sobre un corpus multilingue de varios billones de tokens (el informe tecnico de Qwen2.5 indica 18 billones de tokens para la familia) y posteriormente ajustado por instrucciones y preferencias (SFT y optimizacion de preferencias) para alinearlo con instrucciones de usuario.

Sobre ese punto de partida, el autor aplica una intervencion de abliteration: se identifican direcciones de activacion asociadas a la negativa a responder y se proyectan fuera de los pesos, eliminando el comportamiento de rechazo sin reentrenar. El sufijo "kl0.1" indica que el proceso incorpora una restriccion de divergencia KL de 0,1 respecto al modelo original, una tecnica que limita el dano colateral en las capacidades generales. El termino "heretic" hace referencia a la herramienta HereThic/Heretic usada habitualmente para este tipo de modificaciones automatizadas. No se dispone de informacion detallada sobre el dataset exacto de calibracion ni sobre el numero de pasos del proceso.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento general y respuesta a instrucciones complejas heredadas del base Qwen2.5-32B-Instruct.
- Generacion de codigo y matematicas (capacidades del base, no verificadas especificamente en esta variante).
- Supresion de rechazos: responde a peticiones que el modelo original rechazaria, incluyendo contenido sensible o controvertido.
- Soporte de tool calling y function calling heredado del formato de chat de Qwen2.5 (no verificado en esta cuantizacion).
- Capacidad de razonamiento multi-paso y uso como agente (segun capacidades del base).
- Capacidades multilingues del base (declarado solo ingles en esta ficha).
- Sin vision ni audio: es un modelo puramente de texto.
- Etiquetas think no documentadas en esta variante.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar como se comporta un modelo de 32B cuando se eliminan sus mecanismos de rechazo, comparando respuestas con el base original para analizar direcciones de activacion y sesgos residuales.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas oscuros o controvertidos sin las negativas tipicas de un modelo alineado.
- Red teaming y evaluacion de robustez: uso como modelo adversario para probar sistemas de moderacion, filtros de contenido y clasificadores de seguridad en pipelines de produccion.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M o Q5_K_M puede ejecutarse en GPUs de consumo (RTX 4090 con 24 GB requiere offload parcial o cuantizaciones agresivas), adecuado para entornos sin conexion.
- Analisis de sesgos y comportamiento: comparacion sistematica entre el modelo abliterated y el base para cuantificar que capacidades se degradan tras la intervencion.
- Prototipado de asistentes conversacionales en ingles: con contexto de 32K tokens, util para conversaciones largas y documentos extensos en tareas donde el rechazo no es deseable.
- Fine-tuning posterior: al estar en GGUF no es directamente entrenable, pero el modelo base en safetensors (no incluido en este repo) podria servir como punto de partida para ajustes especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones comparativas con el modelo base ni con otras variantes abliterated, por lo que no es posible cuantificar la degradacion de capacidades tras la intervencion.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M aproximadamente 20-22 GB; en Q5_K_M unos 24-26 GB; en Q6_K alrededor de 28-30 GB; en Q8_0 cerca de 35-37 GB. El repo completo ocupa 72,4 GB, lo que indica que incluye varias cuantizaciones de alta precision.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 6000 Ada para cuantizaciones altas sin offload. Para Q4_K_M, una RTX 4090 (24 GB) es suficiente; una RTX 3090 (24 GB) tambien.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo con cuantizaciones Q3 o Q4 con offload parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de OpenAI. No es compatible con vLLM ni TGI en formato GGUF sin conversion previa a safetensors.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion. En una RTX 4090 con Q4_K_M se puede esperar un throughput del orden de 15-25 tokens/s, pero es una estimacion orientativa no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/Qwen2.5-32B-Instruct-heretic1x-general-kl0.1-GGUF | 32,7B | no disponible (base 32K) | Apache 2.0 | GGUF | Abliterated, acceso gated |
| Qwen2.5-32B-Instruct | 32,7B | 32.768 (ampliable a 131.072) | Apache 2.0 | safetensors, GGUF | Base alineado, rechaza contenido sensible |
| Qwen2.5-32B-Instruct-abliterated (otras variantes de la comunidad) | 32,7B | 32.768 | Apache 2.0 | safetensors, GGUF | Abliteration estandar sin restriccion KL |
| Llama-3.3-70B-Instruct | 70B | 128.000 | Llama 3.3 Community License | safetensors, GGUF | Mayor tamano y contexto, licencia no completamente permisiva |

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros. No es apto para aplicaciones orientadas al publico sin moderacion externa.
- La intervencion puede degradar capacidades generales (razonamiento, matematicas, codigo) respecto al base; no hay benchmarks que cuantifiquen esa perdida.
- Riesgo elevado de alucinacion, comun en modelos de 32B y potencialmente agravado por la modificacion de pesos.
- Idioma declarado solo ingles; el multilingueismo del base puede estar degradado y no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume toda la responsabilidad legal y etica sobre las salidas generadas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la distribucion.
- Solo disponible en GGUF; no es directamente entrenable ni compatible con vLLM/TGI sin conversion.
- No se dispone de informacion sobre el dataset de calibracion de la abliteration ni sobre sesgos especificos introducidos.
- Fecha de creacion del repositorio (2026-11-13) posterior a la fecha de conocimiento habitual; verificar la procedencia y autenticidad del modelo antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-heretic1x-general-kl0.1-GGUF
- Modelo base de la cuantizacion: https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-heretic1x-general-kl0.1
- Modelo original Qwen2.5-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Informe tecnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
