# netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-4bit

## Resumen

`netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-4bit` es una cuantizacion en 4 bits, en formato MLX y con precision mixta por capas, del modelo multimodal `google/gemma-4-26B-A4B-it`. El modelo base es un MoE de Google con 26.000 millones de parametros totales y 3.800 millones activos, capaz de recibir texto e imagenes. La build ocupa 15,4 GB en disco (14,2 GB de pesos del modelo de lenguaje) y esta pensada para ejecutarse en Apple Silicon con 24 GB de memoria unificada.

Su interes radica en el metodo de cuantizacion: LayerFit mide la sensibilidad de cada bloque (atencion, expertos y MLP de cada capa, embeddings) a baja precision y reparte un presupuesto de bits identico al de una cuantizacion 4-bit estandar donde mas reduce el error. Segun el autor, con el mismo tamano de pesos que otras builds 4-bit, la fidelidad frente al bf16 pasa de alrededor del 89-91 % a un 94,2-94,6 % de acuerdo top-1 y reduce la divergencia KL de 0,11-0,16 a 0,026-0,049.

Es relevante para desarrolladores que quieran correr un MoE multimodal de 26B en un portatil Mac sin renunciar a la fidelidad del modelo original, y para quienes estudien tecnicas de cuantizacion con asignacion de precision no uniforme.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal con torre de vision, segun la model card del autor |
| Parametros totales | 26B (modelo base `google/gemma-4-26B-A4B-it`; recuento no verificado) |
| Parametros activos | 3,8B |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits con precision mixta por capas (LayerFit); torre de vision y embeddings conservados en bf16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX; libreria `mlx`, pipeline `image-text-to-text`, compatible con `mlx-vlm` |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos de Google con 26.000 millones de parametros totales y 3.800 millones activos por token, con entrada de imagen y texto. La build de `netprojects` no reentrena el modelo: aplica una cuantizacion en 4 bits de precision mixta denominada LayerFit. El proceso mide cuanto se degrada cada componente (atencion, expertos y MLP de cada capa, embeddings) al reducir bits y asigna un presupuesto fijo de bits donde mas contribuye a la fidelidad. El resultado son 14,2 GB de pesos del modelo de lenguaje mas la torre de vision y los embeddings en bf16, hasta un total de 15,4 GB en el repositorio. La receta exacta esta en `layerfit-recipe.json`.

Sobre el entrenamiento del modelo base no hay informacion en la documentacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO). El autor remite a la model card original de `google/gemma-4-26B-A4B-it` para el modo de razonamiento (etiquetas think), los ajustes de muestreo y los benchmarks publicados. Las mediciones de fidelidad se hicieron contra una conversion propia a bf16 en MLX, con texto de la plantilla de chat, acuerdo top-1 y KL sobre los tokens de respuesta, y GSM8K con el razonamiento desactivado, en un MacBook Pro M5 Max el 29 de noviembre de 2026.

## Capacidades

- Generacion de texto conversacional en formato chat (`image-text-to-text`, `conversational`).
- Entrada de imagenes junto con texto: descripcion, respuesta a preguntas visuales y conversaciones mixtas.
- Razonamiento en modo thinking, segun la model card del modelo base (etiquetas think).
- Resolucion de problemas matematicos basicos: en las pruebas del autor acierta 20/20 en GSM8K en la evaluacion de desarrollo y 48/50 en el conjunto retenido, igual que el bf16 de referencia.
- Generacion de codigo y respuesta a instrucciones de programacion, al estar orientado a instrucciones (`-it`).
- Capacidades de agentes, tool calling y function calling: no disponibles en la informacion proporcionada; consulte la model card del modelo base.
- Multiplicidad de idiomas: no disponible en la informacion proporcionada.
- Servidor compatible con la API de OpenAI mediante `mlx_vlm.server`.

## Casos de uso

