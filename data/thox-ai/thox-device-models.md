# Thox-ai/thox-device-models

## Resumen

Thox Device Models es una colección canónica publicada en Hugging Face por Thox-ai que agrupa la familia de modelos de dispositivo de THOX: modelos de lenguaje compactos, modelos BitNet ternarios, modelos de tool calling, clasificadores embebidos, despliegues GGUF y modelos de inferencia en el borde (edge AI) diseñados para ejecutarse lo más cerca posible del usuario. El repositorio actúa como catálogo de todos los builds y pesos del ecosistema THOX (ThoxOS, MeshStack, ThoxOnDeviceAI), no como un único modelo monolítico.

La colección cubre un rango de tamaños que va desde modelos de rol de 9M y 16M parámetros destinados a firmware y dispositivos (ThoxKey, ThoxAir, ThoxClip), pasando por modelos edge de 125M a 0.8B (ThoxMini, ThoxNano, ThoxEdge, ThoxFlux), hasta modelos de host de 3B, 7B y 12B con acceso restringido (gated): ThoxGlobal-7B multilingüe, ThoxForge-7B orientado a código, ThoxMini-3B y ThoxNova-12B Core/Agent. También incluye un clasificador multi-cabeza int8 en formato TFLite (ThoxMesh-Head-C6) para inteligencia de malla y un modelo específico de function calling, ThoxNeedle-Micro, con evaluación held-out publicada.

Su relevancia actual se debe a la apuesta por la inferencia local-first y privada: los modelos están pensados para ejecutarse en Apple Silicon, dispositivos embebidos y nodos de escritorio, con enrutado local-first (ThoxRoute) que prioriza la ejecución en dispositivo, después la malla y solo de forma explícitamente autorizada la nube. Muchos builds se sirven desde un host emparejado ("mesh-served") y la model card advierte de que ningún modelo es "device-qualified" oficialmente hasta que su tarjeta registre una prueba en hardware. El repositorio pesa 4.9 GB y acumula 1695 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la colección incluye transformers compactos, modelos BitNet ternarios y un clasificador TFLite int8 multi-cabeza; arquitectura específica por submodelo no disponible) |
| Parametros totales | No disponible (rango de la familia: 9M a 12B según submodelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Safetensors, GGUF y MLX; modelos BitNet/ternarios; clasificador en int8 TFLite |
| Idiomas soportados | Inglés (en); ThoxGlobal-7B se describe como multilingüe |
| Licencia | other (mixed-see-per-model-cards); términos por modelo |
| Formato de pesos | Safetensors, GGUF, MLX, TFLite (int8) |

## Arquitectura y entrenamiento

La model card de la colección no describe una arquitectura única, sino un catálogo de builds con enfoques diversos. Los modelos de rol para dispositivos (ThoxKey-9M-role, ThoxAir-16M-role, ThoxClip-9M-role, ThoxMini-125M-role) son modelos muy compactos orientados a roles/chat que no almacenan hechos de la empresa por diseño; en el caso de ThoxAir, el propio dispositivo no aloja el modelo, sino que este se ejecuta en un host emparejado que responde con la "voz" del dispositivo. La colección incluye además modelos BitNet/ternarios (etiquetas `bitnet`, `ternary`), un clasificador multi-cabeza int8 en TFLite (ThoxMesh-Head-C6) para tareas de percepción de malla (wake/sleep, routing de sensores, presencia) y un modelo específico de function calling (ThoxNeedle-Micro).

Los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO, metodología exacta) no están disponibles en la información proporcionada. La model card sí indica ciertas técnicas y política operativa: enrutado local-first con escalado a malla y nube solo explícitamente autorizado, requisito de grounding en el lado de servicio para varios modelos (ThoxEdge-0.5B, ThoxNano-135M, ThoxFlux-350M), y una política de "cero fallos duros" en THOX. La verificación de builds se documenta en un lock file (catalog/thox-device-models.lock.json, versión 0.4.2), con estados como "verified", "verified-on-hardware", "loads-unbranded", "contaminated" y "broken".

## Capacidades

- Generación de texto y conversación: modelos de rol/chat para asistencia en dispositivos y productos del stack THOX.
- Tool calling / function calling: ThoxNeedle-Micro emite la llamada de herramienta que satisface una petición del usuario dado un esquema de herramientas, o una lista vacía si ninguna herramienta disponible sirve.
- Agentes y razonamiento multi-paso: algunos modelos (p. ej., ThoxEdge-0.8B) rinden mejor con el "modo thinking" desactivado; ThoxNova-12B Agent incluido como release restringida.
- Clasificación y enrutado en malla: ThoxMesh-Head-C6 realiza clasificación de eventos, routing de sensores y presencia en la capa de sensado.
- Modelos orientados a código: ThoxForge-7B (release gated).
- Capacidades multilingües: ThoxGlobal-7B se describe como asistente de host multilingüe; el resto de la familia declara inglés.
- Privacidad por diseño: los modelos están entrenados para declinar preguntas sobre detalles no públicos de THOX en lugar de inventar respuestas (grounding obligatorio en varios builds).
- Encaje en múltiples runtimes: ThoxOnDeviceAI (Swift), ThoxMLXRuntime (MLX con Metal en Apple) y ThoxRoute para enrutado de modelos.

## Casos de uso

