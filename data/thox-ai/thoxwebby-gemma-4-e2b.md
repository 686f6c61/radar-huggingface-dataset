# Thox-ai/ThoxWebby-Gemma-4-E2B

## Resumen

ThoxWebby-Gemma-4-E2B es un derivado de tipo fine-tune del checkpoint instruction-tuned con cuantización consciente (QAT) y orientación móvil `google/gemma-4-E2B-it-qat-mobile-transformers`, publicado por Thox-ai (THOX.AI LLC) para su uso en la capa de navegador de ThoxOS. La intención declarada es ejecutar un modelo de generación de texto localmente en el navegador del usuario mediante Transformers.js sobre WebGPU, con funcionamiento completamente offline una vez cacheados los pesos y con los hechos aportados por la capa de servicio.

El repositorio es, en el momento de la consulta, un paquete de documentación y empaquetado: la model card indica explícitamente que los pesos no están adjuntos, que no hay tokenizer ni exportación ONNX y que no se publica ningún artefacto de evaluación. El tamaño del repositorio figura como 0.0 GB y el pipeline declarado es `text-generation` con librería `transformers.js`.

Su relevancia es de tipo arquitectónico más que de rendimiento: ejemplifica un patrón de distribución de modelos de borde (edge) orientados a navegador, con etiquetas como `webgpu`, `qat`, `on-device` y `meshstack`, pero no es un modelo ejecutable tal como se distribuye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 E2B instruction-tuned, checkpoint móvil con cuantización consciente (QAT); el número de capas y cabezas no se declara en el repositorio |
| Parametros totales | No disponible (la model card indica "E2B" como designación, sin cifra publicada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Build QAT móvil, según el identificador del modelo base; no se publican artefactos en este repositorio |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Gemma Terms of Use (declarada como `gemma`, con enlace a la licencia de Gemma 4) |
| Formato de pesos | No disponible: no hay pesos, tokenizer ni exportación ONNX en el repositorio |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al checkpoint `google/gemma-4-E2B-it-qat-mobile-transformers` de Google, es decir, un modelo Gemma 4 de la variante E2B en versión instruction-tuned, con cuantización consciente durante el entrenamiento (QAT) y orientación a despliegue móvil. La model card de este repositorio no detalla el número de capas, cabezas, dimensión de embeddings ni la ventana de contexto nativa, y tampoco publica la plantilla de prompt.

En cuanto al entrenamiento, la ficha describe el artefacto como un fine-tune de THOX sobre el checkpoint base, pero no registra adaptador, log de entrenamiento ni declaración de dataset en el repositorio. No se documenta el corpus, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se describe ninguna innovación técnica propia del fine-tune más allá de la herencia del build QAT móvil del modelo base.

## Capacidades

- Generación de texto orientada a chat en dispositivo (on-device) y respuestas breves a tareas, según el uso previsto declarado.
- Ejecución local en el navegador mediante Transformers.js sobre WebGPU, con funcionamiento offline una vez cacheados los pesos.
- Capacidad multilingüe: limitada al inglés según el campo `language` del repositorio.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información publicada.
- Capacidades especiales (modo de razonamiento extendido, visión, audio): no disponible en la información publicada.
- Estado real: el repositorio no incluye pesos ni tokenizer, por lo que ninguna de estas capacidades es ejecutable tal como se distribuye.

## Casos de uso

- Chat local en navegador dentro de ThoxOS: el modelo está pensado para cargarse con Transformers.js y `device: "webgpu"` y atender conversaciones de chat y respuestas cortas sin salida de datos del dispositivo, con los hechos inyectados por la capa de servicio.
- Asistente offline tras la primera carga: una vez cacheados los pesos, la inferencia puede ejecutarse sin conexión, lo que encaja en escenarios de privacidad estricta o conectividad intermitente.
- Respuestas breves de tarea en interfaces web: el uso previsto menciona explícitamente "short task replies", adecuado para autocompletado, resúmenes cortos o respuestas a formularios dentro de una aplicación web.
- Prototipado de pipelines de borde con Transformers.js: sirve como referencia de empaquetado para equipos que quieran distribuir un modelo Gemma 4 QAT a través de WebGPU, aunque hoy habría que sustituir la ruta de pesos por una publicación válida.
- Evaluación de requisitos de memoria en navegador: útil para medir la restricción de memoria del dispositivo WebGPU y la necesidad de fallback a WASM, tal como advierte la propia model card.
- Integración en flujos con datos aportados por el servidor: el diseño asume que el modelo no es una fuente autónoma de hechos de THOX, sino que consume contexto factual desde la capa de servicio.
- No es adecuado para despliegue en servidor como asistente general ni para decisiones críticas de seguridad, médicas o legales sin supervisión humana, según el propio apartado de uso previsto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que no hay artefacto de evaluación publicado y que ninguna cifra está verificada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card no publica tamaño de pesos ni cuantización efectiva; solo se indica que el runtime debe caber en la memoria del dispositivo WebGPU.
- GPU recomendadas: no disponible. El destino declarado es WebGPU en el navegador, sin lista de GPU concretas.
- Cabe en GPU de consumo: no verificable, al no haber pesos publicados. La restricción señalada es la memoria del dispositivo WebGPU, con fallback a WASM previsto.
- Opciones de despliegue: Transformers.js con `device: "webgpu"` en navegador; no se documentan rutas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Thox-ai/ThoxWebby-Gemma-4-E2B | No disponible (designación E2B) | No disponible | No disponible | Gemma Terms of Use | No: el repositorio no adjunta pesos |
| google/gemma-4-E2B-it-qat-mobile-transformers | No disponible en esta ficha | No disponible | No disponible | Gemma Terms of Use | Modelo base referenciado por el autor; no verificado en esta búsqueda |
| Otros derivados Gemma 4 E2B | No disponible | No disponible | No disponible | Gemma Terms of Use | No disponible |

La comparación cuantitativa no es posible con la información proporcionada: el modelo analizado no publica parámetros, contexto, benchmarks ni pesos, y no se dispone de datos verificados de alternativas en esta consulta.

## Limitaciones y advertencias

- El repositorio no publica pesos, tokenizer ni exportación ONNX, por lo que nada de lo distribuido es ejecutable tal como está.
- No se registran el tamaño del modelo, la longitud de contexto ni la calidad; sin artefacto de evaluación, ninguna cifra está verificada.
- La memoria del navegador es la restricción principal de esta capa: el runtime debe caber en la memoria del dispositivo WebGPU y estar preparado para caer a WASM.
- La licencia declarada en el repositorio (`gemma`) y los términos upstream de Gemma deben revisarse antes de cualquier redistribución; donde haya conflicto, prevalecen los términos upstream.
- El comportamiento y los sesgos reflejan el checkpoint base; el fine-tune de THOX no está documentado, por lo que no se puede caracterizar su deriva respecto al modelo original.
- El modelo está etiquetado solo para inglés, lo que limita su uso en entornos multilingües.
- Riesgo de alucinación: no cuantificado en la información disponible; el propio uso previsto asume que los hechos los aporta la capa de servicio, no el modelo.
- Uso fuera de alcance declarado: decisiones críticas de seguridad, médicas o legales sin humano en el bucle, despliegue en servidor como asistente general y uso como fuente autónoma de hechos de THOX.
- El acceso es público y sin gating desde el 31 de octubre de 2026, según la model card, pero ello no implica disponibilidad de artefactos.

## Enlaces

- Modelo: https://huggingface.co/Thox-ai/ThoxWebby-Gemma-4-E2B
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Licencia upstream de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
