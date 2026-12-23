# netprojects/gemma-4-31B-it-LayerFit-MLX-4bit

## Resumen

`netprojects/gemma-4-31B-it-LayerFit-MLX-4bit` es una cuantizacion a 4 bits en formato MLX del modelo multimodal `google/gemma-4-31B-it`, un transformer denso de 31.000 millones de parametros desarrollado por Google con capacidad de entrada de imagen y texto. La cuantizacion la firma NetProjects (Paris Michalas) mediante LayerFit, una tecnica de busqueda por capa que asigna presupuesto de bits de forma no uniforme: mide cuanto degrada cada bloque (atencion, MLP, embeddings) al reducir precision y concentra los bits donde mas impacta.

El resultado ocupa 18,4 GB en disco, de los cuales 17,3 GB corresponden a los pesos del modelo de lenguaje (el resto es la torre de vision y los embeddings en bf16). Frente a cuantizaciones 4-bit estandar del mismo tamano (lmstudio-community, mlx-community), LayerFit reporta una mayor fidelidad respecto al bf16 original: 94,5 % de acuerdo top-1 y KL de 0,0588 en el conjunto de prueba del autor, frente a 93,3-93,5 % y 0,0786-0,0803. Es relevante ahora porque permite ejecutar un modelo multimodal de 31B en Mac con 24-32 GB de memoria unificada manteniendo mas calidad que una cuantizacion uniforme del mismo peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (entrada de texto e imagen); detalles internos no disponibles |
| Parametros totales | 31B (segun nombre y model card; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX con precision mixta por capa (LayerFit) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`, `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-31B-it`, un transformer denso de 31B con torre de vision integrada que acepta entradas de imagen y texto (pipeline `image-text-to-text`). Esta ficha corresponde a una conversion cuantizada, no a un entrenamiento nuevo: NetProjects parte de los pesos originales y aplica LayerFit, un procedimiento de busqueda por capa que mide la perdida de fidelidad (acuerdo top-1 y divergencia KL frente a bf16) de cada submodulo al bajar precision y reparte el presupuesto de bits de forma optima bajo una restriccion de tamano fijo. La receta exacta se publica en `layerfit-recipe.json` dentro del repositorio.

La cuantizacion afecta solo a los pesos del modelo de lenguaje (17,3 GB); la torre de vision y los embeddings se mantienen en bf16, lo que explica que la descarga total (18,4 GB) supere el tamano de los pesos de texto. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se detallan en la informacion disponible y deben consultarse en la model card de `google/gemma-4-31B-it`.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (variante `-it`).
- Entrada de imagen junto con texto (pipeline `image-text-to-text`), gestionada por `mlx-vlm`.
- Modo de razonamiento (thinking mode) heredado del modelo base; el autor remite a la model card original para su configuracion.
- Resolucion de problemas matematicos: el autor reporta 20/20 en GSM8K con thinking desactivado y 47/50 en el subconjunto 20-69.
- Generacion de codigo: la model card incluye un ejemplo de generacion de una funcion Python.
- Conversaciones multi-turno con plantilla de chat.
- Servidor compatible con la API de OpenAI mediante `python -m mlx_vlm.server`.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada (debe verificarse en la model card del modelo base).

## Casos de uso

- Asistente conversacional local en Mac: con 18,4 GB en disco y 24-32 GB de memoria unificada recomendada, se puede servir un chat multimodal en un MacBook Pro con Apple Silicon sin depender de la nube, usando `mlx_vlm.server` como endpoint compatible con OpenAI.
- Analisis de imagenes con preguntas en lenguaje natural: el pipeline `image-text-to-text` permite pasar una imagen con `--image` y formular preguntas sobre su contenido, util para revision de capturas, documentos escaneados o diagramas.
- Generacion de codigo en el puesto de trabajo: el modelo puede producir funciones y scripts (el autor incluye un ejemplo de funcion Python) y ejecutarse en local para evitar enviar codigo propietario a servicios externos.
- Razonamiento matematico asistido: con 47/50 en GSM8K en el conjunto held-out, es adecuado para resolver problemas aritmeticos de varios pasos en modo thinking, por ejemplo en herramientas educativas o de apoyo a estudiantes.
- Prototipado de aplicaciones multimodales en Apple Silicon: al exponer una API compatible con OpenAI, se puede integrar en aplicaciones existentes que esperen ese contrato y probar flujos de vision-lenguaje sin infraestructura GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el repositorio publica la receta LayerFit y las metricas frente a builds de lmstudio-community, mlx-community y unsloth, lo que lo convierte en una referencia practica para estudiar el impacto de la precision mixta por capa en modelos de 31B.

## Benchmarks y rendimiento

Metricas publicadas por el autor (harness propio: pesos del modelo de lenguaje frente a su conversion bf16 en MLX, texto con plantilla de chat, acuerdo top-1 y KL sobre tokens de respuesta, GSM8K con thinking desactivado; medido en un MacBook Pro M5 Max el 29 de noviembre de 2026).

Conjunto de prueba del autor (respuestas de chat + GSM8K):

| Build | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 4-bit (este build) | 17,3 GB | 94,5 % | 0,0588 | 20/20 |
| 4-bit estandar (mismo tamano) | 17,3 GB | 93,3 % | 0,0803 | 20/20 |
| lmstudio-community/gemma-4-31B-it-MLX-4bit | 17,3 GB | 93,5 % | 0,0786 | 20/20 |
| mlx-community/gemma-4-31b-it-4bit | 17,3 GB | 93,3 % | 0,0803 | 20/20 |
| unsloth/gemma-4-31b-it-UD-MLX-4bit | 22,1 GB | 95,4 % | 0,0421 | 20/20 |
| mlx-community/gemma-4-31B-it-qat-OptiQ-4bit | 22,4 GB | 93,8 % | 0,0600 | 20/20 |

Conjunto held-out (respuestas reales de ultrachat `test_sft` + GSM8K items 20-69):

| Build | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 4-bit (este build) | 17,3 GB | 94,3 % | 0,0312 | 47/50 |
| lmstudio-community/gemma-4-31B-it-MLX-4bit | 17,3 GB | 93,7 % | 0,0415 | 47/50 |
| mlx-community/gemma-4-31b-it-4bit | 17,3 GB | 93,6 % | 0,0416 | 47/50 |
| unsloth/gemma-4-31b-it-UD-MLX-4bit | 22,1 GB | 95,4 % | 0,0184 | 47/50 |
| mlx-community/gemma-4-31B-it-qat-OptiQ-4bit | 22,4 GB | 94,7 % | 0,0279 | 47/50 |
| bf16 original (referencia) | — | 100 % | 0 | 47/50 |

No se han publicado en la informacion disponible resultados de benchmarks estandar del modelo base (MMLU, HumanEval, etc.); el autor remite a la model card de `google/gemma-4-31B-it` para las puntuaciones publicadas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,4 GB de pesos en disco; el autor recomienda 24 GB (ajustado) o 32 GB de memoria en Mac.
- GPU recomendadas: Apple Silicon exclusivamente (formato MLX); probado en MacBook Pro M5 Max con `mlx-vlm` 0.7.11.
- No es ejecutable en GPU NVIDIA/AMD con CUDA ni en consumer GPU x86; el formato MLX esta ligado a Apple Silicon.
- Opciones de despliegue: `mlx-vlm` para generacion (`python -m mlx_vlm.generate`) y servidor compatible con OpenAI (`python -m mlx_vlm.server`). No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativas del mismo autor para menos memoria: builds LayerFit MLX 3-bit (14,6 GB), 2.5-bit (14,1 GB) y TCQ 2.5-bit (11,1 GB, requiere `--trust-remote-code`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 vs bf16 (held-out) | KL (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LayerFit 4-bit (este build) | 31B (sin verificar) | No disponible | 94,3 % | 0,0312 | Apache-2.0 | MLX / Apple Silicon |
| lmstudio-community/gemma-4-31B-it-MLX-4bit | 31B | No disponible | 93,7 % | 0,0415 | Apache-2.0 | MLX / Apple Silicon |
| mlx-community/gemma-4-31b-it-4bit | 31B | No disponible | 93,6 % | 0,0416 | Apache-2.0 | MLX / Apple Silicon |
| unsloth/gemma-4-31b-it-UD-MLX-4bit | 31B | No disponible | 95,4 % | 0,0184 | Apache-2.0 | MLX / Apple Silicon (22,1 GB) |
| mlx-community/gemma-4-31B-it-qat-OptiQ-4bit | 31B | No disponible | 94,7 % | 0,0279 | Apache-2.0 | MLX / Apple Silicon (22,4 GB) |

La ventaja de LayerFit es conseguir fidelidad superior a las cuantizaciones 4-bit estandar con el mismo tamano (17,3 GB de pesos de texto). Unsloth UD y QAT OptiQ obtienen mejores metricas de fidelidad, pero a costa de 4,8-5,1 GB adicionales de descarga.

## Limitaciones y advertencias

- Es una cuantizacion 4-bit: introduce degradacion inevitable frente al bf16 original (94,3 % de acuerdo top-1 en held-out, no 100 %), con riesgo de divergencia acumulada en generaciones largas.
- Las metricas de fidelidad son autoinformadas por el autor con un harness propio y un conjunto de evaluacion limitado (GSM8K de 50 items y respuestas de ultrachat); no equivalen a benchmarks estandarizados.
- El recuento de parametros (31B) procede del nombre del modelo y de la model card, sin verificacion independiente.
- Formato MLX: no ejecutable fuera de Apple Silicon; no hay pesos GGUF ni safetensors estandar para CUDA.
- La torre de vision y los embeddings se mantienen en bf16, por lo que el consumo real de memoria supera el de los pesos cuantizados de texto.
- Licencia Apache-2.0 segun el autor, heredada de `google/gemma-4-31B-it`; conviene verificar los terminos del modelo base antes de uso comercial.
- Sesgos, riesgo de alucinacion, idiomas soportados y longitud de contexto no se detallan en la informacion disponible; deben consultarse en la model card del modelo base.
- Proyecto no afiliado a Google; LayerFit es marca registrada de NetProjects.
- El repositorio tiene pocas descargas (85) y 0 likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su comportamiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Build LayerFit 3-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-3bit
- Build LayerFit 2.5-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Build LayerFit TCQ 2.5-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit
- Coleccion LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- lmstudio-community/gemma-4-31B-it-MLX-4bit: https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-4bit
- mlx-community/gemma-4-31b-it-4bit: https://huggingface.co/mlx-community/gemma-4-31b-it-4bit
- unsloth/gemma-4-31b-it-UD-MLX-4bit: https://huggingface.co/unsloth/gemma-4-31b-it-UD-MLX-4bit
- mlx-community/gemma-4-31B-it-qat-OptiQ-4bit: https://huggingface.co/mlx-community/gemma-4-31B-it-qat-OptiQ-4bit
- Sitio del autor: https://netprojects.com
