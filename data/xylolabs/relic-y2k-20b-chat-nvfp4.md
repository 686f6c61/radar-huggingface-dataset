# Xylolabs/Relic-Y2K-20B-Chat-NVFP4

## Resumen

Relic-Y2K-20B-Chat-NVFP4 es la cuantizacion en NVFP4 del modelo de chat Relic-Y2K-20B-Chat, desarrollado por Xylolabs sobre el modelo base de General Reasoning. Se trata de un transformer decoder-only denso de 20.000 millones de parametros con una peculiaridad central: su conocimiento termina el 31 de diciembre de 1999, porque fue preentrenado exclusivamente con texto escrito antes del 1 de enero de 2000. Es el primer modelo abierto de la serie Relic de General Reasoning, disenada para crear modelos "punto en el tiempo" cuyas predicciones sobre el futuro puedan contrastarse con lo que realmente ocurrio.

Esta version concreta reduce los pesos a 4 bits (W4A16: pesos de 4 bits, activaciones de 16 bits) mediante NVFP4 y ModelOpt, manteniendo en BF16 los embeddings, la capa de salida y las normalizaciones. Las 350 matrices de atencion y MLP estan cuantizadas. El resultado ocupa 13,1 GB y esta pensado para servirse en vLLM, con un plugin del autor del modelo base necesario para las capas de ventana deslizante. La cuantizacion consigue una divergencia KL media de 0,01099 y un 94,80 % de acuerdo top-1 frente al BF16, con perplejidades practicamente identicas.

Su relevancia ahora es doble: por un lado, permite usar en una GPU de 24 GB un modelo de 20B con contexto de hasta 131.072 tokens; por otro, abre un caso de investigacion poco comun, el de evaluar el razonamiento y las predicciones de un modelo desprovisto de todo conocimiento posterior a 1999.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso; atencion hibrida con capas globales y capas de ventana deslizante de 1.024 tokens |
| Parametros totales | 20B (recuento no verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens en el modelo base; el ejemplo de despliegue usa 32.768 tokens |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits); embeddings, capa de salida y normas en BF16; tambien disponible en GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 13,1 GB), con codigo personalizado y plugin de vLLM incluido |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 50 capas con atencion hibrida: cada quinta capa atiende de forma global y las otras cuatro usan una ventana deslizante de 1.024 tokens. Emplea 64 cabezas de consulta y 8 de clave-valor (GQA), dimension de cabeza de 128, RMSNorm en q/k y una base RoPE de 1.000.000 en las capas globales y de 10.000 en las de ventana deslizante. El vocabulario contiene 131.072 tokens y el modelo se entrena en bfloat16.

El entrenamiento se hizo desde cero en tres fases. La pre-trenamiento consumio un billon de tokens de texto de calidad filtrado escrito antes del ano 2000, con material mas reciente sobremuestreado para enfatizar el conocimiento de los anos noventa, proveniente de libros de dominio publico, web temprana, documentos gubernamentales, literatura cientifica y codigo fuente. El mid-training uso 28.200 millones de tokens: 6.200 millones de trazas agenticas provenientes de modelos modernos resolviendo problemas matematicos y de codigo anteriores a 2000 en sandboxes configurados como de 1999, 7.600 millones repetidos de la fase anterior y el resto de corpus textual inedito de alta calidad, con extension de contexto hasta 131.072 tokens. Las trazas se filtraron para eliminar anacronismos y conocimiento posterior a 2000. El post-training aplico aprendizaje por refuerzo sobre 74 entornos, segun la informacion disponible.

La cuantizacion NVFP4 de Xylolabs se aplica a las 350 matrices de atencion y MLP, dejando los embeddings, la capa de salida y las normas en BF16. El repositorio incluye sin cambios el plugin de vLLM de General Reasoning que el modelo necesita para las capas de ventana deslizante.

## Capacidades

- Generacion de texto conversacional en ingles y razonamiento sobre conocimiento historico hasta 1999.
- Parsing de razonamiento integrado en vLLM via `--reasoning-parser qwen3`, orientado a las etiquetas think del modelo.
- Soporte de tool calling y function calling con `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`.
- Entrenamiento con trazas agenticas, lo que le dota de capacidades de agente en tareas de codigo y matematicas anteriores al ano 2000.
- Capacidad de razonamiento matematico y de programacion sobre problemas pre-2000, incluido uso de sandboxes.
- Contexto extendido hasta 131.072 tokens en el modelo base.
- Modelo de referencia para pronostico historico verificable: sus estimaciones cientificas y economicas pueden contrastarse con resultados reales documentados.
- No soporta vision, audio ni otros idiomas distintos del ingles, segun la informacion disponible.

## Casos de uso

