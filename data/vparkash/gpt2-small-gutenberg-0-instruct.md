# vparkash/gpt2-small-gutenberg.0.instruct

## Resumen

gpt2-small-gutenberg.0.instruct es un ajuste fino por instrucciones del modelo base vparkash/gpt2-small-gutenberg.0, una variante de GPT-2 Small entrenada sobre el corpus Project Gutenberg. Lo desarrolla el usuario vparkash y se publica en Hugging Face bajo licencia MIT. El modelo resuelve un problema acotado: dotar a un GPT-2 Small de capacidad basica de seguimiento de instrucciones y de un mecanismo de inyeccion de herramienta para evaluar expresiones matematicas mediante una calculadora externa.

Tecnicamente es un transformer decoder-only de la familia GPT-2, con 163.043.328 parametros totales (124 millones del modelo original mas los embeddings de los tokens especiales anadidos). Mantiene la tokenizacion BPE de GPT-2 ampliada con cuatro tokens especiales para el bucle de llamada a herramienta. El contexto maximo es el nativo de GPT-2 Small, 1024 tokens.

Su relevancia es fundamentalmente didactica y de investigacion: es un ejemplo minimo y reproducible de como implementar tool calling mediante tokens de control en un modelo pequeno, sin depender de APIs propietarias. No esta pensado para produccion ni para tareas generales de razonamiento, sino como banco de pruebas de tecnicas de instruction tuning y de integracion de herramientas en modelos de baja capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 Small) |
| Parametros totales | 163.043.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto nativo de GPT-2 Small) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantificable a 8/4 bits con herramientas estandar) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 Small: 12 capas transformer con atencion multi-cabeza causal, 12 cabezas de atencion, dimension de embedding de 768 y 124 millones de parametros en el cuerpo del modelo. Sobre esa base, el autor anade cuatro tokens especiales al vocabulario original de 50.257 tokens: `<calc>` (id 50257), `</calc>` (id 50258), `<result>` (id 50259) y `</result>` (id 50260), lo que eleva el total a 163.043.328 parametros al ampliar la matriz de embeddings.

El modelo base se entreno sobre el corpus Project Gutenberg, segun indica el identificador del repositorio. Sobre esa base se aplica un ajuste fino por instrucciones para obtener capacidad basica de seguimiento de ordenes y el formato de inyeccion de calculadora. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset de instrucciones ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles. El modelo sigue la plantilla de chat ALPACA. La innovacion tecnica destacable es el bucle de inferencia con parada controlada: la generacion se detiene al producir `</calc>`, se evalua la expresion contenida entre las etiquetas y se reinyecta el resultado entre `<result>` y `</result>` antes de reanudar la generacion.

## Capacidades

- Generacion de texto basica en ingles con seguimiento limitado de instrucciones.
- Inyeccion de herramienta calculadora mediante tokens especiales: el modelo emite `<calc>expresion</calc>` y el orquestador externo evalua y devuelve el resultado entre `<result>...</result>`.
- Soporte de plantilla de chat ALPACA para formatear turnos de instruccion.
- Razonamiento aritmetico delegado a la herramienta externa, no calculado internamente.
- Capacidad multilingue: solo ingles.
- No dispone de modo de razonamiento extendido, vision, audio ni soporte nativo de function calling multiple.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla del bucle unico de calculadora.

## Casos de uso

- Prototipado de bucles de tool calling: sirve para validar la logica de parada por token especial, extraccion de expresiones y reinyeccion de resultados en un pipeline propio, con un coste computacional minimo.
- Docencia e investigacion sobre instruction tuning: permite estudiar como un GPT-2 Small responde a ajuste fino por instrucciones y comparar con el modelo base sin ampliar.
- Pruebas de integracion de plantillas ALPACA: util para verificar que un orquestador formatea correctamente prompts de instruccion antes de migrar a modelos mayores.
- Evaluacion de cuantizacion y despliegue ligero: por su tamano, permite medir latencia y throughput en CPU y GPU de gama baja antes de escalar a modelos de mayor tamano.
- Generacion de texto corto en ingles para tareas de relleno o demostracion, con expectativas de calidad limitadas a un modelo de 124 millones de parametros.
- Banco de pruebas de seguridad y alucinacion: al ser un modelo pequeno con contexto de 1024 tokens, es adecuado para estudiar fallos de seguimiento de instrucciones y desviaciones en contextos largos de forma controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,65 GB de pesos mas overhead de activaciones; en fp16 alrededor de 0,33 GB.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1650 o una RTX 3060, y tambien en CPU.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Opciones de despliegue: transformers, text-generation-inference (el repo incluye la etiqueta endpoints_compatible), llama.cpp y Ollama tras conversion a GGUF, y vLLM para servir en lote.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| vparkash/gpt2-small-gutenberg.0.instruct | 163 M | 1024 | MIT | Hugging Face | Ajuste por instrucciones con tool calling de calculadora |
| gpt2 (OpenAI) | 124 M | 1024 | MIT | Hugging Face | Base sin ajuste por instrucciones ni herramientas |
| vparkash/gpt2-small-gutenberg.0 | 124 M | 1024 | MIT | Hugging Face | Modelo base sobre Gutenberg, sin instrucciones |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face | Mayor capacidad y contexto, requiere mas recursos |

## Limitaciones y advertencias

- Modelo de 124 millones de parametros: la calidad de generacion y el seguimiento de instrucciones son limitados y no comparables con modelos de varios miles de millones.
- Contexto de solo 1024 tokens, insuficiente para conversaciones largas o documentos extensos.
- Solo entrenado en ingles; el rendimiento en castellano u otros idiomas sera deficiente.
- Riesgo elevado de alucinacion y de desviacion del formato de herramienta, especialmente fuera del dominio de entrenamiento.
- El bucle de calculadora depende de un orquestador externo que evalue la expresion; no hay garantia de que el modelo emita siempre las etiquetas correctas.
- Sesgos heredados del corpus Project Gutenberg, predominantemente literatura anglosajona historica, con posible infrarrepresentacion de registros contemporaneos.
- Licencia MIT permite uso comercial, pero la calidad y fiabilidad del modelo no lo hacen adecuado para produccion sin validacion exhaustiva.
- No se documentan datos de entrenamiento, evaluacion ni procesos de alineacion; la trazabilidad es minima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vparkash/gpt2-small-gutenberg.0.instruct
- Modelo base: https://huggingface.co/vparkash/gpt2-small-gutenberg.0
- Paper de GPT-2 (referencia de arquitectura): https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
- Repositorio de transformers: https://github.com/huggingface/transformers
- Corpus Project Gutenberg: https://www.gutenberg.org/
