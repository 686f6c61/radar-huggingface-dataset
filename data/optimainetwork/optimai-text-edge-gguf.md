# optimainetwork/OptimAI-Text-Edge-GGUF

## Resumen

OptimAI Text Edge GGUF es una cuantización en formato GGUF del modelo OptimAI Text Edge, un fine-tune de Qwen3.5-0.8B desarrollado por optimainetwork. Su propósito es muy específico: convertir una idea breve y tosca en un prompt terminado para generación de imagen o vídeo, o en un breve resumen ("brief") de vídeo, en 17 idiomas. El modelo está pensado para ejecutarse en dispositivo (edge/on-device) mediante llama.cpp, con un único archivo de 777 MB en cuantización Q8_0.

El modelo cuenta con 720.798.528 parámetros según los metadatos del Hub, una ventana de contexto recomendada de 2.048 tokens (aunque la arquitectura base Qwen3.5-0.8B define la suya propia, no detallada en la información disponible) y licencia Apache 2.0. Su relevancia actual radica en que ofrece una tarea de "prompt enhancement" multilingüe muy acotada, con métricas propias de calidad (88,8 sobre 100 en cumplimiento de lo solicitado) y un consumo de memoria de unos 1,3 GB, lo que permite desplegarlo en portátiles y hardware de gama consumer.

Cabe destacar que **no es un modelo de chat**: no responde preguntas ni mantiene conversaciones. Sigue un formato de system prompt estricto y cada petición es independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-0.8B; detalles internos no disponibles) |
| Parámetros totales | 720.798.528 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens recomendados por el autor |
| Tipos de cuantización | Q8_0 (único archivo publicado en este repo) |
| Idiomas soportados | 17: inglés, vietnamita, español, portugués brasileño, francés, alemán, italiano, indonesio, turco, ruso, árabe, hindi, tailandés, japonés, coreano, chino simplificado y chino tradicional |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B de Qwen y ha sido afinado por optimainetwork para una única tarea de mejora de prompts. El GGUF se generó a partir de los pesos originales posteriores al entrenamiento, no a partir de la versión de 4 bits para navegador. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Como innovaciones prácticas, el archivo GGUF incorpora sus propios ajustes de muestreo (temperatura 0,3, top-p 0,8, top-k 64, en ese orden de samplers), y la plantilla de chat cierra automáticamente las etiquetas think, de modo que no hay modo de razonamiento que desactivar. El autor reporta que en 3.006 piezas de tokens a temperatura 0, el GGUF coincidió con los pesos originales en 2.982 elecciones (prácticamente idéntico). También se observó que mantener top-k en 64 (en lugar de 0) mejora el throughput: en un Apple M1 Pro con ocho peticiones simultáneas se pasó de 278 a 387 piezas por segundo.

## Capacidades

- Generación de prompts para imagen (`image`, `portrait`) y vídeo (`video`, `video edit`), con estructura por segmentos temporales.
- Generación de briefs de vídeo mediante el tipo `agent`.
- Soporte multilingüe en 17 idiomas, tanto en entrada como en salida.
- Control de longitud y segmentación para vídeos de 4 a 15 segundos, con hasta tres partes y opción `starts from a picture`.
- Cumplimiento de formato estricto mediante system prompt fijo (`Improve my text · KIND · reply in LANGUAGE`).
- No soporta tool calling, function calling, agentes ni conversación multi-turno.
- No dispone de visión, audio ni modo de razonamiento explícito (etiquetas think cerradas por la plantilla).

## Casos de uso

- **Generación de prompts para herramientas de imagen**: el modelo toma una idea corta ("un faro pequeño en una tormenta") y la convierte en un prompt detallado listo para modelos de difusión, con temperatura baja (0,3) para mantener consistencia.
- **Prompts de vídeo con estructura temporal**: para `video`, el modelo produce prompts segmentados por rangos de tiempo (`[0-4s]`, `[4-8s]`) con duración entre 4 y 15 segundos, útil en pipelines de generación de vídeo con control de escenas.
- **Briefs de vídeo para producción**: el tipo `agent` genera un breve resumen estructurado que puede alimentar flujos de preproducción o guiones rápidos.
- **Asistentes de escritura de prompts en aplicación de escritorio**: al caber en ~1,3 GB de memoria, puede integrarse como función local en herramientas de edición de imagen o vídeo sin depender de la nube.
- **Aplicaciones multilingües en dispositivo**: cubre 17 idiomas (incluidos español, árabe, hindi, chino simplificado y tradicional), lo que permite generar prompts en el idioma del usuario para usuarios internacionales en móvil o portátil.
- **Mejora de prompts en pipelines automatizados**: con una tasa de cumplimiento del 97,9 % de formato en primera pasada (y 99,4 % con reparaciones), puede integrarse en servicios batch que normalicen descripciones de usuario antes de llamar a modelos generativos.
- **Edición de prompts de vídeo existentes**: el tipo `video edit` permite reescribir o refinar prompts ya existentes para ajustarlos a requisitos de duración o idioma.