- Investigacion en pronostico verificable: pedir al modelo estimaciones sobre tecnologia, economia o ciencia a partir de 1999 y contrastar las respuestas con registros reales posteriores, evitando la contaminacion de conocimiento moderno.
- Evaluacion de sesgos temporales: medir como un modelo sin datos del siglo XXI razona sobre conceptos emergentes, util para estudiar dependencia del conocimiento reciente en LLM.
- Agentes de codigo con restricciones historicas: entrenado con trazas de pre-2000 y parser `qwen3_coder`, sirve para reproducir tareas de programacion tal y como se planteaban en los noventa en entornos de sandbox aislados.
- Atencion al cliente ambientada en 1999: usando el system prompt de ChatY2K recomendado por el autor, el modelo mantiene contexto multi-turno amplio (32.768 tokens en la configuracion de ejemplo) en escenarios de rol historico.
- Generacion de codigo en produccion offline: cuantizado en NVFP4, cabe en una GPU de 24 GB y se despliega con vLLM en pipelines de razonamiento o simulacion de entornos historicos.
- Analisis de documentos y corpus pre-2000: lectura y resumen de textos largos gracias a la ventana de hasta 131.072 tokens, con la cuantizacion manteniendo fidelidad de salida (94,80 % de acuerdo top-1 respecto a BF16).
- Demos educativas y de divulgacion: sobre ChatY2K o integraciones propias para mostrar como darian respuesta los sistemas tecnicos del ano 1999 a preguntas actuales.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo en BF16 sobre 80 ventanas de WikiText-2, 40 de chat y 40 ventanas reservadas de 512 tokens, en PyTorch con las escalas de peso que aplica vLLM:

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 |
|---|---:|---:|
| Tamano | 13,14 GB | no disponible |
| KL WikiText-2 | 0,01005 | no disponible |
| KL chat | 0,01434 | no disponible |
| KL reservado | 0,00857 | no disponible |
| KL media | 0,01099 | no disponible |
| Acuerdo top-1 | 94,80 % | referencia |
| Perplejidad WikiText-2 | 14,84 | 14,83 |
| Perplejidad chat | 5,80 | 5,80 |
| Perplejidad reservado | 4,97 | 4,96 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,1 GB de pesos y 2,2 GB de cache KV para 32.768 tokens; el autor recomienda planificar para 24 GB de GPU.
- GPU recomendadas: cualquier GPU NVIDIA con capacidad NVFP4 y 24 GB o mas; en un NVIDIA DGX Spark hay que anadir `--gpu-memory-utilization 0.2`.
- Cabe en GPU de consumo: si, en el rango de 24 GB (por ejemplo, la serie RTX 4090); no cabe en GPUs de 16 GB o inferiores en la configuracion indicada.
- Opciones de despliegue: vLLM (probado con la version 0.34.0 y el plugin incluido en el repositorio), con ejemplo de arranque `vllm serve . --served-model-name relic-y2k-20b-chat --max-model-len 32768 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`. Tambien existe formato GGUF en `Xylolabs/Relic-Y2K-20B-Chat-GGUF`, cuya compatibilidad con llama.cpp u Ollama no se detalla en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay modelos comparables en la informacion proporcionada. La peculiaridad de conocimiento limitado al 31 de diciembre de 1999 y la serie Relic no tienen alternativa identificada con datos en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Relic-Y2K-20B-Chat-NVFP4 | 20B (denso) | 131.072 (modelo base) | Apache 2.0 | Hugging Face, vLLM |
| Relic-Y2K-20B-Chat (BF16) | 20B (denso) | 131.072 | Apache 2.0 | Hugging Face, API de GR (0,10 $/M input, 0,30 $/M output) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conocimiento deliberadamente limitado: el modelo desconoce cualquier hecho, tecnologia o concepto posterior al 31 de diciembre de 1999 y puede alucinar al responder sobre temas actuales sin advertirlo.
- Idioma: solo soportado en ingles; se espera un rendimiento degradado en castellano u otros idiomas.
- Sesgos de su corpus: al entrenar con web temprana y literatura pre-2000, hereda los sesgos y puntos ciegos de la epoca.
- Riesgo de alucinacion en contextos modernos: el autor recomienda usar el system prompt de ChatY2K ("Today's date is Friday, December 31, 1999"), sin el cual el encuadre temporal puede romperse.
- Codigo personalizado: requiere el plugin de vLLM incluido y vLLM 0.34.0 o compatible; no funciona en cargadores genericos sin soporte para atencion de ventana deslizante.
- Contexto: aunque el modelo base soporta 131.072 tokens, el ejemplo de despliegue lo limita a 32.768 y la cache KV a ese tamano ya consume 2,2 GB.
- Licencia Apache 2.0: permite uso comercial, con los avisos y cambios documentados en LICENSE y NOTICE.
- Recuento de parametros no verificado y repo sin descargas ni likes en el momento de la consulta; conviene validar el despliegue en el entorno propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Relic-Y2K-20B-Chat-NVFP4
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Version GGUF: https://huggingface.co/Xylolabs/Relic-Y2K-20B-Chat-GGUF
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/relic-y2k-20b-chat-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs (assets): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Anuncio de Relic: https://gr.inc/releases/relic
- Demo ChatY2K: https://chaty2k.com
- API de General Reasoning: https://platform.gr.inc
- Web del autor: https://gr.inc
