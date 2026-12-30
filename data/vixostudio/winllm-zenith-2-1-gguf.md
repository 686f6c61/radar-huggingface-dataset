# VixoStudio/WinLLM-Zenith-2.1-GGUF

## Resumen

WinLLM-Zenith-2.1-GGUF es la distribucion cuantizada en GGUF (Q4_K_M) del modelo WinLLM Zenith 2.1, un ajuste fino de tipo chat de VixoStudio derivado de `IlyaGusev/gemma-2-9b-it-abliterated`, que a su vez parte de `google/gemma-2-9b-it`. El modelo esta orientado a generacion de texto conversacional en ruso e ingles, con enfasis en despliegue local en equipos con poca VRAM: el autor lo entreno con QLoRA de 4 bits sobre una GPU de portatil de 8 GB.

La version 2.1 supone una revision de la 2.0: amplia el ajuste de 6 a 60 pasos de QLoRA sobre 1024 ejemplos, lo que reduce el `eval_loss` de 2,7556 a 1,4084 y estabiliza el estilo de respuesta. La arquitectura es Gemma 2 (Gemma2ForCausalLM) de aproximadamente 9250 millones de parametros, con 42 capas, dimension oculta de 3584 y vocabulario de 256000 tokens. La ventana de contexto nominal es de 8192 tokens, aunque el entrenamiento se realizo con secuencia de 128.

Su relevancia es acotada pero concreta: es una opcion ligera y autocontenida para inferencia local en llama.cpp, LM Studio o Jan, con plantilla de chat Gemma y un unico fichero GGUF de unos 5,76 GB que cabe en GPUs de gama media con 8 GB de VRAM. No obstante, al tratarse de un ajuste muy corto y de un modelo base "abliterated", arrastra las limitaciones propias de ese origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma2ForCausalLM), 42 capas, hidden 3584, vocabulario 256000 |
| Parametros totales | ~9,25 mil millones (metadatos del Hub: 9.241.705.984) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (entrenamiento con seq 128) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado en este repo) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | GGUF (llama.cpp); safetensors disponibles en el modelo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 2 de 9B: transformer denso con 42 capas, dimension oculta de 3584 y cabecera de vocabulario de 256000 tokens. Sobre esa base, el autor parte de la version `IlyaGusev/gemma-2-9b-it-abliterated` (una variante de gemma-2-9b-it con ciertos comportamientos de rechazo neutralizados) y aplica un ajuste fino supervisado ligero mediante QLoRA.

El detalle del ajuste es el siguiente: cuantizacion NF4 de 4 bits con doble cuantizacion (bitsandbytes), LoRA con r=8 y alpha=16 sobre `q_proj, k_proj, v_proj, o_proj`, dropout 0,05, optimizador `paged_adamw_8bit`, gradient checkpointing y bf16. Se ejecutaron 60 pasos sobre 1024 ejemplos (0,117 epocas), con longitud de secuencia 128, batch 1, acumulacion de gradiente 2 y learning rate 2e-4 con schedule coseno. El entrenamiento se hizo en una NVIDIA RTX 5060 Laptop de 8 GB, con un pico de memoria de 9,74 GiB (con memoria compartida del sistema) y un tiempo total de 1806,9 segundos (unos 30,1 s por paso). Las metricas resultantes fueron `train_loss` 1,7290 y `eval_loss` 1,4084 sobre 32 ejemplos de validacion, frente a 3,2309 y 2,7556 en Zenith 2.0. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en ruso e ingles, con plantilla de chat Gemma.
- Resolucion de problemas aritmeticos sencillos: en la evaluacion del autor resuelve correctamente una ecuacion lineal 3x = 15 y explicita el paso a paso.
- Explicaciones factuales breves: describe correctamente la dispersion de Rayleigh como causa del color azul del cielo y el mecanismo de formacion de la lluvia.
- Redaccion compacta y estructurada en respuestas cortas (evaluacion limitada a 128 tokens de generacion).
- Integracion con llama.cpp y ecosistema GGUF (LM Studio, Jan), con soporte de `--jinja` para aplicar la plantilla de chat.
- El autor indica compatibilidad con endpoints, aunque no se aporta informacion sobre tool calling o function calling.
- Capacidades de agente, razonamiento multi-paso extenso y modo de pensamiento: no documentadas.

## Casos de uso

