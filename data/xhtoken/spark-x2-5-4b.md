# XHToken/Spark-X2.5-4B

## Resumen

Spark-X2.5-4B es un modelo de lenguaje compacto de proposito general desarrollado por XHToken (familia SparkLLM), publicado en Hugging Face bajo licencia Apache 2.0. Con 4.112.079.360 parametros, se posiciona en la categoria de modelos pequenos orientados a despliegue eficiente, pero incorpora caracteristicas poco habituales en este rango de tamano, como una ventana de contexto nativa de hasta 1M tokens y soporte declarado para mas de 200 idiomas.

El modelo emplea una arquitectura de atencion hibrida que combina una capa de atencion completa con tres capas de atencion de ventana deslizante (sliding-window attention, SWA). Este diseno busca reducir el coste computacional asociado al contexto largo y contener el tamano del KV-cache, un factor critico en cargas de trabajo agenticas con muchas llamadas encadenadas. La version publicada es un modelo post-entrenado sobre Spark-X2.5-4B-Base, con etapas de SFT y aprendizaje por refuerzo a gran escala.

Su relevancia actual radica en la combinacion de tamano reducido, contexto muy largo, soporte de tool calling y compatibilidad con los principales frameworks de inferencia (vLLM, SGLang, llama.cpp, MLX) y plataformas de despliegue (Ollama, LM Studio). Esto lo hace candidato para entornos con GPU de gama media o incluso consumer, y para pipelines de agentes donde el coste por token y la latencia del primer token son determinantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida: 1 capa de atencion completa + 3 capas de sliding-window attention (SWA) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (compatible con llama.cpp/MLX, lo que implica soporte de cuantizaciones habituales) |
| Idiomas soportados | mas de 200 idiomas declarados; tags de Hugging Face limitados a en y zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con GGUF via llama.cpp y MLX |
| Modelo base | XHToken/Spark-X2.5-4B-Base |
| Tamano del repositorio | 8,2 GB |
| Libreria | transformers (requiere `custom_code`) |
| Region declarada | us |

## Arquitectura y entrenamiento

Spark-X2.5-4B se basa en un transformer decoder-only con un esquema de atencion hibrida: por cada capa de atencion completa se intercalan tres capas de atencion de ventana deslizante. El objetivo declarado es triple: mantener la calidad de recuperacion de informacion a larga distancia (aportada por las capas full-attention), reducir el coste cuadratico del contexto largo (gracias a las capas SWA) y limitar el crecimiento del KV-cache durante generaciones extensas o conversaciones multi-turno. No se especifica en la informacion disponible el tamano de ventana de las capas SWA, el numero de capas totales, la dimension oculta ni el vocabulario.

