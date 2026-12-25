# takenoko888/glimmer-1.5-30b-128k-4070-super

## Resumen

Este repositorio de Hugging Face no contiene un modelo nuevo, sino un informe de ajuste de ejecución (runtime tuning report) para servir Muse Glimmer 1.5 30B con una ventana de 131.072 tokens en una GPU de consumo RTX 4070 SUPER de 12 GB. El autor, takenoko888, emplea los pesos Q4_K y el borrador DFlash-2 originales de Meta y no distribuye ningún peso en el repositorio.

El problema que aborda es práctico: cómo pasar del perfil habitual de 8K a 128K sin agotar la VRAM. La conclusión principal es no cuantizar el modelo sino la caché KV: con Q8_0 para K y V, 22 capas en GPU y lotes de 256 (64 para el borrador DFlash-2), el servidor mantiene más de 1.366 MiB de VRAM libre incluso durante una consulta de 117.649 tokens, que el modelo resolvió correctamente.

La relevancia radica en que demuestra que un contexto de 128K con decodificación especulativa es viable en hardware de gama consumer, a costa de latencia en prompts muy largos (386,5 s para completar una respuesta sobre 117.649 tokens). Los datos son de un único equipo y el repositorio no incluye licencia propia ni pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los pesos de destino son GGUF Q4_K de Muse Glimmer 1.5 30B; se usa decodificación especulativa con borrador DFlash-2) |
| Parametros totales | 30B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (presupuesto compartido entre prompt, historial, plantilla, razonamiento y respuesta; máximo probado: 117.649 tokens) |
| Tipos de cuantizacion | Pesos Q4_K; caché KV en Q8_0 (perfil 128K) o F16 (perfil 8K) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (rigen la licencia y los términos de uso de los pesos originales de Meta) |
| Formato de pesos | GGUF (no distribuidos en este repositorio) |

## Arquitectura y entrenamiento

El repositorio no entrena ni ajusta ningún modelo. Se limita a documentar una configuración de inferencia con llama.cpp b13418 (Windows x64, CUDA 12.4) sobre la release GGUF oficial de Meta, fijada a la revisión 916bf4e6737f6e99751310a7d4c569f21da516aa, con el modelo objetivo Q4_K y el borrador DFlash-2. La arquitectura interna de Muse Glimmer 1.5 30B no se describe en la model card.

Los cambios documentados son cuatro: elevar el lote físico de 64 a 256 (y a 768 en el perfil 8K) para acelerar el procesamiento del prompt; no escalar directamente el perfil 8K a 128K; cuantizar la caché KV a Q8_0 y bajar a 22 capas en GPU con `--spec-draft-n-ubatch 64` para la decodificación DFlash-2; y actualizar el frontend de chat para contar la plantilla y el historial, reservar espacio para razonamiento y respuesta, y avisar de desbordamiento de contexto en lugar de truncar. El razonamiento se fija en nivel `medium` mediante `chat_template_kwargs.reasoning_effort`.

## Capacidades

- Generación de texto en contexto largo: recuperación de dos valores separados dentro de una entrada de 117.649 tokens y cálculo correcto de su diferencia.
- Decodificación especulativa con borrador DFlash-2 (hasta 15 tokens de borrador por configuración `--spec-draft-n-max 15`).
- Tareas estructuradas breves, como un JSON corto en japonés de 228 tokens de entrada con 315 tokens generados.
- Modo de razonamiento configurable por nivel (`reasoning_effort`: medium en todas las pruebas).
- Servidor HTTP de llama.cpp con clave de API local (`--api-key-file`), modo `--offline` y plantilla Jinja.
- Soporte de plantilla de chat con historial multi-turno sujeto al presupuesto de 131.072 tokens.
- Capacidades multilingües: hay una prueba en japonés, pero no hay lista oficial de idiomas.

## Casos de uso

- Análisis de documentos muy largos en local: con el perfil 128K y KV en Q8_0, un documento de hasta ~117K tokens cabe junto con el historial y el razonamiento; el caso de recuperación de dos datos distantes y su diferencia demuestra este uso.
- Asistente de programación sobre repositorios medianos: 131.072 tokens permiten cargar varios ficheros de contexto, siempre contando la plantilla de chat y reservando espacio para la respuesta.
- Procesamiento de JSON estructurado en lotes pequeños: la prueba de 228 tokens con salida de 315 tokens y tiempo de 15,7 s en el perfil 8K lo valida como tarea de baja latencia.
- Servidor de inferencia personal en una sola RTX 4070 SUPER: el script de PowerShell con clave de API local y una única petición simultánea (`-np 1`) sirve para uso individual con blindaje de red.
- Evaluación comparativa de perfiles: los perfiles 8K (F16, lote 768) y 128K (Q8_0, 22 capas) permiten medir el compromiso entre latencia y capacidad antes de fijar una configuración.
- Resumen y preguntas sobre transcripciones o informes extensos: el perfil 128K prioriza capacidad sobre velocidad y tolera entradas de más de 100.000 tokens con tiempo de 386,5 s por respuesta.
- Flujos locales con datos sensibles: todo corre en local con `--offline`, lo que evita el envío de material a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas medidas son de latencia y corrección funcional en el equipo de prueba (Windows 11, RTX 4070 SUPER de 12 GB, Ryzen 9 7900X3D, 32 GB de RAM, una petición a la vez, sin reutilización de caché, temperatura 0, semilla 42):

