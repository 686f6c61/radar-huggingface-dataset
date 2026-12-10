# Quicksort-fr/jev-recovery-router

## Resumen

Jev Recovery Router es un sistema de investigacion de pequeno tamano disenado para decidir, en tareas de clasificacion de intenciones, si conviene comprometerse con una intencion recuperada, ampliar el conjunto de candidatos o derivar la consulta (handoff). Lo desarrolla Murad Mustafayev y se publica bajo la cuenta Quicksort-fr. No es un modelo generativo al uso: es un paquete de inferencia personalizado compuesto por un modelo de creencia (belief model) basado en Qwen3-1.7B adaptado con LoRA, un recuperador congelado MiniLM, una calibracion de probabilidades sobre datos reservados y un actor de recuperacion separado condicionado por costes.

El problema que aborda es el de la prediccion selectiva en enrutamiento de intenciones: en lugar de forzar siempre una etiqueta, el sistema estima la incertidumbre y decide si merece la pena gastar una segunda pasada de recuperacion o derivar la consulta a un humano o sistema posterior. La relevancia actual reside en su planteamiento de aprendizaje sensible a costes y en el uso de RL muestreado (REINFORCE con linea base de valor) para entrenar el actor, aunque el propio autor acota explicitamente que los resultados no demuestran una ventaja general de recuperacion ni preparacion para produccion.

El modelo base es Qwen3-1.7B con una adaptacion LoRA de rango 16 sobre q_proj y v_proj, y una cabeza de posicion de candidato aprendida mas NONE. El contexto de entrada esta limitado a 512 tokens incluyendo candidatos, y el exceso se rechaza en lugar de truncarse. Se trata de un prototipo de investigacion, no de un modelo compatible con `AutoModel.from_pretrained` ni de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-1.7B) con adaptacion LoRA rango 16 (alpha 32, dropout 0.05, q_proj/v_proj) mas cabeza de posicion de candidato y NONE; recuperador congelado all-MiniLM-L6-v2; actor de recuperacion separado condicionado por costes |
| Parametros totales | No disponible (depende del backbone Qwen3-1.7B y del adaptador; el repo ocupa 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens como maximo, incluyendo candidatos; el exceso se rechaza, no se trunca |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bundle personalizado con adapter, tokenizer, policy, calibracion y datos procesados) |

## Arquitectura y entrenamiento

El sistema combina cuatro piezas. El modelo de creencia parte de Qwen3-1.7B (revision 70d244cc...) adaptado con LoRA de rango 16 sobre q_proj y v_proj, con una cabeza aprendida que puntua posiciones de candidato e incluye una clase NONE. El recuperador es all-MiniLM-L6-v2 congelado (revision 1110a243...), que produce el conjunto inicial de un candidato y hasta cinco tras una expansion. La calibracion se realiza con temperaturas separadas para la primera pasada y la expandida (2.312891 y 1.874854 respectivamente). El actor de recuperacion es un componente independiente entrenado con REINFORCE de dos pasos con linea base de valor, condicionado al estado observado y a costes simulados configurables.

El modelo de creencia se entrena con entropia cruzada supervisada; el actor, con RL muestreado. El checkpoint liberado corresponde al paso 3.227, epoca 7, seleccionado entre 5.532 actualizaciones ejecutadas en 12 epocas, con semilla 42. Los datos de entrenamiento provienen de CLINC (clinc/clinc_oos) y BANKING77 (PolyAI/banking77). El autor indica explicitamente que los resultados respaldan una mejora en las comparaciones especificadas de CLINC, especialmente en rechazo fuera de alcance, pero no establecen una ventaja general de recuperacion, ni superioridad del RL muestreado sobre optimizacion exacta, ni preparacion para produccion, ni aceleracion de despliegue. La transferencia a BANKING77 sigue siendo un caso de fallo sustancial.

## Capacidades

- Clasificacion de intenciones en ingles con prediccion selectiva: decide entre comprometerse con una intencion, expandir candidatos o derivar.
- Estimacion de incertidumbre calibrada con probabilidades por candidato, incluida la clase NONE.
- Recuperacion en dos etapas: una primera pasada con un candidato y, solo si el actor lo decide, una segunda pasada con hasta cinco candidatos.
- Razonamiento sensible a costes: el actor incorpora costes simulados configurables en su decision.
- Salida JSON estructurada con accion (commit o handoff), indicador de expansion, intencion seleccionada opcional, probabilidades de candidatos, trazas de etapa y tiempos medidos.
- Soporte de ejecucion en CPU y CUDA, con carga offline mediante HF_HUB_OFFLINE y TRANSFORMERS_OFFLINE tras precargar las revisiones fijadas.
- Verificacion de integridad: el actor comprueba sus vinculos al fingerprint del modelo y al hash de calibracion durante la carga por CLI.
- No soporta generacion de texto libre, tool calling, agentes multi-paso ni capacidades multimodales.

