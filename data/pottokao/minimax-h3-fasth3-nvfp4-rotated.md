# pottokao/MiniMax-H3-FastH3-NVFP4-rotated

## Resumen

MiniMax-H3-FastH3-NVFP4-rotated es una cuantizacion NVFP4 con rotacion Hadamard del modelo FastH3, que a su vez es una destilacion de MiniMax-H3 (modelo de generacion de video con audio sincronizado de MiniMaxAI). La publica el usuario pottokao como un unico archivo safetensors de aproximadamente 12,8 GB, pensado para ejecutarse integramente en una GPU Blackwell de 16 GB sin offload a CPU, usando el kernel nativo W4A4 de nunchaku (SVDQuant).

El interes tecnico esta en tres decisiones concretas: la cuantizacion a 4 bits en pesos y activaciones (NVFP4) con una rotacion Hadamard de bloque 256 aplicada en tiempo de ejecucion antes de la GEMM, que reparte los valores atipicos y evita que la rejilla de 4 bits quede dominada por unos pocos valores grandes; la destilacion de FastH3 a solo 4 pasos de muestreo (frente a los ~10 habituales en recetas NVFP4 estandar); y el empaquetado en un solo archivo con bloques NVFP4, una AdaLN de rango 32 en base de curvas y zonas aisladas en bf16.

El resultado, segun las mediciones del autor en una RTX 5070 Ti de 16 GB, es un clip de 124 fotogramas a 832x480 en unos 25-30 segundos de denoising, con audio estéreo a 32 kHz preservado y un pico de VRAM de 13,7 GB. Es, por tanto, una pieza de infraestructura para inferencia local de video generativo, no un modelo fundacional nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para video con audio sincronizado; derivado de MiniMax-H3 con destilacion VSA de FastVideo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generacion por difusion, no por contexto de tokens) |
| Tipos de cuantizacion | NVFP4 (W4A4) con rotacion Hadamard de bloque 256 en runtime; islas en bf16; AdaLN en base de curvas de rango 32 |
| Idiomas soportados | no disponible (prompts de texto; idiomas no declarados) |
| Licencia | MiniMax-H3 Community License (uso comercial con atribucion; solicitud a MiniMax para EE. UU., Reino Unido, UE y Corea del Sur; autorizacion separada por encima de 20 M USD/año) |
| Formato de pesos | safetensors (archivo unico `h3_fasth3_T1.safetensors`, ~12,8 GB) |

## Arquitectura y entrenamiento

La base es MiniMax-H3, un transformer de difusion que genera video y audio sincronizado de forma conjunta. Sobre el se aplica FastH3, la variante de FastVideo destilada a 4 pasos e incorporando destilacion VSA (una tecnica de atencion dispersa que acelera el paso de inferencia a costa de recortar la longitud maxima de clip). Esta ficha no dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni la presencia de RLHF o DPO en el modelo original; esa informacion no esta incluida en la model card.

La contribucion propia de esta publicacion es la cuantizacion. Los pesos se almacenan en NVFP4 (4 bits en pesos y activaciones) y, antes de cada GEMM, se aplica una rotacion Hadamard de bloque 256 estilo QuaRot. La rotacion reparte los valores atipicos a lo largo de la rejilla de cuantizacion, de modo que esta no queda dominada por unos pocos valores grandes. El autor reporta una comparacion con pesos identicos y solo la rotacion activada o desactivada: la version rotada mantiene bordes nitidos y reflejos definidos, mientras que la no rotada se ve velada y suaviza el detalle de plano medio; la mejora es de aproximadamente +70% en una metrica de nitidez basada en varianza laplaciana, y superior en todas las metricas IQA sin referencia empleadas. El coste es de un ~15% adicional por paso y un dibujo distinto para una misma semilla. El empaquetado final incluye 200 capas lineales en NVFP4 rotado, 0 capas protegidas en bf16, una AdaLN comprimida a rango 32 (frente a los 26 GB que necesitaria sin comprimir) y una huella de offload a CPU de solo ~1,2 GB.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio sincronizado a 32 kHz en estéreo.
- Generacion en 4 pasos de muestreo, gracias a la destilacion de FastH3.
- Resoluciones soportadas en una tarjeta de 16 GB: 480p (832x480) y 768p; el limite de longitud de clip depende de la resolucion.
- Longitud maxima de clip en modo dinamico: ~12,9 s (310 fotogramas) a 480p y ~5,17 s (124 fotogramas) a 768p.
- Modo VSA: mucho mas rapido por paso pero con clips mas cortos (480p ~2,8 s / 68 fotogramas; 768p no cabe).
- Inferencia integra en GPU, sin offload a CPU, con pico de VRAM de 13,7 GB.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni vision de entrada; es un modelo generativo de video, no un LLM conversacional.

## Casos de uso

