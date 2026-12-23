# Stelath/tern-e2b-compact-coreml

## Resumen

Tern E2B Compact es una exportación cuantizada en Core ML del modelo Tern E2B, desarrollado por Stelath y orientado a la limpieza de transcripciones de dictado en inglés sobre Apple Silicon. El modelo convierte la salida de un reconocedor de voz en texto listo para pegar: elimina muletillas, aplica correcciones habladas y conserva las preguntas en las palabras del hablante. Está pensado para integrarse en Glide, una aplicación de dictado para macOS.

La versión Compact reutiliza los pesos entrenados de Tern E2B almacenados a menor precisión: cada grupo de 16 canales de salida comparte una tabla de 256 valores, con índices de 8 bits por peso lineal y tablas de embeddings de 4 bits leídas fila a fila. El resultado reduce la descarga de 6,14 GB a 3,90 GB y la memoria pico del Neural Engine de 4,57 GB a 2,34 GB.

Con 35 capas de decodificador y una ventana de 512 tokens que incluye el prompt de sistema, la transcripción y la respuesta, el modelo prioriza latencia y huella de memoria sobre capacidades generalistas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (35 capas de decodificador) exportado a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (prompt de sistema + transcripción + respuesta) |
| Tipos de cuantizacion | Cuantización por grupos de 16 canales de salida con tabla compartida de 256 valores; índices de 8 bits en pesos lineales y tablas de embeddings de 4 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage), con ficheros auxiliares tokens.bin, layers.bin y tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 35 capas, empaquetado en un bundle Core ML compuesto por 34 ficheros de ejecución. El pipeline se divide en `project.mlpackage` (prepara las entradas por capa), siete bloques `body0` a `body6` (los tres primeros escriben la caché de atención y los cuatro restantes la reutilizan) y dos cabezas `head0` y `head1` que puntúan el vocabulario en dos mitades, con selección del siguiente token en CPU. Cada llamada procesa 16 posiciones. En el Mac de pruebas, Core ML asignó las 292 operaciones lineales al Neural Engine.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que Compact emplea los mismos pesos entrenados que Tern E2B, almacenados a menor precisión, y que la actualización entrenada ya está fusionada en el bundle. El modelo base es `Stelath/tern-e2b-coreml` y la relación declarada es de cuantización.

## Capacidades

- Limpieza de transcripciones de dictado en inglés: elimina muletillas ("um", "oh"), aplica correcciones habladas ("el miércoles, digo el jueves") y normaliza referencias numéricas.
- Conservación del significado: mantiene preguntas y formulaciones del hablante en lugar de reescribirlas.
- Procesamiento de texto limpio: deja intacto el texto ya correcto (110 de 112 casos en la evaluación sintética).
- Manejo de nombres propios y números: normaliza referencias como "oh oh eight eight six one one" a "0088611" y capitaliza nombres de bandas y canciones.
- Generación de texto en inglés con contexto de 512 tokens.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Limpieza de dictado en macOS: integrado en Glide mediante el paquete GlideKit (producto Cleaner), el modelo recibe la transcripción del reconocedor de voz y devuelve un mensaje listo para pegar. Su ventana de 512 tokens cubre prompt de sistema, transcripción y respuesta, y Glide trocea los dictados más largos en fragmentos.
- Aplicaciones de productividad con entrada por voz: cualquier app macOS 26 o posterior puede enlazar Cleaner y mantener una instancia viva entre dictados para evitar recargar el modelo.
- Normalización de referencias numéricas en formularios: el modelo convierte secuencias habladas ("oh oh eight eight six one one") en cadenas numéricas ("0088611"), útil en captura de referencias de pedido o códigos.
- Corrección de cambios de opinión en notas de voz: detecta reformulaciones ("We land on Wednesday, I mean Thursday") y devuelve solo la versión final, reduciendo el trabajo de edición manual.
- Procesamiento local sin conexión: una vez descargado el bundle de 3,90 GB, la limpieza se ejecuta íntegramente en el dispositivo, lo que permite escenarios con requisitos de privacidad donde no se quiere enviar audio ni transcripciones a la nube.
- Evaluación y experimentación en Python: el repositorio original incluye un adaptador MLX para probar el modelo fuera del runner de Swift.

## Benchmarks y rendimiento

Evaluación sintética de preservación de significado:

