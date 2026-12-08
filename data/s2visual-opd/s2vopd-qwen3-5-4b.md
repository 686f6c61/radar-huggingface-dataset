# S2Visual-OPD/S2VOPD-Qwen3.5-4B

## Resumen

S2VOPD-Qwen3.5-4B es un modelo vision-language de percepción visual fina desarrollado por S2Visual-OPD, un grupo de investigación vinculado al paper *Self-Supervised Visual On-Policy Distillation* (arXiv:2608.14144). Se construye como un fine-tune del modelo base Qwen/Qwen3.5-4B y su contribución principal no es tanto el modelo en sí como el método de entrenamiento: destilación on-policy auto-supervisada en la que el propio estudiante genera sobre una vista degradada de la imagen mientras un profesor EMA puntúa el mismo prefijo sobre la imagen original limpia. No hay modelo profesor más grande, ni modelo de recompensa, ni anotación humana.

El modelo resuelve un problema concreto: la pérdida de detalle visual fino en tareas de percepción (lectura de texto en imágenes de alta resolución, localización de objetos pequeños, conteo). Con 5.174.964.736 parámetros reales en safetensors (etiquetado comercialmente como "4B" por su base), un único epoch de 65 pasos de entrenamiento y un dataset de solo 6.241 muestras, consigue resultados notables en benchmarks de percepción fina como V* Bench (91,10) o HR-Bench 4K (86,75).

Es relevante ahora porque demuestra que la destilación on-policy sin profesor externo puede mejorar capacidades de percepción visual con un coste de entrenamiento muy bajo, y porque se publica con licencia Apache 2.0 sobre un base model de la familia Qwen3.5, lo que facilita su evaluación y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (image-text-to-text), basada en Qwen3.5-4B con adaptador visual; tipo exacto de vision encoder no disponible |
| Parametros totales | 5.174.964.736 (dato real de safetensors) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible de forma explicita; el entrenamiento usa prompt <= 8192 tokens y respuesta <= 1024, y la evaluacion matematica emplea hasta 24576 tokens de generacion |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors en bfloat16 es cuantizable a GGUF/AWQ/GPTQ con herramientas estandar, pero no se publican versiones cuantizadas |
| Idiomas soportados | No disponibles de forma explicita; hereda los del base Qwen3.5-4B (no confirmado en la informacion proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16); tamano del repo 20,7 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y anade capacidad de entrada visual mediante un pipeline image-text-to-text. La innovacion central es el procedimiento de entrenamiento: destilacion on-policy auto-supervisada. El estudiante genera sobre una vista degradada de la imagen y un profesor EMA (tasa de actualizacion 0,05) puntua el mismo prefijo sobre la imagen original limpia. La discrepancia entre ambas distribuciones es la senal de entrenamiento completa, formulada como una JSD generalizada (alpha=0,5, top-k=100 renormalizado dentro del top-k del profesor, is_clip=2,0). La divergencia es grande exactamente en los tokens que dependen de detalle visual fino y casi nula en el resto.

El entrenamiento es extremadamente corto: 65 pasos (un epoch), batch de 96 prompts con n=8 rollouts, learning rate 2e-6 con 10 pasos de warmup, prompt <= 8192 y respuesta <= 1024. El dataset es Vision-OPD-6K, 6.241 muestras sin cajas delimitadoras: ambas vistas provienen de la imagen original y se elimina la pista de caja roja de cada pregunta. Cada imagen recibe exactamente una degradacion, elegida entre tres familias al 30% cada una (resolucion no uniforme, zoom-out, downscale con jitter fotometrico) y un 10% se deja intacta. El autor justifica no apilar degradaciones: destruirian la imagen y la brecha profesor-estudiante dejaria de informar sobre detalle visual.

## Capacidades

- Comprension visual de grano fino: lectura de texto en imagenes, localizacion de objetos pequenos, conteo y reconocimiento en escenas de alta resolucion (hasta 8K segun HR-Bench).
- Razonamiento matematico multimodal: resuelve problemas sobre figuras y diagramas (MathVista, MathVerse, MathVision, WeMath).
- Generacion de texto y conversacion multi-turno en modalidad image-text-to-text.
- Razonamiento de cadena larga: la evaluacion matematica requiere hasta 24.576 tokens de generacion, lo que sugiere capacidad de razonamiento extendido.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modelo es conversacional pero no se documentan capacidades agenticas.
- Capacidades multilingues: no disponibles; la model card no detalla idiomas. Existe un benchmark MME-RealWorld-CN con resultados, lo que sugiere competencia en chino ademas de ingles.
- Capacidades especiales: no se documenta thinking mode explicito ni audio; la etiqueta de tarea es image-text-to-text.

## Casos de uso

