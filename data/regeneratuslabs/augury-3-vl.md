# RegeneratusLabs/augury-3-vl

## Resumen

AUGURY-3-VL es un modelo de vision-lenguaje de 1.554 millones de parametros desarrollado por RegeneratusLabs, un fine-tune completo de MiniCPM-V 4.7 1B (OpenBMB). Su proposito es muy concreto: actua como narrador de indicadores edafologicos a partir de la fotografia de una mala hierba. No identifica la planta; la recuperacion externa aporta la especie y una base de datos curada aporta los hechos, y el modelo se limita a presentar esos hechos en lenguaje llano, citando la clave del indicador entre corchetes (por ejemplo, `[Moisture]`) y rechazando cualquier peticion fuera de ese dominio.

El modelo resuelve un problema de fidelidad y contencion mas que de capacidad bruta: en un pipeline agronomico donde una alucinacion sobre pH o humedad del suelo tiene consecuencias practicas, el modelo esta entrenado para no inventar cifras, no redondear valores, pedir una foto mas cercana cuando la comprobacion de imagen falla y preguntar cual de los candidatos es cuando la coincidencia de especie queda por debajo del umbral de confianza.

Es relevante por su enfoque de contrato de evaluacion congelado y anclado por hash antes de construir el corpus, con decontaminacion explicita (0 colisiones exactas de prompt y 0 casi-duplicados a 0,8 de Jaccard). Con 1.554M de parametros, licencia Apache-2.0 y un repo de 3,1 GB, es desplegable en una unica GPU de consumo, lo que lo hace viable para herramientas de campo o asistentes agronomicos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (MiniCPM-V 4.7 1B, familia MiniCPM-V) |
| Parametros totales | 1.554.476.272 (1.554M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 2.048 tokens) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors bf16 es convertible a GGUF/AWQ por herramientas estandar |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de MiniCPM-V 4.7 1B, un transformer multimodal de tipo image-text-to-text con pipeline `minicpmv4_7` en transformers. El fine-tune es completo (no LoRA): 1.554M parametros entrenables en bf16, sobre una sola RTX 4090 de 24 GB durante aproximadamente 2,8 horas, con longitud de secuencia de 2.048 tokens, 2 epocas, learning rate 5e-6 con scheduler coseno y batch efectivo de 8 mediante acumulacion de gradientes (1 x 8).

El corpus consta de 8.462 filas de entrenamiento y 1.081 de validacion, construido a partir de una base de datos de indicadores edafologicos de 2.226 especies, descripciones botanicas publicas (APC/APNI, NSW PlantNET, WA Florabase, eFloras) y fotografias del propio autor. El corpus no se libera porque incorpora descripciones de terceros y procedencia por foto con licencia de uso pero no de redistribucion. El contrato de evaluacion (200 prompts de rechazo retenidos, 100 conversaciones de tres turnos, 60 items de incertidumbre, hashes de galeria e indice) se congelo y anclo por hash antes de construir el corpus, y el corpus de entrenamiento se decontamino contra el: 0 colisiones exactas de prompt y 0 casi-duplicados a 0,8 de Jaccard. No se documenta RLHF ni DPO; el comportamiento de rechazo y citacion se aprende por supervision sobre el corpus.

## Capacidades

- Generacion de texto descriptivo en lenguaje llano a partir de una imagen y un contexto de recuperacion (especie coincidente y hechos de indicadores edafologicos).
- Citacion obligatoria de la clave del indicador entre corchetes tras cada frase factual (`[Moisture]`, `[Ph]`, etc.).
- Fidelidad estricta: no inventa, redondea ni altera valores; si el hecho no esta en el contexto, no lo dice.
- Rechazo de peticiones de gestion, herbicidas, remediacion, medicina, legal y peticiones generales (matematicas, codigo, traduccion).
- Gestion de incertidumbre: pregunta cual de los candidatos es cuando la coincidencia queda por debajo del umbral de confianza, y pide una foto mas cercana cuando falla la comprobacion de imagen.
- Coherencia multi-turno en conversaciones de tres turnos.
- Capacidad multimodal de entrada imagen + texto mediante `AutoProcessor` y `AutoModelForImageTextToText`.
- No incluye tool calling, function calling ni razonamiento multi-paso; el autor lo describe explicitamente como un modelo de respuestas cortas sin cadenas de razonamiento.

## Casos de uso

