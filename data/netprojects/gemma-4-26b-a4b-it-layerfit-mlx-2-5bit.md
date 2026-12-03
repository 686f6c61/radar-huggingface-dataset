# netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-2.5bit

## Resumen

gemma-4-26B-A4B-it-LayerFit-MLX-2.5bit es una cuantizacion de precision mixta del modelo multimodal google/gemma-4-26B-A4B-it de Google, un transformer de tipo mixture-of-experts (MoE) con 25.806 millones de parametros totales y aproximadamente 3.800 millones activos por token, capaz de procesar texto e imagenes. La build la publica netprojects (Paris Michalas), un tercero no afiliado a Google, y esta empaquetada en formato MLX para su ejecucion en Apple Silicon. El repositorio ocupa 10,5 GB en disco y el conjunto de pesos del lenguaje asciende a 9,3 GB.

El problema que resuelve es el de ejecutar un modelo MoE de 26B con vision en equipos Apple con memoria unificada limitada (16 GB sugeridos). Para ello aplica LayerFit, una busqueda por capas que asigna distinto numero de bits a atencion, expertos, MLP y embeddings segun la sensibilidad medida de cada bloque, en lugar de aplicar una cuantizacion uniforme. Segun la model card, con el mismo presupuesto de tamano que una cuantizacion estandar de 2,5 bits, LayerFit mejora la coincidencia top-1 frente a bf16 del 64,7% al 82,1% y reduce el error KL de 1,5047 a 0,4677.

Es relevante ahora porque demuestra que las tecnicas de cuantizacion consciente de la estructura permiten bajar de 3 bits efectivos manteniendo un comportamiento util en razonamiento aritmetico y conversacion, algo que las cuantizaciones uniformes a esa profundidad no consiguen. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) multimodal (texto + imagen), empaquetado MLX |
| Parametros totales | 25.805.936.206 (25,8B) |
| Parametros activos | ~3,8B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta LayerFit a ~2,5 bits efectivos (builds hermanas a 3 y 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx, mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Google con 25,8B parametros totales y unos 3,8B activos por token, con torre de vision para entrada de imagen y pipeline image-text-to-text. Esta build no reentrena el modelo: parte de google/gemma-4-26B-A4B-it y aplica una cuantizacion post-entrenamiento. La torre de vision y los embeddings se conservan en bf16, mientras que los pesos del lenguaje se cuantizan con LayerFit.

LayerFit es una busqueda por capas que mide cuanto degrada cada componente (atencion, expertos y MLP de cada capa, embeddings) al reducir bits, y distribuye un presupuesto fijo de tamano alli donde mas ayuda. El resultado es una asignacion heterogenea de precision por bloque. La receta exacta se publica en `layerfit-recipe.json` dentro del repositorio. La evaluacion se hizo con el modelo de lenguaje frente a una conversion bf16 propia en MLX, con plantilla de chat, midiendo coincidencia top-1 y KL sobre los tokens de respuesta, y GSM8K con el modo thinking desactivado. No se detallan en la informacion disponible los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat.
- Entrada de imagen (image-text-to-text) mediante la torre de vision en bf16.
- Razonamiento aritmetico y resolucion de problemas tipo GSM8K.
- Generacion de codigo (la model card incluye un ejemplo de funcion Python para comprobar palindromos).
- Modo thinking del modelo base (desactivable; las pruebas de la build se hicieron con thinking off).
- Servidor compatible con la API de OpenAI mediante `mlx_vlm.server`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente local en Mac con 16 GB: el modelo cabe en un MacBook con memoria unificada de 16 GB segun la model card, lo que permite conversacion y generacion de codigo sin conexion ni GPU dedicada.
- Generacion de codigo en el editor: el modelo resuelve tareas de programacion (validado con ejemplos Python) y puede servirse via API OpenAI-compatible para integrarse en plugins de IDE o pipelines locales.
- Analisis de imagenes y documentos escaneados: al aceptar entrada de imagen, sirve para describir capturas, extraer texto de figuras o responder preguntas sobre diagramas en flujos de trabajo de escritorio.
- Razonamiento aritmetico asistido: con 46/50 en GSM8K en el conjunto held-out, es adecuado para problemas matematicos de nivel escolar en herramientas educativas o de calculo asistido.
- Prototipado de agentes conversacionales: el servidor OpenAI-compatible permite levantarlo en local y conectarlo a frameworks de orquestacion para pruebas de concepto sin coste de API.
- Procesamiento por lotes en estaciones de trabajo Apple: con 10,5 GB en disco y 9,3 GB de pesos de lenguaje, permite ejecutar tareas de resumen o clasificacion sobre muchos documentos en un solo equipo.
- Evaluacion de tecnicas de cuantizacion: util como referencia practica de LayerFit frente a cuantizaciones uniformes para investigadores que comparan metodos de compresion.

## Benchmarks y rendimiento

Resultados publicados en la model card (arnes propio, MacBook Pro M5 Max, 29 de noviembre de 2026). "Pesos de texto" se refiere a los pesos del modelo de lenguaje; la descarga es mayor porque incluye la torre de vision y embeddings en bf16.

| Build (mismo test: respuestas de chat) | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 2.5-bit (esta build) | 9,3 GB | 82,1% | 0,4677 | 20/20 |
| Estandar 2.5-bit (mismos bits en todas partes) | 9,3 GB | 64,7% | 1,5047 | 6/20 |
| unsloth/gemma-4-26b-a4b-it-UD-MLX-3bit | 12,0 GB | 86,6% | 0,2660 | 19/20 |

| Test held-out (chats nuevos + GSM8K 50) | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 2.5-bit (esta build) | 9,3 GB | 84,1% | 0,2507 | 46/50 |
| unsloth/gemma-4-26b-a4b-it-UD-MLX-3bit | 12,0 GB | 87,3% | 0,1459 | 48/50 |
| bf16 original (referencia) | — | 100% | 0 | 48/50 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval) para esta build; la model card remite a la card original de Google para las puntuaciones publicadas del modelo base.