## Casos de uso

- Enrutamiento de consultas en atencion al cliente: dado un catalogo de intenciones, el sistema decide si asigna una intencion con confianza suficiente o deriva la consulta, reduciendo asignaciones erroneas en consultas ambiguas.
- Rechazo de consultas fuera de alcance: la clase NONE y la calibracion permiten identificar peticiones que no encajan en el catalogo y derivarlas en lugar de forzar una etiqueta incorrecta.
- Investigacion en prediccion selectiva: sirve como banco de pruebas reproducible para comparar estrategias de expansion de candidatos y politicas de handoff con costes configurables.
- Estudio de aprendizaje sensible a costes: el actor condicionado por costes permite simular distintos compromisos entre cobertura y riesgo de error en un pipeline de clasificacion.
- Evaluacion de calibracion: las temperaturas separadas por etapa permiten analizar como varia la fiabilidad de las probabilidades al ampliar el conjunto de candidatos.
- Prototipado de sistemas de recuperacion en dos pasadas: util para medir el ahorro de una segunda pasada de recuperacion cuando el actor decide no expandir, con trazas de tiempo incluidas.
- Analisis de transferencia entre dominios: el caso de BANKING77 documentado por el autor permite estudiar el fallo de transferencia de un router entrenado en CLINC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. El autor menciona cualitativamente una mejora en las comparaciones especificadas de CLINC, especialmente en rechazo fuera de alcance, y un fallo sustancial en la transferencia a BANKING77, pero no se aportan cifras concretas de MMLU, HumanEval, GSM8K ni metricas de clasificacion en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al partir de Qwen3-1.7B mas MiniLM, la inferencia en precision completa requiere varios GB, aunque el sistema esta pensado para ejecutarse tambien en CPU.
- GPU recomendadas: no especificadas por el autor; el CLI admite `--device cuda` con PyTorch compatible con CUDA. No se detallan modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: probablemente si, dado el tamano del backbone (1.7B) y el recuperador MiniLM, pero no se confirma en la informacion disponible.
- Opciones de despliegue: paquete Python propio instalado desde un commit fijado de GitHub (`recovery_router.inference`), con soporte de CPU y CUDA y carga offline. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI; de hecho, se indica explicitamente que no es compatible con `AutoModel.from_pretrained`.
- Latencia y throughput: no disponibles; la salida incluye tiempos medidos por ejecucion, pero no se publican cifras agregadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros routers de intenciones, sistemas de prediccion selectiva o modelos de clasificacion comparables en parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de generacion de texto ni compatible con `AutoModel.from_pretrained`; requiere el paquete de inferencia propio y los artefactos del bundle.
- Solo soporta ingles; no hay capacidades multilingues.
- Entrada limitada a 512 tokens incluyendo candidatos; el exceso se rechaza y puede provocar errores en consultas largas.
- La transferencia a BANKING77 se describe como un caso de fallo sustancial, lo que limita su uso fuera de CLINC sin reentrenamiento.
- El autor acota explicitamente que los resultados no demuestran ventaja general de recuperacion, superioridad del RL muestreado sobre optimizacion exacta, preparacion para produccion ni aceleracion de despliegue.
- Handoff significa que el modelo no resuelve la consulta; no implica que un humano la resuelva con exito.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un clasificador, el riesgo principal es la asignacion erronea de intenciones, mitigada parcialmente por la calibracion y la clase NONE.
- Licencia Apache 2.0, que permite uso comercial, pero el estado de prototipo de investigacion desaconseja su despliegue en produccion sin validacion adicional.
- La integridad del bundle depende de mantener sin cambios `model/adapter/` y `model/tokenizer/`, incluido el README del adaptador, ya que participan en el fingerprint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quicksort-fr/jev-recovery-router
- Codigo, instalacion y documentacion tecnica en GitHub: https://github.com/Muradmustafayev-03/jev-recovery-router
- Commit fijado de la implementacion: https://github.com/Muradmustafayev-03/jev-recovery-router/tree/6e6ea40c3156a0b971c22bdb3ea3ef9f26924c80
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Recuperador all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset CLINC OOS: https://huggingface.co/datasets/clinc/clinc_oos
- Dataset BANKING77: https://huggingface.co/datasets/PolyAI/banking77
- Reglas de conteo de descargas de Hugging Face: https://huggingface.co/docs/hub/models-download-stats
- Manifiesto de publicacion (en el repo del modelo): https://huggingface.co/Quicksort-fr/jev-recovery-router/blob/main/publication_manifest.json
