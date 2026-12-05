# Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales de la base, y entrenado especificamente para comprension de texto e imagen de caracter medico. Se distribuye como un checkpoint instruction-tuned de tipo Mixture-of-Experts (MoE) con 25.805.936.206 parametros totales y aproximadamente 4B parametros activos por token, lo que permite despliegues en servidores on-premises hospitalarios y nubes privadas con un coste computacional por token propio de un modelo mucho menor. Soporta una ventana de contexto de hasta 256K tokens.

La ficha que nos ocupa, Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit, no es el modelo original sino una cuantizacion afin de 8 bits en formato MLX, pensada para ejecucion en hardware Apple Silicon mediante las librerias mlx-lm y mlx-vlm. El autor, Xylolabs, aplica una calibracion basada en Optimal Brain Surgeon (OBS) con Hessianos completos en dos pasadas y un refit Gauss-Seidel de los pares (scale, bias), preservando en BF16 los encoders de vision (SigLIP) y manteniendo el formato estandar de MLX sin sobrecoste en tiempo de ejecucion.

Su relevancia actual radica en que traslada un modelo medico multimodal de razonamiento de escala servidor a un formato cuantizado de 27.957 GB que puede ejecutarse localmente en equipos Apple, con una fidelidad respecto al BF16 original de PyTorch medida en KL de 0.113084 sobre WikiText-2 (87.44% top-1), 0.071283 en chat (92.26% top-1) y 0.097301 en held-out (89.24% top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), MoE con 128 expertos enrutados top-8 mas MLP denso; vision encoder SigLIP; 30 capas de LM |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4B por token (variante A4B) |
| Longitud de contexto | Hasta 256K tokens (modelo base) |
| Tipos de cuantizacion | 8 bits afin (MLX), con calibracion OBS + Gauss-Seidel; el autor publica tambien builds de 3, 4 y 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF Terms of Use) |
| Formato de pesos | Safetensors en formato MLX (`format="mlx"`), 27.957 GB (27.956.683.900 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only basado en Gemma 4 sin modificaciones arquitectonicas respecto a la base. La variante A4B emplea una capa MoE con 128 expertos enrutados con top-8 y un MLP denso adicional, distribuida en 30 capas de LM, y combina un encoder de vision SigLIP para el procesamiento de imagenes. El modelo original de Google esta entrenado para tareas medicas de texto e imagen y ajustado por instrucciones; la model card de esta ficha no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, por lo que esos datos no estan disponibles.

La innovacion tecnica de esta ficha concreta es el proceso de cuantizacion. Se preservan en BF16 los encoders de vision y audio, y se aplica una calibracion en dos pasadas con Hessianos completos de OBS sobre un corpus multilingue, de codigo y tecnico disjunto de los conjuntos de evaluacion (128 x 2048 tokens), con ordenacion de saliencia por grupo y dentro de grupo, y un refit acoplado Gauss-Seidel de (scale, bias) a 4 barridos con una guarda monotona estricta por fila frente al RTN estandar. El resultado se empaqueta en el formato nativo de MLX sin sobrecoste en runtime.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre contenido medico (texto e imagen).
- Comprension de imagenes medicas mediante el encoder SigLIP preservado en BF16 (radiologia, hallazgos de imagen, etc.).
- Razonamiento clinico multi-paso, orientado a flujos de trabajo reales segun la model card del modelo base.
- Procesamiento de contexto largo: hasta 256K tokens en la variante 26B-A4B.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Resumen de hallazgos de imagen: el modelo puede recibir una radiografia o estudio de imagen y generar un resumen estructurado de hallazgos clave, como sugiere el ejemplo de uso de la model card ("Summarize key imaging findings for pneumonia"), aprovechando el encoder SigLIP en BF16.
- Asistencia a la documentacion clinica: generacion y sintesis de notas e informes a partir de texto e imagenes asociadas, con contexto de hasta 256K tokens para historiales extensos.
- Despliegue on-premises en entornos hospitalarios: la variante MoE con ~4B parametros activos y su formato MLX de 8 bits permiten ejecucion en servidores privados o equipos Apple sin depender de la nube, algo relevante por requisitos de privacidad de datos sanitarios.
- Investigacion y prototipado local: desarrolladores e investigadores pueden evaluar el comportamiento del modelo en hardware Apple Silicon con mlx-vlm antes de escalar a infraestructura mayor.
- Formacion y simulacion clinica: generacion de casos y preguntas de razonamiento medico multi-paso a partir de imagenes y texto de referencia.
- Comparacion de fidelidad de cuantizacion: el propio autor publica metricas KL frente a BF16, lo que permite usar esta build como referencia para estudiar el impacto de distintas cuantizaciones (3, 4, 6 y 8 bits) en tareas medicas.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.). Si aporta metricas de fidelidad de cuantizacion frente al checkpoint BF16 sin cuantizar de PyTorch, evaluadas en log-softmax FP32 sobre 80 fragmentos de WikiText-2, 39 de chat y 40 held-out a contexto 512:

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) |
|---|---:|---:|---:|---:|
| Xylolabs OBS + GS 3bit | 12.953 GB | 0.262191 (79.31%) | 0.318644 (82.16%) | 0.223417 (82.44%) |
| nativ-community RTN 4bit | 15.346 GB | 0.547502 (71.24%) | 0.539548 (76.59%) | 0.430959 (76.02%) |
| Xylolabs OBS + GS 4bit | 15.346 GB | 0.239316 (80.50%) | 0.286998 (83.30%) | 0.212312 (83.40%) |
| nativ-community RTN 6bit | 21.651 GB | 0.167966 (84.27%) | 0.125190 (89.33%) | 0.134481 (86.76%) |
| Xylolabs OBS + GS 6bit | 21.651 GB | 0.133846 (86.24%) | 0.101730 (90.50%) | 0.110569 (88.30%) |
| nativ-community RTN 8bit | 27.957 GB | 0.109541 (87.47%) | 0.086207 (91.67%) | 0.103028 (88.95%) |
| Xylolabs OBS + GS 8bit (esta ficha) | 27.957 GB | 0.113084 (87.44%) | 0.071283 (92.26%) | 0.097301 (89.24%) |

