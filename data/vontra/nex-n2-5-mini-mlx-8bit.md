# Vontra/Nex-N2.5-mini-MLX-8bit

## Resumen

Nex-N2.5-mini-MLX-8bit es una conversion cuantizada a 8 bits del modelo Nex-N2.5-mini de Nex-AGI, adaptada para su ejecucion en Apple Silicon mediante la libreria MLX. La conversion la firma TensorFold (publicada bajo la cuenta Vontra en Hugging Face) como estandar comunitario, no como lanzamiento oficial del autor original. El modelo es multimodal (texto e imagen) y emplea una arquitectura de mezcla de expertos (MoE) identificada como `qwen3_5_moe`, con 35.107.181.936 parametros totales segun los pesos safetensors.

El problema que resuelve es practico: permitir que un modelo de vision-lenguaje de gran tamano se ejecute en equipos Mac con memoria unificada, sin necesidad de GPUs dedicadas. La cuantizacion affine de MLX-VLM aplica 8 bits con group size 64, aunque no todos los tensores se cuantizan: el conversor reporta una media de 8,596 bits por peso, y los modulos multimodales excluidos por el predicado por defecto conservan mayor precision.

La relevancia actual es doble. Por un lado, ofrece una via de despliegue local en Apple Silicon para un modelo MoE multimodal. Por otro, la model card es inusualmente honesta sobre lo que se ha validado y lo que no: pruebas basicas de aritmetica, tool calling formateado y vision sintetica, pero sin evaluacion completa de codigo, agentes o contexto largo. La licencia Apache-2.0 del repositorio original facilita su uso comercial, aunque el autor de la conversion advierte que los benchmarks upstream no evaluan esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (mixture-of-experts, vision-language) |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine MLX-VLM, group size 64 (media 8,596 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura es de mezcla de expertos con capacidad de vision y lenguaje, etiquetada como `qwen3_5_moe`. El checkpoint BF16 original declara una capa MTP (multi-token prediction), pero el conversor no encontro tensores MTP coincidentes en el checkpoint inspeccionado, por lo que esta release no ofrece decodificacion MTP probada y debe mantenerse desactivada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base. La unica innovacion tecnica documentada corresponde a la conversion: cuantizacion affine de MLX-VLM con 8 bits y group size 64, con exclusion selectiva de modulos multimodales que retienen mayor precision. La validacion se realizo con oMLX 0.6.4 sobre un Apple Silicon Studio con 256 GiB de memoria unificada.

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo de razonamiento configurable mediante `reasoning_effort`.
- Comprension de imagenes (pipeline image-text-to-text): identificacion de contenido visual sintetico verificado en las pruebas.
- Aritmetica exacta: la comprobacion registrada devolvio 323 para 17 x 19 con muestreo recomendado.
- Tool calling / function calling: se verifico el formateo de una llamada forzada a herramienta meteorologica con argumento "Paris", aunque no se ejecuto la llamada.
- Generacion de codigo: cuatro peticiones probadas, dos completadas y dos truncadas por el limite de 4096 tokens; los bloques completos se validaron sintacticamente, no se ejecutaron.
- Salida estructurada JSON: la prueba paso.
- Generacion de texto largo controlado: una historia de 884 palabras dentro del rango solicitado de 700-900.
- Capacidades multilingues: no disponible.
- Capacidades de agente multi-paso: no verificadas.

## Casos de uso

- Asistente de vision local en Mac: el modelo puede describir y clasificar imagenes directamente en un equipo Apple Silicon con memoria unificada, sin enviar datos a la nube, lo que resulta adecuado para flujos con requisitos de privacidad.
- Prototipado de agentes con tool calling: la verificacion del formateo de llamadas a herramientas permite usar el modelo para construir prototipos de agentes que invocan APIs, siempre que se valide la ejecucion real de las llamadas en el pipeline propio.
- Generacion de codigo asistida en local: con 35.000 millones de parametros totales y arquitectura MoE, puede integrarse en editores o scripts de desarrollo para autocompletado y generacion de funciones, teniendo en cuenta el limite practico observado de 4096 tokens de salida.
- Extraccion de datos estructurados: la prueba superada de salida JSON lo hace util para convertir texto libre o imagenes en registros estructurados en pipelines de ingestion.
- Generacion de contenido textual largo: la prueba de 884 palabras dentro de un rango objetivo sugiere uso para redaccion controlada por longitud, como resumenes extensos o articulos.
- Experimentacion e investigacion en Apple Silicon: sirve como banco de pruebas para estudiar el comportamiento de modelos MoE multimodales cuantizados en MLX, comparando precision y latencia frente al checkpoint BF16.
- Educacion y demostraciones offline: al ejecutarse localmente, permite montar demos de vision-lenguaje en entornos sin conectividad ni GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones upstream no evaluan esta cuantizacion.

Datos de rendimiento medidos por el autor de la conversion:

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput de salida | 77-81 tokens por segundo de API | End-to-end, cuatro peticiones de codigo, sin control de estado de cache |
| Memoria pico por peticion | no medida | - |
| Limites de ajuste de contexto | no medidos | - |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 37,7 GB en disco; la inferencia requiere memoria unificada suficiente para los pesos mas el contexto y las activaciones, aunque el autor no ha medido la memoria pico por peticion ni los limites de ajuste de contexto, por lo que no se reclama ninguna recomendacion de tier de memoria para Mac.
- GPU recomendadas: Apple Silicon con memoria unificada; la validacion se hizo en un Apple Silicon Studio con 256 GiB.
- Cabe en GPU consumer: no aplica de forma directa, ya que el formato MLX esta pensado para Apple Silicon, no para GPUs NVIDIA o AMD.
- Opciones de despliegue: oMLX 0.6.4 (probado); MLX-VLM como base de la conversion. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 77-81 tokens de salida por segundo de API transcurrido en las pruebas de codigo, sin benchmark controlado de decodificacion.
- Muestreo recomendado upstream: temperature 0.7, top_p 0.95, top_k 40. Evitar decodificacion greedy, que reprodujo un bucle de repeticion en las pruebas del autor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas del modelo base como para establecer una comparativa cuantitativa fiable con alternativas. La informacion proporcionada no incluye modelos comparables con parametros, contexto y rendimiento verificables.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Nex-N2.5-mini-MLX-8bit | 35,1 B totales | no disponible | apache-2.0 | MLX safetensors 8-bit |
| Nex-N2.5-mini (BF16) | no disponible | no disponible | apache-2.0 | safetensors BF16 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La validacion es basica: pruebas de aritmetica, tool calling formateado, vision sintetica, JSON y generacion de texto; no constituye una evaluacion completa de codigo, vision o agentes.
- Dos de cuatro peticiones de codigo se truncaron por el limite de 4096 tokens; la correccion del codigo generado no se verifico, solo su sintaxis.
- Las llamadas a herramientas se comprobaron en formato, no se ejecutaron.
- La calidad en contexto largo, conversaciones multi-turno y vision general queda sin verificar.
- La memoria pico y los limites de ajuste de contexto no se han medido, por lo que no hay recomendaciones fiables de memoria para Mac.
- La decodificacion MTP no esta probada y debe mantenerse desactivada.
- La decodificacion greedy puede producir bucles de repeticion; usar el muestreo recomendado.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta cuantizacion.
- Es una conversion comunitaria independiente, no un lanzamiento oficial de Nex-AGI; los benchmarks upstream no aplican a esta version.
- La licencia Apache-2.0 permite uso comercial, pero se debe verificar el cumplimiento de las condiciones del modelo base y atribuir correctamente a Nex-AGI y a los contribuyentes upstream.
- El rendimiento medido (77-81 tokens/s) es end-to-end y no un benchmark controlado de decodificacion, con estado de cache no controlado y subidas a HF solapadas durante las pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/Vontra/Nex-N2.5-mini-MLX-8bit
- Modelo base: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Repositorio upstream: https://github.com/nex-agi/Nex-N2.5
- Sitio de Nex-AGI: https://nex-agi.com/
- TensorFold (autor de la conversion): https://huggingface.co/TensorFold
- TensorFold web: https://tensorfold.dev
