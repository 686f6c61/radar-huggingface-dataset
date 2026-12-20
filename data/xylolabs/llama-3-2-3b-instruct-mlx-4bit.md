# Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit

## Resumen

Llama-3.2-3B-Instruct-MLX-4bit es una version cuantizada a 4 bits del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs en formato MLX para su ejecucion en Apple Silicon. El modelo original es un transformer decoder-only de 3.000 millones de parametros ajustado con instrucciones, disenado para generacion de texto y conversacion, con una ventana de contexto de 128K tokens en su version original (32K en la configuracion documentada para esta cuantizacion en Apple Silicon).

La relevancia de esta version radica en que reduce el peso del modelo a 1,850 GB en disco, lo que permite ejecutarlo en equipos Mac con 16 GB de memoria unificada manteniendo una fidelidad razonable frente a la referencia en BF16: divergencia KL media de 0,0376 en WikiText-2 con un 90,15 % de acuerdo top-1, y 0,0417 en chat con un 91,31 % de acuerdo top-1. Es una alternativa practica para desarrolladores que necesitan inferencia local en portatiles y equipos de sobremesa Apple sin GPU dedicada.

La cuantizacion se realizo con calibracion Hessian OBS a 4 bits y se evaluo con divergencia KL en BF16. El modelo se distribuye bajo la Llama 3.2 Community License y forma parte de una familia del mismo autor con variantes de 3, 6 y 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantizado a 4 bits en formato MLX |
| Parametros totales | 3B (modelo base); el recuento de parametros del repo no esta verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens en la configuracion documentada para Apple Silicon (128K en el modelo base original) |
| Tipos de cuantizacion | 4-bit (por debajo de 4,5 bpw) con calibracion Hessian OBS; familia disponible en 3, 4, 6 y 8 bits |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 3B Instruct, un transformer decoder-only con atencion por grupos (GQA) y ajuste por instrucciones. Esta publicacion no entrena un modelo nuevo: convierte los pesos de meta-llama/Llama-3.2-3B-Instruct (commit `0cb88a4f`) a MLX y los cuantiza a 4 bits mediante calibracion Hessian OBS (Optimal Brain Surgeon), un metodo de cuantizacion post-entrenamiento que minimiza el error de reconstruccion capa a capa usando informacion de segundo orden.

La evaluacion reportada mide divergencia KL media y acuerdo top-1 frente a la referencia en BF16 sobre WikiText-2, un conjunto de chat y prosa reservada. La version de 4 bits obtiene 0,0376 de KL y 90,15 % de acuerdo top-1 en WikiText-2, 0,0417 y 91,31 % en chat, y 0,0505 y 87,10 % en prosa reservada. La version de 8 bits del mismo autor alcanza 0,0013 de KL y 98,14 % de acuerdo top-1 en WikiText-2, lo que muestra el coste de fidelidad de bajar a 4 bits. No se documentan datos de entrenamiento, RLHF ni DPO en esta publicacion, ya que corresponden al modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruct.
- Razonamiento basico y respuesta a instrucciones en lenguaje natural.
- Generacion de codigo y tareas de programacion de complejidad moderada, heredadas del modelo base.
- Matematicas de nivel basico a intermedio.
- Capacidad multilingue heredada del modelo base (el modelo original de Llama 3.2 soporta varios idiomas, aunque la model card de esta cuantizacion no detalla la lista).
- No se documenta soporte de vision, audio, tool calling ni modo de razonamiento explicito en esta publicacion.
- Ejecucion local en Apple Silicon mediante `mlx_lm`, con una unica linea de comando para generar texto.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 16 GB de memoria unificada con contexto de 32K, lo que permite mantener conversaciones largas sin conexion a la nube y con baja latencia en portatiles Apple Silicon.
- Prototipado rapido de aplicaciones de chat: un desarrollador puede integrar el modelo con `mlx_lm` para validar prompts, flujos conversacionales y respuestas antes de pasar a un modelo mayor o a un despliegue en servidor.
- Generacion de codigo asistida en el editor: al ser un modelo instruct de 3B, puede completar funciones, explicar fragmentos y sugerir correcciones en tareas acotadas, ejecutandose localmente sin enviar codigo a servicios externos.
- Resumen y reescritura de documentos: con 32K de contexto puede procesar articulos, informes o hilos de correo de longitud media y producir resumenes o versiones reescritas en local.
- Educacion y demostraciones: sirve para ensenar conceptos de cuantizacion, inferencia local y evaluacion de fidelidad (divergencia KL, acuerdo top-1) con un modelo pequeno y reproducible.
- Clasificacion y extraccion de informacion en pipelines internos: el modelo puede etiquetar texto, extraer campos estructurados o generar respuestas a preguntas sobre documentos en entornos con requisitos de privacidad, al no requerir salida a red.
- Evaluacion comparativa de cuantizaciones: el mismo autor publica variantes de 3, 4, 6 y 8 bits, lo que permite medir en un Mac el compromiso entre memoria, velocidad y fidelidad antes de elegir una configuracion para produccion.

