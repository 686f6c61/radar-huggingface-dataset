# Victor9944/lab21-qwen3-0.6b-logix-gguf

## Resumen

Lab21-Qwen3-0.6B-LogiX es un ajuste fino por LoRA del modelo Qwen3-0.6B de Alibaba, desarrollado por el usuario Victor9944 en el contexto del laboratorio "AI in Action LAB 21". El objetivo del modelo es especializar un modelo base muy pequeno en tareas de tool calling (llamada a funciones) estructuradas, un caso de uso en el que los modelos de menos de mil millones de parametros suelen fallar de forma sistematica. El ajuste se ha fusionado en los pesos base y se distribuye exclusivamente en formato GGUF para su uso con llama.cpp.

La relevancia del modelo es doble. Por un lado, demuestra que un ajuste LoRA muy ligero (10 millones de parametros entrenables, 130 pasos) puede transformar el comportamiento de un modelo de 0,6B en una tarea concreta: el pass^k en tareas de tool calling pasa de 0,27 con el modelo base y prompting few-shot a 1,00 con el adaptador en zero-shot. Por otro, el modelo incluye una advertencia operativa critica: es necesario desactivar el modo de razonamiento de Qwen3 mediante el parametro `enable_thinking: false`, ya que en caso contrario el rendimiento cae a aproximadamente 0,20.

Se trata de un modelo experimental, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin informacion sobre idiomas soportados. Su interes es principalmente como prueba de concepto de destilacion de comportamiento en modelos diminutos y como ejemplo de evaluacion in-distribution.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Qwen3-0.6B), ajuste LoRA all-linear fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del base Qwen3-0.6B; no confirmada en la model card) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (publicados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (generado con llama.cpp b12977) |
| Parametros entrenables (LoRA) | 10.092.544 |
| Configuracion LoRA | r=16, alpha=32, dropout 0.05, all-linear |
| Tamano del repo | 2,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso de aproximadamente 596 millones de parametros. Sobre el se aplico un ajuste LoRA con rango 16, alpha 32, dropout 0.05 y aplicacion a todas las capas lineales, lo que resulta en 10.092.544 parametros entrenables. El entrenamiento uso learning rate 2e-4 con scheduler coseno, una epoca (130 pasos), batch efectivo de 8, longitud maxima de 1536 tokens, semilla 21 y precision bf16. Posteriormente el adaptador se fusiono en los pesos base y se convirtio a GGUF con llama.cpp b12977.

Los datos de entrenamiento son trazas sinteticas de tool calling generadas para el laboratorio LogiX, sin datos reales de usuarios. Un detalle tecnico destacable es que la perdida se calculo unicamente sobre el bloque final `<tool_call>...</tool_call><|im_end|>` de cada decision, lo que supone solo el 3,1% de los tokens supervisados. Esta eleccion concentra el aprendizaje en la estructura de la llamada a herramienta y no en el texto de razonamiento previo. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline text-generation, tag conversational).
- Tool calling estructurado: emision de bloques `<tool_call>...</tool_call>` con el formato de plantilla de Qwen3.
- Ejecucion en modo zero-shot de tareas de seleccion y construccion de llamadas a herramientas, segun los resultados del autor.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp / llama-server mediante `--jinja`.
- Soporte de modo thinking heredado de Qwen3, aunque el autor recomienda desactivarlo para esta tarea.
- Capacidades multilingues: no disponibles (no declaradas).
- No se documentan capacidades de vision, audio, codigo general ni matematicas mas alla de lo que aporte el modelo base.

## Casos de uso

- Enrutamiento de llamadas a funciones en agentes ligeros: el modelo puede decidir que herramienta invocar y con que argumentos en un bucle de agente, con un coste computacional minimo al tener menos de 600 millones de parametros.
- Despliegue en el borde o en dispositivos con recursos limitados: al caber en cuantizacion Q4_K_M en unos 400 MB, es viable en CPUs, Raspberry Pi o moviles para asistentes locales con acceso a herramientas.
- Clasificacion y extraccion de intenciones con salida estructurada: el ajuste supervisa solo el bloque de llamada, lo que lo hace adecuado para generar JSON de acciones a partir de lenguaje natural.
- Prototipado rapido de pipelines de tool calling: sirve como sustituto barato de modelos mayores durante el desarrollo de orquestadores, antes de escalar a modelos mas capaces.
- Filtrado o preprocesado en cascada: usar este modelo como primera etapa para resolver llamadas sencillas y derivar solo los casos ambiguos a un modelo mayor, reduciendo coste y latencia.
- Investigacion sobre destilacion de comportamiento: util como referencia reproducible de como un LoRA de 10M de parametros puede especializar un modelo de 0,6B en una tarea concreta con datos sinteticos.
- Educacion y demos de tool calling: el tamano reducido y el formato GGUF facilitan ejecutarlo en portatiles para demostraciones sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 30 tareas de desarrollo retenidas (k=3), con llama-server `--jinja` y thinking desactivado:

