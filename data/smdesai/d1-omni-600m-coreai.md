# smdesai/d1-omni-600M-CoreAI

## Resumen

d1-omni-600M-CoreAI es una conversión a Apple Core AI del modelo LiquidAI/d1-omni-600M, un modelo de decisión de 587 millones de parámetros. No es un modelo generativo al uso: recibe un estado (texto, JSON, una imagen o un clip de audio) junto con preguntas con nombre y devuelve respuestas tipadas (una probabilidad sí/no, una elección entre opciones nombradas o un nivel) leídas de su propia distribución en una sola pasada, sin generar tokens. El autor de la conversión es smdesai, y el modelo base lo desarrolla LiquidAI.

La relevancia de esta ficha está en el empaquetado: los pesos originales se han re-autorado para ejecutarse en el Neural Engine de Apple y en la GPU, con bundles compilados para iPhone 17 Pro (h18p) e iPhone 18 Pro (h19p), además de modelos portables para Mac. Incluye una torre de visión SigLIP2 y un codificador de audio FastConformer, lo que lo convierte en un pipeline multimodal de decisión totalmente on-device.

El repositorio ocupa 4,4 GB e incluye el trunk de decisión (604 MB en Neural Engine, fp16), visión (180 MB), audio (218 MB), la tabla de embeddings (128 MB) y los bundles compilados. La licencia es la LFM Open License v1.0, etiquetada como "other" en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de decisión multimodal basado en el trunk de LiquidAI/d1-omni-600M (arquitectura líquida LFM2.5) con cabeza de clasificación; towers SigLIP2 (visión) y FastConformer (audio) |
| Parámetros totales | 587 M (modelo base); trunk de decisión ~604 MB fp16 |
| Parámetros activos | no disponible |
| Longitud de contexto | Buckets de secuencia de 128, 256, 512, 1024 y 2048 tokens en el trunk; prefijos multimodales de 512, 1024 y 2048; ventana de audio de 30 s; una imagen por llamada |
| Tipos de cuantización | fp16 en los grafos del Neural Engine; fp16 con matemáticas fp32 en los grafos de GPU; tabla de embeddings en fp16 |
| Idiomas soportados | en, de, es, fr, it, nl, pl, pt, ar, hi, ja, ru, tr, vi, zh |
| Licencia | LFM Open License v1.0 (etiquetada como "other") |
| Formato de pesos | `.aimodel` (Core AI), `.aimodelc` (compilados), `embed_tokens.f16`, `tokenizer.json`, `config.json`, `manifest.json` |

## Arquitectura y entrenamiento

El modelo base es un modelo de decisión: en lugar de decodificar texto token a token, procesa un estado y un conjunto de preguntas nombradas y produce logits tipados (probabilidad binaria, selección entre opciones o nivel) en una única pasada. El trunk se ejecuta con 19 entrypoints de forma fija sobre una sola copia de los pesos en el Neural Engine, con padding exacto (posiciones rellenadas a cero y enmascaradas), de modo que un bucket consume cómputo pero no afecta a la precisión. La atención usa caché k/v de dimensiones (6, 1, 8, P, 64) y estado convolucional (10, 1, 1024), coherente con una arquitectura híbrida de tipo líquido.

La parte multimodal se compone de una torre de visión SigLIP2 con proyector (entrada de 1024 parches de 7 píxeles, según el fragmento disponible) y un codificador de audio FastConformer con adaptador sobre ventanas de 30 segundos. La conversión a Core AI mantiene el tokenizador y la configuración de decisión originales (temperaturas y longitudes) y ofrece rutas separadas para Neural Engine y GPU; los grafos de GPU usan formas dinámicas y matemáticas fp32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Decisión tipada en una pasada: probabilidad sí/no, elección entre opciones nombradas o nivel, sin generación de tokens.
- Entrada multimodal: texto, JSON, imagen (una por llamada) y audio (ventana de 30 s).
- Preguntas con nombre y múltiples preguntas por llamada (hasta 16 en los entrypoints de texto del trunk).
- Clasificación y calibración de decisiones sobre estados estructurados.
- Procesamiento on-device en Neural Engine y GPU de Apple.
- Soporte multilingüe en 15 idiomas.
- No soporta tool calling ni function calling: no es un modelo generativo ni de agentes.
- No dispone de modo thinking ni de razonamiento multi-paso generativo.