Frente al build RTN de 8 bits del mismo tamano, esta version empeora ligeramente en WikiText-2 (+3.2% de KL) y mejora en chat y held-out (-17.3% y -5.6% de KL respectivamente).

## Requisitos de hardware

- VRAM/peso en disco: 27.957 GB de pesos en safetensors; el repo ocupa 28.0 GB.
- Plataforma: la libreria es MLX, por lo que requiere hardware Apple Silicon (chips de la serie M). No es ejecutable directamente en GPU NVIDIA sin conversion a otro formato.
- Memoria unificada recomendada: al menos ~32 GB para cargar los pesos de 8 bits con margen para el contexto; configuraciones de 64 GB o superiores permiten contextos mas amplios.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo esta pensado para Mac con memoria unificada. Para GPU NVIDIA habria que recurrir al checkpoint original de Google en otro formato.
- Cabe en consumer GPU: no en el formato MLX; en cuanto a memoria, 28 GB superan la VRAM de la mayoria de tarjetas de consumo.
- Opciones de despliegue: mlx-vlm / mlx-lm (comando `python -m mlx_vlm.generate`). vLLM, llama.cpp, Ollama o TGI no estan soportados para este formato segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit (esta ficha) | 25.8B totales, ~4B activos | 256K (base) | MLX 8 bits, 27.957 GB | HAI-DEF | Calibracion OBS + Gauss-Seidel |
| nativ-community/medgemma-2-26B-A4B-it-8bit | 25.8B totales, ~4B activos | 256K (base) | 8 bits RTN, 27.957 GB | HAI-DEF | Referencia de cuantizacion RTN en la tabla del autor |
| google/medgemma-2-26B-A4B-it | 25.8B totales, ~4B activos | 256K | BF16 (original) | HAI-DEF | Modelo base sin cuantizar |
| MedGemma 2 4B (E4B) | ~4B efectivos | 128K | No disponible | HAI-DEF | Variante compacta para edge y movil |

## Limitaciones y advertencias

- Uso medico: es un modelo de apoyo a desarrolladores, no un dispositivo medico; no debe usarse para diagnostico o decision clinica sin validacion profesional y regulatoria.
- La licencia HAI-DEF (Health AI Developer Foundations Terms of Use) impone condiciones especificas para uso comercial y sanitario; es necesario revisar los terminos antes de cualquier despliegue en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente critico en dominio clinico; requiere verificacion humana.
- Idiomas soportados no documentados en la informacion disponible; el rendimiento fuera del ingles no esta garantizado.
- La cuantizacion de 8 bits introduce una degradacion medible frente a BF16 (KL de 0.113084 en WikiText-2), lo que puede afectar a tareas sensibles.
- Dependencia de hardware Apple Silicon y de la libreria MLX; no hay soporte documentado para vLLM, llama.cpp u otros motores.
- No hay benchmarks de tareas medicas estandar publicados en esta ficha; la evaluacion se limita a metricas de fidelidad de cuantizacion.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: ecosistema y validacion comunitaria practicamente inexistentes.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Repositorio GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
- Gemma 4: https://gemma.ai/models/gemma-4/
- Build RTN de referencia: https://huggingface.co/nativ-community/medgemma-2-26B-A4B-it-8bit
