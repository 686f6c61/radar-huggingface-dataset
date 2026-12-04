# vogel61/Qwen4-35B-A3B-oQ2.7h-mtp

## Resumen

Qwen4-35B-A3B-oQ2.7h-mtp es una cuantizacion mixta del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario vogel61 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint comprimido mediante la herramienta oQ (oMLX v0.8.5), que aplica precision mixta por tensor para reducir el peso del modelo manteniendo la estructura original. El resultado es un repositorio de 28,5 GB con 27.444 millones de parametros reales en safetensors, pensado para su uso con la libreria MLX en hardware Apple Silicon.

El modelo base es un MoE multimodal (image-text-to-text) con atencion a texto e imagen, e incluye una cabeza MTP (multi-token prediction) que sugiere decodificacion especulativa integrada. La cuantizacion emplea un esquema poco habitual: un 74,6% de los pesos logicos corresponden a una tabla de embeddings N-gram cuantizada a 4 bits (grupo 32), mientras que el modelo de lenguaje ocupa solo 5.659 millones de parametros logicos. Esto da un promedio efectivo de 18,028 bits/peso sin contar la tabla N-gram, o 8,306 bits/peso para el checkpoint completo.

La relevancia de esta ficha es acotada: es una publicacion de cuantizacion con cero descargas y cero likes en el momento de la consulta, sin model card detallada sobre capacidades, entrenamiento o benchmarks. Su interes practico reside en la posibilidad de ejecutar un modelo multimodal de gran tamano en equipos con memoria unificada limitada mediante MLX, a costa de una perdida de precision no documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con cabeza MTP; cuantizacion mixta oQ |
| Parametros totales | 27.444.443.795 (27,444B) |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 4-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, U32, N-gram affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B, no un modelo entrenado de forma independiente. La arquitectura subyacente es un transformer MoE multimodal con capacidad de procesar imagen y texto (pipeline image-text-to-text), al que se anade una cabeza MTP (multi-token prediction) de 0,859B parametros logicos, orientada a decodificacion especulativa o prediccion de varios tokens por paso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion mixta aplicado por oQ: cada componente recibe una precision distinta segun su sensibilidad. El modelo de lenguaje (5,659B logicos) se almacena en 14,290 GB; la tabla de embeddings N-gram (20,480B logicos) se comprime a 4 bits con grupo 32 y ocupa 12,800 GB; la torre de vision (0,447B) ocupa 0,893 GB y la cabeza MTP (0,859B) 0,510 GB. El desglose por formatos incluye 2,802B parametros en U32 (10,438 GiB, el 32% del almacenamiento) y 0,501B en BF16, lo que indica que una parte relevante del checkpoint permanece sin cuantizar.

## Capacidades

- Generacion de texto y procesamiento multimodal imagen-texto, segun el pipeline declarado image-text-to-text.
- Prediccion multi-token mediante la cabeza MTP incluida en el checkpoint.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible, aunque es esperable en la familia Qwen4; no se documenta en la model card.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado en formato MLX y ocupa 28,5 GB, por lo que puede cargarse en equipos con memoria unificada de 32 GB o superior, permitiendo ejecutar un modelo multimodal de 27B parametros sin GPU dedicada.
- Prototipado de aplicaciones imagen-texto en local: al ser un pipeline image-text-to-text, sirve para experimentar con descripcion de imagenes o respuesta a preguntas visuales en un entorno de desarrollo sin depender de APIs externas.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta con detalle la distribucion de bits por componente, lo que lo convierte en un caso de estudio util para comparar precision mixta frente a cuantizacion uniforme.
- Pruebas de decodificacion especulativa: la presencia de la cabeza MTP permite experimentar con prediccion multi-token en MLX y medir su impacto en latencia.
- Investigacion sobre degradacion por cuantizacion agresiva: con un promedio efectivo de 8,306 bits/peso y un 10,2% de pesos en U32, es adecuado para estudiar el equilibrio entre tamano y calidad en modelos MoE multimodales.
- Despliegue de bajo consumo en estaciones de trabajo Mac: al no requerir CUDA, encaja en flujos de trabajo de oficina o laboratorio con hardware Apple, aunque sin garantias de calidad documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 28,5 GB de almacenamiento; se recomienda al menos 32 GB de memoria unificada para cargar el checkpoint con margen para el contexto.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (series M1/M2/M3/M4 con 32 GB o mas); no se documenta soporte para CUDA.
- GPU de consumo: no aplicable en el sentido habitual; en Apple Silicon cabe en configuraciones de 32 GB, 64 GB y superiores.
- Opciones de despliegue: libreria MLX (declarada); vLLM, llama.cpp, Ollama y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.7h-mtp (este) | 27,444B reales | no disponible | MLX safetensors | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de cuantizacion MLX de la familia Qwen | no disponible | no disponible | MLX | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- La cuantizacion agresiva (promedio efectivo de 8,306 bits/peso, con la tabla N-gram a 4 bits) puede degradar la calidad respecto al modelo base; no se documenta ninguna evaluacion de perdida de precision.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar si se permite uso comercial; debe verificarse en el repositorio del modelo base.
- No se declaran idiomas soportados ni longitud de contexto, lo que limita la planificacion de despliegues multilingues o con ventanas largas.
- Riesgo de alusion: inherente a los modelos generativos; no hay evaluaciones publicadas para este checkpoint.
- Sesgos conocidos: no documentados.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado el mismo dia (2026-12-04), por lo que no hay evidencia de uso en produccion ni validacion por la comunidad.
- El formato MLX restringe el despliegue a hardware Apple Silicon; no es portable a ecosistemas CUDA sin reconversion.
- La presencia de un 10,2% de pesos en U32 y un 1,8% en BF16 indica que parte del checkpoint no esta cuantizada, lo que afecta al tamano final y debe tenerse en cuenta al estimar memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vogel61/Qwen4-35B-A3B-oQ2.7h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
