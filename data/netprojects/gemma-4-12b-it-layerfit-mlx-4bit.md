# netprojects/gemma-4-12B-it-LayerFit-MLX-4bit

## Resumen

`netprojects/gemma-4-12B-it-LayerFit-MLX-4bit` es una cuantizacion en 4 bits del modelo multimodal `google/gemma-4-12B-it` de Google, preparada por NetProjects para ejecutarse en Apple Silicon mediante la libreria MLX. El modelo base es un transformer denso de 12.000 millones de parametros con capacidad de entrada de imagen y texto (pipeline `image-text-to-text`), y esta version lo empaqueta en 6,8 GB en disco con una tecnica propietaria llamada LayerFit.

La innovacion principal es LayerFit: en lugar de aplicar la misma precision a todas las capas, mide la sensibilidad de cada componente (atencion, MLP, embeddings) a la cuantizacion y reparte el presupuesto de bits donde mas reduce el error. Segun los datos del autor, con el mismo tamano de pesos que una cuantizacion 4-bit estandar, mejora la fidelidad frente al modelo bf16 original (90,2% de coincidencia top-1 frente a 87,3% en el conjunto de ajuste, y 91,2% frente a 86,7% en el conjunto de validacion).

Es relevante porque permite desplegar un modelo multimodal de 12B en equipos Apple con 16 GB de memoria unificada, manteniendo una calidad cercana al original sin necesidad de GPU dedicada. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (entrada de texto e imagen); no se especifica el detalle interno |
| Parametros totales | 12B (segun el nombre del modelo base `gemma-4-12B-it`) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit con precision mixta por capa (LayerFit) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`), 6,8 GB en disco |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it`, un transformer denso de 12B parametros con torre de vision para entrada de imagen. Esta version es una conversion cuantizada a 4 bits mediante LayerFit, una busqueda por capa que asigna distinto numero de bits a atencion, MLP y embeddings segun su sensibilidad medida. La torre de vision y los embeddings se mantienen en bf16, lo que explica que la descarga (6,8 GB) sea mayor que los pesos del modelo de lenguaje cuantizados (6,7 GB).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base. La receta exacta de la cuantizacion esta en el archivo `layerfit-recipe.json` del repositorio. La evaluacion del autor se realizo con `mlx-vlm` 0.7.11 en un MacBook Pro M5 Max el 29 de noviembre de 2026.

## Capacidades

- Generacion de texto conversacional con plantilla de chat.
- Entrada de imagen: pipeline `image-text-to-text`, con soporte de `--image` en `mlx_vlm.generate`.
- Razonamiento y matematicas: el autor reporta 48/50 en GSM8K con el modo de razonamiento desactivado.
- Generacion de codigo: el ejemplo de la model card pide una funcion Python para detectar palindromos.
- Modo de razonamiento (thinking): mencionado en la model card original; en las pruebas del autor se uso con thinking desactivado.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 16 GB de memoria unificada y se sirve con `mlx_vlm.server` como API compatible con OpenAI, adecuado para prototipos y uso personal sin GPU dedicada.
- Analisis de imagenes con descripcion en texto: la torre de vision en bf16 permite tareas de image-to-text (descripcion, respuesta a preguntas sobre imagenes) en Apple Silicon.
- Generacion de codigo asistida en el editor: el modelo produce funciones Python y puede integrarse en flujos locales de autocompletado o explicacion de codigo.
- Resolucion de problemas matematicos de nivel escolar: los 48/50 en GSM8K lo hacen util para tutoria o verificacion de ejercicios, aunque con thinking desactivado.
- Clasificacion y resumen de documentos con imagenes: al aceptar texto e imagen, sirve para extraer informacion de capturas o documentos escaneados en local.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye receta y metricas (top-1, KL) utiles para investigadores que comparan tecnicas de cuantizacion en MLX.

## Benchmarks y rendimiento

Datos publicados por el autor (harness propio, pesos del modelo de lenguaje frente a su conversion bf16 en MLX, plantilla de chat, GSM8K con thinking desactivado, MacBook Pro M5 Max):

Conjunto de ajuste (respuestas de chat + GSM8K):

