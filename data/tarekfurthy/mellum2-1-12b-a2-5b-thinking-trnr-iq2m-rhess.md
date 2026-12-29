# tarekfurthy/Mellum2.1-12B-A2.5B-Thinking-trnr-IQ2M-rhess

## Resumen

Mellum2.1-12B-A2.5B-Thinking-trnr-IQ2M-rhess es una cuantizacion GGUF en formato IQ2_M del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, una arquitectura MoE de 12,15 mil millones de parametros totales con aproximadamente 2,5 mil millones de parametros activos. La publica el usuario tarekfurthy como reemplazo directo ("drop-in replacement") del archivo IQ2_M estandar, manteniendo exactamente el mismo tamano de 5,3997 GB para poder cargarse en llama.cpp sin parches ni cambios en la configuracion.

La innovacion de esta version es la recodificacion de 48 tensores expertos IQ2_S (gate/up, capas 0-27) mediante un codificador Hessian enrutado por experto, con ponderacion de activaciones a partir de 48 trazas de prompt y 16 fragmentos de calibracion de WikiText-2. El resultado declarado por el autor es una perplejidad un 4,1% inferior a la del control estandar al mismo tamano, y una divergencia KL respecto al modelo en fp16 reducida de 0,1758 a 0,1419 en la variante completa IQ2_S.