| Perfil | Entrada | Tiempo hasta respuesta completa | Resultado |
|---|---:|---:|---|
| 8K F16, lote físico 256 a 768 | 5.758 tokens | 30,1 s a 22,3 s | Correcto en ambos casos |
| 8K F16, lote físico 768 | 228 tokens (JSON corto en japonés) | 15,7 s, 315 tokens generados | Correcto |
| 128K KV Q8_0, 22 capas GPU | Misma tarea de 228 tokens | 20,6 s, 387 tokens generados | Correcto |
| 128K KV Q8_0, 22 capas GPU | 117.649 tokens (recuperación) | 386,5 s, 423 tokens generados | Correcto con parada normal |

En el caso largo, 351,9 s correspondieron al procesamiento del prompt. El procesamiento de prompt en una entrada de 2.282 tokens bajó de 20,7 s a 7,0 s (de 29,8 s a 16,7 s hasta respuesta completa) al subir el lote físico de 64 a 256. La VRAM libre no bajó de 1.366 MiB durante el perfil 128K y quedó en unos 612 MiB con KV F16 y 24 capas, motivo por el que se descartó.

## Requisitos de hardware

- VRAM: el perfil 128K con KV Q8_0 y 22 capas necesita al menos 10.400 MiB libres según el lanzador del autor; con 10.200 MiB libres baja a 21 capas y no arranca por debajo de ese umbral.
- GPU recomendada por el autor: RTX 4070 SUPER de 12 GB; el perfil 8K con KV F16 y 24 capas se probó también y deja unos 612 MiB libres.
- Cabe en GPU de consumo: sí, en una RTX 4070 SUPER de 12 GB con los ajustes descritos.
- Despliegue: llama.cpp b13418 para Windows x64 con CUDA 12.4 mediante el servidor HTTP; el ejemplo usa `-c 131072 -ngl 22 -np 1 -t 12 -tb 12 -b 256 -ub 256 --spec-draft-n-ubatch 64 --spec-type draft-dflash2 --spec-draft-n-max 15 --spec-draft-ngl all --flash-attn on --cache-type-k q8_0 --cache-type-v q8_0 --cache-ram 0 --no-context-shift --fit off --no-warmup --jinja`.
- Latencia medida: respuesta completa en 15,7 s a 22,3 s para entradas cortas y medianas en el perfil 8K, 20,6 s en el perfil 128K para la tarea de 228 tokens, y 386,5 s para la entrada de 117.649 tokens.
- Throughput: no disponible; los datos no permiten estimar tokens por segundo de generación de forma fiable.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos en la información disponible. La única variante interna documentada es el perfil 8K con KV F16 y lote físico 768 frente al perfil 128K con KV Q8_0 y 22 capas.

| Configuración | Contexto | Caché KV | Tarea de 228 tokens | Entrada de 117.649 tokens |
|---|---|---|---|---|
| Perfil 8K, lote físico 768 | 8K | F16 | 15,7 s | no soportado |
| Perfil 128K, 22 capas | 131.072 | Q8_0 | 20,6 s | 386,5 s, correcto |

## Limitaciones y advertencias

- No es un modelo ni un ajuste fino: es un informe de ajuste de runtime y no aporta pesos; el repositorio indica explícitamente que no distribuye ninguno.
- Los resultados provienen de una sola máquina, una sola petición simultánea, sin reutilización de caché, con temperatura 0 y semilla 42; no establecen límites generales ni paridad de calidad.
- No se ha demostrado el límite real de 131.072 tokens de entrada: el máximo probado fue 117.649; tampoco hay datos de throughput en respuestas largas.
- Los umbrales de VRAM del lanzador (10.400 y 10.200 MiB) son específicos del equipo de prueba; el resultado largo solo se midió con 22 capas.
- El perfil 128K es más lento que el de 8K en tareas cortas (20,6 s frente a 15,7 s).
- Los recuentos de tokens generados los informa el servidor y pueden incluir el razonamiento.
- La ventana de 131.072 tokens es un presupuesto compartido entre prompt, historial, plantilla, razonamiento y respuesta; no hacerlo bien puede truncar material fuente.
- Licencia y términos de uso dependen de los pesos originales de Meta; este repositorio no publica licencia propia.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas: solo hay evidencia de una tarea en japonés y texto en inglés en la documentación; no hay lista oficial.

## Enlaces

- Repositorio: https://huggingface.co/takenoko888/glimmer-1.5-30b-128k-4070-super
- Pesos GGUF oficiales de Meta (revisión fijada): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Documentación de DFlash-2 de Meta: https://dev.meta.ai/docs/muse-glimmer/spec-decode
- llama.cpp b13418 (Windows CUDA 12.4): https://github.com/ggml-org/llama.cpp/releases/tag/b13418
- Documentación del servidor de llama.cpp b13418: https://github.com/ggml-org/llama.cpp/blob/b13418/tools/server/README.md
