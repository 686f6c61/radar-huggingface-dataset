# optimainetwork/OptimAI-Text-Edge

## Resumen

OptimAI-Text-Edge es un modelo de texto de 0,8B parámetros derivado por fine-tuning de Qwen/Qwen3.5-0.8B y publicado por optimainetwork (OptimAI). Su función es acotada y específica: convertir una idea breve y tosca en un prompt o brief estructurado para modelos de imagen, retrato y vídeo, así como reescribir instrucciones de edición de vídeo de forma que el resto de elementos permanezca inalterado. No es un modelo conversacional: no responde preguntas ni mantiene diálogos.

El modelo está empaquetado para ejecución íntegra en navegador mediante MLC-LLM y WebLLM sobre WebGPU, con un tamaño de repositorio de 0,4 GB (la model card cita 422 MB para los artefactos de inferencia). Soporta 17 idiomas de entrada y salida, lo que permite escribir la idea en la lengua del usuario y recibir el prompt en inglés u otro idioma seleccionado.

Su relevancia actual radica en el despliegue edge: inferencia local en el dispositivo del usuario sin servidor, con ventana de 1.024 tokens compartida entre idea y respuesta, lo que encaja en aplicaciones de creación de contenido que necesitan privacidad, funcionamiento offline y latencia baja en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-0.8B, fine-tuning); detalles de capas y atención no disponibles |
| Parametros totales | 0,8B (según el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens compartidos entre idea y respuesta (según la model card, aproximadamente 700 palabras en inglés y menos en otros sistemas de escritura) |
| Tipos de cuantizacion | Pesos cuantizados para MLC-LLM/WebGPU; no se detallan los esquemas concretos (p. ej. q4f16) en la información disponible |
| Idiomas soportados | 17: en, vi, es, pt, fr, de, it, id, tr, ru, ar, hi, th, ja, ko, zh y zht (chino tradicional en el parámetro `reply`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Artefactos MLC-LLM para WebGPU/WebLLM (`text-edge.wasm` compilado para WebLLM 0.2.85); no disponible si se publican safetensors o GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8B parámetros, y se somete a un fine-tuning orientado a una tarea concreta: la mejora de prompts. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineamiento como RLHF o DPO; estos datos no están disponibles.

La innovación práctica no reside en la arquitectura, sino en el pipeline de despliegue y en el formato de instrucción. El modelo espera una línea de cabecera generada por el wrapper `text-edge.js` con el esquema `Improve my text · <kind> · <segundos> · [0-4s] · [4-8s] · reply in <idioma>`, donde `kind` admite `picture`, `portrait`, `video`, `video edit` y `brief`. El wrapper también elimina una línea inicial `keep:` que el modelo a veces antepone y reinicia la generación hasta tres veces si el modelo entra en bucle o deriva a otro sistema de escritura. Los artefactos se compilan para WebLLM 0.2.85 y requieren WebGPU con shaders de 16 bits (probado en Chrome).

## Capacidades

- Generación de prompts detallados para modelos de imagen y retrato, con descripción de composición, iluminación, óptica y encuadre.
- Generación de prompts de vídeo con desglose temporal por segmentos (por ejemplo `[0-3s]`, `[3-7s]`, `[7-10s]`), duración configurable entre 4 y 15 segundos y opción de vídeo a partir de una imagen.
- Edición de vídeo instruccional: reescribe una modificación puntual preservando explícitamente movimiento, encuadre, timing, personas y objetos del clip original.
- Redacción de briefs breves de vídeo a partir de una frase.
- Traducción implícita: entrada en cualquiera de los 17 idiomas y salida en el idioma indicado por el parámetro `reply` (incluido inglés).
- Control de variabilidad mediante semilla (`seed`).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio.
- No es un modelo de chat: no responde preguntas ni mantiene conversaciones multi-turno.

## Casos de uso

- Generación de prompts para modelos de imagen en aplicaciones de creación: el usuario escribe una idea de una línea y el modelo devuelve un prompt fotorrealista con lente, apertura, iluminación y profundidad de campo, listo para enviar a un generador de imágenes.
- Prompts de vídeo con estructura temporal: para clips de 4 a 15 segundos, el modelo produce un guion por segmentos con indicaciones de cámara y sonido, adecuado para modelos texto-a-vídeo que aceptan descripciones temporales.
- Edición de vídeo asistida: reescribir instrucciones del tipo "mueve las cortinas" añadiendo la cláusula de preservación de todo lo demás, lo que reduce derivas no deseadas en modelos de edición de vídeo.
- Herramientas de navegador con privacidad: al ejecutarse vía WebLLM/WebGPU, las ideas del usuario nunca salen del dispositivo, lo que resulta adecuado para apps de creación con requisitos de confidencialidad o funcionamiento offline.
- Creación de contenido multilingüe: un creador escribe en turco, vietnamita o español y obtiene el prompt en inglés para alimentar modelos que rinden mejor en ese idioma, sin pasar por un servicio de traducción externo.
- Redacción de briefs para producción audiovisual: a partir de una frase se obtiene un brief estructurado que sirve como punto de partida para equipos o para encadenar con otras herramientas.
- Integración en editores web y extensiones: el wrapper `text-edge.js` expone una API simple (`openTextEdge` y `model.improve`) que facilita incrustar la mejora de prompts en interfaces existentes sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye cinco ejemplos cualitativos de 30 solicitudes seleccionadas por el autor, cada una generada en un primer intento en navegador, sin métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,4 GB y la model card cita 422 MB para los artefactos de inferencia; el consumo real de memoria depende de la cuantización compilada para WebGPU, no detallada.
- GPU recomendadas: no se especifican modelos concretos; el requisito declarado es un navegador con WebGPU y shaders de 16 bits (el autor usó Chrome).
- GPU de consumo: por tamaño (0,8B y menos de 0,5 GB de artefactos) es viable en GPU integradas y dedicadas de gama media con soporte WebGPU; no hay lista oficial de dispositivos validados.
- Opciones de despliegue: WebLLM 0.2.85 en navegador (vía `text-edge.js` y `text-edge.wasm`); no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI, y no hay pesos GGUF ni safetensors publicados en la información disponible.
- Latencia y throughput: no disponibles. La model card solo indica que los ejemplos se generaron en el navegador y que el wrapper reintenta hasta tres veces en caso de bucle o deriva de escritura, lo que afecta al tiempo total en esos casos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Despliegue |
|---|---|---|---|---|---|
| OptimAI-Text-Edge | 0,8B | 1.024 tokens | Mejora de prompts y briefs (5 modos) | Apache-2.0 | Navegador vía WebLLM/WebGPU |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible en la información proporcionada | Modelo generalista de texto | No disponible en la información proporcionada | Múltiple (no detallado aquí) |
| Alternativas especializadas en mejora de prompts de tamaño similar | No disponible | No disponible | Mejora de prompts | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada; la comparación se limita al modelo base declarado y a la categoría funcional.

## Limitaciones y advertencias

- Modelo de propósito único: no responde preguntas ni mantiene conversación; usarlo como chat produce resultados fuera de su dominio.
- Ventana efectiva de 1.024 tokens compartida entre idea y respuesta, lo que limita la longitud de las ideas de entrada y de los prompts de salida (menos palabras en escrituras no latinas).
- Riesgo de alucinación en detalles técnicos del prompt (lentes, aperturas, iluminación) que el usuario no haya solicitado; conviene revisar la salida antes de enviarla a un generador.
- El propio wrapper documenta derivas a otros sistemas de escritura y bucles de generación, mitigados con hasta tres reintentos, lo que puede aumentar la latencia en esos casos.
- Dependencia de WebLLM 0.2.85: otra versión de WebLLM puede no ser compatible con el `text-edge.wasm` incluido.
- Requisito de WebGPU con shaders de 16 bits: descarta navegadores y dispositivos sin soporte, incluidos muchos entornos móviles y de escritorio antiguos.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; no se declaran restricciones adicionales, pero deben respetarse las condiciones de la licencia del modelo base.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- El parámetro `reply` admite `zht` (chino tradicional), aunque la lista de idiomas del repositorio solo enumera `zh`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/optimainetwork/OptimAI-Text-Edge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- OptimAI (sitio del autor): https://optimai.studio
- WebLLM: https://github.com/mlc-ai/web-llm
- Paquete WebLLM en esm.run: https://esm.run/@mlc-ai/web-llm@0.2.85
- Repositorio MLC-LLM: https://github.com/mlc-ai/mlc-llm
- Demo local tras descarga: http://localhost:8000/example.html?here=1