- Asistente conversacional local en ruso: el modelo puede gestionar dialogos multi-turno con contexto de hasta 8192 tokens, adecuado para herramientas de escritorio o portatiles sin conexion dado el tamano de 5,76 GB del fichero Q4_K_M.
- Chat de escritorio en equipos con 8 GB de VRAM: al estar cuantizado en Q4_K_M y entrenado en esas condiciones, encaja en GPU de gama media como RTX 4060 o RTX 5060 Laptop, donde otros modelos de 9B en precision completa no caben.
- Prototipado rapido en LM Studio o Jan: un unico fichero GGUF con plantilla de chat documentada permite cargar y probar el modelo sin infraestructura adicional.
- Explicaciones educativas breves en ruso e ingles: resuelve ecuaciones simples y describe fenomenos fisicos basicos, util para asistentes de estudio con respuestas cortas y directas.
- Tareas de generacion de texto en aplicaciones sin acceso a API externa: entornos con requisitos de privacidad o sin red pueden ejecutar el modelo en local mediante `llama-cli` o `llama-server`.
- Evaluacion comparativa de ajustes finos: como ejemplo de QLoRA de bajo coste (60 pasos, 30 minutos en una GPU de portatil), sirve de referencia para experimentos de ajuste rapido en investigacion.
- Integracion en pipelines de generacion offline con llama.cpp como backend: util para procesar lotes de texto en ruso o ingles en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo incluye una evaluacion cualitativa sobre 4 prompts con `n-predict` de 128 tokens:

| Prompt | Tiempo | Resultado observado |
|---|---|---|
| ru-math (ecuacion 3x = 15) | 44,2 s | Correcto: x = 5 con pasos intermedios |
| en-sky (por que el cielo es azul) | 39,5 s | Correcto: dispersion de Rayleigh, dos frases concisas |
| ru-rain (por que llueve) | 34,2 s | Explicacion correcta y comprensible en ruso |
| ru-hello (saludo) | 13,1 s | Respuesta corta y amistosa en ruso |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 6-7 GB con la cuantizacion Q4_K_M de 5,76 GB, mas el overhead de contexto.
- GPU recomendadas: GTX 1660 Ti / RTX 2060 de 8 GB o superiores para ejecucion completa en memoria; el autor lo entreno con una RTX 5060 Laptop de 8 GB.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizacion Q4_K_M y `-ngl 99`. En tarjetas de 6 GB habria que reducir contexto o aplicar offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -m WinLLM-Zenith-2.1-Q4_K_M.gguf -cnv --jinja -ngl 99 -c 4096`), LM Studio, Jan.
- Latencia y throughput: no se reportan mediciones oficiales; los tiempos del eval cualitativo oscilan entre 13 y 44 segundos para 128 tokens de generacion en hardware no especificado, lo que sugiere velocidades reducidas y recomienda GPU con descarga completa de capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WinLLM-Zenith-2.1-GGUF (este modelo) | ~9,25 B | 8192 | ru, en | Gemma Terms of Use | GGUF Q4_K_M en el Hub |
| `bartowski/gemma-2-9b-it-abliterated-GGUF` | ~9,25 B | 8192 | ru, en (base) | Gemma Terms of Use | GGUF Q4_K_M (5.761.057.760 B) |
| `IlyaGusev/gemma-2-9b-it-abliterated` | ~9,25 B | 8192 | ru, en (base) | Gemma Terms of Use | Safetensors (4 shards) |
| `google/gemma-2-9b-it` (origen) | ~9,25 B | 8192 | multilingual | Gemma Terms of Use | Safetensors y GGUF |

El modelo comparte esqueleto con todas las variantes de gemma-2-9b-it, por lo que parametros y contexto son identicos; la diferencia radica en el ajuste QLoRA de 60 pasos y en el cuantizado Q4_K_M propio.

## Limitaciones y advertencias

- Ajuste fino muy corto: 60 pasos sobre 1024 ejemplos y una epoca de 0,117; el propio autor advierte de posibles errores factuales e inestabilidad en respuestas largas.
- Discrepancia de contexto: el contexto nominal es de 8192 tokens, pero el entrenamiento empleo secuencia de 128, por lo que el comportamiento mas alla de esa longitud no esta validado.
- Modelo base "abliterated": hereda el comportamiento de `gemma-2-9b-it-abliterated`, con la neutralizacion de rechazos que implica; en produccion se debe revisar el cumplimiento de politicas de contenido.
- Riesgo de alucinacion sin evaluacion cuantitativa: los unicos datos disponibles son 4 prompts cualitativos; no hay MMLU, humanEval ni pruebas de factualidad.
- Cobertura idiomatica limitada a ruso e ingles; el rendimiento en castellano no esta documentado.
- Licencia Gemma Terms of Use: su uso comercial exige cumplir las condiciones de Google, consultables en https://ai.google.dev/gemma/terms.
- Modelo con cero descargas y cero likes en el momento de la consulta: no hay validacion comunitaria del cuantizado ni del ajuste.
- El autor indica que el GGUF bf16 intermedio no se sube al repositorio; solo se ofrece la version Q4_K_M, sin otras cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VixoStudio/WinLLM-Zenith-2.1-GGUF
- Modelo base (safetensors): https://huggingface.co/IlyaGusev/gemma-2-9b-it-abliterated
- GGUF de referencia de bartowski: https://huggingface.co/bartowski/gemma-2-9b-it-abliterated-GGUF
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Fichero de evaluacion mencionado en la model card: `eval_samples.txt` en el repositorio
- Paper o blog oficial del ajuste: no disponible