## Benchmarks y rendimiento

Datos de fidelidad frente a la referencia en BF16 publicados por el autor (divergencia KL media y acuerdo top-1):

| Modelo | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Prosa reservada KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (esta ficha) | 1,850 | 0,037574 | 90,15 % | 0,041731 | 91,31 % | 0,050510 | 87,10 % | - |
| Xylolabs MLX 8-bit | 3,414 | 0,001313 | 98,14 % | 0,001379 | 98,69 % | 0,001863 | 97,75 % | - |
| Xylolabs MLX 6-bit | 2,766 | 0,001929 | 97,65 % | 0,002904 | 97,80 % | 0,002717 | 96,71 % | 7/7 |
| Xylolabs MLX 3-bit | 1,680 | 0,097052 | 85,86 % | 0,104113 | 86,78 % | 0,112110 | 81,71 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite a BENCHMARKS.md para comparaciones ampliadas.

## Requisitos de hardware

- Memoria unificada: el repo ocupa 1,9 GB y el peso de la cuantizacion 4-bit es de 1,850 GB; con el overhead de MLX y la cache KV para 32K de contexto, el autor documenta encaje en equipos Mac con 16 GB de memoria unificada.
- Equipos recomendados por el autor: MacBook Air, Mac mini y MacBook Pro con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada, todos con contexto de 32K documentado.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato MLX esta pensado para Apple Silicon; para GPU NVIDIA habria que usar la version original en safetensors/GGUF.
- Despliegue: `mlx_lm.generate` o `mlx_lm` como libreria Python (comando de ejemplo en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta publicacion concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-MLX-4bit | 3B (4-bit) | 32K documentado | MLX safetensors | Llama 3.2 Community | Hugging Face (Xylolabs) |
| Xylolabs Llama-3.2-3B-Instruct-MLX-8bit | 3B (8-bit) | 32K documentado | MLX safetensors | Llama 3.2 Community | Hugging Face (Xylolabs) |
| meta-llama/Llama-3.2-3B-Instruct | 3B (BF16) | 128K | safetensors | Llama 3.2 Community | Hugging Face (Meta) |
| Xylolabs Llama-3.2-3B-Instruct-MLX-3bit | 3B (3-bit) | 32K documentado | MLX safetensors | Llama 3.2 Community | Hugging Face (Xylolabs) |

La variante de 8 bits del mismo autor es la alternativa directa cuando la memoria lo permite (3,4 GB frente a 1,85 GB) y mejora el acuerdo top-1 en WikiText-2 del 90,15 % al 98,14 %. El modelo original en BF16 ofrece el contexto completo de 128K pero requiere bastante mas memoria. No se dispone de datos para comparar con modelos de otros autores de tamano similar (p. ej. Qwen2.5-3B o Gemma 2 2B) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad medible: 90,15 % de acuerdo top-1 en WikiText-2 y 87,10 % en prosa reservada frente a BF16, con divergencia KL de 0,0376 y 0,0505 respectivamente.
- El contexto documentado para esta configuracion en Apple Silicon es de 32K tokens, inferior a los 128K del modelo base original.
- Al ser un modelo de 3B, su capacidad de razonamiento, matematicas y codigo es limitada en comparacion con modelos mayores; es propenso a errores en tareas complejas y a alucinaciones en hechos poco frecuentes.
- No se documentan sesgos especificos de esta cuantizacion; los sesgos del modelo base de Llama 3.2 siguen presentes.
- La licencia Llama 3.2 Community License impone condiciones de uso, incluida la politica de uso aceptable (USE_POLICY.md) y requisitos de atribucion ("Built with Llama"); es necesario revisar los terminos antes de uso comercial.
- El formato MLX limita el despliegue a Apple Silicon; para servidores con GPU NVIDIA o entornos x86 es necesario recurrir a otras distribuciones del modelo base.
- No hay datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta; las cifras de fidelidad no equivalen a rendimiento en tareas.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Variante 6-bit del mismo autor: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Variante 3-bit del mismo autor: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks ampliados: BENCHMARKS.md (referenciado en la model card, sin URL directa en la informacion disponible)
