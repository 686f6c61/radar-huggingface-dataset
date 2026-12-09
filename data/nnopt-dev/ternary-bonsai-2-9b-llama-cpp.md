# nnopt-dev/Ternary-Bonsai-2-9B-llama.cpp

## Resumen

Ternary-Bonsai-2-9B-llama.cpp es un repositorio de portabilidad e inferencia en dispositivo creado por nnopt-dev para ejecutar el modelo Ternary-Bonsai-2-9B de Prism ML en un Samsung Galaxy S26+ con Android 16 y chip Snapdragon 8 Elite Gen 5 (SM8850). No contiene pesos del modelo: incluye 12 parches sobre el fork de llama.cpp de Prism ML, un runner propio y scripts de compilación, despliegue y ejecución cruzada mediante Android NDK. El modelo subyacente es un transformer de 9.000 millones de parámetros con cuantización ternaria PTQ1_0 (grupo de 128) y ventana de contexto no especificada en la información disponible.

El repositorio ofrece dos rutas de ejecución verificadas: una acelerada por GPU (Adreno 840 vía Vulkan) y otra en CPU (núcleos Oryon con NEON). La variante GPU alcanza 21,4 tokens/s en decodificación plana con un pico de memoria de 892 MB, mientras que la CPU se queda en 2,9 tokens/s con 2.311 MB de pico. Ambas rutas mantienen los pesos originales descargados desde el repositorio de Prism ML mediante un script con checksum fijado.

Su relevancia radica en demostrar inferencia viable de un modelo de 9B con cuantización ternaria en hardware móvil de consumo, con verificación de coincidencia de siguiente token al 100 % frente al código de referencia. Está orientado a desarrolladores que necesiten desplegar generación de texto en Android sin depender de la nube, con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Ternary-Bonsai-2-9B de Prism ML); runtime llama.cpp fork prism-b10777-e3de715 |
| Parámetros totales | 9.000 millones (según nombre del modelo) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | PTQ1_0 (ternaria, grupo 128); caché KV en f16; cuantización de activaciones Q8_0 para productos punto en CPU |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Ternary-Bonsai-2-9B-PTQ1_0.gguf, 2,0 GB) |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base; solo distribuye parches y scripts de inferencia sobre el fork de llama.cpp de Prism ML (commit e3de715). El modelo subyacente es un transformer de 9B con pesos cuantizados de forma ternaria (PTQ1_0) en grupos de 128, lo que reduce el tamaño del archivo GGUF a 2,0 GB. La caché KV se mantiene en f16 en ambas rutas.

La innovación técnica del repositorio reside en los 12 parches aplicados al fork para optimizar la ejecución en el hardware móvil: la ruta GPU delega la computación principal a la Adreno 840 mediante Vulkan, reservando la CPU para la búsqueda de embeddings y el argmax; la ruta CPU emplea los núcleos Oryon con NEON y cuantización Q8_0 de activaciones para los productos punto. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Generación de texto a partir de texto (modalidad text -> text), según la model card.
- Inferencia en dispositivo en Android, tanto en GPU (Vulkan) como en CPU (NEON).
- Decodificación plana de un token por paso; el repositorio no contabiliza el prompt-lookup drafting (NNOPT_DRAFT=4) como aceleración.
- Verificación de coincidencia de siguiente token al 100 % frente al código de referencia en entradas ocultas (ruta GPU).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.
- Soporte multilingüe: no disponible.

## Casos de uso

