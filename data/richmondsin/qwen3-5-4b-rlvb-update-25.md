# richmondsin/Qwen3.5-4B-RLVB-Update-25

## Resumen

Qwen3.5-4B-RLVB-Update-25 es un ajuste fino del modelo base Qwen/Qwen3.5-4B, publicado por el investigador richmondsin en el marco del trabajo "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe" (arXiv:2611.32884), desarrollado junto con Peilin Feng, Wenbin Wang y Soujanya Poria (Declare Lab). El modelo es un merge completo: se ha integrado un adaptador LoRA entrenado con GRPO (RLVB) directamente en los pesos del modelo base, de modo que el resultado es un checkpoint autónomo de 4.659.865.088 parámetros que no requiere cargar el adaptador por separado.

El problema que aborda es el de los "agentes perezosos": sistemas que, pese a disponer de información verificable en su contexto, responden en contra de sus propias creencias internas. El entrenamiento con RLVB (Reinforcement Learning with Verifiable Beliefs) busca alinear la respuesta final del agente con la creencia que el propio modelo declara tener, usando recompensas verificables. Se trata de un run de tipo "stall" (fase 5, phase_set 240, set_keep 160, sin término de longitud, stall_cap 3.5), lo que indica una configuración concreta dentro de una campaña de experimentos más amplia.

Por su naturaleza, es un modelo multimodal de entrada imagen-texto (pipeline image-text-to-text) orientado a conversación y a razonamiento agéntico. Es relevante ahora porque documenta de forma reproducible (con informe de merge, hashes SHA-256 y verificación byte a byte) cómo se puede materializar un experimento de RL sobre un modelo de 4B en un artefacto desplegable, algo útil para investigadores que quieran replicar o auditar el resultado sin depender de la infraestructura de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), repo de 9,3 GB; compatible con transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 con capacidad de procesar imagen y texto. Sobre él se aplicó un adaptador LoRA con rango r=16 y lora_alpha=32 (escala 2.0), entrenado mediante GRPO dentro del esquema RLVB descrito en el paper. El adaptador se fusionó con la regla W ← W + (lora_alpha / r) · B @ A, calculada en fp32 y almacenada en bf16, afectando a 200 módulos; el resto de tensores (538) permanece byte-idéntico al modelo base, y el total de bytes de tensores coincide con el del base (9.319.737.856).

La configuración del run es explícita: fase 5, phase_set 240, set_keep 160, sin término de longitud, rho_exact 1, teacher_row 1, stall_cap 3.5 y stall_play 1, sin belief score. Esto sugiere un entrenamiento por refuerzo con recompensas verificables orientado a que el agente actúe conforme a la creencia que declara, con un mecanismo de "stall" que limita la recompensa en escenarios de bloqueo. El merge se verificó con MERGE-REPORT.json: tres módulos aleatorios dentro del redondeo bf16 de W + s·B@A y el resto de tensores idénticos al base. Los ficheros no-peso (config, tokenizer, chat template, processor configs, generation config) son los del base sin modificar.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-4B.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text), incluyendo preguntas sobre imágenes.
- Razonamiento agéntico orientado a actuar según las creencias declaradas, objetivo central del entrenamiento RLVB.
- Comportamiento alineado con recompensas verificables en tareas con respuesta comprobable.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación de agentes: usar el modelo como checkpoint de referencia para estudiar si un agente actúa conforme a la creencia que declara, comparándolo con el base Qwen3.5-4B sin el merge.
- Reproducción de experimentos RLVB: al ser un merge autónomo con informe de verificación, permite auditar el resultado del run "update25" sin reconstruir el adaptador ni el pipeline de entrenamiento.
- Evaluación de robustez ante contexto contradictorio: probar escenarios donde el modelo dispone de información verificable en el contexto y comprobar si la usa o responde en contra de ella.
- Prototipado de asistentes multimodales: al aceptar imagen y texto, sirve para construir demos de preguntas y respuestas sobre capturas, diagramas o documentos escaneados en entornos de laboratorio.
- Análisis de dinámicas de "stall" en RL: el run incorpora stall_cap y stall_play, por lo que es útil para estudiar cómo se comporta un modelo entrenado con penalización de bloqueo en tareas de razonamiento de varios pasos.
- Base para nuevos ajustes: al estar en safetensors bf16 y ser compatible con transformers, puede servir como punto de partida para LoRA adicionales o para comparativas controladas frente al base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para pesos, más overhead de activaciones y del procesador multimodal; en la práctica, 12-16 GB para contextos moderados.
- Cuantización: no se documentan versiones GGUF ni AWQ/GPTQ; habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40 GB u H100 para despliegue con vLLM o TGI; RTX 4090 (24 GB) para inferencia en bf16 con margen; RTX 3090 (24 GB) también viable.
- GPU de consumo: cabe en tarjetas de 16 GB solo con cuantización a 8 bits o inferior, que no está publicada; en 24 GB cabe en bf16.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI si el soporte de la arquitectura qwen3_5 está disponible en la versión correspondiente; llama.cpp/Ollama requerirían conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-RLVB-Update-25 | 4,66 B | no disponible | imagen-texto | no disponible | Hugging Face (70 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | imagen-texto | la del base (no verificada aquí) | Hugging Face, ampliamente disponible |
| Alternativas de 4B con RLHF/GRPO | no disponible | no disponible | texto o multimodal | variable | no disponible |

La comparación cuantitativa de rendimiento con el base o con otros modelos de 4B no está disponible en la información proporcionada; el propio autor no publica métricas en la model card.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; hay que consultar la licencia del modelo base Qwen/Qwen3.5-4B antes de cualquier despliegue en producción.
- El merge se hizo en bf16, por lo que las salidas pueden diferir ligeramente respecto a cargar base + adaptador en tiempo de ejecución; el autor lo advierte explícitamente.
- Es un checkpoint de investigación derivado de un único run ("update25") de una campaña de experimentos; no hay evidencia publicada de robustez general ni de benchmarks.
- Riesgo de alucinación inherente a un modelo de 4B; el entrenamiento RLVB no garantiza corrección factual fuera de las tareas de recompensa verificable.
- Idiomas soportados no documentados: no se puede asegurar un rendimiento adecuado en castellano sin evaluarlo.
- Contexto máximo no documentado: planificar pruebas empíricas antes de asumir ventanas largas.
- El nombre anterior del repositorio (grpo-posterior-stall-run-qwen3.5-4b-update25) redirige al actual; verificar el ID al automatizar descargas.
- Sin versiones cuantizadas oficiales: el despliegue en hardware limitado exige conversión propia y validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3.5-4B-RLVB-Update-25
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Página del proyecto RLVB: https://declare-lab.github.io/RLVB/
