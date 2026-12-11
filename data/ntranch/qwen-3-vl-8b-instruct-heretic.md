# NTRanch/Qwen-3-VL-8B-Instruct-heretic

## Resumen

Qwen-3-VL-8B-Instruct-heretic es una variante "abliterated" (descensurada) del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba. La modificacion la produce la herramienta Heretic v1.3.0 (p-e-w/heretic), que aplica tecnicas de abliteration sobre los pesos del modelo original para eliminar los mecanismos de rechazo aprendidos durante el alineamiento, sin reentrenar. El repositorio aqui descrito es un espejo publico de la publicacion original de heretic-org, alojado bajo la cuenta NTRanch.

El modelo base es un transformer denso vision-lenguaje de 8.767.123.696 parametros (aproximadamente 8,77 mil millones), con soporte nativo de contexto de 256K tokens expandible a 1M, y capacidades destacadas en percepcion visual, razonamiento espacial, OCR multilingue (32 idiomas) y comprension de video de larga duracion. La variante heretic conserva la arquitectura y el conocimiento del original, pero modifica el comportamiento de rechazo: segun la model card, las negativas bajan de 100/100 a 6/100 en el conjunto de evaluacion, con una divergencia KL de 0,0214 respecto al modelo original.

Su relevancia actual reside en dos factores. Por un lado, Qwen3-VL es una de las familias vision-lenguaje mas capaces del ecosistema abierto, con licencia Apache-2.0. Por otro, la version heretic permite a investigadores estudiar el comportamiento de modelos sin alineamiento de seguridad y a desarrolladores desplegar asistentes multimodales sin filtros de rechazo, algo util en dominios donde las negativas del modelo base resultan contraproducentes. El modelo se distribuye en formato safetensors, con un tamano de repositorio de 17,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-lenguaje (Qwen3-VL), con Interleaved-MRoPE, DeepStack y alineacion texto-marca temporal |
| Parametros totales | 8.767.123.696 (~8,77 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens nativos, expandible a 1M |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; el modelo base admite cuantizacion estandar, pero no se detalla) |
| Idiomas soportados | No disponible como lista; el OCR del modelo base cubre 32 idiomas |
| Licencia | Apache-2.0 (los outputs; la herramienta Heretic es AGPL-3.0 y no se aplica a los pesos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-8B-Instruct: un transformer denso con un codificador visual ViT acoplado al decodificador de lenguaje. Incorpora tres innovaciones del modelo base: Interleaved-MRoPE, que asigna frecuencias posicionales completas sobre tiempo, anchura y altura para mejorar el razonamiento sobre video de horizonte largo; DeepStack, que fusiona caracteristicas ViT de multiples niveles para afinar el alineamiento imagen-texto; y alineacion texto-marca temporal, que sustituye a T-RoPE para localizar eventos con precision temporal. El contexto nativo es de 256K tokens con extension a 1M.

Sobre el entrenamiento original no se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni las fases de RLHF/DPO del modelo base. Lo que si se documenta es el proceso de abliteration: Heretic v1.3.0 identifica direcciones de rechazo en el espacio de activaciones y las proyecta fuera de los pesos de las capas `attn.o_proj` y `mlp.down_proj`, con parametros concretos (direction_index 19,36; pesos maximos y minimos por capa y distancias asociadas) reproducibles mediante el directorio `reproduce`. El resultado es un modelo con divergencia KL de 0,0214 frente al original y una tasa de rechazo de 6/100 frente a 100/100.

## Capacidades

- Generacion de texto y razonamiento multimodal: responde sobre imagenes, video y texto combinados, con analisis causal y respuestas basadas en evidencia en STEM y matematicas.
- Percepcion visual avanzada: reconocimiento amplio de objetos, celebridades, anime, productos, puntos de referencia y flora/fauna.
- Razonamiento espacial: juicio de posiciones, puntos de vista y oclusiones, con grounding 2D y 3D para IA encarnada.
- OCR extendido: 32 idiomas, robusto en condiciones de baja luz, desenfoque e inclinacion, con mejor manejo de caracteres raros o antiguos y parseo de estructura de documentos largos.
- Comprension de video de larga duracion: recuperacion completa e indexacion a nivel de segundo en videos de horas.
- Agente visual: opera interfaces de PC y movil, reconoce elementos, entiende funciones e invoca herramientas para completar tareas.
- Codigo visual: genera diagramas Draw.io, HTML, CSS y JavaScript a partir de imagenes o videos.
- Soporte de tool calling y function calling: heredado del modelo base, orientado a interaccion con agentes.
- Razonamiento multi-paso y comportamiento de agente.
- Comportamiento sin rechazo: la abliteration reduce las negativas del modelo alineado, lo que permite respuestas en dominios que el original rechazaria.
- Capacidades multilingues: no se detalla la lista completa, pero el OCR cubre 32 idiomas.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla, fotos de productos o documentos enviados por el usuario junto con texto, y mantener conversaciones multi-turno gracias a su ventana de 256K tokens. La ausencia de rechazos evita fricciones en consultas delicadas como reclamaciones o contenido sensible.
- Automatizacion de interfaz de usuario (RPA visual): como agente visual, reconoce elementos de pantalla en PC y movil, entiende su funcion e invoca herramientas para completar flujos, lo que permite construir automatizaciones sobre aplicaciones sin API.
- Digitalizacion de documentos y archivos: el OCR en 32 idiomas con soporte de caracteres antiguos y estructura de documentos largos lo hace adecuado para extraer texto y tablas de escaneos, manuscritos o documentos historicos.
- Generacion de codigo a partir de disenos: a partir de una imagen o video de una interfaz, produce HTML, CSS, JavaScript o diagramas Draw.io, util para prototipado rapido y conversion de mockups en codigo funcional.
- Analisis de video de vigilancia o deportivo: con indexacion a nivel de segundo y contexto de hasta 1M tokens, puede localizar eventos concretos en grabaciones de horas y responder preguntas temporales sobre ellos.
- Investigacion sobre alineamiento y seguridad: la version heretic permite estudiar como se distribuyen las direcciones de rechazo en un modelo multimodal, comparar comportamiento antes y despues de la abliteration y evaluar riesgos de modelos sin filtros.
- Asistentes para IA encarnada: el grounding 3D y el razonamiento espacial permiten usar el modelo en robots o agentes que necesitan interpretar posiciones relativas, oclusiones y perspectivas.
- Moderacion y analisis de contenido sin restricciones: en entornos de investigacion donde el modelo base rechaza analizar cierto material, esta variante puede procesarlo, siempre con las salvaguardas externas adecuadas.

## Benchmarks y rendimiento

La informacion proporcionada incluye unicamente las metricas del proceso de abliteration, no resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). La model card del modelo base referencia graficos de rendimiento multimodal y de texto puro (imagenes alojadas en qianwen-res.oss-accelerate.aliyuncs.com), pero los valores numericos no estan disponibles en el texto.