- Asistentes de texto sin conexión en Android: el modelo se ejecuta íntegramente en el dispositivo con 892 MB de pico en GPU, lo que permite generar respuestas sin enviar datos a la nube y sin depender de conectividad.
- Prototipado de aplicaciones móviles con IA generativa: los scripts de compilación, despliegue y ejecución permiten integrar el runner en un pipeline de desarrollo Android con NDK r27 y adb, reduciendo el tiempo de puesta en marcha.
- Procesamiento de texto en campo o entornos aislados: al no requerir red, encaja en escenarios de inspección, logística o asistencia técnica donde no hay cobertura o se exige privacidad.
- Evaluación de cuantización ternaria en hardware móvil: investigadores pueden reproducir las mediciones de decodificación (21,4 tok/s en GPU, 2,9 tok/s en CPU) y comparar rutas de ejecución sobre el mismo dispositivo.
- Generación de texto de baja latencia en primer token moderado: con 17,04 s de tiempo al primer token en GPU, es adecuado para respuestas no interactivas o por lotes, no para chat en tiempo real.
- Despliegue en dispositivos con memoria limitada: el pico de 892 MB en GPU permite ejecutar un modelo de 9B en un teléfono de gama alta sin swapping agresivo.
- Integración en flujos de CI para validación de portes: los parches combinados y REPRO.md permiten reproducir mediciones y verificar que una build mantiene la coincidencia de tokens.

## Benchmarks y rendimiento

| Métrica | GPU (Adreno 840, Vulkan) | CPU (Oryon, NEON) |
|---|---|---|
| Coincidencia de siguiente token | 100,0 % (umbral ≥ 98,0 %) | no verificada (solo benchmark) |
| Decodificación | 21,4 tok/s | 2,9 tok/s (p10 2,2 – p90 3,12, 5 ejecuciones) |
| Prefill | 8,57 tok/s | 5,3 tok/s |
| Tiempo al primer token | 17,04 s | 29,2 s |
| Throughput extremo a extremo | no disponible | 1,79 tok/s |
| Tiempo por petición | no disponible | 71,7 s |
| Tiempo de carga | 1,71 s | 905 ms |
| Memoria pico | 892 MB | 2.311 MB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Dispositivo de referencia: Samsung Galaxy S26+, Android 16, Snapdragon 8 Elite Gen 5 (SM8850).
- GPU: Adreno 840 con soporte Vulkan; la ruta GPU reserva la CPU para embeddings y argmax.
- CPU: núcleos Oryon con NEON; requiere aproximadamente 2,5 GB libres en el dispositivo para la ruta CPU.
- Memoria pico: 892 MB en GPU y 2.311 MB en CPU.
- Herramientas de compilación: Android NDK r27, CMake ≥ 3,19 (GPU) o ≥ 3,14 (CPU), Ninja, Python 3, curl, git, cabeceras OpenCL y adb.
- Despliegue: scripts build.sh, deploy.sh y run.sh del repositorio; runtime llama.cpp fork prism-b10777-e3de715 con backend Vulkan o CPU.
- No se documenta compatibilidad con vLLM, Ollama, TGI ni llama.cpp estándar en la información disponible.
- Latencia y throughput: ver tabla de benchmarks; la ruta GPU es aproximadamente 7,4 veces más rápida en decodificación que la CPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables en la misma categoría (modelos de ~9B con cuantización ternaria para dispositivo móvil).

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo: deben descargarse desde prism-ml/Ternary-Bonsai-2-9B-gguf mediante fetch.sh, con checksum fijado.
- Solo se ha verificado en un dispositivo concreto (Galaxy S26+ con Adreno 840); el comportamiento en otros Android con Vulkan no está documentado.
- La ruta CPU es notablemente lenta: 2,9 tok/s en decodificación y 71,7 s por petición, lo que limita su uso interactivo.
- El tiempo al primer token es alto en ambas rutas (17,04 s en GPU, 29,2 s en CPU), lo que desaconseja su uso en chat en tiempo real.
- La coincidencia de tokens solo se comprobó en la ruta GPU; la ruta CPU se midió como benchmark sin verificación de referencia.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma del modelo base en la información disponible.
- Licencia Apache 2.0 para los parches y scripts; la licencia de los pesos del modelo base debe consultarse en su repositorio de origen.
- El repositorio tiene 458 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2-9B-llama.cpp
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Carpeta GPU: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2-9B-llama.cpp/tree/main/sm8850-gpu-ptq1_0
- Carpeta CPU: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2-9B-llama.cpp/tree/main/sm8850-cpu-ptq1_0
- Sitio del autor: https://nnopt.dev
