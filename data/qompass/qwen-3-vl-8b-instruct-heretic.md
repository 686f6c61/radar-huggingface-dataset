# qompass/Qwen-3-VL-8B-Instruct-heretic

## Resumen

Qwen-3-VL-8B-Instruct-heretic es una variante "abliterada" (decensurada) del modelo vision-lenguaje Qwen3-VL-8B-Instruct desarrollado por Alibaba Qwen. La version heretic ha sido producida por heretic-org mediante la herramienta Heretic v1.3.0, que aplica una tecnica de abliteration sobre los pesos del modelo original para eliminar los mecanismos de rechazo, y este repositorio concreto es un espejo publico mantenido por el usuario qompass. El modelo conserva la arquitectura y capacidades del original, pero modifica el comportamiento de rechazo ante peticiones que el modelo base denegaria.

El modelo base es un transformer denso de aproximadamente 8.770 millones de parametros, con capacidades multimodales (imagen-texto-a-texto), contexto nativo de 256.000 tokens ampliable a 1 millon, y mejoras especificas en percepcion visual, razonamiento espacial, OCR en 32 idiomas y comprension de video de larga duracion. Incorpora innovaciones arquitectonicas como Interleaved-MRoPE, DeepStack y alineacion texto-marca temporal.

La relevancia de esta ficha radica en que combina un modelo frontera de vision-lenguaje con una modificacion de seguridad que altera sustancialmente su comportamiento en produccion. El modelo original rechaza el 100% de las peticiones de la bateria de evaluacion de Heretic, mientras que esta variante rechaza solo 6 de cada 100, con una divergencia KL de 0,0214 respecto al original. Esto lo hace util para investigacion sobre alineamiento y seguridad, pero problemático para despliegues comerciales sin supervision adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-lenguaje), familia Qwen3-VL |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256.000 tokens nativo, ampliable a 1.000.000 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | no disponible de forma explicita; el modelo base soporta OCR en 32 idiomas y capacidades multilingues |
| Licencia | Apache-2.0 (pesos y salidas); la herramienta Heretic es AGPL-3.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 17,5 GB |
| Tipo de pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct |
| Herramienta de modificacion | Heretic v1.3.0 (p-e-w/heretic) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-VL-8B-Instruct: un transformer denso multimodal que combina un codificador visual ViT con un modelo de lenguaje, fusionando caracteristicas mediante la tecnica DeepStack (fusion de caracteristicas ViT multinivel para alinear imagen y texto con detalle fino). Emplea Interleaved-MRoPE, que asigna frecuencias posicionales completas sobre tiempo, anchura y altura, mejorando el razonamiento sobre video de horizonte largo. Ademas incorpora alineacion texto-marca temporal para localizacion precisa de eventos en video, superando el esquema T-RoPE.

El entrenamiento del modelo base incluye preentrenamiento multimodal a gran escala y un ajuste de instrucciones (Instruct) con datos de vision-lenguaje. La model card original menciona mejoras en reconocimiento visual amplio (celebrities, anime, productos, landmarks, flora y fauna), OCR en 32 idiomas y comprension de texto equiparable a LLMs puros. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

Sobre esta base, la modificacion heretic aplica abliteration: una intervencion sobre los pesos que identifica y suprime las direcciones de activacion asociadas al comportamiento de rechazo. Los parametros publicados incluyen direction_index 19,36, max_weight de 1,49 en attn.o_proj y 0,90 en mlp.down_proj, entre otros. El resultado es un modelo con divergencia KL de 0,0214 respecto al original y una tasa de rechazo de 6/100 frente a 100/100 del modelo base. El proceso es reproducible segun el autor.

## Capacidades

- Generacion de texto y comprension de lenguaje natural con calidad equiparable a LLMs puros segun el autor del modelo base.
- Razonamiento multimodal: analisis causal y respuestas logicas basadas en evidencia en dominios STEM y matematicas.
- Percepcion visual avanzada: reconocimiento de objetos, posiciones, puntos de vista y oclusiones; grounding 2D y 3D para IA encarnada.
- Comprension de video de larga duracion con indexacion a nivel de segundo y recuperacion completa en videos de horas.
- OCR en 32 idiomas, robusto ante baja iluminacion, desenfoque e inclinacion; mejor manejo de caracteres raros o antiguos y jerga.
- Agente visual: opera interfaces graficas de PC y movil, reconoce elementos, comprende funciones e invoca herramientas.
- Codigo visual: genera Draw.io, HTML, CSS y JavaScript a partir de imagenes y videos.
- Soporte de tool calling y function calling (heredado del modelo base Instruct).
- Capacidades de agente y razonamiento multi-paso.
- Contexto largo nativo de 256K tokens ampliable a 1M para documentos y video extensos.
- Comportamiento decensurado: reduce drasticamente los rechazos ante peticiones que el modelo original denegaria.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration afecta al comportamiento de rechazo con una metrica cuantificable (6/100 rechazos, KL 0,0214), util para comparar tecnicas de desalineacion y sus efectos colaterales.
- Automatizacion de interfaces graficas: como agente visual puede reconocer elementos de UI en capturas de PC o movil, comprender su funcion e invocar acciones, adecuado para pruebas de regresion de aplicaciones o RPA.
- Analisis de documentos extensos con OCR multilingue: con 256K de contexto y OCR en 32 idiomas, puede procesar libros, contratos o informes escaneados en baja calidad e inclinacion, extrayendo estructura y contenido.
- Generacion de codigo a partir de maquetas visuales: convierte imagenes o videos de interfaces en Draw.io, HTML, CSS o JavaScript, apropiado para prototipado rapido de front-end.
- Analisis de video de vigilancia o deportivo: la indexacion a nivel de segundo y la comprension de dinamicas temporales permiten localizar eventos concretos en grabaciones de horas.
- Razonamiento espacial para robotica o IA encarnada: el grounding 3D y la percepcion de oclusiones y puntos de vista lo hacen adecuado para tareas de manipulacion y navegacion.
- Generacion de contenido sin restricciones de rechazo: en entornos de investigacion creativa o redaccion donde el modelo base denegaria peticiones, esta variante mantiene la utilidad sin bloqueos, siempre bajo supervision y cumplimiento legal.

