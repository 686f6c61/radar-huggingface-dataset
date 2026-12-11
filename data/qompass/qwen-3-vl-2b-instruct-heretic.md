# qompass/Qwen-3-VL-2B-Instruct-heretic

## Resumen

Qwen-3-VL-2B-Instruct-heretic es una variante "abliterada" (decensurada) del modelo vision-lenguaje Qwen3-VL-2B-Instruct desarrollado por Alibaba Qwen. La publicacion original corre a cargo de heretic-org, y este repositorio de qompass es un espejo publico creado el 11 de diciembre de 2026. El proceso de abliteracion se realizo con la herramienta Heretic v1.4.0, que elimina direcciones de activacion asociadas al rechazo de peticiones, reduciendo drasticamente la tasa de negativas del modelo.

El modelo base es un transformer denso de 2.127.532.032 parametros (aproximadamente 2B) con capacidades multimodales: procesa imagen, video y texto. Incorpora arquitectura Interleaved-MRoPE, fusion DeepStack de caracteristicas ViT y alineacion texto-marca temporal para modelado temporal de video. El contexto nativo es de 256K tokens, ampliable a 1M, lo que permite manejar libros completos y videos de varias horas.

La relevancia de esta ficha radica en dos factores: por un lado, el modelo base Qwen3-VL-2B es una opcion ligera y capable para despliegue en edge y consumer GPU; por otro, la version heretic reduce los rechazos de 97/100 a 4/100 con una divergencia KL de 0.0627 respecto al original, lo que la hace util para aplicaciones donde el modelo original resulta excesivamente restrictivo. La licencia Apache-2.0 permite uso comercial de los pesos y salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-lenguaje) con Interleaved-MRoPE, DeepStack y alineacion texto-marca temporal |
| Parametros totales | 2.127.532.032 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens nativo, ampliable a 1M |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, probablemente bfloat16) |
| Idiomas soportados | No disponible (OCR soporta 32 idiomas segun la model card del base) |
| Licencia | Apache-2.0 (pesos y salidas); la herramienta Heretic es AGPL-3.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4.3 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers (Qwen3VLForConditionalGeneration) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-2B-Instruct emplea una arquitectura transformer densa con un codificador visual ViT y un decoder de lenguaje. Las innovaciones arquitectonicas documentadas incluyen Interleaved-MRoPE, que asigna frecuencias completas a lo largo de tiempo, anchura y altura para mejorar el razonamiento sobre video de largo horizonte; DeepStack, que fusiona caracteristicas ViT de multiples niveles para capturar detalles finos y afinar la alineacion imagen-texto; y alineacion texto-marca temporal, que sustituye a T-RoPE para localizacion precisa de eventos en video.

Sobre el entrenamiento del modelo base no se proporcionan detalles en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). La modificacion heretic consiste en una abliteracion: se identifican direcciones en el espacio de activaciones (direction_index 15.19) y se aplican pesos de intervencion en las proyecciones `attn.o_proj` (max_weight 1.41, min_weight 1.10) y `mlp.down_proj` (max_weight 1.48, min_weight 0.53), con posiciones y distancias especificas. El proceso es reproducible segun el directorio `reproduce` del repositorio.

## Capacidades

- Generacion de texto y comprension lectora con calidad cercana a LLM puros, segun la model card del base.
- Razonamiento multimodal: analisis causal y respuestas logicas basadas en evidencia en STEM y matematicas.
- Percepcion visual avanzada: reconocimiento de celebridades, anime, productos, puntos de referencia, flora y fauna.
- OCR ampliado a 32 idiomas, robusto en condiciones de baja luz, desenfoque e inclinacion, con mejor manejo de caracteres raros o antiguos y jerga.
- Comprension de video de larga duracion con recuperacion completa e indexacion a nivel de segundo.
- Percepcion espacial avanzada: juicio de posiciones de objetos, puntos de vista y oclusiones; grounding 2D y 3D para IA encarnada.
- Agente visual: opera interfaces graficas de PC y movil, reconoce elementos, comprende funciones e invoca herramientas.
- Codigo visual: genera diagramas Draw.io y HTML/CSS/JS a partir de imagenes o videos.
- Soporte de tool calling y function calling (heredado del base).
- Capacidades de agente y razonamiento multi-paso.
- Modo thinking disponible en la variante Thinking del base (esta version es Instruct).

## Casos de uso

- **Atencion al cliente multimodal**: el modelo puede procesar capturas de pantalla, fotos de productos o documentos escaneados enviados por el usuario y responder en conversaciones multi-turno gracias a su contexto de 256K tokens, manteniendo el historial completo de la interaccion sin truncar.
- **Automatizacion de RPA sobre GUI**: con su capacidad de agente visual, puede reconocer elementos de interfaz en PC y movil, comprender su funcion e invocar herramientas para completar tareas repetitivas de oficina, como rellenar formularios o extraer datos de aplicaciones legacy.
- **Generacion de codigo frontend desde disenos**: a partir de una imagen o video de una interfaz, el modelo produce HTML/CSS/JS o diagramas Draw.io, lo que acelera la conversion de mockups en prototipos funcionales dentro de pipelines de desarrollo.
- **Digitalizacion de documentos con OCR multilingue**: su OCR en 32 idiomas y su robustez ante baja luz, desenfoque e inclinacion permiten extraer texto estructurado de facturas, contratos y documentos historicos con caracteres raros o jerga tecnica.
- **Analisis de video de vigilancia o deportivo**: la alineacion texto-marca temporal y la comprension de video de horas permiten indexar eventos a nivel de segundo y responder preguntas como "que ocurrio en el minuto 47" con recuperacion completa.
- **Asistencia a IA encarnada y robotica**: el grounding 3D y la percepcion espacial permiten al modelo juzgar posiciones y oclusiones de objetos en escenas reales, util para planificacion de manipulacion o navegacion.
- **Investigacion en alineacion y seguridad**: al ser una version abliterada reproducible, sirve para estudiar como la eliminacion de direcciones de rechazo afecta al comportamiento del modelo (divergencia KL de 0.0627, rechazos de 4/100 frente a 97/100).

