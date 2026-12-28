# Xylolabs/mobius-1-INT4

## Resumen

mobius-1-INT4 es la version cuantizada a 4 bits (INT4) del modelo multimodal vllm-sr/mobius-1, publicada por Xylolabs el 25 de diciembre de 2026. Se trata de un modelo de tipo image-text-to-text orientado a clasificacion zero-shot y a tareas de decision estructurada (metodo `decide`), empaquetado para su uso directo con Transformers mediante `trust_remote_code`. El repositorio ocupa 24,2 GB en formato safetensors.

Su relevancia radica en la eficiencia de la cuantizacion: segun la model card, con 24,1 GB de pesos obtiene una divergencia KL media de 0,0008 frente a BF16, un 46% inferior a la build INT4 de 23,0 GB del publicador original (0,0015), y eleva la concordancia de respuestas del 99,3% al 99,6%. El precio es una ligera perdida en precision sobre preguntas etiquetadas (94,7% frente a 95,0%). La licencia Apache-2.0 y la compatibilidad con endpoints facilitan su integracion en produccion.

La informacion disponible no detalla la arquitectura interna, el numero de parametros ni la longitud de contexto del modelo original; estos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (custom_code, transformers) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (GPTQ, compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que mobius-1-INT4 es una cuantizacion INT4 del modelo base vllm-sr/mobius-1, realizada con GPTQ y empaquetada con compressed-tensors. El modelo emplea codigo personalizado (`custom_code`) que requiere `trust_remote_code=True` en Transformers (version >= 5.17 segun el quickstart). La model card expone una interfaz de alto nivel mediante el metodo `decide`, que recibe preguntas estructuradas con criterios de eleccion y devuelve decisiones, lo que sugiere un diseno orientado a clasificacion y enrutamiento controlado.

No se especifican en la informacion proporcionada el tipo de transformer, el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el esquema de calibracion GPTQ mas alla de los resultados de fidelidad frente a BF16.

## Capacidades

- Clasificacion zero-shot mediante el pipeline `zero-shot-classification`.
- Entrada multimodal image-text-to-text (imagenes y texto).
- Decision estructurada con el metodo `decide(question, questions)`, que admite preguntas de tipo `choice` con criterios etiquetados.
- Cuantizacion INT4 con alta fidelidad frente a BF16 (99,6% de concordancia y KL media de 0,0008 sobre 5.602 preguntas).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, modo de razonamiento ni idiomas concretos.

## Casos de uso

- Enrutamiento y triaje de tickets: el metodo `decide` permite clasificar cada incidencia en categorias predefinidas con criterios explicitos, reduciendo la necesidad de prompting libre y facilitando la integracion en sistemas de soporte.
- Clasificacion de documentos con imagen: al aceptar entradas image-text, puede etiquetar capturas, formularios o documentos escaneados en categorias predefinidas dentro de un flujo zero-shot.
- Moderacion de contenido: la decision estructurada sobre criterios binarios o multiclase permite construir filtros reproducibles con menor varianza que la generacion libre.
- Extraccion de estados en pipelines de automatizacion: la demo de la model card (`backup` completado o fallido) ilustra el uso para inferir el estado de una tarea a partir de un registro textual.
- Despliegue en entornos con VRAM limitada: la cuantizacion INT4 reduce la huella de pesos a 24,1 GB con 29,44 GB de memoria GPU pico en H200, lo que permite ejecutar el modelo en GPUs de 32-48 GB.
- Evaluacion comparativa de cuantizaciones: el modelo incluye BENCHMARKS.md con divergencia KL y concordancia frente a BF16, util para decidir entre builds INT4 en pipelines de investigacion.
- Clasificacion batch a gran escala: el procesamiento de preguntas estructuradas con 1,51 s de mediana para una peticion de 4.080 tokens permite estimar costes de ejecucion en volumen.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 5.602 preguntas medidas en una H200, frente a la build INT4 del publicador original y a BF16:

| Metrica | Xylolabs INT4 (24,1 GB) | INT4 publicador original (23,0 GB) | BF16 |
|---|---:|---:|---:|
| Concordancia de respuestas | 99,6% | 99,3% | referencia |
| Divergencia KL media | 0,0008 | 0,0015 | referencia |
| Precision en preguntas etiquetadas | 94,7% | 95,0% | no disponible |

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria GPU pico medida: 29,44 GB en una H200 con los pesos INT4 de 24,1 GB.
- GPU recomendadas: H200 para las cifras publicadas; por huella de memoria, cualquier GPU con 32 GB o mas de VRAM (por ejemplo A100 40 GB) deberia poder cargar el modelo, aunque no hay mediciones publicadas en esas tarjetas.
- GPU de consumo: no cabe en GPUs consumer de 16-24 GB en INT4 con el tamano de pesos actual; no se documentan variantes GGUF ni cuantizaciones adicionales.
- Despliegue: Transformers >= 5.17 con PyTorch, Accelerate y Pillow; carga mediante `AutoModel.from_pretrained` con `trust_remote_code=True` y `device_map="cuda"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 1,51 s de mediana por peticion de 4.080 tokens en H200.
- Entorno: requiere entorno CUDA de Python; el modelo se puede cargar desde disco local con la variable `MOBIUS_MODEL`.

## Comparativa con modelos similares

| Modelo | Pesos | Concordancia con BF16 | KL media | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Xylolabs/mobius-1-INT4 | 24,1 GB | 99,6% | 0,0008 | Apache-2.0 | Hugging Face |
| Build INT4 del publicador original | 23,0 GB | 99,3% | 0,0015 | Apache-2.0 (heredada) | no disponible |
| vllm-sr/mobius-1 (BF16) | no disponible | referencia | referencia | no disponible | Hugging Face |

No se dispone de datos de otros modelos multimodales de la misma categoria para comparar parametros, contexto o rendimiento en tareas estandar; no disponible.

## Limitaciones y advertencias

- La cuantizacion INT4 introduce una perdida medible: la precision en preguntas etiquetadas baja al 94,7% frente al 95,0% de la build del publicador original.
- La precision absoluta en el conjunto de evaluacion es del 94,7%, lo que implica aproximadamente un 5,3% de respuestas incorrectas en preguntas etiquetadas.
- No se documentan sesgos conocidos, pero la ausencia de datos sobre composicion del dataset impide evaluar riesgos de sesgo.
- No se especifican idiomas soportados ni longitud de contexto, por lo que no se puede garantizar cobertura multilingue ni ventanas largas.
- Requiere `trust_remote_code=True`: el codigo personalizado del repositorio se ejecuta en local, con el riesgo de seguridad que ello implica.
- La interfaz depende de la metodologia `decide` y del selector de preguntas; no se documenta soporte para generacion libre ni tool calling.
- Los datos de rendimiento se han medido unicamente en H200; el comportamiento en otras GPU no esta verificado.
- Licencia Apache-2.0, permisiva para uso comercial, pero conviene revisar NOTICE y el estado de licencia del modelo base vllm-sr/mobius-1.
- El recuento de parametros no esta verificado y no debe inferirse el tamano del modelo a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/mobius-1-INT4
- Modelo base: https://huggingface.co/vllm-sr/mobius-1
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/mobius-1-int4/
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/mobius-1-INT4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/mobius-1-INT4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/mobius-1-INT4/blob/main/NOTICE
