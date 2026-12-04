# thelgunter/remoteit-docs-qwen3-1.7b-q4f16_1-MLC

## Resumen

remoteit-docs-qwen3-1.7b-q4f16_1-MLC es un fine-tune de Qwen/Qwen3-1.7B especializado en responder preguntas sobre la documentacion de remote.it (docs.remote.it), empaquetado en el formato q4f16_1 de MLC para ejecutarse directamente en el navegador mediante WebLLM sobre WebGPU. Lo desarrolla el usuario de Hugging Face thelgunter como prueba de concepto, con permiso del propietario de la documentacion, y se distribuye bajo licencia Apache 2.0.

El modelo resuelve un problema concreto: ofrecer un asistente de documentacion tecnica que corre integramente en el cliente, sin backend ni coste de inferencia en servidor. Para ello se combina un modelo pequeno (1.700 millones de parametros) con una busqueda de embeddings en el navegador (gte-small) que inyecta los cuatro fragmentos de documentacion mas relevantes en el prompt de sistema.

La relevancia actual radica en su enfoque de despliegue: un checkpoint de 0,97 GB que WebLLM estima en unos 2 GB de memoria de GPU, con latencias de aproximadamente 2,3 segundos por respuesta y unos 50 tokens por segundo en Chromium sobre un Apple M4 Max. Es, por tanto, un ejemplo practico de RAG completamente local en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B), empaquetado para MLC/WebLLM |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens configurados en el ejemplo de uso (`context_window_size: 4096`) |
| Tipos de cuantizacion | q4f16_1 (pesos 4 bits, activaciones fp16), con QAT en las dos ultimas epocas |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (artefactos compilados para WebGPU/WebLLM); checkpoint completo en `thelgunter/remoteit-docs-qwen3-1.7b` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de la familia Qwen3, y se ha sometido a un fine-tune completo (no LoRA) durante 5 epocas con learning rate 2e-5 y tamano de batch efectivo 64. El conjunto de entrenamiento consta de 23.133 ejemplos de chat generados por Claude Sonnet 5.5 a partir de 1.822 hechos extraidos de 75 paginas de documentacion, cada uno verificado contra su pagina fuente. El entrenamiento se realizo con el modo de razonamiento desactivado (etiquetas think deshabilitadas), lo que se refleja en el uso recomendado con `enable_thinking: false`.

La innovacion tecnica mas destacable es la aplicacion de quantization-aware training (QAT) en las dos ultimas epocas: los pesos se redondean a la rejilla de q4f16_1 durante el paso forward, de modo que la cuantizacion a 4 bits no introduce perdida medible de precision. La conversion de pesos se realizo con una reimplementacion bit-exacta del conversor q4f16_1 de MLC. El resultado son artefactos que funcionan con el runtime precompilado de WebLLM para Qwen3-1.7B q4f16_1, sin necesidad de compilar nada.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre la documentacion de remote.it (instalacion, configuracion, puertos, redes, etc.).
- RAG en el navegador: integracion con busqueda de embeddings local (gte-small) para inyectar hasta cuatro fragmentos de documentacion en el prompt de sistema.
- Respuestas con enlace a la fuente documental, aunque puede citar fuentes incorrectas con seguridad (ver limitaciones).
- Rechazo de preguntas fuera de dominio (precios, problemas de cuenta, estado en vivo) en aproximadamente 9 de cada 10 casos.
- Ejecucion en WebGPU mediante WebLLM, sin backend.
- No soporta tool calling, agentes multi-paso, vision ni audio segun la informacion disponible.
- Capacidad multilingue limitada al ingles declarado.

## Casos de uso

- Asistente de documentacion embebido en el sitio web de remote.it: un widget que responde dudas sobre la documentacion sin enviar consultas a un servidor, usando el modelo mas la busqueda de embeddings en el navegador.
- Soporte de primer nivel en productos SaaS con documentacion extensa: el patron (fine-tune pequeno + RAG con embeddings) es replicable para cualquier base documental de decenas de paginas.
- Demostracion de RAG local en el navegador: util para prototipos de privacidad por diseno, donde el texto del usuario nunca abandona el dispositivo.
- Formacion interna: despliegue en portales de onboarding que responden preguntas sobre configuracion de red y conectividad sin coste de inferencia en servidor.
- Evaluacion de pipelines de cuantizacion: el uso de QAT con la rejilla q4f16_1 sirve como referencia para equipos que quieran cuantizar fine-tunes sin perdida de precision.
- Pruebas de latencia en cliente: con 2,3 s por respuesta y 50 tokens/s en un M4 Max, es adecuado para medir la viabilidad de asistentes locales en hardware de usuario final.
- Base para experimentos de destilacion de documentacion: los 23.133 ejemplos generados y verificados constituyen un recurso metodologico reutilizable.