| Build | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 4-bit (este build) | 6,7 GB | 90,2% | 0,1246 | 20/20 |
| 4-bit estandar (mismo tamano) | 6,7 GB | 87,3% | 0,1976 | 20/20 |
| lmstudio-community/gemma-4-12B-it-MLX-4bit | 6,7 GB | 87,2% | 0,2000 | 20/20 |
| mlx-community/gemma-4-12B-it-4bit | 6,7 GB | 87,3% | 0,1976 | 20/20 |
| mlx-community/gemma-4-12B-it-qat-4bit | 10,9 GB | 93,0% | 0,0702 | 20/20 |

Conjunto de validacion (chats nuevos de ultrachat test_sft + GSM8K items 20-69):

| Build | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 4-bit (este build) | 6,7 GB | 91,2% | 0,0710 | 48/50 |
| lmstudio-community/gemma-4-12B-it-MLX-4bit | 6,7 GB | 86,7% | 0,1605 | 48/50 |
| mlx-community/gemma-4-12B-it-4bit | 6,7 GB | 86,7% | 0,1580 | 48/50 |
| mlx-community/gemma-4-12B-it-qat-4bit | 10,9 GB | 93,2% | 0,0454 | 48/50 |
| bf16 original (referencia) | — | 100% | 0 | 48/50 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; el autor remite a la model card original para las puntuaciones publicadas del modelo base.

## Requisitos de hardware

- Memoria sugerida por el autor: 16 GB de memoria unificada en Mac (el build ocupa 6,8 GB en disco).
- Inferencia en Apple Silicon exclusivamente: la libreria `mlx` y `mlx-vlm` 0.7.11 no funcionan en GPU NVIDIA ni en CPU x86.
- Probado en un MacBook Pro M5 Max; no hay datos de latencia ni throughput publicados.
- Despliegue con `python -m mlx_vlm.generate` o servidor compatible con OpenAI mediante `python -m mlx_vlm.server --port 8080`.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano en disco | Top-1 vs bf16 (validacion) | Licencia |
|---|---|---|---|---|---|
| LayerFit 4-bit (este build) | 12B | 4-bit precision mixta | 6,8 GB | 91,2% | Apache-2.0 |
| mlx-community/gemma-4-12B-it-4bit | 12B | 4-bit uniforme | 6,7 GB (pesos de texto) | 86,7% | Apache-2.0 |
| lmstudio-community/gemma-4-12B-it-MLX-4bit | 12B | 4-bit uniforme | 6,7 GB (pesos de texto) | 86,7% | Apache-2.0 |
| mlx-community/gemma-4-12B-it-qat-4bit | 12B | 4-bit QAT | 10,9 GB (pesos de texto) | 93,2% | Apache-2.0 |

Frente a las cuantizaciones 4-bit uniformes, LayerFit mejora la fidelidad sin aumentar el tamano. Frente al build QAT, este ultimo obtiene mejor Top-1 y menor KL, pero ocupa 10,9 GB de pesos de texto frente a 6,7 GB.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon; no es desplegable en GPUs NVIDIA ni en entornos Linux x86.
- La evaluacion de calidad la ha realizado el propio autor con su harness; no hay validacion independiente.
- Los benchmarks estandar del modelo base no se reproducen en esta ficha; consultar la model card original.
- La torre de vision y los embeddings permanecen en bf16, por lo que el consumo de memoria es mayor de lo que sugiere el tamano de los pesos cuantizados.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base es de Google y el autor declara no estar afiliado a Google; revisar `NOTICE` y la licencia del modelo base.
- El nombre del build indica un modelo "gemma-4-12B-it" que no figura en la informacion publica de Google disponible en esta ficha; verificar la procedencia del modelo base antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/gemma-4-12B-it-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Build 4-bit de lmstudio-community: https://huggingface.co/lmstudio-community/gemma-4-12B-it-MLX-4bit
- Build 4-bit de mlx-community: https://huggingface.co/mlx-community/gemma-4-12B-it-4bit
- Build QAT 4-bit de mlx-community: https://huggingface.co/mlx-community/gemma-4-12B-it-qat-4bit
- Sitio del autor: https://netprojects.com
