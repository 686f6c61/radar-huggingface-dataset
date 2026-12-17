# sinamsv00/Luna-1-Lite-LoRA-Demo

## Resumen

Luna 1 Lite (Test 2) es un adaptador LoRA experimental sobre el modelo base Qwen/Qwen2.5-Coder-3B-Instruct de Alibaba Cloud, desarrollado por el usuario sinamsv00. Su objetivo es convertir un modelo de generacion de codigo de 3.000 millones de parametros en un agente de programacion que planifica brevemente antes de actuar, invoca herramientas de forma sensata y mantiene un conocimiento actualizado de librerias. Forma parte de una familia prevista de dos modelos, siendo Luna el pequeno y Quasar el mayor.

El adaptador se entrena con QLoRA de 4 bits (r=16, alpha=16) sobre un conjunto de datos propio muy reducido: 76 registros de entrenamiento y 14 de evaluacion. La model card advierte explicitamente de que se trata de una demo temprana para validar el pipeline de entrenamiento, no de un modelo terminado, y desaconseja su uso en produccion. Su relevancia radica en mostrar un formato agentico propio basado en etiquetas XML (`<plan>`, `<tools>`, `<tool_response>`) en lugar del token especial `<tool_call>`, que el modelo base no pudo aprender con un ajuste solo de LoRA.

La licencia es la Qwen Research License, restringida a uso no comercial de investigacion y evaluacion, lo que limita su aplicacion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-3B-Instruct) con adaptador LoRA |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA con r=16, alpha=16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | QLoRA 4-bit durante entrenamiento; inferencia en el dtype del modelo base (no se especifican cuantizaciones publicadas) |
| Idiomas soportados | Ingles (segun la model card); el modelo base soporta mas idiomas, pero el adaptador solo se entreno en ingles |
| Licencia | Qwen Research License (no comercial, solo investigacion y evaluacion) |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se descarga por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros orientado a codigo. El adaptador se entrena con QLoRA en 4 bits, rango 16 y alpha 16, durante 4 epocas con tasa de aprendizaje 2e-4, scheduler coseno y tamano de lote efectivo de 4. La perdida se calcula unicamente sobre los turnos del asistente. El entrenamiento se realizo con Unsloth y TRL en una GPU Colab T4 gratuita, con longitud maxima de 4096 tokens.

El conjunto de datos sinamsv00/Luna contiene 76 registros de entrenamiento y 14 de evaluacion, con los ejemplos etiquetados como `wasteful` excluidos. El fine-tune persigue tres comportamientos: planificacion breve antes de actuar, uso eficiente de herramientas y conocimiento actualizado de librerias (objetivo no alcanzado segun las limitaciones declaradas). Las herramientas vistas en entrenamiento son `read_file`, `write_file`, `list_dir`, `grep_search`, `run_tests` y `run_command`. El formato de salida usa ChatML con etiquetas `<plan>`, `<tools>` y `<tool_response>`, y no el token especial `<tool_call>` del modelo base, que no pudo aprenderse con un ajuste solo de LoRA.

## Capacidades

- Generacion de texto conversacional y de codigo en ingles, heredada del modelo base Qwen2.5-Coder-3B-Instruct.
- Planificacion explicita antes de actuar mediante la etiqueta `<plan>`.
- Invocacion de herramientas (tool calling) en formato JSON dentro de etiquetas `<tools>`, con seis herramientas definidas en entrenamiento.
- Razonamiento agentico de un solo turno: el modelo emite llamadas a herramientas, pero la aplicacion debe ejecutarlas y devolver los resultados en un turno `user` envuelto en `<tool_response>`.
- Soporte de conversaciones multi-turno mediante plantilla ChatML.
- Capacidad multilingue limitada al ingles en el adaptador (el modelo base soporta mas idiomas).
- No dispone de vision, audio, modo de razonamiento extendido ni capacidades multimodales.

## Casos de uso

