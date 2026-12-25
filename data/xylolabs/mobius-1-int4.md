# Xylolabs/mobius-1-INT4

## Resumen

mobius-1-INT4 es una cuantizacion en INT4 (agrupacion de grupo 32) del modelo multimodal vllm-sr/mobius-1, publicada por Xylolabs. El modelo original trabaja como clasificador zero-shot multimodal (entrada imagen-texto) mediante el tipo de modelo `muse_glimmer` y el pipeline `zero-shot-classification`, con una API de decision (`decide`) que responde a preguntas con criterios definidos por el usuario.

La cuantizacion reduce el peso de los pesos a 24,1 GB, frente a los 60,3 GB de la version BF16 del mismo modelo, manteniendo las vision weights en BF16 y las de readout y seis extensiones en FP32 con sus pesos originales. Segun la model card, la version INT4 de Xylolabs conserva el 99,61% de acuerdos con BF16 y una KL media de 0,00083 sobre 5.602 preguntas, lo que la hace relevante para despliegues en entornos con presupuesto de VRAM limitado sin renunciar a la precision del modelo original.

La ficha se publica bajo licencia Apache-2.0, igual que el modelo base, y esta pensada para ejecutarse en Transformers (>=5.17) con `trust_remote_code=True` en un entorno CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tipo de modelo `muse_glimmer`, multimodal imagen-texto) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona una peticion de 4.080 tokens en la prueba de latencia) |
| Tipos de cuantizacion | INT4 con agrupacion de grupo 32 (GPTQ / compressed-tensors); vision weights en BF16; readout y seis extensiones en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 24,2 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base ni los datos de entrenamiento del original; solo indica que el modelo pertenece al tipo `muse_glimmer`, es multimodal (imagen-texto) y expone un metodo `decide` que responde preguntas con criterios estructurados. El modelo base es `vllm-sr/mobius-1` (revision `2085611f76`), y esta version es una cuantizacion GPTQ con configuracion de grupo 32 aplicada a los pesos.

La cuantizacion deja en BF16 los pesos de vision y en FP32 el readout y seis extensiones, lo que explica que el tamano total (24,1 GB) sea ligeramente superior al de la cuantizacion INT4 de vllm-sr (23,0 GB). No se ha publicado informacion sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Clasificacion zero-shot multimodal imagen-texto mediante el metodo `decide`, con criterios definidos explicitamente en forma de mapa de preguntas y opciones.
- Razonamiento sobre preguntas de opcion multiple y respuesta estructurada (el ejemplo oficial usa preguntas con criterios del tipo "completed" / "failed").
- Procesamiento de entradas de texto e imagen (pipeline `image-text-to-text`).
- Ejecucion con `trust_remote_code=True` y `device_map="cuda"` en Transformers.
- Compatibilidad con endpoints (`endpoints_compatible` segun las etiquetas del repo).
- No se mencionan capacidades de tool calling, uso de agentes, thinking mode, audio ni otros modos especiales en la informacion disponible.

## Casos de uso

- Clasificacion de incidencias con imagen y texto: el modelo puede responder a preguntas estructuradas sobre capturas, fotos o documentos acompanantes para etiquetar el estado de un proceso (por ejemplo, "backup completado / fallido" en el ejemplo oficial).
- Validacion automatizada de formularios o tickets: dado un criterio definido por el equipo, el modelo decide sobre la evidencia textual o visual, con un coste de inferencia menor gracias a la cuantizacion INT4.
- Moderacion o triaje de contenido multimodal: al recibir una imagen y una descripcion, el modelo puede clasificar el contenido en categorias predefinidas en modo zero-shot sin reentrenamiento.
- Enrutado de solicitudes en atencion al cliente: el modelo decide a que categoria pertenece una solicitud a partir de texto e imagen adjunta, permitiendo derivarla al flujo adecuado.
- Control de calidad en pipelines documentales: clasificacion zero-shot de documentos escaneados o fotografias frente a criterios de cumplimiento definidos por el usuario.
- Evaluacion de resultados de sistemas automaticos: uso del modelo como arbitro o clasificador de segundo nivel cuando existe una pregunta y un conjunto cerrado de respuestas posibles.
- Despliegue en entornos con VRAM limitada: la version INT4 permite ejecutar el modelo en una unica GPU de gama alta (por ejemplo, H200 segun la medicion de la model card) con un pico de 29,44 GB de memoria, frente a los 60,3 GB de la version BF16.

## Benchmarks y rendimiento