## Casos de uso

- Decisiones de cámara en el iPhone: la app D1Omni usa el modelo para responder preguntas sobre una foto en 0,76 s; adecuado porque la torre de visión SigLIP2 procesa un recorte por llamada con latencia subsegundo.
- Triaje de tickets de soporte: responder tres preguntas nombradas sobre un ticket de texto en 97 ms, aprovechando que el trunk devuelve logits tipados sin decodificación.
- Análisis de notas de voz: clasificar una nota de 10 s en 155 ms con el codificador FastConformer y el adaptador de audio.
- Moderación y filtrado on-device: clasificar contenido de texto o JSON con preguntas binarias calibradas, sin enviar datos a la nube.
- Asistentes de accesibilidad en iOS: responder preguntas sí/no sobre el entorno capturado por la cámara, ejecutándose en el Neural Engine con el entitlement de memoria ampliada.
- Enrutamiento de decisiones en pipelines locales: usar las salidas tipadas como señales de control en aplicaciones Mac o iOS, con los grafos de GPU de formas dinámicas para entradas variables.
- Evaluación de calidad y calibración: emplear las probabilidades devueltas para umbrales ajustables en sistemas de decisión automatizada.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son de fidelidad y latencia en iPhone 17 Pro con Neural Engine:

| Métrica | Resultado |
|---|---|
| Fidelidad vs. modelo original (1.011 preguntas golden) | 100 % misma respuesta; diferencia máxima de probabilidad 0,042 |
| Ticket de soporte con 3 preguntas | 97 ms |
| Foto con 3 preguntas | 0,76 s |
| Nota de voz de 10 s | 155 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: en iPhone 17 Pro el entitlement `com.apple.developer.kernel.increased-memory-limit` eleva el margen del Neural Engine de 1,9 a 4,75 GB y el de la GPU de 3,3 a 6,2 GB.
- Bundles compilados para iPhone 17 Pro / Pro Max (A19 Pro, h18p: Neural Engine + GPU) e iPhone 18 Pro / Pro Max (A20 Pro, h19p: solo GPU).
- En Mac, los archivos `gpu/*.aimodel` se ejecutan directamente y Core AI los especializa en la primera carga; es la ruta más rápida para entradas largas.
- Compilación para otros dispositivos con `compile.sh <arch> <ios|macos>` (~2,5 min), que usa `xcrun coreai-build compile` y verifica el número de regiones del Neural Engine (19 en el trunk, 1 en visión y audio).
- Despliegue: Core AI de Apple exclusivamente; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 97 ms para texto, 0,76 s para imagen y 155 ms para audio de 10 s en iPhone 17 Pro; no se dispone de datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-omni-600M-CoreAI | 587 M | buckets hasta 2048 | Decisión multimodal on-device (Core AI) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/d1-omni-600M | 587 M | no disponible | Decisión multimodal original | LFM Open License v1.0 | Hugging Face |
| Modelos generativos pequeños tipo LFM2 | no disponible | no disponible | Generación de texto | no disponible | no disponible |

No se dispone de información sobre benchmarks comparativos con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- Solo se ejecuta en el ecosistema Core AI de Apple; no hay rutas de despliegue en servidores convencionales.
- En iPhone 18 Pro (h19p) solo funcionan los bundles de GPU: con Xcode 27.2 la compilación para Neural Engine falla con exit 139 en todas las arquitecturas iOS.
- Los bundles `ane/h18p` se compilaron con una cadena de herramientas anterior; la reproducibilidad depende de la versión de Xcode.
- Los grafos del Neural Engine usan formas fijas y padding a buckets, lo que añade cómputo en entradas cortas.
- Una sola imagen por llamada en la torre de visión y ventana de audio limitada a 30 s.
- Riesgo de sesgo y alucinación del modelo base no documentado en la información disponible; las probabilidades deben calibrarse por caso de uso.
- La licencia LFM Open License v1.0 impone condiciones para uso comercial que deben revisarse antes de producción.
- El modelo tiene 51 descargas y 0 likes, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/smdesai/d1-omni-600M-CoreAI
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