## Benchmarks y rendimiento

El autor publica una evaluación sobre 1.947 peticiones no vistas en entrenamiento, con una sola respuesta por petición y sin selección manual. La primera columna (88,8 / 87,4 / 86,9) proviene de un evaluador automático (Gemma 4 31B), no de personas, y debe interpretarse como comparación relativa.

| Variante | Contenido solicitado y sin contradicciones (de 100) | Cumple formato: longitud, idioma, etiquetas, sin cortes (de 100) |
|---|---|---|
| Este archivo GGUF Q8_0, primera pasada (solo quitando línea `keep:`) | 88,8 | 97,9 |
| Este archivo GGUF Q8_0 con todas las reparaciones del navegador | 88,8 | 99,4 |
| Pesos originales 16-bit, primera pasada | 87,4 | 97,8 |
| Versión 4-bit para navegador con reparaciones | 86,9 | 99,4 |

Además, a temperatura 0 el GGUF coincidió con los pesos originales en 2.982 de 3.006 piezas de tokens.

Rendimiento en Apple M1 Pro (GPU integrada): ~95 piezas por segundo, lo que supone ~2 segundos para un prompt de vídeo de 8 segundos. Memoria del servidor: ~1,3 GB incluido el archivo. Con ocho peticiones simultáneas y top-k 64: 387 piezas/s (frente a 278 con top-k 0).

## Requisitos de hardware

- VRAM/memoria estimada: ~1,3 GB para el servidor llama.cpp con Q8_0 (incluye el archivo de 777 MB).
- GPU recomendadas: no se especifican GPU dedicadas; el autor reporta funcionamiento en Apple M1 Pro con GPU integrada.
- Cabe en GPU consumer: sí, en cualquier GPU con ≥2 GB de VRAM libres (GTX 1050, RTX 3050, etc.) y en portátiles con GPU integrada modernos.
- Despliegue: llama.cpp (probado con release b13793), llama-server con endpoint compatible con `/v1/chat/completions`. Compatible con endpoints tipo OpenAI.
- Latencia/throughput: ~95 tokens/s en Apple M1 Pro; ~2 s por prompt de vídeo de 8 s; 387 piezas/s con 8 peticiones concurrentes y top-k 64.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| OptimAI Text Edge GGUF (Q8_0) | 720,8 M | 2.048 recomendado | Prompt enhancement multilingüe | Apache 2.0 |
| Qwen3.5-0.8B (base) | ~0,8 B | No disponible en la info | Modelo generalista multilingüe | No disponible en la info |
| OptimAI Text Edge (pesos 16-bit) | 720,8 M | 2.048 recomendado | Prompt enhancement multilingüe | Apache 2.0 |
| Versión 4-bit navegador de OptimAI Text Edge | 720,8 M | 2.048 recomendado | Prompt enhancement en navegador | Apache 2.0 |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **No es un modelo de chat**: no responde preguntas ni mantiene conversaciones. Enviar otro system prompt o mensajes previos degradará el resultado.
- **Idiomas más débiles**: ruso, alemán y turco (85-88 sobre 100 en primera pasada). El hindi presenta errores gramaticales frecuentes. Traducir entre idiomas (idea en uno, respuesta en otro) rinde peor (81) que mantener el mismo idioma (93).
- **Fugas de palabras en inglés**: en ruso, árabe, hindi, tailandés, japonés, coreano y chino puede colarse alguna palabra inglesa si no se aplica la gramática de `spelling` de `example.py`.
- **Línea `keep:` espuria**: en aproximadamente una de cada tres respuestas el modelo antepone una línea `keep:` que debe eliminarse.
- **Repeticiones o cortes**: ~1 de cada 65 primeras respuestas entra en bucle o se corta; se recomienda regenerar con temperatura 0,7.
- **Dependencia de llama.cpp reciente**: requiere soporte de Qwen3.5 (probado con b13793).
- **Sesgos conocidos**: no se documentan sesgos específicos en la información disponible.
- **Riesgo de alucinación**: inherente a un modelo de 0,8 B; la evaluación se centra en cumplimiento de instrucciones y formato, no en veracidad factual.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen3.5-0.8B.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/optimainetwork/OptimAI-Text-Edge-GGUF
- Hugging Face (modelo original): https://huggingface.co/optimainetwork/OptimAI-Text-Edge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Script de navegador (`text-edge.js`): https://huggingface.co/optimainetwork/OptimAI-Text-Edge/blob/main/text-edge.js