## Benchmarks y rendimiento

La model card del repositorio proporciona unicamente metricas del proceso de abliteracion, no benchmarks estandar de tareas:

| Metrica | Este modelo | Modelo original (Qwen3-VL-2B-Instruct) |
|---|---|---|
| Divergencia KL | 0.0627 | 0 (por definicion) |
| Rechazos | 4/100 | 97/100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MMMU, etc.) en la informacion disponible. La model card del base remite a imagenes externas con graficas comparativas de rendimiento multimodal y de texto puro entre las variantes 2B y 32B, pero los valores numericos no estan incluidos en el texto proporcionado.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 2.127.532.032 parametros en bfloat16, los pesos ocupan aproximadamente 4.3 GB; el codificador visual y el procesador anaden overhead. Se estima un minimo de 6-8 GB de VRAM en bfloat16 para inferencia basica, aunque no se dispone de cifras oficiales en la informacion proporcionada.
- **GPU recomendadas**: para despliegue en produccion, A100 o H100 con flash_attention_2 para escenarios multi-imagen y video; para desarrollo, RTX 4090 o RTX 3090.
- **Consumer GPU**: cabe en GPUs de consumo con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante) en bfloat16, y con menos si se aplica cuantizacion (no se documentan formatos GGUF oficiales en este repositorio).
- **Opciones de despliegue**: transformers (recomendado por la model card, con `Qwen3VLForConditionalGeneration` y `AutoProcessor`), flash_attention_2 para aceleracion. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-3-VL-2B-Instruct-heretic (este) | 2.13B | 256K (1M ampliable) | Si (imagen, video, texto) | Apache-2.0 | Abliterado, 4/100 rechazos |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2.13B | 256K (1M ampliable) | Si | Apache-2.0 | 97/100 rechazos, sin modificar |
| Qwen3-VL-32B-Instruct | ~32B | 256K (1M ampliable) | Si | Apache-2.0 | Version mayor de la misma familia, mas capable pero mas pesada |
| Modelos VLM ligeros de otras familias (p. ej. PaliGemma, SmolVLM) | 2-3B | Variable, tipicamente menor | Si | Variable | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa directa con alternativas de otras familias no puede completarse con rigor porque no se han proporcionado benchmarks estandar en la informacion disponible.

## Limitaciones y advertencias

- **Sesgos**: al ser una abliteracion del base, hereda los sesgos del entrenamiento original de Qwen3-VL; la eliminacion de direcciones de rechazo puede aumentar la probabilidad de generar contenido sesgado, ofensivo o inapropiado que el modelo original rechazaria.
- **Riesgo de alucinacion**: como todo LLM, puede inventar detalles en descripciones de imagenes, OCR o respuestas de razonamiento; la abliteracion no corrige este comportamiento y podria agravarlo en dominios sensibles.
- **Restricciones de licencia**: los pesos y salidas son Apache-2.0, lo que permite uso comercial; sin embargo, la herramienta Heretic empleada para producirlos es AGPL-3.0, licencia que afecta a la herramienta, no a las salidas. Verificar el cumplimiento si se redistribuye el proceso de reproduccion.
- **Idiomas**: la lista de idiomas soportados no esta disponible en la informacion proporcionada; el OCR cubre 32 idiomas segun el base, pero la cobertura linguistica general del decoder no se detalla.
- **Contexto**: aunque el contexto nativo es de 256K, la ampliacion a 1M puede degradar la calidad en tareas de recuperacion; no se documentan pruebas de aguja en pajar para esta variante.
- **Adecuacion para produccion**: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y es un espejo de un tercero; no hay garantias de mantenimiento, soporte ni validacion independiente de la calidad de la abliteracion.
- **Uso responsable**: al tratarse de un modelo decensurado, no es adecuado para aplicaciones dirigidas a menores o entornos donde se requiera filtrado estricto de contenido sin capas adicionales de moderacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qompass/Qwen-3-VL-2B-Instruct-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Publicacion original (heretic-org): https://huggingface.co/heretic-org/Qwen-3-VL-2B-Instruct-heretic
- Herramienta Heretic: https://heretic-project.org
- Repositorio Heretic (p-e-w/heretic): https://github.com/p-e-w/heretic
- Demo en Spaces: https://huggingface.co/spaces/akhaliq/Qwen3-VL-2B-Instruct
- Paper Qwen3-VL (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL (arxiv:2502.13923): https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL (arxiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (arxiv:2308.12966): https://arxiv.org/abs/2308.12966
