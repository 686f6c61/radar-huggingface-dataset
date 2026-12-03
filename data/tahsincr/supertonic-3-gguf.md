# TahsinCr/supertonic-3-gguf

## Resumen

Supertonic 3 GGUF (AssistVoxFlow) es una conversión a formato GGUF del modelo de síntesis de voz Supertonic 3, desarrollado originalmente por Supertone. El modelo base implementa un sistema TTS (text-to-speech) basado en Flow-Matching combinado con un vocoder HiFT, y da soporte a 31 idiomas, entre ellos el castellano. Esta conversión la firma TahsinCr y está empaquetada y verificada para funcionar con AssistVoxFlow, un runtime de voz escrito en C99, C++, Python y Node.js.

El modelo cuenta con aproximadamente 99,4 millones de parámetros, lo que lo sitúa en la categoría de modelos TTS ligeros, aptos para inferencia en CPU o en GPU de gama baja. Se distribuye en tres precisiones dentro de GGUF v3: Q8_0 (183,9 MiB), F16 (190,7 MiB) y F32 (357,2 MiB), todas con checksums SHA-256 publicados. La licencia es OpenRAIL, heredada del modelo original de Supertone.

La relevancia de esta ficha radica en que ofrece pesos autónomos en formato GGUF que pueden ejecutarse sin depender del stack original de PyTorch, lo que facilita su integración en aplicaciones de escritorio, asistentes de voz locales y entornos con recursos limitados. La conversión incluye además una ruta de despliegue concreta (AssistVoxFlow) con ejemplos en Python, Node.js y CLI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow-Matching + vocoder HiFT (text-to-speech) |
| Parámetros totales | 99.440.676 (aprox. 99,4 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (matmuls 2D) + F16 (Conv1D) + F32 (normas/sesgos); F16 + F32; F32 |
| Idiomas soportados | 31 idiomas: tr, en, ar, bg, hr, cs, da, nl, et, fi, fr, de, el, hi, hu, id, it, ja, ko, lv, lt, pl, pt, ro, ru, sk, sl, es, sv, uk, vi |
| Licencia | openrail |
| Formato de pesos | GGUF v3 (variantes Q8_0, F16, F32) |

## Arquitectura y entrenamiento

El modelo base Supertonic 3 combina un esquema de Flow-Matching para la generación de características acústicas con un vocoder HiFT para la síntesis de la forma de onda final. Esta arquitectura es característica de los sistemas TTS modernos que buscan calidad de voz natural sin recurrir a modelos autoregresivos de gran tamaño. El modelo resultante es compacto (99,4 M de parámetros) y está diseñado para inferencia de baja latencia.

La información disponible no detalla el número de horas de audio de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o ajuste fino por preferencias, por lo que estos datos deben considerarse no disponibles. La conversión a GGUF realizada por TahsinCr preserva la estructura de la red asignando precisión diferenciada por tipo de tensor: multiplicaciones matriciales 2D en Q8_0, convoluciones 1D en F16 y normas y sesgos en F32, una estrategia habitual para mantener calidad numérica en las capas sensibles.

## Capacidades

- Síntesis de voz multilingüe en 31 idiomas, incluido el castellano (es).
- Generación de audio por streaming: el runtime AssistVoxFlow permite emitir fragmentos PCM a medida que se sintetiza el texto.
- Selección de voz mediante identificadores (por ejemplo, "F1" en los ejemplos de la model card).
- Control de idioma explícito en la llamada de síntesis.
- Ejecución local sin dependencia de servicios en la nube.
- Integración vía API en Python, Node.js y CLI.
- Compatibilidad con GPU mediante backend Vulkan.
- No se documentan capacidades de clonación de voz, control de emociones ni tool calling.

## Casos de uso

- Asistentes de voz locales: el modelo puede sintetizar respuestas en castellano dentro de un asistente de escritorio o domótico, ejecutándose en el propio dispositivo gracias a su tamaño reducido (menos de 200 MiB en Q8_0).
- Lectura de notificaciones y accesibilidad: integración en aplicaciones que convierten texto en voz para usuarios con discapacidad visual, con soporte multilingüe para cambiar de idioma según el contenido.
- Generación de audiolibros o pódcasts: síntesis por lotes de textos largos con selección de voz y streaming de PCM para reproducir mientras se genera.
- Sistemas de atención al cliente con respuesta hablada: combinación con un LLM que genere el texto y Supertonic 3 para la locución, usando el runtime AssistVoxFlow en el servidor o en el cliente.
- Integración en aplicaciones Node.js o Python: gracias a las APIs nativas del runtime, se puede añadir TTS a un backend existente sin desplegar infraestructura de GPU dedicada.
- Dispositivos embebidos y de gama baja: los pesos Q8_0 caben en memoria de sistemas con recursos limitados y pueden ejecutarse en CPU, lo que permite TTS en Raspberry Pi o mini-PC.
- Pruebas de calidad y pipelines de CI: los checksums SHA-256 publicados permiten verificar la integridad de los pesos en pipelines automatizados antes de desplegarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 0,5 GB en todas las variantes (Q8_0 ~184 MiB, F16 ~191 MiB, F32 ~357 MiB), más el overhead del runtime.
- GPU recomendadas: cualquier GPU compatible con Vulkan; la model card indica que F16 es la opción recomendada por defecto para GPU Vulkan.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con soporte Vulkan; también es viable en CPU.
- Opciones de despliegue: runtime AssistVoxFlow (Python, Node.js, CLI). No se documenta soporte directo en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Supertonic 3 GGUF (esta ficha) | ~99,4 M | 31 | GGUF (Q8_0/F16/F32) | openrail | Conversión comunitaria para AssistVoxFlow |
| Supertonic 3 (original) | ~99,4 M | 31 | Pesos originales (no especificado) | openrail | Modelo base de Supertone |
| Alternativas TTS ligeras | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La información sobre sesgos del modelo no está documentada en la model card.
- Riesgo de errores de pronunciación en textos con nombres propios, siglas o mezclas de idiomas dentro de una misma frase.
- El modelo está orientado a TTS; no realiza comprensión semántica ni razonamiento sobre el texto.
- La licencia OpenRAIL incluye cláusulas de uso restringido que deben revisarse antes de un despliegue comercial; se recomienda consultar los términos del modelo original de Supertone.
- El soporte de despliegue documentado se limita al runtime AssistVoxFlow; no se garantiza compatibilidad con otras herramientas GGUF.
- No se especifican límites de longitud de texto de entrada ni de contexto; los textos muy largos deberán trocearse manualmente.
- La fecha de creación del repositorio (2026) y el reducido número de likes (1) sugieren un proyecto reciente y con poca validación comunitaria; conviene verificar los checksums antes de usar los pesos.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/TahsinCr/supertonic-3-gguf
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Runtime y documentación AssistVoxFlow: https://github.com/TahsinCr/assistvoxflow
- Script de conversión: https://github.com/TahsinCr/assistvoxflow/blob/main/tools/models/convert-supertonic3-to-gguf.py