| Modelo / fichero | Tool pass^k | SQL pass^k (regresion) | pass^1 |
|---|---|---|---|
| Base Qwen3-0.6B, mejor prompt few-shot | 0,27 | 0,18 | no disponible |
| Adaptador LoRA (zero-shot) | 1,00 | 0,42 | no disponible |
| n21-f16.gguf | 1,00 | no disponible | 1,00 |
| n21-Q8_0.gguf | 1,00 | no disponible | 1,00 |
| n21-Q4_K_M.gguf | 0,93 | no disponible | 0,98 |

Advertencia del autor: las tareas de desarrollo pertenecen a las mismas 6 familias que las de entrenamiento, por lo que los resultados son in-distribution y no deben interpretarse como capacidad de generalizacion. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en F16, 640 MB en Q8_0 y 400 MB en Q4_K_M (tamanos de fichero publicados; el consumo real anade overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM libre es suficiente; tambien funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas (GTX 1050 Ti en adelante, RTX 20/30/40, integradas con suficiente memoria compartida).
- Opciones de despliegue: llama.cpp y llama-server con `--jinja` (metodo validado por el autor), Ollama y otros frontends basados en llama.cpp. vLLM y TGI no estan documentados para este repositorio GGUF.
- Latencia y throughput: no disponibles. Por el tamano del modelo, se espera inferencia en decenas de tokens por segundo en CPU moderna y muy superior en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|
| Lab21-Qwen3-0.6B-LogiX | 596M | no disponible | Especializado (pass^k 1,00 in-distribution) | no disponible | GGUF |
| Qwen3-0.6B (base) | 596M | no disponible | Generico (pass^k 0,27 con few-shot) | Apache 2.0 (segun el modelo base) | safetensors, GGUF |
| Qwen2.5-0.5B-Instruct | ~494M | 32K (segun documentacion del modelo) | Generico | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M-Instruct | ~360M | no disponible | Limitado | Apache 2.0 | safetensors, GGUF |

La comparativa directa con el modelo base es la mas informativa: el ajuste mejora el pass^k de 0,27 a 1,00 en las mismas tareas, aunque con la salvedad de que la evaluacion es in-distribution. Frente a otros modelos pequenos de proposito general, este destaca solo en tool calling estructurado y no en capacidades generales.

## Limitaciones y advertencias

- Evaluacion in-distribution: las tareas de test comparten familias con las de entrenamiento, por lo que el pass^k de 1,00 no garantiza generalizacion a dominios nuevos.
- Dependencia critica del flag `enable_thinking: false`: sin el, el modelo entra en modo thinking y el pass^k cae a aproximadamente 0,20.
- Datos de entrenamiento sinteticos: el comportamiento aprendido puede no cubrir la variedad y ruido de trazas reales de usuarios.
- Posible olvido catastrofico: la regresion en SQL pass^k (0,42 frente a 0,18 del base, pero lejos de 1,00) sugiere que el ajuste mejora una tarea a costa de no consolidar otras.
- Licencia no declarada: no hay garantia explicita de uso comercial; debe verificarse con el autor antes de cualquier despliegue en produccion.
- Idiomas no declarados: se desconoce el soporte multilingue real mas alla del que herede Qwen3-0.6B.
- Modelo con cero descargas y cero likes: no hay validacion externa ni reportes de terceros sobre su comportamiento.
- Riesgo de alucinacion en argumentos de herramientas: al supervisarse solo el bloque de llamada, el modelo puede generar nombres de funcion o parametros plausibles pero incorrectos.
- Longitud de contexto no confirmada en la model card: no debe asumirse la ventana del modelo base sin verificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Victor9944/lab21-qwen3-0.6b-logix-gguf
- Adaptador LoRA original: https://huggingface.co/Victor9944/lab21-qwen3-0.6b-logix-lora
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- llama.cpp (conversor y servidor usado): https://github.com/ggml-org/llama.cpp
