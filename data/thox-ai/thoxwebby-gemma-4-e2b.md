# Thox-ai/ThoxWebby-Gemma-4-E2B

## Resumen

ThoxWebby-Gemma-4-E2B es un derivado de google/gemma-4-E2B-it-qat-mobile-transformers publicado por Thox-ai (THOX.AI LLC) como supuesto "browser tier" de su stack ThoxOS: un checkpoint de instrucciones con cuantizacion aware (QAT) en formato mobile, pensado para ejecutarse con Transformers.js sobre WebGPU directamente en el navegador del usuario y de forma offline una vez cacheados los pesos. El objetivo declarado es chat on-device y respuestas cortas de tarea dentro del navegador, con los hechos inyectados por la capa de servicio.

Lo relevante ahora es que el repositorio no es funcional: el propio autor indica explicitamente que los pesos no estan adjuntos ("Status: WEIGHTS NOT ATTACHED"). El repo ocupa 0.0 GB, no contiene pesos, tokenizador ni exportacion ONNX, y la model card no publica arquitectura de capas, numero de parametros, longitud de contexto, plantilla de prompt ni resultados de evaluacion. A efectos practicos, se trata de una ficha de empaquetado y documentacion, no de un modelo descargable.

La licencia registrada es `gemma`, gobernada por los terminos de Gemma 4 del modelo base de Google, y el idioma declarado es unicamente ingles. Cualquier evaluacion tecnica real debe hacerse sobre el modelo base, ya que la fine-tune de THOX no esta documentada ni disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en este repositorio. Base declarada: Gemma 4 E2B instruction-tuned, checkpoint mobile con QAT; numero de capas y cabezas no publicado |
| Parametros totales | No disponible. La nomenclatura E2B sugiere categorias de "2B efectivos", pero el repo no publica ficha de parametros ni pesos |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QAT mobile (segun identificador del modelo base); no se publican artefactos de cuantizacion |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma Terms of Use (declarada como `gemma`, con enlace a la licencia de Gemma 4) |
| Formato de pesos | No disponible: no hay pesos, tokenizador ni ONNX en el repositorio |

## Arquitectura y entrenamiento

La arquitectura concreta no esta documentada en la model card. Lo unico que se afirma es que el modelo base es un checkpoint de Gemma 4 con identificador E2B, afinado para instrucciones y con cuantizacion aware del tipo mobile, destinado originalmente a Transformers.js. No se indican profundidad, atencion, tamanos de capa, vocabulario ni uso de tecnicas como decodificacion especulativa o atencion lineal.

Respecto al entrenamiento, el autor declara que se trata de una fine-tune de THOX sobre el modelo base, pero no publica dataset, corpus, numero de tokens, procedimiento (RLHF/DPO u otros) ni adversario o adaptador. No existe registro de entrenamiento ni changelog tecnico. La seccion de evaluacion indica explicitamente que no hay artefacto de evaluacion publicado y que ninguna cifra es verificada.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`, orientado a chat on-device y respuestas breves de tarea.
- Ejecucion en navegador via Transformers.js sobre WebGPU, con fallback a WASM residual (mencionado en limitaciones).
- Modo offline tras cachear los pesos en el navegador del usuario (no aplicable aqui, al no haber pesos).
- Razonamiento multimodal, tool calling, function calling, agentes multi-paso, vision, audio o modo de pensamiento: no disponibles o no declarados en la informacion proporcionada.
- Multilingue: limitado a ingles segun la metadatura del repo.
- Capacidad especial: el checkpoint es QAT mobile, pero no se documenta ninguna capacidad diferencial derivada de ello en esta tarjeta.

## Casos de uso

- Asistente de chat en navegador: integracion en una aplicacion web mediante Transformers.js (`pipeline("text-generation", ..., { device: "webgpu" })`) para conversacion ligera sin envio de datos al servidor. No operable hoy porque faltan pesos.
- Respuestas cortas de tarea dentro de paginas web: autocompletar restricciones, resumenes muy breves o ayuda contextual en formularios, con hechos inyectados por la capa de servicio.
- Modo offline en PWA: una vez cacheados los pesos, el modelo puede atender consultas sin conexion, lo que encaja en aplicaciones que operan en entornos con conectividad intermitente.
- Filtrado y semantica en cliente antes de llamar a un backend: clasificacion o deteccion de intencion en el navegador para reducir las peticiones al servidor.
- Prototipado de demos sin costes de inferencia: valido para mostrar un chatbot en pagina estatica con WebGPU, siempre que existan los pesos.
- Servicios de produccion server-side como asistente general: fuera de alcance explicito segun la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara de forma explicita que no hay artefacto de evaluacion y que ninguna cifra es verificada.

## Requisitos de hardware

- VRAM: no disponible en este repositorio. Dependera del modelo base `google/gemma-4-E2B-it-qat-mobile-transformers` y del formato final del artefacto.
- GPU recomendadas: no disponible. La ruta declarada es WebGPU, por lo que el hardware realistico es el propio dispositivo del usuario; la tarjeta menciona el fallback a WASM cuando la GPU del navegador no puede con la memoria.
- Compatibilidad con GPU de consumo: no verificable sin pesos. La intencion declarada del tier "browser" implica que el artefacto deberia caber en memoria de un navegador, pero no hay cifras publicadas.
- Opciones de despliegue: Transformers.js (Javascript) con `device: "webgpu"` como ruta nominal. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxWebby-Gemma-4-E2B | No disponible (E2B nominal) | No disponible | Sin evaluacion publicada | Gemma | Publico, sin pesos |
| google/gemma-4-E2B-it-qat-mobile-transformers (base) | No disponible (E2B nominal) | No disponible | No disponible en la ficha | Gemma | Disponible en Hugging Face |
| Otras alternativas on-device (p. ej. modelos QAT para navegador) | No disponible | No disponible | No disponible | Varios | No disponibles desde la informacion proporcionada |

Comparativa no disponible con datos verificables: la unica referencia segura es el modelo base, sobre el que no se ofrecen numeros en esta tarjeta. No se puede comparar rendimiento con alternativas como Gemma 4 E4B u otros modelos QAT sin cifras publicadas.

## Limitaciones y advertencias

- No hay pesos, tokenizador ni exportacion ONNX en el repositorio; nada es ejecutable tal como se distribuye.
- Tamanos, contexto y calidad no estan registrados; no existe evaluacion verificada.
- La memoria del navegador es el limite real del tier WebGPU; se requiere plan de fallback a WASM.
- Conflicto potencial de licencia: el repo declara `gemma` y enlaza la licencia de Gemma 4; donde haya conflicto, rigen los terminos upstream de Google.
- La fine-tune de THOX no esta documentada; sesgos y comportamiento dependen del checkpoint base.
- Uso fuera de alcance segun la propia ficha: decisiones criticas (medico, legal, seguridad), asistente general en servidor, y usar el modelo como fuente de verdad sobre los hechos de THOX.
- Idioma unico: ingles; riesgo de alucinacion y de calidad inferior en castellano para el que no hay afirmacion alguna.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxWebby-Gemma-4-E2B
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license (el enlace visible en la ficha aparece truncado como `https://ai.google.dev/gemma/doc`)