El preentrenamiento se realizo sobre aproximadamente 20 billones (20T) de tokens procedentes de web, libros, publicaciones academicas, codigo y materiales enciclopedicos, con estudios de mezcla de datos orientados a equilibrar matematicas, logica, codigo y conocimiento general. La capacidad de contexto largo se desarrollo en una etapa dedicada con cientos de miles de millones de tokens y longitudes de secuencia de hasta 1M tokens. El post-entrenamiento consta de un SFT supervisado sobre un corpus curado y, despues, aprendizaje por refuerzo a gran escala en varios dominios (comprension del lenguaje, razonamiento, programacion, comportamiento agentico con herramientas e instrucciones). Las distintas politicas docentes especializadas por dominio se consolidaron en un unico modelo desplegable mediante la tecnica denominada MOPD. El entrenamiento se ejecuto en clusters Huawei Ascend, un dato relevante para evaluar la portabilidad del stack.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento y resolucion de problemas, reforzado mediante RL en dominios de lenguaje y logica.
- Generacion de codigo en tareas cotidianas de programacion, con rendimiento declarado de nivel state-of-the-art entre modelos de tamano comparable.
- Soporte de tool calling y function calling, integrado con arneses de agentes como Codex, Claude Code, OpenClaw y Hermes.
- Flujos agenticos multi-paso, incluyendo planificacion y ejecucion encadenada de herramientas.
- Traduccion y capacidades multilingues: mas de 200 idiomas declarados por el autor.
- Instrucciones estructuradas y generacion con formato controlado (SFT orientado a instruction following).
- No se menciona soporte de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Agentes de codigo en produccion: el modelo puede integrarse en arneses tipo Claude Code o Codex para tareas de refactorizacion, generacion de tests y correccion de errores, aprovechando el tool calling nativo y el contexto largo para mantener el estado de un repositorio completo en memoria.
- Atencion al cliente automatizada: con 1M tokens de contexto, es posible mantener historiales de conversacion extensos, documentacion de producto y politicas internas en la misma ventana, reduciendo la necesidad de sistemas RAG complejos para sesiones largas.
- Analisis de documentos extensos: resumen y extraccion de informacion de contratos, informes o expedientes de cientos de miles de tokens en una sola pasada, adecuado para backoffice legal o financiero.
- Traduccion multilingue: el soporte declarado de mas de 200 idiomas permite usarlo como motor de traduccion en productos con cobertura internacional, con la ventaja de un unico modelo de 4B desplegable en infraestructura modesta.
- Automatizacion de flujos con herramientas: pipelines que requieren llamadas encadenadas a APIs (consulta de bases de datos, envio de correos, actualizacion de CRM) se benefician del soporte de function calling y de la reduccion de KV-cache de la atencion hibrida.
- Despliegue en el borde o on-premise: al caber en GPU consumer y ser compatible con llama.cpp, Ollama y LM Studio, es viable para asistentes locales con requisitos de privacidad, sin enviar datos a la nube.
- Generacion de codigo en CI/CD: integracion como paso de revision automatica de pull requests, con latencia de primer token baja segun las metricas declaradas por el autor (TTFT/TOPT superiores a modelos de tamano similar).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona una comparativa grafica (`images/model-benchmark-comparison.svg`) frente a modelos on-device de tamano similar en tareas de agente, codigo, matematicas e instrucciones, pero los valores concretos no se incluyen en el texto proporcionado. El autor afirma mejor TTFT, TOPT y eficiencia de inferencia frente a modelos de tamano comparable en multiples plataformas de hardware, sin cifras verificables en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8,2 GB solo para pesos, mas overhead de KV-cache y activaciones; en la practica, 10-12 GB para contextos moderados.
- Cuantizacion a 8 bits: en torno a 4-5 GB de pesos; a 4 bits: en torno a 2,5-3 GB, aunque los valores exactos de cuantizacion no estan documentados en la informacion disponible.
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia y contexto de 1M tokens; L40S o A10G para servicio en produccion con contexto medio.
- GPU consumer: cabe en RTX 4090 (24 GB), RTX 4080/4070 Ti (16 GB) y, con cuantizacion agresiva, en GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Frameworks de despliegue: vLLM, SGLang, llama.cpp, MLX, Ollama, LM Studio y TGI no confirmado explicitamente.
- Fine-tuning: compatible con LLaMA-Factory segun el autor.
- Hardware alternativo: soporte declarado para NVIDIA, Huawei Ascend, Hygon y HOUMO.AI.
- Latencia y throughput: el autor afirma ventajas en TTFT y TOPT frente a modelos de tamano similar, pero no se aportan valores numericos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B | 4,11B | 1M tokens | Apache 2.0 | 200+ declarados | Atencion hibrida SWA, tool calling, agentes |
| Spark-X2.5-1.7B | no disponible (familia) | 1M tokens | Apache 2.0 | 200+ declarados | Version menor de la misma familia |
| Alternativas de 3-4B (Qwen, Llama, Gemma) | ~3-4B | 128K-256K tipico | variable | variable | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de resultados de benchmarks publicados en la informacion disponible que permitan una comparacion cuantitativa fiable con modelos de la misma categoria. La comparativa se limita, por tanto, a parametros estructurales.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos de 4B: la capacidad de conocimiento factual es menor que en modelos de mayor tamano, especialmente en dominios especializados.
- El contexto nativo de 1M tokens no garantiza recuperacion perfecta de informacion en posiciones intermedias; el patron de atencion hibrida puede degradar el recall en contextos muy largos.
- Idiomas: aunque se declaran mas de 200, los tags de Hugging Face solo listan ingles y chino; el rendimiento en castellano no esta verificado ni documentado.
- Requiere `custom_code` en transformers: la integracion no es estandar y puede complicar el despliegue en stacks que no admitan codigo remoto.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o alineacion en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar los terminos de los modelos base y de los datos de entrenamiento, no detallados.
- El entrenamiento en clusters Huawei Ascend puede implicar dependencias de toolchain especificas no documentadas para reproduccion.
- No se especifican las cuantizaciones oficiales soportadas ni los tamanos de ventana SWA, lo que limita la planificacion precisa de memoria en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XHToken/Spark-X2.5-4B
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B-Base
- Slack: https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- Discord: https://discord.gg/kTDE2Hg8aw
- YouTube: https://www.youtube.com/@SparkLLM
- dev.to: https://dev.to/sparkllm
- Bluesky: https://bsky.app/profile/sparkllm.bsky.social
- X (Twitter): https://x.com/sparkllm
- Zhihu: https://www.zhihu.com/people/zhiikz7qh7m
