# Vishva007/clef-flash-W4A16-AutoRound-GPTQ

## Resumen

Clef-Flash-W4A16-AutoRound-GPTQ es una version cuantizada a 4 bits del modelo multimodal Cloudflare/clef-flash, publicada por el usuario Vishva007. El modelo base es un sistema de decision multimodal de aproximadamente 9B parametros, post-entrenado a partir de Qwen3.5, que no genera texto de forma autorregresiva: en su lugar evalua esquemas estructurados (texto, JSON, imagen, video) y devuelve distribuciones de probabilidad calibradas sobre preguntas tipadas en un unico paso forward.

La cuantizacion emplea Intel AutoRound en formato W4A16 (pesos de 4 bits, activaciones de 16 bits, simetrica, group_size=32), preservando en BF16 nativo la torre de vision, la cabeza de esquema conjunto (joint_head) y las convoluciones lineales de las capas de atencion lineal de Qwen3.5. Esto evita la degradacion en OCR y en la deriva de las capas de atencion lineal.

El interes de esta release es practico: reduce el peso del checkpoint a un formato de 4 bits compatible con compressed-tensors y vLLM, manteniendo, segun el autor, cero perdida de precision frente al checkpoint base en pruebas de texto, estado JSON y multimodal. Esta pensado para despliegues de clasificacion y enrutamiento estructurado en produccion, no para generacion libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5, con atencion lineal, torre de vision y cabeza de esquema conjunto (joint schema head) para salida tipada no autorregresiva |
| Parametros totales | 2.491.309.296 (~2,49B en safetensors; la model card describe el base como 9B, discrepancia no aclarada) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k tokens (configuracion de servicio indicada: --max-model-len 32k) |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), simetrica, group_size=32, Intel AutoRound; vision tower, joint_head y convoluciones lineales en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (GPTQ / AutoRound) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash es un modelo multimodal post-entrenado sobre Qwen3.5. Su rasgo diferencial es que sustituye la generacion autorregresiva de tokens por una cabeza de esquema conjunto que, en un solo paso forward, produce distribuciones de probabilidad calibradas sobre preguntas tipadas definidas por el usuario (choice, score, noul). Integra una torre de vision para entradas de imagen y video, y hereda de Qwen3.5 las capas de atencion lineal, que en esta version cuantizada se mantienen en BF16 para evitar deriva numerica.

Sobre el entrenamiento del base no se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La release cuantizada documenta el proceso de cuantizacion (Intel AutoRound W4A16) y afirma cero perdida de precision frente al checkpoint base en las suites de prueba de texto, JSON y multimodal, pero no aporta curvas de calibracion ni metricas numericas de dichas pruebas.

## Capacidades

- Evaluacion de estados estructurados (texto plano, JSON, imagen y video) y devolucion de respuestas tipadas con nivel de confianza calibrado.
- Preguntas de tipo choice (seleccion entre criterios), score (puntuacion ordinal) y noul (booleano si/no).
- Procesamiento multimodal de imagenes, con torre de vision preservada en BF16 (OCR y lectura de documentos).
- Salida estructurada en un unico forward pass, sin generacion autorregresiva de tokens.
- Soporte de multiples preguntas simultaneas en una misma llamada (esquema conjunto).
- API de servicio via vLLM con endpoint /v1/systemone y SDK cliente typesafe_sdk.
- Capacidades multilingues: no disponible.
- Tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Triaje de incidentes en produccion: el modelo recibe el estado del sistema (logs, latencia, errores) y devuelve severidad, equipo responsable y decision de rollback con confianza asociada, como muestra el ejemplo de la model card con latencia de 4.000 ms y errores 504.
- Enrutamiento de tickets de soporte: clasificacion de cada ticket en categorias y equipos mediante preguntas choice, aprovechando la salida calibrada para derivar casos ambiguos a revision humana.
- Verificacion documental con imagenes: lectura de facturas o recibos para comprobar legibilidad e importes superiores a un umbral, usando la torre de vision en BF16 para preservar el OCR.
- Moderacion y clasificacion de contenido multimodal: evaluacion de texto e imagenes contra criterios tipados con probabilidades calibradas, adecuado para pipelines que necesitan umbrales de decision auditables.
- Automatizacion de QA sobre estados JSON: validacion de estructuras de datos y respuestas booleanas o de puntuacion en pipelines de CI/CD, sin coste de generacion de texto.
- Sistemas de decision con requisitos de latencia baja: al resolver en un solo paso forward y con pesos de 4 bits, encaja en servicios de clasificacion de alto volumen donde la generacion autorregresiva seria demasiado costosa.
- Enrutamiento en agentes: uso como componente de decision previo a un LLM generativo, seleccionando la accion o herramienta a invocar segun el estado recibido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma cero perdida de precision frente al checkpoint base en pruebas de texto, JSON y multimodal, pero no aporta cifras concretas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 9,3 GB, pero los pesos cuantizados a 4 bits del modelo de ~2,49B parametros deberian ocupar aproximadamente 1,5-2 GB; a ello se suman vision tower, joint_head y convoluciones lineales en BF16.
- La configuracion de servicio de referencia usa --gpu-memory-utilization 0.90, --kv-cache-dtype fp8 y --max-num-seqs 128, lo que sugiere despliegue en GPU de datacenter.
- GPU recomendadas: A100 o H100 para el servicio vLLM con contexto de 32k y 128 secuencias concurrentes; no se especifican requisitos minimos.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano de pesos es plausible en GPUs con 8-16 GB, pero no hay validacion publicada.
- Opciones de despliegue: vLLM (> v0.31.0 o imagen vllm/vllm-openai:nightly) con --trust-remote-code; carga directa con transformers y huggingface_hub mediante el modulo joint_schema_model incluido en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (decision multimodal con salida tipada no autorregresiva), ni datos de rendimiento que permitan una comparacion rigurosa con alternativas.

## Limitaciones y advertencias

- Discrepancia de tamano: la model card describe el base como 9B, mientras que los safetensors declaran ~2,49B parametros; conviene verificar el checkpoint antes de dimensionar infraestructura.
- El modelo no es un generador de texto libre: su salida son distribuciones sobre preguntas tipadas, por lo que no sirve para tareas de generacion abierta.
- Requiere codigo personalizado (--trust-remote-code y el modulo joint_schema_model); esto implica revisar el codigo antes de ejecutarlo en produccion.
- La afirmacion de cero perdida de precision procede del autor y no esta respaldada por benchmarks publicos en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Idiomas soportados no declarados; no se puede garantizar un comportamiento multilingue.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5 conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- El autor de la release (Vishva007) no es el desarrollador del modelo base (Cloudflare); la calidad del proceso de cuantizacion depende de un tercero.
- Las rutas del ejemplo de servicio (OpenTensorLab/clef-flash-W4A16-AutoRound) no coinciden con el ID del repo de esta ficha, lo que puede requerir ajustes en los comandos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/clef-flash-W4A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repo alternativo citado en la model card: https://huggingface.co/OpenTensorLab/clef-flash-W4A16-AutoRound
- Intel AutoRound: no disponible en la informacion proporcionada
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada
