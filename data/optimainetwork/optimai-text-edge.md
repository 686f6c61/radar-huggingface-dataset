# optimainetwork/OptimAI-Text-Edge

## Resumen

OptimAI Text Edge es un modelo de generacion de texto de 0,8B parametros desarrollado por OptimAI, obtenido mediante fine-tuning del modelo base Qwen/Qwen3.5-0.8B. Su proposito es muy especifico: convertir una idea breve y tosca del usuario en un prompt detallado o en un brief de produccion, orientado a modelos de generacion de imagen, retrato, video o edicion de video. No es un modelo conversacional: no responde preguntas ni mantiene dialogos multi-turno.

El modelo esta empaquetado para ejecutarse integramente en el navegador del usuario mediante WebGPU, empleando la libreria MLC-LLM y WebLLM, con un tamano de descarga de 422 MB y sin necesidad de servidor. Soporta 17 idiomas segun su model card (en, vi, es, pt, fr, de, it, id, tr, ru, ar, hi, th, ja, ko, zh y zht), con la particularidad de que el usuario puede escribir en su idioma y solicitar la respuesta en ingles u otra lengua.

Su relevancia actual reside en el nicho de modelos de borde (edge) orientados a tareas concretas: al ejecutarse en el dispositivo del usuario, mantiene las peticiones en local, funciona sin conexion y reduce los costes de inferencia en servidor para una operacion de procesamiento de prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Qwen/Qwen3.5-0.8B, libreria mlc-llm) |
| Parametros totales | 0,8B (segun el identificador del modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (empaquetado precompilado para MLC/WebGPU de 422 MB) |
| Idiomas soportados | en, vi, es, pt, fr, de, it, id, tr, ru, ar, hi, th, ja, ko, zh, zht (17 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | pesos precompilados para MLC-LLM / WebLLM (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna del modelo mas alla de su base: Qwen/Qwen3.5-0.8B, un modelo de 0,8B parametros. El modelo se distribuye en formato precompilado para MLC-LLM y se ejecuta en el navegador a traves de WebLLM con WebGPU y shaders de 16 bits.

El proceso de entrenamiento es un fine-tuning (base_model_relation: finetune) sobre Qwen3.5-0.8B orientado a "prompt enhancement". La model card describe el comportamiento esperado: recibe una idea breve precedida por una linea de control con metadatos (tipo de salida, duracion del video, idioma de respuesta) y devuelve un prompt estructurado. No se especifican numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. La model card menciona que la libreria `text-edge.js` aplica correcciones heuristicas posteriores (eliminar lineas iniciadas por `keep:`, restaurar nombres con @, reintentar hasta tres veces en caso de derivas de idioma o bucles), lo que sugiere que el fine-tuning no garantiza por si solo la robustez de formato.

## Capacidades

- Generacion de prompts detallados para modelos de imagen, retrato y video a partir de una idea breve.
- Generacion de briefs de produccion a partir de una frase.
- Edicion de prompts de video: expresar un unico cambio manteniendo el resto de elementos inalterados.
- Traduccion implicita: el usuario escribe en su idioma y solicita la respuesta en ingles u otro idioma soportado.
- Soporte de salida temporal segmentada para videos (por ejemplo, fragmentos [0-4s] y [4-8s]).
- Control de duracion de video (4 a 15 segundos) y de si parte de una imagen.
- Control de semilla para obtener variantes distintas de un mismo prompt.
- Generacion de salida en 17 idiomas con control explicito del idioma de respuesta.
- Ejecucion en navegador con WebGPU mediante WebLLM, sin servidor.
- NO soporta conversacion multi-turno, respuesta a preguntas ni seguimiento de instrucciones generales.

## Casos de uso

- Generacion de prompts para modelos de imagen: el usuario escribe una idea corta (por ejemplo, "pila de libros viejos y un gato durmiendo encima") y el modelo devuelve un prompt con encuadre, iluminacion, lente y estilo; es adecuado porque el fine-tuning esta especializado en estructurar ese tipo de descripciones.
- Edicion de prompts de video: el modelo reformula un cambio unico ("mueve las cortinas feas a un lado") preservando explicitamente el resto de elementos de la escena; util para pipelines donde la consistencia del plano es critica.
- Traduccion de prompts para creadores no angloparlantes: un usuario que escribe en turco o vietnamita obtiene el prompt final en ingles, que suele ser el idioma nativo de los modelos generativos.
- Aplicaciones web offline: la ejecucion en WebGPU permite incrustar la mejora de prompts en una pagina sin servidor, manteniendo las peticiones en el dispositivo por privacidad o por requisitos de conectividad.
- Herramientas de creadores de contenido: generacion de briefs de video a partir de una frase, con duracion especificada (4-15 s) y segmentacion temporal.
- Prototipado y demos interactivas: el modelo de 422 MB se descarga y ejecuta en el navegador, por lo que es viable para demos que no requieran backend ni cuentas de API.
- Integracion en productos de borde: aplicaciones que capturan ideas en movil o escritorio y necesitan expandirlas sin enviar datos a un servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye cinco ejemplos cualitativos de 30 peticiones, pero no cifras de MMLU, HumanEval, GSM8K ni metricas comparativas.

## Requisitos de hardware

- Inferencia en navegador con WebGPU y shaders de 16 bits; el autor indica que uso Chrome.
- Tamano del repo/distribucion: 0,4 GB (422 MB segun la model card); cabe en cualquier GPU consumer moderna con WebGPU.
- VRAM estimada: no disponible de forma explicita; 422 MB de pesos en 16 bits apunta a una huella muy baja, compatible con GPUs integradas y graficas de portatil con WebGPU.
- GPU dedicadas recomendadas: no aplica de forma especifica; no hay datos de rendimiento en A100, H100 ni RTX 4090.
- Opciones de despliegue: WebLLM (via MLC-LLM) en navegador. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Importante: la funcionalidad de robustez de `text-edge.js` aplica hasta tres reintentos en caso de derivas, lo que puede multiplicar el tiempo de respuesta en casos problematicos.

## Comparativa con modelos similares

No disponible. No se dispone de datos de benchmarks ni de detalles de modelos comparables en la informacion proporcionada. Se puede indicar como referencia que el modelo base Qwen/Qwen3.5-0.8B pertenece a la familia Qwen3.5, pero no hay datos comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo de tarea unica: no es un chat y no responde preguntas ni sigue conversaciones generales.
- La model card reconoce que el modelo puede escribir lineas autoiniciadas con `keep:`, derivar a otro alfabeto en respuestas no latinas, entrar en bucles o perder nombres con @; por ello la libreria `text-edge.js` reintenta hasta tres veces, lo que introduce latencia y variabilidad.
- Los ejemplos publicados son "cinco de 30 peticiones, elegidas por el autor", por lo que no son una muestra representativa ni una evaluacion sistematica.
- No hay benchmarks publicados; el rendimiento real en produccion no esta cuantificado.
- No se especifica la longitud de contexto soportada, lo que limita la previsibilidad para entradas largas o salidas extensas.
- No se detalla el dataset de fine-tuning; no se puede evaluar el sesgo ni la cobertura real de los 17 idiomas declarados.
- Uso comercial permitido por la licencia Apache 2.0 del repo, pero se recomienda verificar la licencia heredada del modelo base Qwen/Qwen3.5-0.8B.
- La ejecucion requiere WebGPU con shaders de 16 bits; no funciona en navegadores o dispositivos sin ese soporte.
- El repo tiene 54 descargas y 0 likes; es un modelo recien creado (25-26 de diciembre de 2026) sin validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/optimainetwork/OptimAI-Text-Edge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- WebLLM: https://github.com/mlc-ai/web-llm
- OptimAI: https://optimai.studio