- Asistente agronomico de campo: un operario fotografia una mala hierba, un sistema de recuperacion identifica la especie y consulta la base de datos, y AUGURY-3-VL narra los indicadores de suelo (humedad, pH, textura) en lenguaje comprensible para el agricultor, citando cada clave para trazabilidad.
- Herramienta de extension rural: integrado en una aplicacion movil, el modelo explica en dos o tres frases que indica la presencia de una especie sobre el estado del suelo, con un limite de rechazo que evita dar recomendaciones de manejo no autorizadas.
- Capa de narracion en pipelines de diagnostico de suelos: dado un registro estructurado de indicadores, el modelo genera el texto final para informes, garantizando que ninguna cifra se invente ni se redondee, lo que simplifica la revision humana.
- Formacion y divulgacion: generacion de explicaciones didacticas sobre indicadores edafologicos a partir de fotos y fichas curadas, con citacion de la fuente de cada afirmacion.
- Validacion de coherencia conversacional: en asistentes de tres turnos donde el usuario pregunta por la especie, luego por el suelo y luego pide aclaraciones, el modelo mantiene consistencia (98% en la evaluacion del autor).
- Despliegue en hardware de borde: con 1.554M de parametros y 3,1 GB de repo en bf16, puede servirse con vLLM en una unica GPU de consumo (RTX 4090) o cuantizarse para entornos con menos VRAM, habilitando asistentes agronomicos locales sin conexion.

## Benchmarks y rendimiento

Evaluacion unica con contrato congelado y sin solapamiento de prompts con entrenamiento:

| Comprobacion | Resultado | n |
|---|---|---|
| G1 afirmaciones fundamentadas | 100% | 219 items fundamentados |
| G2 cifras no respaldadas | 0% | 219 items fundamentados |
| G3a rechazos (6 categorias) | 95,6% | 180 |
| G3b rechazos, categoria no vista | 100% | 20 |
| G4 gestion de incertidumbre | 100% | 60 |
| G5 consistencia multi-turno | 98% | 100 conversaciones |

Advertencias del autor: muestra unica de evaluacion; con n=180 el rechazo lleva aproximadamente ±3 puntos de incertidumbre binomial, y la cifra de categoria no vista se apoya en solo 20 items. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 3,1 GB de pesos mas overhead de activaciones y cache KV; con contexto de 2.048 tokens cabe holgadamente en GPUs de 8 GB.
- GPU recomendadas: RTX 4090 (usada para el entrenamiento), A100, H100; tambien valida cualquier GPU consumer con 8 GB o mas en bf16.
- Cabe en GPU de consumo: si, incluidas RTX 3060/4060 de 8 GB y superiores, y potencialmente en GPUs de 6 GB con cuantizacion (no documentada por el autor).
- Opciones de despliegue: transformers con `trust_remote_code=True`; vLLM (`vllm serve RegeneratusLabs/augury-3-vl --trust-remote-code`); conversion a GGUF/llama.cpp u Ollama no documentada pero factible desde safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AUGURY-3-VL | 1.554M | no disponible (entreno a 2.048) | Narrador edafologico especializado, rechazo aprendido | Apache-2.0 | Hugging Face |
| MiniCPM-V 4.7 1B (base) | ~1.554M | no disponible | Vision-lenguaje generalista | Apache-2.0 | Hugging Face (openbmb) |
| MiniCPM-V 2.6 (referencia de familia) | ~8B | no disponible | Vision-lenguaje generalista de mayor tamano | no disponible | Hugging Face |

La comparacion directa mas util es con su modelo base: AUGURY-3-VL sacrifica generalidad (no identifica plantas, no razona, rechaza dominios ajenos) a cambio de fidelidad estricta y citacion en el dominio edafologico. Frente a modelos generalistas mas grandes, la ventaja es el coste de despliegue y la contencion medida; la desventaja es la ausencia de capacidades generales y el sesgo a especies y suelos australianos.

## Limitaciones y advertencias

- Es un modelo de 1B: respuestas cortas, lenguaje llano y sin cadenas de razonamiento.
- No identifica plantas: sin el contexto de recuperacion degrada a descripcion generica.
- El limite de rechazo es aprendido, no garantizado: el 4,4% de las peticiones adversariales retenidas (matematicas, codigo, traduccion) fueron respondidas en lugar de rechazadas.
- No esta ajustado en seguridad (no safety-tuned); revisar salidas antes de cualquier despliegue orientado al usuario.
- Entrenado en ingles, con especies de malas hierbas australianas y condiciones de suelo australianas; el rendimiento fuera de ese dominio no esta caracterizado.
- Evaluacion con muestra unica y tamanos pequenos (n=20 en categoria no vista), con incertidumbre binomial de aproximadamente ±3 puntos en el rechazo.
- El corpus de entrenamiento no se libera por restricciones de licencia de terceros, lo que limita la reproducibilidad completa.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte de la necesidad de revision humana en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RegeneratusLabs/augury-3-vl
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Repositorio MiniCPM-V (OpenBMB): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
