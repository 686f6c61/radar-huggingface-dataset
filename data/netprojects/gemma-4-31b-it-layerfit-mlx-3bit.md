# netprojects/gemma-4-31B-it-LayerFit-MLX-3bit

## Resumen

gemma-4-31B-it-LayerFit-MLX-3bit es una cuantizacion de 3 bits del modelo denso google/gemma-4-31B-it de Google, publicada por NetProjects y optimizada para ejecucion en Apple Silicon mediante la libreria MLX. El modelo conserva la modalidad original de entrada de imagen y texto (pipeline image-text-to-text) y reduce el peso en disco a 14,6 GB, lo que permite ejecutarlo en equipos con 24 GB de memoria unificada.

La innovacion principal es LayerFit, un procedimiento de busqueda de precision mixta por capa que asigna mas bits a las partes del modelo mas sensibles a la cuantizacion (atencion, MLP y expertos de cada capa, embeddings) manteniendo el mismo presupuesto de tamano. Segun la model card, esta asignacion no uniforme mejora la fidelidad frente a una cuantizacion estandar de 3 bits del mismo tamano.

El modelo base tiene 31.273.088.876 parametros reales segun los safetensors, es de tipo denso (no MoE) y mantiene la licencia Apache-2.0 del original. Es relevante para desarrolladores que quieren desplegar un modelo multimodal de 31B en portatiles o estaciones de trabajo Mac sin renunciar a la entrada de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (gemma4), cuantizacion por capas LayerFit |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (LayerFit, precision mixta por capa); existen builds 4-bit y 2.5-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 14,6 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del gemma-4-31B-it de Google, un transformer denso con capacidad de entrada de imagen y texto. La torre de vision y los embeddings se mantienen en bf16, mientras que los pesos del modelo de lenguaje se cuantizan a 3 bits mediante LayerFit. El procedimiento mide la perdida de fidelidad de cada componente (atencion, MLP, expertos y embeddings) a baja precision y distribuye el presupuesto de bits donde mas impacta, en lugar de aplicar un ancho uniforme.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre fases de RLHF o DPO del modelo base en la informacion proporcionada. La model card indica que el modo thinking, los ajustes de muestreo y los benchmarks publicados deben consultarse en la tarjeta original de Google. La receta exacta de cuantizacion esta en el archivo `layerfit-recipe.json` del repositorio.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Entrada de imagenes (image-text-to-text) mediante la torre de vision en bf16.
- Razonamiento y matematicas: la model card reporta 47/50 en GSM8K con thinking desactivado en el conjunto held-out.
- Generacion de codigo: el ejemplo de uso de la model card es una funcion Python para comprobar palindromos.
- Modo thinking disponible en el modelo base (consultar la tarjeta original para su activacion).
- Servidor compatible con OpenAI mediante `mlx_vlm.server`.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para Mac: el modelo puede generar y explicar funciones Python y otros lenguajes directamente en un portatil con 24 GB de memoria unificada, sin depender de la nube, usando `mlx_vlm.generate`.
- Analisis de capturas y documentos con imagen: al aceptar entrada de imagen, sirve para describir capturas de pantalla, extraer texto de figuras o responder preguntas sobre diagramas tecnicos en flujos de trabajo locales.
- Prototipado de agentes conversacionales: el servidor compatible con OpenAI permite conectar el modelo a frameworks de agentes que esperan una API estilo OpenAI, con contexto multi-turno.
- Evaluacion de cuantizaciones: util como referencia practica para comparar la fidelidad de LayerFit 3-bit frente a cuantizaciones estandar de 3 bits y builds de otros autores en tareas de chat y GSM8K.
- Procesamiento por lotes de texto en estaciones Mac: el tamano de 14,6 GB y la ejecucion en MLX permiten ejecutar tareas de resumen, clasificacion o reescritura en equipos Apple Silicon sin GPU dedicada.
- Educacion e investigacion: permite estudiar el comportamiento de un modelo multimodal de 31B en hardware de consumo, con la receta de cuantizacion documentada y reproducible.

## Benchmarks y rendimiento

Resultados reportados por el autor en su harness (respuestas de chat, top-1 frente a bf16 y KL sobre los tokens de respuesta; GSM8K con thinking desactivado):

| Build | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 3-bit (esta build) | 13,4 GB | 88,8% | 0,2640 | 20/20 |
| Estandar 3-bit (mismo tamano) | 13,4 GB | 84,9% | 0,4465 | 20/20 |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 19,5 GB | 90,6% | 0,1851 | 20/20 |

Prueba held-out (chats nuevos de ultrachat test_sft y GSM8K items 20-69):

| Build | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 3-bit (esta build) | 13,4 GB | 88,7% | 0,1433 | 47/50 |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 19,5 GB | 91,5% | 0,0801 | 47/50 |
| bf16 original (referencia) | no disponible | 100% | 0 | 47/50 |

Medido en un MacBook Pro M5 Max el 29 de noviembre de 2026. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible; la model card remite a la tarjeta original de Google para los benchmarks del modelo base.

## Requisitos de hardware

- Memoria recomendada: 24 GB de memoria unificada para esta build de 3 bits (segun la model card).
- Builds alternativas del mismo autor: 4-bit con 18,4 GB en disco (24 GB justo o 32 GB recomendado) y 2.5-bit con 14,1 GB en disco (24 GB).
- Hardware objetivo: Apple Silicon (probado en MacBook Pro M5 Max). No esta pensado para GPU NVIDIA.
- Cabe en equipos Mac de consumo con 24 GB o mas de memoria unificada.
- Despliegue: `mlx-vlm` (version probada 0.7.11) mediante `mlx_vlm.generate` o `mlx_vlm.server` (API compatible con OpenAI). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 vs bf16 (held-out) | KL (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LayerFit 3-bit (este) | 31,27B | no disponible | 88,7% | 0,1433 | Apache-2.0 | MLX, 14,6 GB |
| unsloth UD-MLX-3bit | 31B (base) | no disponible | 91,5% | 0,0801 | Apache-2.0 (base) | MLX, 19,5 GB |
| Estandar 3-bit (mismo tamano) | 31B (base) | no disponible | no disponible (84,9% en el test principal) | no disponible (0,4465 en el test principal) | Apache-2.0 (base) | MLX, 13,4 GB de pesos de texto |

La comparativa se limita a las builds MLX de 3 bits citadas por el autor. No se dispone de datos de otros modelos multimodales de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion medible: top-1 del 88,7% frente a bf16 en el conjunto held-out, con un error KL de 0,1433.
- Frente a la build de unsloth del mismo nivel de bits, esta version tiene menor fidelidad (88,7% frente a 91,5%) pero ocupa menos espacio en disco (14,6 GB frente a 19,5 GB).
- Solo es ejecutable con MLX en Apple Silicon; no hay pesos GGUF ni compatibilidad con ecosistemas CUDA.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta cuantizacion; aplican los del modelo base.
- El modo thinking, los ajustes de muestreo y los benchmarks oficiales deben consultarse en la tarjeta de google/gemma-4-31B-it.
- La licencia es Apache-2.0, igual que el modelo base, pero conviene revisar el archivo `NOTICE` del repositorio para los terminos de la conversion.
- LayerFit es una marca registrada de NetProjects; el autor no esta afiliado a Google.
- El modelo se publico el 29 de noviembre de 2026 y tiene 53 descargas, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Build LayerFit 4-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-4bit
- Build LayerFit 2.5-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Build comparable de unsloth: https://huggingface.co/unsloth/gemma-4-31b-it-UD-MLX-3bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Sitio del autor: https://netprojects.com