- Asistente conversacional local en Mac: el modelo atiende conversaciones multi-turno en un portatil con 24 GB de memoria unificada, sin GPU dedicada ni conexion a la nube. La cuantizacion 4-bit reduce el coste de memoria a 15,4 GB, con lo que cabe en un MacBook Pro M5 Max con margen para el contexto.
- Analisis de imagenes y documentos en local: con `--image` en `mlx_vlm.generate` el modelo procesa capturas, diagramas o fotos y responde en texto. Apto para prototipos de vision por computador sin enviar datos a servicios externos.
- Prototipado de un MoE de 3,8B activos en Apple Silicon: al activarse solo una fraccion de los parametros por token, la latencia de decodificacion es menor que la de un denso de 26B, ventaja util para iterar en local sobre prompts y plantillas.
- Evaluacion de cuantizaciones en investigacion: la build incluye la receta `layerfit-recipe.json` y metricas de fidelidad (top-1, KL), lo que la convierte en referencia para comparar esquemas de bits no uniformes frente a 4-bit estandar, QAT o UD.
- Servicio interno con API compatible con OpenAI: levantando `python -m mlx_vlm.server --port 8080` se obtiene un endpoint local para integrar en herramientas del equipo, continuaciones de codigo o clasificacion textual.
- Tareas de razonamiento aritmetico moderado: con el modo thinking del modelo base (etiquetas think) puede resolver enunciados de matematica elemental, como los 48/50 de GSM8K retenido; util como comprobador rapido de problemas de negocio sencillos.
- Banco de pruebas de motores de inferencia: util para validar `mlx-vlm` (probado con la version 0.7.11) y comparar el rendimiento entre builds de 2,5, 3 y 4 bits del mismo modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre su propio harness (pesos del modelo de lenguaje frente a su conversion bf16, acuerdo top-1 y KL sobre tokens de respuesta, GSM8K con thinking desactivado):

| Build | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 4-bit (esta build) | 14,2 GB | 94,2 % | 0,0486 | 20/20 |
| 4-bit estandar (mismo tamano) | 14,2 GB | 89,3 % | 0,1569 | 20/20 |
| mlx-community/gemma-4-26b-a4b-it-4bit | 14,2 GB | 89,5 % | 0,1568 | 20/20 |
| lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit | 14,5 GB | 89,7 % | 0,1355 | 20/20 |
| lmstudio-community/gemma-4-26B-A4B-it-MLX-4bit | 14,5 GB | 90,8 % | 0,1282 | 20/20 |
| unsloth/gemma-4-26b-a4b-it-UD-MLX-4bit | 15,0 GB | 92,8 % | 0,0732 | 20/20 |

Conjunto retenido (respuestas reales de chat de ultrachat test_sft y elementos 20-69 de GSM8K):

| Build | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 4-bit (esta build) | 14,2 GB | 94,6 % | 0,0260 | 48/50 |
| mlx-community/gemma-4-26b-a4b-it-4bit | 14,2 GB | 89,2 % | 0,1088 | 48/50 |
| lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit | 14,5 GB | 90,9 % | 0,0749 | 48/50 |
| lmstudio-community/gemma-4-26B-A4B-it-MLX-4bit | 14,5 GB | 91,0 % | 0,0804 | 48/50 |
| unsloth/gemma-4-26b-a4b-it-UD-MLX-4bit | 15,0 GB | 93,5 % | 0,0391 | 47/50 |
| bf16 original (referencia) | — | 100 % | 0 | 48/50 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion proporcionada; el autor remite a la model card del modelo base de Google. Las pruebas se midieron en un MacBook Pro M5 Max el 29 de noviembre de 2026; no hay datos de latencia ni throughput.

## Requisitos de hardware

