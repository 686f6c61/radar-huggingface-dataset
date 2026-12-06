# netprojects/Qwen-Concept-27B-LayerFit-MLX-3bit

## Resumen

Qwen-Concept-27B-LayerFit-MLX-3bit es una cuantizacion de 3 bits del modelo multimodal ConceptCountry/qwen-concept-27b, publicada por NetProjects (Paris Michalas) para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base es una edicion de pesos de Qwen3.8-27B orientada a reducir el numero de tokens de razonamiento, con torre de vision y cabeza de prediccion multi-token (MTP). Esta version ocupa 13,1 GB en disco y esta pensada para Macs con 24 GB de memoria unificada.

La innovacion principal es el metodo LayerFit, una busqueda por capas que asigna presupuestos de bits desiguales a cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) en funcion de su sensibilidad a la cuantizacion, manteniendo el mismo tamano total que una cuantizacion uniforme de 3 bits. Segun el autor, esto mejora la fidelidad respecto al modelo en bf16 sin aumentar el peso en disco.

El modelo conserva la torre de vision en bf16 y la cabeza MTP en 8 bits para acelerar la decodificacion especulativa. La licencia es Apache-2.0, heredada del modelo base, y los pesos estan en formato MLX safetensors, compatibles con mlx-lm, mlx-vlm y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5 / Qwen3.8) con atencion lineal hibrida, torre de vision y cabeza MTP; cuantizacion mixta por capas (LayerFit) |
| Parametros totales | 28.206.101.232 (~28,2 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits con precision mixta por capas (LayerFit); torre de vision en bf16; cabeza MTP en 8 bits. Existen builds de 2, 2.5, 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible (el modelo base es multilingue segun la familia Qwen, sin listado oficial en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 13,2 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint ConceptCountry/qwen-concept-27b, que a su vez deriva de Qwen3.8-27B. La arquitectura combina bloques de atencion estandar con bloques de atencion lineal (hibrida), incorpora una torre de vision para entrada image-text-to-text y anade una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa con el propio modelo como draft model. El checkpoint pesa 28,2 mil millones de parametros, lo que sugiere una arquitectura densa o cuasi-densa sin datos publicos sobre parametros activos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La edicion de pesos de ConceptCountry ("weight-edited Qwen3.8-27B that thinks with fewer tokens") no se detalla en la model card. La innovacion tecnica documentada en esta publicacion es exclusivamente la cuantizacion LayerFit: una busqueda por capas que mide la degradacion de cada bloque (MLP, atencion, atencion lineal, embeddings, cabeza de salida) a baja precision y distribuye el presupuesto de bits donde mas impacta. El autor indica que la receta de bits se calculo sobre la base Qwen3.8-27B y se revalido sobre este modelo; el detalle esta en `layerfit-recipe.json`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think), verificado por el autor con 2/2 pruebas superadas.
- Generacion de codigo, con 3/3 pruebas de coding superadas segun la model card.
- Aritmetica y razonamiento matematico basico (GSM8K-50 con thinking desactivado: 45/50).
- Entrada de imagen (image-text-to-text) mediante torre de vision conservada en bf16.
- Tool calling / function calling (prueba de tool call superada segun el autor).
- Decodificacion especulativa mediante cabeza MTP en 8 bits, usando el propio modelo como draft model.
- Capacidades multilingues: no confirmadas explicitamente en la model card, aunque el arnes de evaluacion menciona pasajes en ingles, otros idiomas, codigo, tool calls y matematicas.

## Casos de uso

- Asistente local en Mac con 24 GB: el modelo cabe en memoria unificada y permite conversaciones multi-turno sin conexion, adecuado para entornos con requisitos de privacidad.
- Analisis de imagenes con descripcion o extraccion de informacion: la torre de vision en bf16 permite pasar fotografias o capturas y obtener descripciones o respuestas contextualizadas mediante `mlx_vlm.generate`.
- Generacion de codigo en el portatil del desarrollador: las pruebas de coding y tool call superadas permiten integrarlo en flujos de autocompletado o generacion de funciones con LM Studio o mlx-lm.
- Razonamiento paso a paso con modo thinking: util para depuracion logica, explicacion de errores o resolucion de problemas matematicos con la cabeza MTP acelerando la decodificacion.
- Automatizacion de agentes locales con tool calling: el soporte de function calling permite encadenar llamadas a APIs o scripts en un pipeline local sobre Apple Silicon.
- Prototipado rapido de aplicaciones multimodales: al cargarse con mlx-vlm y LM Studio sin conversion adicional, sirve para validar ideas antes de pasar a despliegues mayores.
- Evaluacion comparativa de cuantizaciones: al existir builds de 2, 2.5, 3, 4, 6 y 8 bits del mismo modelo, es util para estudiar el compromiso entre tamano y calidad en hardware Apple.

## Benchmarks y rendimiento

| Prueba | Resultado | Contexto |
|---|---|---|
| GSM8K-50 (thinking off) | 45/50 | Build de 3 bits |
| Coding | 3/3 | Build de 3 bits |
| Tool call | pass | Build de 3 bits |
| Thinking | 2/2 | Build de 3 bits |
| Concordancia top-1 con bf16 | 88,6% (LayerFit 3-bit) vs 84,4% (3-bit estandar) | Arnes propio del autor, solo pesos de lenguaje |
| Error KL frente a bf16 | 0,0897 (LayerFit) vs 0,1442 (3-bit estandar), 38% menor | Arnes propio del autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible. Los datos de la tabla proceden del arnes interno del autor y no son directamente comparables con evaluaciones publicas de terceros.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,1 GB de pesos; con overhead de contexto y sistema, el autor recomienda un Mac de 24 GB.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 en configuraciones de 24 GB o superiores). No esta pensado para GPU NVIDIA ni AMD.
- Cabe en consumer GPU: si, en Macs de 24 GB; el build de 2 bits (9,1 GB) apunta a Macs de 16 GB y el de 2,5 bits (11,5 GB) como opcion ajustada para 16 GB.
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (multimodal), LM Studio. No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Ajuste adicional: el autor sugiere `sudo sysctl iogpu.wired_limit_mb=12800` para ampliar el limite de memoria cableada de la GPU en configuraciones justas.
- Latencia y throughput: no disponibles; la cabeza MTP en 8 bits esta pensada para acelerar la decodificacion especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Concept-27B-LayerFit-MLX-3bit | 28,2 B | no disponible | 3 bits LayerFit, MLX | Apache-2.0 | Hugging Face, 72 descargas |
| Qwen-Concept-27B-LayerFit-MLX-4bit (mismo autor) | 28,2 B | no disponible | 4 bits LayerFit, MLX | Apache-2.0 | Hugging Face |
| Qwen-Concept-27B-MLX-6bit / 8bit (mismo autor) | 28,2 B | no disponible | 6 y 8 bits, MLX | Apache-2.0 | Hugging Face |
| ConceptCountry/qwen-concept-27b (base) | 28,2 B | no disponible | bf16 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits introduce degradacion respecto a bf16: la concordancia top-1 medida por el autor es del 88,6%, lo que implica divergencias en aproximadamente 1 de cada 9 predicciones.
- Los benchmarks publicados (GSM8K-50, coding 3/3, tool call, thinking) son pruebas reducidas y de arnes propio; no sustituyen a evaluaciones estandarizadas.
- El modelo base es una edicion de pesos de Qwen3.8-27B sin documentacion publica sobre el proceso de edicion, lo que dificulta auditar sesgos o comportamientos especificos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones adicionales en esta publicacion.
- Idiomas soportados no confirmados oficialmente; el rendimiento fuera del ingles y del chino puede degradarse mas alla de lo que ya lo hace la cuantizacion.
- Longitud de contexto no documentada; en un Mac de 24 GB el contexto efectivo estara limitado por la memoria disponible ademas de por la ventana del modelo.
- Licencia Apache-2.0 permite uso comercial, pero el autor no esta afiliado al publicador del modelo base y no ofrece garantias; conviene revisar LICENSE y NOTICE del repositorio.
- Solo funciona en Apple Silicon con MLX; no es desplegable en infraestructura NVIDIA ni en servidores x86 convencionales.
- La marca LayerFit es una marca registrada de NetProjects; el uso del nombre en derivados puede estar restringido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Build de 2 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-2bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-2.5bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
