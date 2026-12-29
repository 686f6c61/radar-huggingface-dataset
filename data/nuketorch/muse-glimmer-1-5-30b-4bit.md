# NukeTorch/Muse-Glimmer-1.5-30B-4bit

## Resumen

Muse-Glimmer-1.5-30B-4bit es un repositorio de pesos cuantizados a 4 bits creado por NukeTorch a partir del modelo base de Meta `meta-models/Muse-Glimmer-1.5-30B`, orientado a ejecución local en macOS sobre Apple Silicon (M4 y M5, M2 y M3 sin probar). Los pesos están publicados el 23 de diciembre de 2026 y actualizados el 26 de diciembre de 2026, con 48 descargas y 0 likes, y se acompañan de un motor de inferencia propio escrito en C++ y Metal por NukeTorch (NukeTorch Glimmer Edition 2.0) para ofrecer velocidades de decodificación de 188 tok/s de media en un M5 Max y 95,2 tok/s en un M4 Max. El empleo principal es generación de texto, código y uso de herramientas con think a niveles configurables (`reasoning_effort`), expuesto a través de un servidor local compatible con las APIs de OpenAI y Anthropic que permite integrar agentes de programación como Claude Code u OpenCode sin salida a la nube. La relevancia resida en que demuestra una vía de ejecución local de un modelo de 30 000 millones de parámetros en portátiles Apple Silicon con cuantización agresiva y un contexto anunciado de hasta 1 000 000 de tokens, un formato cada vez más demandado por desarrolladores que quieren privacidad y agentes de codificación sin instalar varias GPU. El repo ocupa 14,0 GB y no se publican detalles de arquitectura, número de parámetros activos ni composición del dataset de entrenamiento, por lo que las especificaciones técnicas se limitan a lo declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `meta-models/Muse-Glimmer-1.5-30B`; no se detalla si es denso, MoE o híbrido) |
| Parametros totales | no disponible (la model card refiere un modelo de 30B como base; el repo no verifica el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1 000 000 de tokens según la model card, limitado por la memoria disponible del equipo |
| Tipos de cuantizacion | 4-bit (pesos convertidos por NukeTorch desde los pesos de 16-bit del modelo base); el tag de la ficha incluye además "8-bit", lo cual no queda explicado en la model card |
| Idiomas soportados | no disponible |
| Licencia | `nuketorch-weights` (licencia personalizada, categoría "other"); el motor tiene la licencia NukeTorch License, Glimmer Edition, gratuita para uso personal, escuelas y universidades, y organizaciones con menos de 10 millones de USD |
| Formato de pesos | safetensors (según tags del repo, tamaño del repo 14,0 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base de Meta `meta-models/Muse-Glimmer-1.5-30B`: se desconoce si es un transformer denso, un MoE, un híbrido o un SSM, y no se detallan datos de entrenamiento (tokens, composición del dataset, uso de RLHF o DPO). El componente arquitectónico novedoso que sí describe el autor es el motor: NukeTorch Glimmer Edition 2.0 está escrito en C++ y Metal y se presenta como "una nueva arquitectura diseñada para Apple Silicon", aunque no se proporcionan detalles técnicos (por ejemplo, si emplea decodificación especulativa, atención lineal o kernels específicos). La cuantización a 4-bit ha sido realizada por NukeTorch a partir de los pesos originales en 16-bit del modelo de Meta, y el autor advierte que el motor NukeTorch Glimmer Edition 2.0 debe usarse obligatoriamente con estos pesos. El repositorio se acompaña de un segundo repositorio de pesos (`NukeTorch/Muse-Glimmer-1.5-30B-4bit-DFlash2`) que la model card exige descargar en paralelo; no se explica el propósito de ese segundo artefacto (posiblemente pesos adicionales del motor o de un componente auxiliar).

Según la model card, la configuración de muestreo por defecto coincide con la recomendada por Meta (temperatura 1.0, top_p 0.95, top_k 64), y se admiten niveles de esfuerzo de razonamiento `reasoning_effort` en valores low, medium, high y xhigh (por defecto). También se menciona que el servidor recuerda prompts anteriores y evita releer conversaciones largas en cada turno, lo cual sugiere algún tipo de caché de clave/valor o de prompt. La cuantización de 4 bits, la ingesta de hasta 1 000 000 de tokens y el requisito mínimo de 32 GB de RAM plantean la pregunta de cuánto contexto real cabe en un Mac de esas características, pero la model card no da la relación memoria/contexto.

## Capacidades

- Generación de texto conversacional y de código (tagger `coding`, `text-generation`, `conversational`).
- Uso de herramientas (*tool calls*) y *function calling* a través de la API OpenAI y Anthropic.
- Razonamiento con niveles configurables: `reasoning_effort` low, medium, high, xhigh; la model card indica que en los benchmarks se ejecutó "thinking on" y temperatura 1,0.
- Contexto ampliable hasta 1 000 000 de tokens "hasta donde lo permita la memoria" del equipo, con una caché que evita reenviar los prompts anteriores de conversaciones largas.
- *Streaming* de respuestas y varias peticiones simultáneas (por defecto 8, configurable hasta con `--lanes`).
- Compatibilidad con agentes de programación: la model card proporciona configuración para Claude Code y OpenCode apuntando a `http://127.0.0.1:8080`, lo que implica soporte de mensajes multi-turno, uso de herramientas y estado de conversación en bucles de varios pasos.
- Exposición de los endpoints OpenAI `/v1/chat/completions`, `/v1/completions`, `/v1/responses`, `/v1/models` y Anthropic `/v1/messages`.
- Ejecución 100 % local, con la privacidad que ello implica: el servidor se ejecuta en el Mac del usuario.

## Casos de uso

- Agente de programación local en Mac: el usuario puede configurar Claude Code u OpenCode apuntando a `http://127.0.0.1:8080` con el modelo `Muse-Glimmer-1.5-30B` y delegar tareas de refactorización, generación de tests y corrección de errores sin enviar código a un servidor remoto. La model card reporta 215,7 tok/s en la tarea "agent work with tools" en M5 Max, el caso de mayor velocidad observado.
- Autocompletado y corrección de código en el editor: con 201,6 tok/s de media en "fixing code" en M5 Max y 98,8 tok/s en M4 Max, es viable integrarlo en extensiones de editor que pidan series cortas de completación o corrección de fragmentos.
- Revisión de código en pipelines de CI/CD locales: con licencia para organizaciones con menos de 10 millones de USD y el endpoint `/v1/chat/completions` compatible con OpenAI, se puede invocar desde un contenedor o un runner sin sacar código de la infraestructura.
- Asistente conversacional privado: el servidor mantiene el contexto de conversaciones largas hasta 1 000 000 de tokens (limitado por memoria), lo que permite resúmenes y consultas sobre documentos extensos sin salir del Mac.
- Chats sobre documentación o código de un proyecto: el contexto señalado y la caché de prompts permiten pegar archivos completos o rutas de repositorio y preguntar repetidamente sin reenviar todo el historial.
- Prototipado de APIs compatibles OpenAI/Anthropic en desarrollo: al hablar los mismos protocolos que los proveedores remotos, se puede usar el servidor local como sustituto en tests de integración y quitar la dependencia de la nube.
- Investigación con contexto muy largo: con un máximo de 1 000 000 de tokens y `--max-context` configurable (por ejemplo, `--max-context 100000`), el modelo permite experimentar con tareas de recuperación sobre documentos extensos en un equipo con 48 o 64 GB de memoria.

## Benchmarks y rendimiento

La model card publica resultados del motor NukeTorch Glimmer Edition 2.0 ejecutando estos pesos de 4-bit frente a otros motores en Apple Silicon. Los propios datos de la model card se transcriben a continuación (test de 40 tareas de programación, decodificación desde el primer al último token, "thinking on" y temperatura 1,0, repetido tres veces por motor en M5 Max y con distinto número de pasadas en M4 Max).

M5 Max (GPU de 40 núcleos, 64 GB de RAM), tok/s:

| Tarea | NukeTorch Glimmer 2.0 | Splash 1.9.1 | oMLX 0.8.9 | Meta muse-inference 0.1.0rc7 |
|---|---:|---:|---:|---:|
| Tareas cortas de código | 171,1 | 133,5 | 108,4 | 85,2 |
| Corrección de código | 201,6 | 153,7 | 123,6 | 72,7 |
| Trabajo de agente con herramientas | 215,7 | 163,8 | 99,6 | 83,4 |
| Programas largos | 163,7 | 132,1 | 101,3 | 63,9 |
| Media de las 40 tareas | 188,0 | 145,8 | 108,2 | 76,3 |
| Respuestas correctas | 120/120 | 120/120 | 117/120 | 119/120 |

M4 Max (GPU de 40 núcleos, 128 GB de RAM), tok/s:

| Tarea | NukeTorch Glimmer 2.0 | Splash 1.9.1 | oMLX 0.8.9 | Meta muse-inference 0.1.0rc7 |
|---|---:|---:|---:|---:|
| Tareas cortas de código | 92,0 | 70,4 | 66,5 | 65,5 |
| Corrección de código | 98,8 | 86,2 | 78,8 | 57,8 |
| Trabajo de agente con herramientas | 102,5 | 91,8 | 77,1 | 64,4 |
| Programas largos | 87,6 | 77,0 | 67,4 | 48,7 |
| Media de las 40 tareas | 95,2 | 81,3 | 72,4 | 59,1 |
| Respuestas correctas | 79/80 | 40/40 | 40/40 | 40/40 |

No se publican resultados de benchmarks estandarizados tipo MMLU, HumanEval o GSM8K en la model card proporcionada. El test de 40 tareas es un benchmark propio de NukeTorch; los prompts están en `benchmark/standard_bench_40_prompts.md` y el informe completo en `benchmark/glimmer15_30b_M5.pdf`.

## Requisitos de hardware

- Apple M4 o M5 (M2 y M3 no probados), macOS 27.2 o superior; no hay soporte anunciado para Windows, Linux, CUDA, ROCm ni otras plataformas.
- Memoria unificada: 32 GB como mínimo, 48 GB recomendados.
- Disco: aproximadamente 16 GB para los pesos (el repo ocupa 14,0 GB, y la model card indica unos 16 GB para el conjunto con el segundo repositorio).
- No se proporcionan requisitos ni trucos para GPU NVIDIA/AMD ni se menciona VRAM dedicada; el rendimiento solo está caracterizado en Apple Silicon con Metal.
- Opciones de despliegue: el motor propietario NukeTorch Glimmer Edition 2.0 se descarga desde GitHub, se descomprime y se lanza con `zsh NukeTorch-Glimmer-1.5-30B/run.zsh Muse-Glimmer-1.5-30B-4bit`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI u otros runners; de hecho, la model card exige usar el motor de NukeTorch con estos pesos.
- Parámetros de servidor: `--port` (8080 por defecto), `--max-context` (tokens en una petición, prompt más respuesta), `--lanes` (8 por defecto, 16 configurado en los benchmarks), `--max-memory` (límite en GB para arrancar).
- Throughput de referencia: 188,0 tok/s de media en M5 Max (40-core GPU, 64 GB) y 95,2 tok/s en M4 Max (40-core GPU, 128 GB), con picos de 215,7 y 102,5 tok/s respectivamente en tareas de agente con herramientas.
- No se publican datos de latencia al primer token ni de tiempo total por tarea.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables del mismo tamaño y plataforma; los únicos puntos de comparación que ofrece la model card son los motores, no modelos:

| Dimensión | NukeTorch Glimmer 2.0 (pesos 4-bit de NukeTorch) | Splash 1.9.1 | oMLX 0.8.9 | Meta muse-inference 0.1.0rc7 |
|---|---|---|---|---|
| Modelo de referencia | Muse-Glimmer-1.5-30B (4-bit NukeTorch) | Muse-Glimmer-1.5-30B (motor Splash) | Muse-Glimmer-1.5-30B (pesos oQ4e) | Muse-Glimmer-1.5-30B (motor de Meta) |
| Velocidad media M5 Max (40 tareas) | 188,0 tok/s | 145,8 tok/s | 108,2 tok/s | 76,3 tok/s |
| Velocidad media M4 Max (40 tareas) | 95,2 tok/s | 81,3 tok/s | 72,4 tok/s | 59,1 tok/s |
| Precisión (M5 Max, 40 tareas) | 120/120 | 120/120 | 117/120 | 119/120 |
| Licencia / soporte | Licencia específica NukeTorch; solo Apple Silicon | No detallada en la model card | No detallada en la model card | Motor de Meta, no documentado aquí |

No hay datos sobre MMLU, HumanEval u otros benchmarks estándar que permitan comparar con otros modelos de 30B; para esa comparación, la referencia habría de ser el modelo base `meta-models/Muse-Glimmer-1.5-30B`, cuya ficha no se ha proporcionado.

## Limitaciones y advertencias

- La arquitectura, parámetros totales, parámetros activos y datos de entrenamiento del modelo base no se publican; no es posible verificar capacidad real de razonamiento fuera del test propio de 40 tareas de codificación.
- Idiomas soportados no disponibles; la model card solo describe tareas de codificación y de uso de herramientas.
- El contexto de 1 000 000 de tokens queda limitado por la memoria del Mac (mínimo 32 GB, recomendado 48 GB): en la práctica no cabe un millón de tokens en un equipo de 32-64 GB, y la model card no detalla cómo se gestiona la memoria de caché.
- Solo probado en Apple M4/M5 con macOS 27.2 o superior; M2 y M3 no están testados. No hay soporte anunciado para Linux/Windows/CUDA, lo que impide desplegarlo en clústeres convencionales.
- La model card indica que los pesos de 4-bit de NukeTorch están pensados para funcionar únicamente con el motor NukeTorch Glimmer Edition 2.0; usar otro runner puede no funcionar o no corresponderse con los resultados publicados.
- La licencia `nuketorch-weights` es `other` personalizada: el motor tiene licencia NukeTorch License, Glimmer Edition, gratuita para individuos, escuelas, universidades y organizaciones con menos de 10 millones de USD; no se da el texto completo de la licencia de los pesos, por lo que el uso comercial por encima de ese umbral debe revisarse en `LICENSE.md`.
- La cifra de "121 de 120" en la tabla no existe; sin embargo, en la fila M4 Max la model card lista "79 de 80" para NukeTorch y "40 de 40" para los demás motores, lo que plantea dudas de comparabilidad del test (distinto número de ejecuciones por motor: dos pasadas frente a una).
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad; el uso en producción debe considerar auditoría propia.
- El benchmark de 40 tareas es propiedad del autor del motor; no hay una evaluación independiente de los resultados de calidad ni de la fidelidad de la cuantización 4-bit frente a 16-bit.
- La model card anuncia compatibilidad con Claude Code y OpenCode, pero no se documentan pruebas de compatibilidad de la API Anthropic/OpenAI más allá del benchmark; librerías cliente no estándar podrían necesitar ajustes.
- El repositorio tiene 48 descargas y 0 likes: no hay evidencia de uso ni de validación por terceros, por lo que no debería usarse en producción sin verificación previa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/NukeTorch/Muse-Glimmer-1.5-30B-4bit
- Repositorio de pesos complementario (obligatorio según la model card): https://huggingface.co/NukeTorch/Muse-Glimmer-1.5-30B-4bit-DFlash2
- Repositorio GitHub del proyecto: https://github.com/NukeTorch/Muse-Glimmer-1.5-30B-4bit
- Descarga del motor NukeTorch Glimmer Edition: https://github.com/NukeTorch/Muse-Glimmer-1.5-30B-4bit/releases/latest/download/NukeTorch-Glimmer-1.5-30B.tar.gz
- Informe de benchmarks: https://huggingface.co/NukeTorch/Muse-Glimmer-1.5-30B-4bit/benchmark/glimmer15_30b_M5.pdf
- Prompts del benchmark (40 tareas): https://huggingface.co/NukeTorch/Muse-Glimmer-1.5-30B-4bit/benchmark/standard_bench_40_prompts.md
- Licencia: https://huggingface.co/NukeTorch/Muse-Glimmer-1.5-30B-4bit/LICENSE.md
- Modelo base en Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