La model card publica resultados de exactitud de la cuantizacion frente a la version BF16 del modelo base, medidos sobre 5.602 preguntas de 1.897 peticiones. "Agreement" es la proporcion de preguntas con la misma respuesta que BF16, "Mean KL" compara las probabilidades de respuesta con BF16, y "Correct answers" se calcula sobre 1.104 preguntas con respuesta conocida.

| Version | Pesos | Agreement con BF16 | Mean KL | Correct answers |
|---|---:|---:|---:|---:|
| Xylolabs INT4 | 24,1 GB | 99,61% | 0,00083 | 94,66% |
| vllm-sr INT4 | 23,0 GB | 99,32% | 0,00153 | 95,02% |
| vllm-sr FP8 | 35,2 GB | 99,77% | 0,00028 | 95,11% |
| vllm-sr BF16 | 60,3 GB | 100,00% | 0,00000 | 95,20% |

Latencia publicada: en una NVIDIA H200 con Transformers 5.17.0, una peticion de 4.080 tokens tardo 1,51 s (mediana de cinco ejecuciones en caliente) con un pico de memoria de proceso de 29,44 GB. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada: 29,44 GB de pico de proceso medidas en la model card para una peticion de 4.080 tokens en H200. El repo ocupa 24,2 GB, por lo que el peso en disco es de 24,1 GB y el margen adicional corresponde a activaciones y overhead de ejecucion.
- GPU recomendada: NVIDIA H200 (medicion oficial). Una GPU con al menos ~30 GB de VRAM disponible es el minimo practico segun esa medicion.
- GPU de consumo: no cabe en RTX 4090 (24 GB) con los datos publicados; no se dispone de mediciones para otras consumer GPU.
- Despliegue: Transformers >=5.17 con `torch`, `accelerate` y `pillow`, usando `trust_remote_code=True` y `device_map="cuda"`. Las etiquetas incluyen `compressed-tensors` y `endpoints_compatible`, pero no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Throughput/latencia: 1,51 s por peticion de 4.080 tokens en H200 (mediana de 5 ejecuciones en caliente).

## Comparativa con modelos similares

| Modelo | Formato | Pesos | Licencia | Agreement con BF16 | Mean KL | Correct answers |
|---|---|---:|---|---:|---:|---:|
| Xylolabs mobius-1-INT4 | INT4 (grupo 32) | 24,1 GB | Apache-2.0 | 99,61% | 0,00083 | 94,66% |
| vllm-sr INT4 | INT4 | 23,0 GB | Apache-2.0 (base) | 99,32% | 0,00153 | 95,02% |
| vllm-sr FP8 | FP8 | 35,2 GB | Apache-2.0 (base) | 99,77% | 0,00028 | 95,11% |
| vllm-sr BF16 | BF16 | 60,3 GB | Apache-2.0 (base) | 100,00% | 0,00000 | 95,20% |

No se dispone de datos para comparar con modelos de clasificacion zero-shot multimodal de otras familias; la unica comparativa publicada es frente a las propias versiones del modelo base.

## Limitaciones y advertencias

- El modelo esta cuantizado en INT4, por lo que su respuesta no es identica a la de BF16: 99,61% de agreement y 0,00083 de KL media, con un 94,66% de respuestas correctas frente al 95,20% de BF16.
- La model card no documenta sesgos conocidos ni evalúa sesgos demograficos o culturales.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad o generacion libre; el modelo esta orientado a decision con criterios cerrados, y no se recomienda su uso fuera de ese patron sin validacion.
- Idiomas soportados: no disponibles. La model card no indica cobertura linguistica y el ejemplo oficial esta en ingles.
- Restricciones: licencia Apache-2.0, que permite uso comercial y modificaciones con atribucion; conviene revisar las notas NOTICE y la licencia del modelo base.
- Requiere `trust_remote_code=True` en Transformers y un entorno CUDA, lo que implica ejecutar codigo remoto y limita despliegues fuera de Python/NVIDIA.
- Los datos de latencia son de una unica GPU (H200); no hay mediciones para GPU de consumo ni para otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/mobius-1-INT4
- Modelo base: https://huggingface.co/vllm-sr/mobius-1
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md (referenciado en la model card dentro del repo)
- Resultados de exactitud por tamano: accuracy-by-size.csv (referenciado en la model card)
- Graficas: accuracy-mean-kl-dark.png y accuracy-top1-dark.png (en el repo)
- Licencia y avisos: LICENSE y NOTICE (en el repo)
