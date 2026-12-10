# roman220220/LFM2.5-2.6B-GGUF-jang-imatrix

## Resumen

LFM2.5-2.6B-GGUF-jang-imatrix es una cuantizacion GGUF del modelo LFM2.5-2.6B de Liquid AI, un modelo de razonamiento "on-device" de 2.697 millones de parametros. La publica el usuario roman220220 (IPSupport), no Liquid AI. El modelo base emplea una arquitectura hibrida: 22 de sus 30 capas usan convoluciones cortas con compuerta (gated short convolutions) y las 8 restantes usan atencion completa GQA con QK-layernorm. Este GGUF aplica una asignacion de bits no uniforme (JANG-mixed) sobre la base Q4_K_M, con una importance matrix calculada sobre un corpus amplio.

El objetivo de esta release es ofrecer una version de 1,87 GB que preserve mejor las capas criticas (atencion completa y embeddings) a Q8_0, las proyecciones de las convoluciones a Q6_K y el feed-forward a Q4_K_M, frente a un Q4_K_M estandar. El resultado es un modelo que cabe holgadamente en GPUs de consumo y en CPU, pensado para ejecucion local en llama.cpp, Ollama y LLMTray.

Es relevante ahora porque los modelos pequenos con capacidad de razonamiento y tool calling estan desplazando parte de la inferencia a entornos locales, y esta cuantizacion demuestra que es posible reducir de 5,40 GB (F16) a 1,87 GB con una perplexity en wikitext-2 practicamente equivalente (37,65 frente a 41,72 en F16, dentro de los margenes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 22 capas de convolucion corta con compuerta + 8 capas de atencion completa GQA con QK-layernorm (30 capas) |
| Parametros totales | 2.697.198.592 (2,7 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con mezcla JANG: Q8_0 (atencion completa y embeddings), Q6_K (proyecciones de convolucion), Q4_K_M (feed-forward), F32 (kernels de convolucion y normas) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp), con Modelfile para Ollama |

## Arquitectura y entrenamiento

La arquitectura del modelo base LFM2.5-2.6B es hibrida. De las 30 capas, 22 implementan convoluciones cortas con compuerta (gated short convolutions) con kernels de 3 taps, y las 8 restantes son capas de atencion completa con GQA y QK-layernorm. Los embeddings estan atados (tied) a la cabeza de salida. Esta combinacion busca reducir el coste computacional de la atencion en secuencias largas manteniendo capacidad de modelado.

Sobre el entrenamiento del modelo base no se aporta informacion en esta model card: no se detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La model card de esta cuantizacion se centra en el proceso de cuantizacion: se calculo una importance matrix con `llama-imatrix` sobre 200 chunks de `calibration_datav3` de bartowski (codigo, prosa, hechos y multilingue) en una RTX 4090, y se aplico una asignacion de precision por tipo de tensor mediante `llama-quantize --tensor-type`. La innovacion tecnica destacable es precisamente ese reparto no uniforme de bits, que dedica mas precision a las capas de atencion y a los embeddings y menos al feed-forward.

## Capacidades

- Generacion de texto conversacional: el modelo es de tipo chat y su plantilla abre etiquetas think, por lo que razona antes de responder.
- Razonamiento explicito: el autor indica que "siempre razona antes de responder" mediante etiquetas think gestionadas por la plantilla de chat.
- Tool calling / function calling: la model card menciona que la plantilla jinja del modelo puede emitir tokens de tool-call, aunque advierte de posibles fugas de tokens como texto plano en Ollama.
- Ejecucion local en CPU y GPU: compatible con llama.cpp (`--jinja`), Ollama y LLMTray en Windows (x64 y ARM64) y macOS (version MLX separada).
- API compatible con OpenAI a traves de LLMTray.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Asistente de razonamiento local en portatil: con 1,87 GB, el modelo se ejecuta en CPU o en una GPU integrada, permitiendo un asistente conversacional que razona paso a paso sin enviar datos a la nube.
- Servicio de API compatible con OpenAI en estacion de trabajo: mediante LLMTray o `llama-server --jinja`, se puede exponer un endpoint local para que aplicaciones y agentes de codigo consuman el modelo sin latencia de red.
- Automatizacion de tareas de codigo en local: el corpus de calibracion incluye codigo y el modelo soporta plantilla de chat con tool calling, lo que permite integrarlo en flujos de edicion y revision de repositorios con agentes locales.
- Prototipado rapido de agentes multi-paso: el modo de razonamiento previo a la respuesta facilita cadenas de pasos con verificacion intermedia en entornos de desarrollo sin GPU dedicada.
- Despliegue en hardware modesto para demos y pruebas: al caber en 2 GB de pesos, se puede distribuir junto a una aplicacion de escritorio y ejecutarse en equipos con 8 GB de RAM.
- Filtrado y clasificacion de texto con contexto conversacional: su naturaleza de chat y su bajo coste de inferencia lo hacen adecuado para tareas de extraccion y resumen por lotes en local.
- Educacion e investigacion: permite estudiar el comportamiento de un modelo hibrido convolucion-atencion cuantizado sin necesidad de infraestructura de datacenter.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la perplexity en wikitext-2 test (40 chunks de 512 tokens, `llama-perplexity`):

| Modelo | Tamano | PPL (wikitext-2) |
|---|---|---|
| F16 | 5,40 GB | 41,72 ± 1,65 |
| Este GGUF (Q4_K_M jang) | 1,87 GB | 37,65 ± 1,46 |

El autor senala que el valor inferior del cuantizado frente a F16 esta dentro de los margenes combinados y que wikitext no es el dominio de entrenamiento del modelo, por lo que la diferencia se considera ruido. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9-2,5 GB para los pesos en este GGUF; con contexto y cache KV, entre 3 y 4 GB para ventanas moderadas.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el autor genero la importance matrix en una RTX 4090, pero no es necesaria para inferencia.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida; tambien en Apple Silicon mediante la version MLX.
- Opciones de despliegue: llama.cpp (`llama-server -ngl 99 --jinja`), Ollama (con el Modelfile incluido), LLMTray en Windows y macOS, y backend Arc/CPU de llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de despliegue: en Ollama no hay RENDERER/PARSER dedicado para LFM2; si los tokens de razonamiento o de tool-call se filtran como texto, el autor recomienda usar llama.cpp con `--jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-2.6B-GGUF-jang-imatrix (este) | 2,7 B | no disponible | lfm1.0 | GGUF | Cuantizacion mixta de 1,87 GB con imatrix |
| LiquidAI/LFM2.5-2.6B (base) | 2,7 B | no disponible | lfm1.0 | safetensors/bf16 | Modelo original de Liquid AI, 5,39 GB en bf16 |
| roman220220/LFM2.5-2.6B-gptq-mlx-jang | 2,7 B | no disponible | lfm1.0 | GPTQ/MLX | Version para macOS con correccion Hessian de GPTQ |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; se remite a la model card de LiquidAI/LFM2.5-2.6B, cuyas limitaciones aplican sin cambios.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; no se aportan evaluaciones de factualidad.
- Idiomas soportados no especificados: el corpus de calibracion es multilingue, pero no se garantiza un rendimiento uniforme por idioma.
- Longitud de contexto no documentada en esta ficha; conviene consultar la model card del modelo base antes de disenar flujos con contexto largo.
- Licencia lfm1.0: es una licencia propia de Liquid AI, no una licencia open source estandar; es necesario revisar sus terminos antes de uso comercial.
- En Ollama pueden filtrarse como texto los tokens de razonamiento o de tool-call por falta de RENDERER/PARSER dedicado; se recomienda llama.cpp con `--jinja` para produccion.
- Esta cuantizacion no incorpora la correccion Hessian de GPTQ; su comportamiento puede diferir de la version GPTQ/MLX del mismo modelo.
- El rendimiento medido en perplexity sobre wikitext-2 no es representativo del dominio conversacional del modelo.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/roman220220/LFM2.5-2.6B-GGUF-jang-imatrix
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Version GPTQ/MLX del mismo autor: https://huggingface.co/roman220220/LFM2.5-2.6B-gptq-mlx-jang
- Pipeline de cuantizacion: https://github.com/rromenskyi/quant-ternary
- LLMTray para Windows: https://github.com/ipsupport-llc/llmtray-windows
- LLMTray (web oficial): https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- LLMTray en Microsoft Store: https://apps.microsoft.com/detail/9NPT1456KS29