Es relevante porque ilustra una linea de trabajo practica: mejorar la calidad de cuantizaciones de 2 bits de modelos MoE sin aumentar el peso en disco ni requerir actualizaciones del runtime, lo que permite desplegar modelos de 12B en entornos con memoria muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en transformer; arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | 12.149.923.072 (segun metadatos del Hub) |
| Parametros activos | Aproximadamente 2,5B (segun el nombre del modelo base: A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ2_M, con 48 tensores expertos IQ2_S y 6 tensores IQ3_S y 2 IQ4_XS heredados del archivo estandar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de ~12B parametros totales con ~2,5B activos, lo que permite rendimiento cercano a un modelo denso de menor tamano con un coste de memoria mucho mayor. El archivo distribuido no reentrena el modelo: recodifica los pesos cuantizados existentes. En concreto, los 6 tensores IQ3_S y los 2 IQ4_XS se conservan del archivo estandar, y solo los 48 tensores expertos IQ2_S (gate/up, capas 0-27) se regeneran.

La recodificacion usa un encoder "routed-Hessian" por experto: calcula un Hessian ponderado por activaciones a partir de 48 trazas de prompt y 16 fragmentos de calibracion de WikiText-2, aplica shrinkage hacia la diagonal de cada capa con n0=1024 y utiliza retroalimentacion de error tipo GPTQ dentro de cada bloque de 256 columnas. El requisito de compatibilidad es importante: el archivo se carga en llama.cpp estandar sin aplicar parches.

## Capacidades

- Generacion de texto conversacional en formato GGUF: la etiqueta `conversational` indica formato de chat compatible.
- Modo de razonamiento "thinking" heredado del modelo base (Mellum2.1-12B-A2.5B-Thinking). La model card mide "thinking termination" (capacidad de cerrar el bloque de razonamiento) sobre 24 prompts a temperatura 0.
- Capacidades derivadas del modelo MoE base (codigo, matematicas, razonamiento) no estan documentadas de forma explicita en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agentes y multi-step reasoning: no disponibles en la informacion.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Despliegue en servidores con presupuesto de memoria por debajo de 8 GB: al ocupar 5,4 GB en IQ2_M, permite cargar un MoE de 12B totales en GPU de consumo de 8 GB o en portatiles con 16 GB de RAM, cosa impracticable con el modelo en fp16.
- Sustitucion directa en pipelines existentes de llama.cpp: como el archivo se carga sin parches y tiene identico tamano, se puede intercambiar el archivo de pesos en produccion sin tocar flags ni dependencias, obteniendo la mejora declarada de perplejidad.
- Asistentes conversacionales con modo de razonamiento en entornos de bajo recurso: el modelo conserva el comportamiento "thinking" del base, adecuado para respuestas en varios pasos en hardware modesto, siempre que se controle el presupuesto de tokens de razonamiento.
- Prototipado e investigacion de modelos MoE sin acceso a infraestructura: investigadores que quieren evaluar el comportamiento de un MoE de 12B/2,5B activos en local pueden hacerlo con un archivo de 5,4 GB.
- Comparacion de tecnicas de cuantizacion: el archivo sirve como punto de reproducibilidad para validar el enfoque de Hessian enrutado por experto frente a la cuantizacion estandar, usando los mismos benchmarks del autor (WikiText-2, KL a fp16, terminacion de thinking).
- Despliegue en edge o embebido con llama.cpp: la ausencia de dependencias adicionales y el bajo peso lo hacen apto para aplicaciones locales con interfaz conversacional.

## Benchmarks y rendimiento

| Metrica | IQ2_M estandar | Este archivo (trnr IQ2_M rhess) |
|---|---|---|
| Tamano | 5.3997 GB | 5.3997 GB |
| Perplejidad llama.cpp (WikiText-2 test, -c 512, 20 chunks) | 13.2686 +/- 0.573 | 12.7228 +/- 0.553 |
| Terminacion de thinking (24 prompts, temp 0, 768 tokens) | 22/24 | 21/24 |
| KL a fp16, variante IQ2_S de modelo completo | 0.1758 | 0.1419 |
| KL por capa, formato de bloque IQ2_S equivalente | 0.01236 / 0.01187 | 0.00821 / 0.00806 |

Las mediciones son las declaradas por el autor, con el mismo binario, flags y datos que el control estandar. La perplejidad es aproximadamente un 4,1% inferior; la terminacion de thinking se degrada en un prompt, dentro del ruido segun el autor. No se aportan resultados de benchmarks tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada de inferencia: en torno a 6-7 GB con el archivo de 5,4 GB cargado y contexto corto; la memoria KV escala con la longitud de contexto, que no esta documentada.
- GPU recomendadas: GPUs consumer de 8 GB o mas; para contexto largo, GPUs de 12-16 GB. No se recomienda descartar capas porque el cuantizado a 2 bits sugiere presupuesto objetivo bajo.
- Cabe en GPU consumer: si, en tarjetas de 8 GB y superiores.
- Opciones de despliegue: llama.cpp (soporte nativo sin parches, confirmado por el autor). La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints remotos compatibles con Hugging Face. vLLM, TGI u Ollama no se mencionan de forma explicita en la informacion disponible.
- Latencia y throughput: no disponibles. No se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia |
|---|---|---|---|---|
| Este archivo (GGUF IQ2_M rhess) | 12.15B totales / ~2.5B activos | no disponible | Perplejidad WikiText-2 12.7228; KL 0.1419 | Apache 2.0 |
| IQ2_M estandar de JetBrains/Mellum2.1-12B-A2.5B-Thinking | 12.15B totales / ~2.5B activos | no disponible | Perplejidad 13.2686; KL 0.1758 | Apache 2.0 |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking (fp16/bf16) | 12.15B totales / ~2.5B activos | no disponible | no disponible | Apache 2.0 |

Alternativas de otros autores del mismo tamano o categoria no se han documentado en la informacion disponible.

## Limitaciones y advertencias

- Cuantizacion agresiva a ~2 bits: la perdida de calidad respecto al original es no trivial (perplejidad WikiText-2 de 12,7 frente a un modelo fp16 cuya perplejidad no se publica); se recomienda validar en la tarea objetivo.
- El propio autor reporta una menor tasa de terminacion de thinking (21/24 frente a 22/24); con contexto largo y en modo de razonamiento puede requerir control externo del presupuesto de tokens.
- La calibracion usa un corpus muy pequeno (48 trazas de prompt y 16 fragmentos de WikiText-2), por lo que la calidad numerica puede degradarse en dominios alejados de ese corpus.
- No hay datos de idiomas soportados: el rendimiento en castellano no esta verificado y deberia medirse antes de usarlo en produccion.
- No hay datos de longitud de contexto, sesgos, seguridad ni evaluaciones de alucinacion; el modelo hereda los riesgos del base.
- Licencia Apache 2.0 en este archivo; conviene verificar las condiciones del modelo base de JetBrains y de los datos de entrenamiento antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion de terceros ni revision independiente de los resultados declarados.

## Enlaces

- Hugging Face (este archivo): https://huggingface.co/tarekfurthy/Mellum2.1-12B-A2.5B-Thinking-trnr-IQ2M-rhess
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