- Prototipado de agentes de programacion en investigacion: sirve para validar pipelines de entrenamiento de agentes con QLoRA y formatos XML propios, dado su caracter de demo temprana.
- Experimentos academicos sobre planificacion previa a la accion: permite estudiar como un adaptador LoRA induce un comportamiento de planificacion explicita en un modelo de codigo pequeno.
- Evaluacion de formatos de tool calling alternativos: util para comparar el formato `<tools>` frente al token especial `<tool_call>` en modelos ajustados con LoRA.
- Generacion de llamadas a herramientas para tareas de lectura y busqueda en repositorios: el modelo emite llamadas a `read_file`, `list_dir` y `grep_search` que una aplicacion externa puede ejecutar en un entorno controlado.
- Demostraciones interactivas en Hugging Face Spaces: existe un Space asociado (Luna-1-Lite-Demo) para probar el comportamiento del adaptador sin infraestructura propia.
- Base para fine-tuning posterior: al ser un adaptador pequeno (0,1 GB de repo), puede servir como punto de partida para experimentos de investigacion con datasets mayores.

## Benchmarks y rendimiento

La model card reporta una evaluacion sobre 14 registros reservados, comparando el primer turno del asistente entre el modelo base y Test 2:

| Metrica | Base | Test 2 |
|---|---|---|
| El plan coincide con la referencia | 7% | 93% |
| Llama a una herramienta cuando se espera | 12% | 100% |
| La primera herramienta coincide con la referencia | 0% | 75% |
| El JSON de la llamada a herramienta parsea | 33% | 100% |

Advertencias del autor: la muestra es diminuta (un registro mueve la puntuacion 7 puntos o mas), el prompt de sistema lista las herramientas pero no el formato de llamada (lo que penaliza al modelo base en metricas dependientes de formato), las metricas no penalizan llamar a una herramienta cuando no se necesita, y las metricas de herramientas solo cuentan los registros aplicables. No es un benchmark general de codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3.000 millones de parametros en bfloat16 requiere aproximadamente 6-7 GB de VRAM; en cuantizacion 4-bit (GGUF o AWQ) puede bajar a unos 2-3 GB. El adaptador LoRA anade un consumo minimo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; para cuantizacion 4-bit basta con 4 GB. El entrenamiento se realizo en una T4 de Colab.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; en 4-bit puede ejecutarse en GPUs de 4-6 GB.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card), llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF, vLLM o TGI tras fusionar el adaptador. No se documentan despliegues especificos en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luna 1 Lite Test 2 (este) | 3B (base) + LoRA | 4096 tokens | Agente de codigo con planificacion y tool calling | Qwen Research (no comercial) | Hugging Face, demo en Space |
| Qwen2.5-Coder-3B-Instruct | 3B | 32.768 tokens (segun documentacion de Qwen) | Generacion de codigo e instrucciones | Qwen Research / Apache 2.0 segun variante | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 tokens (segun documentacion de Qwen) | Generacion de codigo e instrucciones | Qwen Research / Apache 2.0 segun variante | Hugging Face |
| CodeLlama-7B-Instruct | 7B | 16.384 tokens (segun documentacion de Meta) | Generacion de codigo e instrucciones | Llama 2 Community | Hugging Face |

Nota: los datos de contexto y licencia de los modelos comparables provienen de su documentacion publica general, no de la informacion proporcionada en esta busqueda; verificar antes de usar.

## Limitaciones y advertencias

- Es una demo temprana entrenada con 76 registros; el autor desaconseja explicitamente su uso en produccion.
- Llama a herramientas cuando una respuesta directa seria suficiente.
- Adivina rutas de fichero en lugar de buscarlas primero.
- Afirma con seguridad hechos incorrectos sobre librerias y APIs.
- Solo se evaluo el primer turno; el comportamiento multi-paso no esta probado.
- Las metricas de evaluacion se basan en 14 registros, con alta varianza.
- El adaptador solo se entreno en ingles.
- Licencia Qwen Research: uso no comercial exclusivamente (investigacion y evaluacion). La licencia MIT del dataset y del codigo no se aplica a los pesos.
- Riesgo de alucinacion en llamadas a herramientas y en conocimiento de APIs; revisar toda llamada antes de ejecutarla, especialmente `write_file` y `run_command`.
- El modelo solo escribe llamadas a herramientas; la aplicacion debe ejecutarlas y devolver los resultados en etiquetas `<tool_response>`.
- No se proporcionan datos sobre sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinamsv00/Luna-1-Lite-LoRA-Demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Dataset: https://huggingface.co/datasets/sinamsv00/Luna
- Demo en Hugging Face Space: https://huggingface.co/spaces/sinamsv00/Luna-1-Lite-Demo
- Repositorio de codigo: https://github.com/sinamsv/Luna
- Perfil del autor: https://github.com/sinamsv
- Unsloth: https://github.com/unslothai/unsloth