- Memoria recomendada: 24 GB de memoria unificada en Mac, segun el autor.
- GPU: plataforma Apple Silicon exclusivamente (formato MLX); no hay soporte declarado para NVIDIA, AMD ni CPU x86.
- Tamano en disco: 15,4 GB de descarga, de los cuales 14,2 GB son pesos del modelo de lenguaje y el resto torre de vision y embeddings en bf16.
- Prueba declarada: MacBook Pro M5 Max con `mlx-vlm` 0.7.11.
- Alternativas del mismo autor para equipos con menos memoria: 3-bit (12,2 GB, 24 GB recomendados), 2,5-bit (10,5 GB, 16 GB recomendados) y las variantes TCQ en 2,5-4 bits (9,9-14,4 GB; las TCQ requieren `--trust-remote-code`).
- Despliegue: `mlx-vlm` para CLI y servidor compatible con OpenAI (`mlx_vlm.server`); no aplica vLLM, llama.cpp, Ollama ni TGI, que no consumen pesos MLX de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Pesos de texto | Top-1 vs bf16 (retenido) | KL | Licencia | Formato |
|---|---|---|---|---|---|---|
| Esta build (LayerFit MLX 4-bit) | 26B totales / 3,8B activos | 14,2 GB | 94,6 % | 0,0260 | Apache-2.0 | MLX safetensors |
| mlx-community/gemma-4-26b-a4b-it-4bit | 26B / 3,8B | 14,2 GB | 89,2 % | 0,1088 | derivada de Gemma 4 | MLX safetensors |
| lmstudio-community/gemma-4-26B-A4B-it-MLX-4bit | 26B / 3,8B | 14,5 GB | 91,0 % | 0,0804 | derivada de Gemma 4 | MLX safetensors |
| lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit | 26B / 3,8B | 14,5 GB | 90,9 % | 0,0749 | derivada de Gemma 4 | MLX safetensors |
| unsloth/gemma-4-26b-a4b-it-UD-MLX-4bit | 26B / 3,8B | 15,0 GB | 93,5 % | 0,0391 | derivada de Gemma 4 | MLX safetensors |

Todas las alternativas de la tabla son cuantizaciones del mismo modelo base; la comparacion se limita a fidelidad y tamano segun los datos del autor. No hay datos comparativos de rendimiento por tarea (contexto, tool calling, vision) ni de modelos de otra arquitectura en la informacion disponible.

## Limitaciones y advertencias

- Los benchmarks y la fidelidad los reporta el autor con su propio harness y su propia conversion bf16 de referencia; no hay evaluacion independiente.
- Las cifras top-1 y KL comparan tokens de respuesta generados por el propio modelo, no capacidades de tarea completa; una diferencia de fidelidad no equivale a mejora fuera de ese dominio.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion 4-bit puede aumentar errores en tareas que exigen precision numerica o citas exactas.
- Se conservan la torre de vision y los embeddings en bf16, de modo que la descarga (15,4 GB) supera el tamano de los pesos del modelo de lenguaje (14,2 GB); tenerlo en cuenta al planificar el almacenamiento.
- Solo Apple Silicon y libreria MLX: no es portable a CUDA, ROCm ni CPU sin reconvertir a otro formato, algo que la documentacion no cubre.
- El modelo se distribuye bajo Apache-2.0, "como google/gemma-4-26B-A4B-it", segun la model card; conviene verificar las condiciones originales del modelo base antes de uso comercial.
- El autor declara no estar afiliado a Google; LayerFit es una marca de NetProjects.
- No se especifican idiomas soportados para esta build, pese a que el modelo base sea de Google; no hay datos propios sobre rendimiento en castellano.
- Las variantes TCQ requieren `--trust-remote-code`, lo que implica ejecutar codigo del repositorio remoto.
- No hay informacion sobre tool calling, function calling, ventana de contexto efectiva ni comportamiento en tareas agenticas; consulte la model card del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Build 3-bit: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-3bit
- Build 2,5-bit: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-2.5bit
- Build TCQ 4-bit: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-4bit
- Build TCQ 3,5-bit: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3.5bit
- Build TCQ 3-bit: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3bit
- Build TCQ 2,5-bit: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-2.5bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Alternativa a comparar: https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit
- Alternativa QAT a comparar: https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit
- Alternativa MLX 4-bit de LM Studio: https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-4bit
- Alternativa UD a comparar: https://huggingface.co/unsloth/gemma-4-26b-a4b-it-UD-MLX-4bit
- Sitio del autor: https://netprojects.com