- Prototipado rapido de video generativo en estacion de trabajo: con 4 pasos y ~25-30 s por clip de 124 fotogramas a 480p en una RTX 5070 Ti, permite iterar sobre prompts y semillas en minutos en lugar de horas, sin depender de APIs externas.
- Generacion de clips con audio para redes sociales: el modelo produce audio sincronizado a 32 kHz en la misma pasada, lo que elimina el paso separado de doblaje o Foley en piezas cortas de menos de 13 segundos.
- Previsualizacion de storyboards y animaticos: a 480p y con clips de hasta 310 fotogramas, un equipo de animacion puede generar versiones preliminares de secuencias antes de comprometer render final en la linea de 8 pasos.
- Demos interactivas en ferias y entornos de exhibicion: al caber entero en una GPU consumer Blackwell de 16 GB con cero offload, se puede desplegar en un equipo de sobremesa sin servidor dedicado.
- Investigacion sobre cuantizacion de modelos de difusion: el par rotado/no rotado con pesos identicos y las metricas IQA incluidas en el repositorio sirven como banco de pruebas reproducible para estudiar el efecto de la rotacion Hadamard en W4A4.
- Generacion de material de referencia para VFX y composicion: clips cortos de alta fidelidad en detalle fino (rostros, agua, neones) que el pipeline de postproduccion puede usar como placa de referencia o para rotoscopia.
- Evaluacion de kernels NVFP4 en Blackwell: util para ingenieros que quieran medir el rendimiento del kernel nunchaku W4A4 frente a alternativas fp8 (que caen a GEMM en bf16) en cargas de difusion de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a un modelo de generacion de video. El autor si publica mediciones de inferencia y de calidad perceptual:

| Metrica | Valor reportado |
|---|---|
| Hardware de medida | 1x RTX 5070 Ti 16 GB, en caliente, solo DiT |
| Pico de VRAM | 13,7 GB |
| Offload a CPU | ~1,2 GB (clase base) |
| 480p (832x480) | ~5,7 s/paso x 4 pasos; clip de 124 fotogramas en ~25-30 s de denoising |
| Longitud maxima, 480p, modo dinamico | ~12,9 s (310 fotogramas) |
| Longitud maxima, 768p, modo dinamico | ~5,17 s (124 fotogramas) |
| Modo VSA, 480p | ~2,8 s por clip (68 fotogramas) |
| Modo VSA, 768p | no cabe en 16 GB |
| Aceleracion frente a receta NVFP4 estandar | ~1,9x extremo a extremo (4 pasos frente a ~10) |
| Coste de la rotacion Hadamard | ~15% por paso |
| Nitidez (proxy de varianza laplaciana) | ~+70% con rotacion frente a sin rotacion |
| Calidad frente a fp8/bf16 | misma nitidez perceptual segun el autor; NVFP4 usa kernel fp4 nativo, fp8 cae a GEMM bf16 |

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-FastH3-NVFP4-rotated (esta ficha) | no disponible | clips de hasta ~12,9 s a 480p | NVFP4 W4A4 rotado, 4 pasos | MiniMax-H3 Community | Hugging Face, requiere nodo ComfyUI propio |
| MiniMax-H3-NVFP4-rotated (linea base de 8 pasos, mismo autor) | no disponible | mismo limite por resolucion | NVFP4 W4A4 rotado, 8 pasos | MiniMax-H3 Community | Hugging Face |
| MiniMax-H3 original (MiniMaxAI) | no disponible | no disponible | bf16 (referencia) | MiniMax-H3 Community | Hugging Face |
| FastH3 (FastVideo) | no disponible | no disponible | bf16 (referencia) | no disponible | no disponible |

La comparativa cuantitativa entre estas variantes se limita a lo reportado por el autor: la linea de 8 pasos ofrece mayor nitidez a costa de velocidad, y esta linea de 4 pasos es ~1,9x mas rapida extremo a extremo. No hay datos publicados que permitan comparar con otros modelos de video de la competencia en esta informacion.

## Limitaciones y advertencias

- La licencia MiniMax-H3 Community exige atribucion para uso comercial; los usuarios de EE. UU., Reino Unido, UE y Corea del Sur deben solicitar autorizacion a MiniMax, y las organizaciones con mas de 20 M USD de ingresos anuales necesitan autorizacion separada. Verificar antes de cualquier despliegue en produccion.
- El sampler importa: con `res_multistep` el modelo produce parpadeo (strobing) en escenas de alto contraste como neones, lluvia o agua. El autor recomienda `euler` con schedule `simple`, sigma shift 12, CFG 1.0 y 4 pasos.
- La rotacion Hadamard introduce un ~15% de coste por paso y altera el resultado para una misma semilla respecto a la version sin rotar; las semillas no son intercambiables entre ambas variantes.
- El limite de longitud de clip depende de la resolucion: a 768p solo caben ~5,17 s en 16 GB, y el modo VSA a 768p no entra en la tarjeta.
- Requiere hardware Blackwell (RTX 50-series o GB10), Linux, torch 2.12.1+cu130 y un wheel de nunchaku para cu13/torch2.12; no funciona en GPUs anteriores sin recompilar o sin el kernel adecuado.
- Depende de un nodo de ComfyUI propio (`H3RotNVFP4Loader`) publicado por el mismo autor; no es un checkpoint cargable con los nodos estandar de ComfyUI.
- El repositorio tiene 0 descargas y 5 likes en el momento de la consulta, y fue creado en septiembre de 2026; no hay validacion independiente de las metricas reportadas por el autor.
- No se dispone de informacion sobre sesgos, tasas de alucinacion visual, limitaciones idiomaticas de los prompts ni comportamiento en dominios sensibles; la model card no los aborda.
- La calidad frente a fp8/bf16 se afirma equivalente solo con las metricas IQA del propio autor; no hay evaluacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pottokao/MiniMax-H3-FastH3-NVFP4-rotated
- Linea base de 8 pasos: https://huggingface.co/pottokao/MiniMax-H3-NVFP4-rotated
- Nodo cargador y metodo completo: https://huggingface.co/pottokao/H3-RotNVFP4-ComfyUI-Loader
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- FastVideo (FastH3, destilacion VSA): no disponible en la informacion proporcionada
- nunchaku / SVDQuant: no disponible en la informacion proporcionada
- ComfyUI: no disponible en la informacion proporcionada