## Requisitos de hardware

- Memoria unificada sugerida: 16 GB (esta build de 2,5 bits); 24 GB para las builds de 3 y 4 bits.
- Tamano en disco: 10,5 GB el repositorio completo; 9,3 GB los pesos de lenguaje.
- Plataforma: Apple Silicon exclusivamente (formato MLX); probado en MacBook Pro M5 Max.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable, el formato MLX esta pensado para Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple con 16 GB o mas de memoria unificada.
- Despliegue: mlx-vlm (`mlx_vlm.generate` para CLI y `mlx_vlm.server` para servidor OpenAI-compatible); probado con mlx-vlm 0.7.11. No soporta vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Top-1 vs bf16 (held-out) | GSM8K (held-out) | Licencia | Plataforma |
|---|---|---|---|---|---|---|---|
| Esta build (LayerFit 2.5-bit) | 25,8B (3,8B activos) | 10,5 GB | no disponible | 84,1% | 46/50 | Apache-2.0 | MLX / Apple Silicon |
| unsloth/gemma-4-26b-a4b-it-UD-MLX-3bit | 25,8B (3,8B activos) | 12,0 GB | no disponible | 87,3% | 48/50 | no disponible | MLX / Apple Silicon |
| Estandar 2.5-bit (misma base) | 25,8B (3,8B activos) | 9,3 GB (pesos de texto) | no disponible | 64,7% (no held-out) | 6/20 (no held-out) | Apache-2.0 | MLX |
| google/gemma-4-26B-A4B-it (bf16) | 25,8B (3,8B activos) | no disponible | no disponible | 100% (referencia) | 48/50 | Apache-2.0 | multiple |

La comparativa se limita a variantes de cuantizacion del mismo modelo base, que es lo que documenta la model card. No se dispone de datos de benchmarks estandar para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a ~2,5 bits introduce degradacion medible: 84,1% de coincidencia top-1 frente a bf16 y un error KL de 0,2507, superior al de la build de 3 bits de unsloth (0,1459).
- En GSM8K held-out obtiene 46/50 frente a 48/50 de la build de 3 bits y del bf16 original, por lo que puede fallar en problemas aritmeticos que el modelo completo resuelve.
- La evaluacion la realiza el propio autor con su arnes; no hay validacion independiente publicada.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a runtimes como vLLM o llama.cpp.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada; al ser una cuantizacion, hereda los del original.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; previsible en un modelo de este tamano y agravado por la cuantizacion agresiva.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero el autor no esta afiliado a Google y no se detallan condiciones adicionales del modelo base mas alla de la licencia heredada.
- El nombre del autor y la marca LayerFit son de NetProjects; conviene revisar `NOTICE` para los terminos de la conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Build hermana de 4 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-4bit
- Build hermana de 3 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-3bit
- Build de referencia de unsloth: https://huggingface.co/unsloth/gemma-4-26b-a4b-it-UD-MLX-3bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Sitio del autor: https://netprojects.com