| Metrica | Este modelo | Modelo original (Qwen3-VL-8B-Instruct) |
|---|---|---|
| Divergencia KL | 0,0214 | 0 (por definicion) |
| Rechazos | 6/100 | 100/100 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 17,5 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto largo (256K) la cache KV crece de forma significativa y puede requerir decenas de GB adicionales.
- Cuantizacion: no se detallan tipos soportados en la informacion; en la practica, el modelo base admite cuantizaciones GGUF/AWQ/GPTQ de la comunidad, pero no se confirma para esta variante.
- GPU recomendadas: A100 80 GB o H100 para contexto completo y bfloat16; en consumer, RTX 4090 (24 GB) puede alojar los pesos en bfloat16 o cuantizados, pero el contexto largo requerira cuantizacion de la cache KV o reducir la ventana.
- Cabe en GPU consumer: si, en RTX 4090 y posiblemente en GPUs de 24 GB con cuantizacion; en GPUs de 16 GB solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: transformers (version reciente con `Qwen3VLForConditionalGeneration`), flash_attention_2 recomendado para ahorro de memoria en escenarios multi-imagen y video; vLLM, llama.cpp, Ollama y TGI no se confirman en la informacion para esta variante concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NTRanch/Qwen-3-VL-8B-Instruct-heretic | ~8,77 B | 256K (1M extensible) | Apache-2.0 | Variante abliterated, sin rechazos (6/100), vision-lenguaje |
| Qwen/Qwen3-VL-8B-Instruct | ~8,77 B | 256K (1M extensible) | Apache-2.0 | Modelo base alineado, rechazos 100/100, vision-lenguaje |
| Qwen3-VL-4B-Instruct | ~4 B | 256K (1M extensible) | Apache-2.0 | Version menor de la misma familia, menor coste de inferencia |
| Modelos vision-lenguaje de 7-9 B de otras familias (p. ej. Llama vision, InternVL) | ~7-9 B | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de resultados de benchmarks comparativos en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La abliteration elimina los rechazos del modelo alineado, lo que implica que el modelo puede generar contenido que el original bloquearia; requiere salvaguardas externas en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar hechos, especialmente en tareas de OCR o grounding visual con imagenes de baja calidad.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion; el modelo hereda los del corpus de entrenamiento de Qwen3-VL, no detallado.
- Idiomas: no se proporciona la lista de idiomas soportados; el OCR cubre 32, pero el soporte de texto general no esta cuantificado.
- Licencia: los pesos se declaran Apache-2.0, pero la herramienta Heretic es AGPL-3.0; el autor aclara que esta licencia no se extiende a los outputs. Verificar la procedencia del espejo antes de uso comercial.
- Contexto largo: 256K nativos con extension a 1M; el rendimiento real en ventanas muy largas puede degradarse y el coste de memoria de la cache KV es elevado.
- Repositorio espejo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad sobre esta copia concreta.
- La model card no detalla el dataset de entrenamiento ni las fases de alineamiento del modelo base, lo que limita la evaluacion de riesgos.
- El pipeline_tag de la model card es image-text-to-text, pero el campo pipeline del repositorio figura como no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NTRanch/Qwen-3-VL-8B-Instruct-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Repositorio original de la publicacion: heretic-org/Qwen-3-VL-8B-Instruct-heretic (referenciado en la model card)
- Directorio de reproduccion: `reproduce/README.md` dentro del repositorio
- Demo de chat Qwen: https://chat.qwenlm.ai/
- Paper Qwen3-VL (referencia arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL (referencia arxiv:2502.13923): https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL (referencia arxiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (referencia arxiv:2308.12966): https://arxiv.org/abs/2308.12966