| Evaluación sintética | Compact · Core ML | Adaptador original · MLX |
|---|---:|---:|
| Casos estándar resueltos correctamente | 379 / 425 | 382 / 425 |
| Texto limpio dejado intacto | 110 / 112 | 111 / 112 |
| Retos adicionales que coinciden con la redacción de referencia | 34 / 42 | 32 / 42 |
| Casos held-out correctos o preservados | 259 / 272 | 259 / 272 |
| Respuestas desbocadas | 0 / 555 | 0 / 555 |

Latencia en inferencia en caliente sobre un M1 Pro de 16 GB:

| Escenario | Mediana | Percentil 90 |
|---|---:|---:|
| Seis dictados cortos, 246 completions | 128 ms | 184 ms |
| Todos los 1.022 inputs de evaluación | 178 ms | 631 ms |

Las mediciones excluyen la carga y compilación del modelo. La memoria reportada cubre solo la asignación del Neural Engine. Compact corrigió el 78,4 % de reinicios sin indicación explícita, por debajo del objetivo del 80 %. Las dos columnas de la evaluación usan runtimes distintos, por lo que la diferencia refleja más que la precisión de los pesos. Algunos ejemplos informaron el desarrollo y la selección del modelo.

## Requisitos de hardware

- Memoria pico del Neural Engine: 2,34 GB (frente a 4,57 GB de la versión original).
- Descarga del bundle: 3,90 GB, más espacio adicional en disco para la compilación.
- Hardware objetivo: Apple Silicon con Neural Engine; el runner de Swift requiere macOS 26 o posterior.
- Equipo de referencia de las mediciones: M1 Pro de 16 GB.
- Despliegue: paquete GlideKit (producto Cleaner) en Swift; adaptador MLX para experimentos en Python; el bundle Core ML no está pensado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 128 ms de mediana en seis dictados cortos y 178 ms de mediana sobre los 1.022 inputs de evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tern E2B Compact (Core ML) | no disponible | 512 tokens | 379/425 estándar; 259/272 held-out | Apache 2.0 | Hugging Face, bundle Core ML |
| Tern E2B original (Core ML) | no disponible | 512 tokens | no disponible en la información proporcionada | Apache 2.0 | Hugging Face, 6,14 GB |
| Adaptador original Tern E2B (MLX) | no disponible | 512 tokens | 382/425 estándar; 259/272 held-out | Apache 2.0 | Repositorio original, adaptador MLX |

No se dispone de datos de otros modelos de limpieza de dictado comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Ventana de contexto de 512 tokens: los dictados largos deben trocearse, como hace Glide.
- Riesgo de error en nombres, números, negaciones y cambios de opinión; la propia model card recomienda revisarlos. El ejemplo "book a table for four for six at the Thai place" se devolvió sin resolver la ambigüedad entre cuatro y seis.
- Compact corrigió el 78,4 % de reinicios sin indicación explícita, por debajo del objetivo del 80 %.
- Una respuesta preservada puede seguir necesitando edición.
- Las mediciones de latencia se tomaron con actividad de fondo variable y las lecturas de consumo energético fueron demasiado ruidosas para estimar el ahorro de batería del sistema.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está empaquetado para Core ML y Apple Silicon; no hay soporte documentado para GPUs NVIDIA ni para servidores Linux.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stelath/tern-e2b-compact-coreml
- Modelo base: https://huggingface.co/Stelath/tern-e2b-coreml
- Repositorio Glide: https://github.com/GhentiLabs/glide/tree/54106720e30dd375e855661ff614aab209fe8d84
- Paquete GlideKit: https://github.com/GhentiLabs/glide/tree/54106720e30dd375e855661ff614aab209fe8d84/Packages/GlideKit
- Runner Swift (TernEngine): https://github.com/GhentiLabs/glide/blob/54106720e30dd375e855661ff614aab209fe8d84/Packages/GlideKit/Sources/Cleaner/TernEngine.swift
- Manifiesto de ficheros (TernModel): https://github.com/GhentiLabs/glide/blob/54106720e30dd375e855661ff614aab209fe8d84/Packages/GlideKit/Sources/Cleaner/TernModel.swift
- Script de exportación compacta: https://github.com/GhentiLabs/glide/blob/54106720e30dd375e855661ff614aab209fe8d84/training/coreml/compact.py
- Conjunto de evaluación estándar: https://github.com/GhentiLabs/glide/blob/df83f24e16c43b8ce67e396ba4631462f81180be/training/cleanup/testset.jsonl
- Conjunto de estrés: https://github.com/GhentiLabs/glide/blob/df83f24e16c43b8ce67e396ba4631462f81180be/training/cleanup/breakset.jsonl