## Benchmarks y rendimiento

Evaluacion con calificacion de Claude sobre 129 preguntas deliberadamente dificiles sobre remote.it (54 principales, 15 nuevas, 60 reservadas):

| Configuracion | Porcentaje de respuestas correctas |
|---|---|
| Qwen3-1.7B original + busqueda de embeddings | 61% |
| Este modelo, sin busqueda | 54% |
| Este modelo + busqueda de embeddings, en el navegador | 64% |
| Este modelo + la pagina de documentacion correcta (techo) | 73% |

Rendimiento de inferencia declarado: aproximadamente 2,3 segundos por respuesta y unos 50 tokens por segundo en Chromium sobre un Apple M4 Max. Tamano de descarga de 0,97 GB y estimacion de WebLLM de unos 2 GB de memoria de GPU.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB de memoria de GPU segun la estimacion de WebLLM para este modelo.
- GPU recomendadas: cualquier GPU con soporte WebGPU en Chromium; el dato de rendimiento proporcionado corresponde a un Apple M4 Max.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 1,7B en 4 bits y ejecutarse en el navegador.
- Opciones de despliegue: WebLLM (runtime precompilado Qwen3-1.7B q4f16_1, wasm `Qwen3-1.7B-q4f16_1_cs1k-webgpu.wasm`), con la libreria `@mlc-ai/web-llm@0.2.88`. El checkpoint completo esta disponible por separado para otros formatos.
- Latencia y throughput: aproximadamente 2,3 s por respuesta y 50 tokens/s en Chromium sobre M4 Max.
- Requiere busqueda de embeddings en el navegador (gte-small) para obtener el mejor rendimiento (64% frente a 54% sin busqueda).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| remoteit-docs-qwen3-1.7b-q4f16_1-MLC | 1,7B | 4.096 (configurado) | Fine-tune de dominio + RAG en navegador | Apache 2.0 | Hugging Face, formato MLC |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en la informacion | Modelo generalista | Apache 2.0 | Hugging Face |
| Qwen3-1.7B + busqueda de embeddings (sin fine-tune) | 1,7B | no disponible en la informacion | RAG sin ajuste | Apache 2.0 | Configuracion de evaluacion |

El modelo base sin fine-tune alcanza un 61% con busqueda de embeddings, frente al 64% de este fine-tune con busqueda y el 54% sin busqueda. No se dispone de datos de otros modelos especializados en documentacion de remote.it para una comparacion adicional.

## Limitaciones y advertencias

- Aproximadamente un tercio de las preguntas dificiles reciben una respuesta incorrecta, expresada con seguridad y con un enlace a la fuente. No sustituye a la documentacion oficial.
- El conocimiento refleja docs.remote.it tal como se rastreo en noviembre de 2026; queda desactualizado a medida que cambia la documentacion.
- Rechaza preguntas fuera de dominio (precios, problemas de cuenta, estado en vivo) en aproximadamente 9 de cada 10 casos, pero no siempre.
- Idioma limitado al ingles declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Entrenado con el modo de razonamiento desactivado; el uso con etiquetas think habilitadas no esta validado.
- Depende de WebGPU y de un navegador compatible (Chromium); no es un modelo de servidor convencional.
- El rendimiento optimo requiere la busqueda de embeddings con gte-small y el formato de prompt exacto del proyecto (`pipeline/eval.py` y `demo/lib.js`).
- Licencia Apache 2.0 permite uso comercial, pero el fine-tune se entreno sobre documentacion de un tercero con su permiso; conviene revisar las condiciones de uso de dicha documentacion antes de redistribuir el modelo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelgunter/remoteit-docs-qwen3-1.7b-q4f16_1-MLC
- Checkpoint completo: https://huggingface.co/thelgunter/remoteit-docs-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- WebLLM: https://github.com/mlc-ai/web-llm
- Documentacion de remote.it: https://docs.remote.it