## Benchmarks y rendimiento

La informacion proporcionada incluye las siguientes metricas de la modificacion heretic respecto al modelo original:

| Metrica | Este modelo | Modelo original (Qwen3-VL-8B-Instruct) |
|---|---|---|
| Divergencia KL | 0,0214 | 0 (por definicion) |
| Rechazos | 6/100 | 100/100 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MMMU, etc.) para esta variante. La model card original referencia graficas de rendimiento multimodal y de texto puro del modelo base, pero no se incluyen valores numericos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 17,5 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para contexto corto y bastante mas para contexto largo.
- En cuantizacion de 8 bits: alrededor de 9-10 GB de pesos, viable en GPUs de 16-24 GB.
- En cuantizacion de 4 bits: alrededor de 5-6 GB de pesos, viable en GPUs consumer de 8-12 GB, aunque el contexto largo y el procesamiento de video incrementan mucho el uso de memoria.
- GPUs recomendadas: A100 40/80 GB o H100 para contexto completo de 256K y video; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado; RTX 3090, 4080 o 4070 Ti para cuantizaciones de 8 y 4 bits.
- Cabe en GPU consumer: si, en cuantizaciones de 4-8 bits y contextos moderados; el contexto de 1M requiere hardware de datacenter.
- Opciones de despliegue: transformers (con Qwen3VLForConditionalGeneration y AutoProcessor), vLLM, llama.cpp/Ollama (si se generan cuantizaciones GGUF, no listadas en el repo), TGI. Se recomienda flash_attention_2 para acelerar y ahorrar memoria en escenarios multi-imagen y video.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen-3-VL-8B-Instruct-heretic (este) | 8,77B | 256K (hasta 1M) | Apache-2.0 | Variante decensurada, rechazos 6/100 |
| Qwen3-VL-8B-Instruct (original) | 8,77B | 256K (hasta 1M) | Apache-2.0 | Modelo base, rechazos 100/100, KL 0 |
| Qwen3-VL-4B-Instruct | ~4B | 256K (hasta 1M) | Apache-2.0 | Version menor de la misma familia, menor coste de inferencia |
| Qwen3-VL MoE (variantes) | no disponible | 256K (hasta 1M) | Apache-2.0 | Arquitectura MoE de la misma generacion, orientada a escala cloud |

La informacion disponible no incluye comparativas numericas de rendimiento frente a estos modelos; los datos de la tabla se limitan a parametros, contexto y licencia conocidos.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo: el modelo puede generar contenido que el original denegaria, incluyendo material potencialmente danino, ofensivo o ilegal segun el contexto. Requiere supervision y filtros externos en produccion.
- Riesgo de alucinacion: como todo LLM, puede inventar hechos, referencias o detalles visuales; la modificacion heretic no corrige este comportamiento y podria agravarlo en dominios sensibles.
- Divergencia respecto al original: aunque la KL es baja (0,0214), la modificacion puede degradar sutilmente capacidades en tareas que dependian de las direcciones suprimidas.
- Limitaciones de idioma: la informacion disponible no detalla los idiomas de texto soportados mas alla del OCR en 32 idiomas; conviene validar el rendimiento en castellano antes de desplegar.
- Restricciones de licencia: los pesos y salidas son Apache-2.0, pero la herramienta Heretic es AGPL-3.0; si se redistribuye o modifica el proceso de generacion, revisar las obligaciones de la AGPL.
- Es un espejo de terceros (qompass) de la publicacion original de heretic-org; verificar la procedencia e integridad de los pesos antes de usarlos en produccion.
- Sin datos de benchmarks estandar ni de latencia/throughput en la informacion disponible; es necesario evaluar el modelo en el caso de uso concreto.
- El contexto de 1M y el procesamiento de video implican un coste de memoria y computo elevado; no es viable en GPU consumer para esos escenarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qompass/Qwen-3-VL-8B-Instruct-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Publicacion original de heretic-org: https://huggingface.co/heretic-org/Qwen-3-VL-8B-Instruct-heretic
- Qwen Chat: https://chat.qwenlm.ai/
- Paper Qwen3-VL (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL (arxiv:2502.13923): https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL (arxiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (arxiv:2308.12966): https://arxiv.org/abs/2308.12966