- Digitalizacion y extraccion de datos de documentos: el modelo esta optimizado para detalle visual fino, por lo que puede leer texto pequeno y tablas en escaneos o capturas de alta resolucion, util en pipelines de facturas, formularios e informes.
- Inspeccion visual de calidad industrial: con buena puntuacion en ZoomBench (57,75) y deteccion de regiones pequenas, puede emplearse para detectar defectos o componentes en imagenes de linea de produccion donde el objeto ocupa una fraccion minima del encuadre.
- Analisis de imagenes satelitales o de dron: HR-Bench 4K y 8K miden rendimiento en alta resolucion, escenario tipico de teledeteccion donde hay que localizar elementos pequenos en escenas amplias.
- Tutoria educativa de matematicas y ciencias: los resultados en MathVista (79,70) y WeMath (87,64) permiten resolver y explicar problemas sobre figuras, util en plataformas de aprendizaje que reciben fotos de ejercicios.
- Accesibilidad: descripcion detallada de imagenes para personas con discapacidad visual, aprovechando la percepcion fina para no omitir texto ni elementos pequenos del entorno.
- Investigacion en destilacion multimodal: el modelo sirve como referencia reproducible del metodo S2VOPD, con codigo y dataset publicos, para experimentar con destilacion on-policy sin profesor externo en otros dominios.
- Moderacion y verificacion de contenido visual: analisis de capturas y memes donde el texto incrustado y los detalles pequenos son relevantes para la clasificacion.

## Benchmarks y rendimiento

Percepcion fina (decodificacion greedy, 4096 tokens, seed 42):

| Benchmark | Puntuacion |
|---|---|
| V* Bench | 91,10 |
| ZoomBench | 57,75 |
| HR-Bench 4K | 86,75 |
| HR-Bench 8K | 82,62 |
| MME-RealWorld | 76,43 |
| MME-RealWorld-CN | 71,91 |
| Media | 77,76 |

Razonamiento matematico (24576 tokens, T=0,3, top-p 0,95, top-k 20, presence penalty 1,5, seed 42; juez Qwen2.5-72B-Instruct):

| Benchmark | Puntuacion |
|---|---|
| MathVista | 79,70 |
| MathVerse | 73,63 |
| MathVision | 65,03 |
| WeMath | 87,64 |
| Media | 76,50 |

El autor advierte que el presupuesto largo de generacion es necesario: con 16k tokens, entre un 8% y un 11% de las generaciones siguen alcanzando el limite, por lo que resultados bajo protocolo greedy/4096 no son comparables. No se proporcionan resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los 5.174.964.736 parametros ocupan aproximadamente 10,3 GB solo en pesos; con cache KV y overhead de activaciones conviene contar con 16-24 GB para contextos moderados. En cuantizacion 8 bits, unos 6-7 GB; en 4 bits, alrededor de 3-4 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion con contexto largo (la suite matematica usa hasta 24.576 tokens de generacion y FlashAttention-2); L40S o RTX 6000 Ada para produccion con batching moderado.
- Consumer GPU: cabe en RTX 4090 (24 GB) en bfloat16 para una sola peticion con contexto moderado, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Despliegue: la model card muestra uso con transformers (AutoModelForImageTextToText, dtype bfloat16, flash_attention_2, device_map="cuda"). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo multimodal Qwen3.5, la compatibilidad con vLLM depende del soporte de esa arquitectura en la version correspondiente (no confirmado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Percepcion fina | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| S2VOPD-Qwen3.5-4B | 5,17B | No disponible (entrenamiento 8192) | V* Bench 91,10; media 77,76 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4B (nominal) | No disponible | No disponible en esta ficha | Segun base (no confirmada) | Hugging Face |
| Alternativas de percepcion fina de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable. La unica referencia directa es el base model Qwen3.5-4B, sobre el que se aplica el fine-tune.

## Limitaciones y advertencias

- El modelo se entrena unicamente para percepcion visual fina y razonamiento matematico multimodal; no se documentan mejoras en otras capacidades y podria degradar comportamiento generalista del base.
- Entrenamiento muy corto (65 pasos, 6.241 muestras): el ajuste es superficial y puede no generalizar fuera de la distribucion de Vision-OPD-6K.
- La evaluacion matematica depende de un juez externo (Qwen2.5-72B-Instruct) y de un presupuesto de 24.576 tokens; resultados con protocolos mas cortos no son comparables y el modelo puede no terminar la respuesta en contextos limitados.
- Riesgo de alucinacion: no se reportan tasas de hallucination ni evaluaciones de fidelidad; en tareas de lectura de texto pequeno, errores de OCR pueden producir respuestas plausibles pero incorrectas.
- Sesgos: no se documenta analisis de sesgos demograficos, culturales o de genero; el dataset de entrenamiento es pequeno y de origen no auditado en esta ficha.
- Idiomas: no se declaran idiomas soportados; el rendimiento fuera de ingles y chino no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que deben verificarse antes de produccion.
- No se publican versiones cuantizadas ni integraciones con servidores de inferencia de alto rendimiento; el despliegue en produccion requiere trabajo adicional de empaquetado.
- El identificador de la model card en el ejemplo de uso es "s2vopd/S2VOPD-Qwen3.5-4B", distinto del ID del repositorio en Hugging Face ("S2Visual-OPD/S2VOPD-Qwen3.5-4B"); conviene verificar la ruta correcta antes de cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/S2Visual-OPD/S2VOPD-Qwen3.5-4B
- Paper: https://arxiv.org/abs/2608.14144
- Pagina del proyecto: https://williamium3000.github.io/s2vopd/
- Codigo: https://github.com/williamium3000/s2vopd
- Dataset de entrenamiento: https://huggingface.co/datasets/yuanqianhao/Vision-OPD-6K
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