- Asistencia en dispositivo para productos THOX: modelos de rol (ThoxKey-9M-role, ThoxMini-125M-role) proporcionan ayuda contextual de producto y de dispositivo sin enviar datos fuera del dispositivo.
- Derivación de peticiones a herramientas sobre esquemas de dispositivo: ThoxNeedle-Micro convierte una petición del usuario en una llamada de función válida o en una lista vacía cuando ninguna herramienta aplica, con paso de confirmación antes de cualquier acción física (exact match 85.1% en eval held-out de 255 ejemplos).
- Enrutado y triaje de malla: ThoxMesh-Head-C6 clasifica eventos y decide routing de sensores y presencia en la capa de nodos; la card advierte que el path de comandos (command parsing) no cumple el umbral y no debe publicarse sobre esos pesos.
- Asistentes edge con requisito de factibilidad: ThoxEdge-0.5B (47/49 en el gate GATE49) y ThoxEdge-0.8B (46/49) se emplean como modelos de ayuda en dispositivos pequeños, siempre con grounding obligatorio en el lado de servicio.
- Asistencia de host para código con ThoxForge-7B: en escenarios de desarrollo local en Apple Silicon o nodo de escritorio, dadas las etiquetas de código y MLX, aunque el acceso es restringido.
- Asistente multilingüe de host con ThoxGlobal-7B: para instalaciones de nodo de escritorio que requieren capacidades en varios idiomas, con acceso gated.
- Clasificación de eventos y alertas de sensores: el clasificador TFLite int8 se integra en pipelines de sensado con presupuesto de cómputo muy bajo (eventos y alertas cumplen el umbral interno; parseo de comandos no).

## Benchmarks y rendimiento

| Modelo / tarea | Métrica | Resultado |
|---|---|---|
| ThoxNeedle-Micro (held-out, 255 ejemplos) | Exact match | 85.1% (base passthrough 54.12%) |
| ThoxNeedle-Micro | Refusal accuracy | 89.86% (base 60.14%) |
| ThoxNano-135M | GATE49 | 23/49 (con grounding requerido) |
| ThoxFlux-350M | GATE49 | 20/49 (con grounding requerido) |
| ThoxEdge-0.5B | GATE49 | 47/49 (grounding obligatorio en servicio) |
| ThoxEdge-0.8B | GATE49 | 46/49 (mejor con thinking desactivado) |
| ThoxUSB-Edge | Benchmark | No publicado (experimental) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son evaluaciones internas del proveedor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del submodelo (9M a 12B). El repositorio completo ocupa 4.9 GB, pero no permite inferir VRAM por modelo.
- GPU recomendadas: Apple Silicon para los modelos MLX (ThoxMLXRuntime con Metal); GPUs de escritorio para los builds GGUF (llama.cpp y similares); dispositivos embebidos para los modelos TFLite int8 y los modelos ternarios/BitNet.
- ¿Cabe en GPU consumer? Los modelos de 9M–0.8B caben holgadamente en cualquier GPU consumer; los de 3B–12B (gated) requieren GPUs con VRAM suficiente según cuantización (no se especifica).
- Opciones de despliegue: MLX (Apple), GGUF vía llama.cpp, TFLite (clasificador int8), ThoxOnDeviceAI y ThoxRoute como capa de enrutado; endpoints compatibles según etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox Device Models (familia) | 9M–12B según submodelo | No disponible | Evaluaciones internas (GATE49, exact match tool calling) | other / mixed-see-per-model-cards | Pública en HF (120+fichas, builds de 3B–12B gated) |
| Modelos compactos tipo Qwen/Llama edge | Variable | Disponible | No comparable | Diversas | Públicas |
| BitNet modelos ternarios (Microsoft) | Variable | Disponible | No comparable | MIT (según versión) | Públicas |

No hay datos suficientes en la información proporcionada para una comparativa numérica fiable con modelos de la misma categoría; los benchmarks publicados por THOX son evaluaciones internas (GATE49, held-out de tool calling) no comparables directamente con estándares públicos.

## Limitaciones y advertencias

- Licencia `other` con términos por modelo (`mixed-see-per-model-cards`): hay que revisar la licencia de cada submodelo antes de uso comercial.
- Acceso restringido (gated) para ThoxGlobal-7B, ThoxForge-7B, ThoxMini-3B y ThoxNova-12B Core/Agent: no son de descarga libre.
- Estado de builds: según el lock file (v0.4.2), `thoxedge-0.8b` está "broken", `thoxnano-135m` y `thoxnano-360m` están "contaminated" (no aptos para demo) y `thoxedge-0.5b`/`thoxflux-350m` están "loads-unbranded". Hay que revisar el estado del build antes de producción.
- Ningún modelo se declara "device-qualified" hasta que su tarjeta registre una prueba en hardware; la mayoría se sirve desde host emparejado.
- La card advierte que en ThoxMesh-Head-C6 el parseo de comandos no cumple el umbral interno y no debe enviarse el path de acción sobre esos pesos.
- Riesgo de alucinación mitigado por diseño (grounding requerido en varios builds y política de declinar preguntas no públicas), pero no eliminado; usar siempre con verificación en el lado de servicio.
- Idioma declarado: inglés para la familia (ThoxGlobal-7B multilingüe); no se garantiza castellano ni otros idiomas.
- Uso fuera de alcance: decisiones médicas, legales, financieras o de seguridad sin revisión humana; control no supervisado de dispositivos físicos o actuadores sin paso de confirmación.
- La model card contiene una nota de visibilidad (2026-12-23) que aclara que textos previos que describían el repo como privado reflejan el estado anterior; el repo es público ahora, pero los términos de uso y licencia siguen aplicando.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-device-models
- Lock file de verificación de builds: `catalog/thox-device-models.lock.json` (v0.4.2) dentro del repositorio
- Recursos del proyecto citados en la card: ThoxOnDeviceAI, ThoxMLXRuntime, ThoxRoute (sin URL específica en la información disponible)
