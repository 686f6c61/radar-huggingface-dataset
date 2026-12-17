# offgrid-ai/qwen3.5-2b-mtp-gguf

## Resumen

Repositorio GGUF de `Qwen3.5-2B` publicado por offgrid-ai que conserva la cabeza MTP (multi-token prediction) del modelo original, una capa adicional que permite decodificación especulativa con llama.cpp (`--spec-type draft-mtp`) sin necesidad de un segundo modelo borrador. El archivo principal es la cuantización Q4_K_M de Unsloth, byte a byte, con la cabeza MTP original cuantizada a Q4_K_M añadida (+36 MiB). Se distribuye también una variante experimental con la cabeza MTP ajustada por offgrid-ai.

El objetivo es acelerar la inferencia en dispositivos de gama móvil y CPU: según el autor, pasa de 17,2 a 22,0 tok/s en CPU de 6 hilos (1,3×), con una tasa de aceptación de borradores del 65 %, mientras que en una RTX 3070 no hay ganancia apreciable (172 frente a 170 tok/s). El modelo base es Qwen3.5-2B, con licencia Apache 2.0, y el repo incluye también el proyector de visión (`mmproj-F16.gguf`) sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B) con cabeza MTP adicional para decodificación especulativa |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal y cabeza MTP); proyector de visión en F16 |
| Idiomas soportados | No disponible (la model card menciona prompts multilingües en sus pruebas, sin listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye `mmproj-F16.gguf` para visión |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B, un transformer de 2B parámetros. Sobre él, Qwen incluye una cabeza MTP: una capa extra que predice los siguientes tokens y que llama.cpp explota para decodificación especulativa. El modelo propone 3 tokens y el modelo completo los verifica en una sola pasada, de modo que se obtienen más tokens por pasada sin cargar un modelo borrador separado. La mayoría de GGUFs de Qwen3.5 descartan esta cabeza; este repo la reincorpora desde los pesos oficiales, cuantizada a Q4_K_M.

El archivo `Qwen3.5-2B-MTP-Q4_K_M.gguf` no implica entrenamiento: es la Q4_K_M de Unsloth más la cabeza original. La variante `Qwen3.5-2B-MTP-Offgrid-Q4_K_M.gguf` ajusta únicamente la cabeza MTP para predecir lo que este Q4_K_M concreto escribe en tareas de aplicación (chat, Q&A de documentos, resúmenes, extracción, workflows, agentes, varios idiomas), usando como objetivos las salidas del propio modelo y sin datos de usuario. Los pasos de borrador 2 y 3 se entrenaron tal como los ejecuta llama.cpp (la cabeza lee su propia salida). Los pesos del modelo principal son idénticos byte a byte a los de Unsloth, por lo que las respuestas no cambian: la cabeza solo propone y el modelo completo verifica. No se detallan datos de entrenamiento del modelo base (tokens, composición, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto con el modelo base Qwen3.5-2B (razonamiento, código, matemáticas y chat según las capacidades del base, no detalladas aquí).
- Decodificación especulativa integrada mediante la cabeza MTP (`--spec-type draft-mtp`, longitud de borrador 3), sin segundo modelo.
- Soporte de visión a través del proyector `mmproj-F16.gguf` incluido (el mismo que publica Unsloth).
- Uso en aplicaciones de agentes y workflows multi-paso (el autor evalúa tareas de agentes, workflows, chat y Q&A de documentos).
- Capacidades multilingües mencionadas en las pruebas del autor, sin listado de idiomas.
- Ejecución offline y on-device: pensado para móvil (iOS/Android vía llama.rn 0.13+) y CPU.

## Casos de uso

- Asistente privado en móvil: la app Offgrid AI ejecuta el modelo 100 % en el teléfono, sin nube ni cuenta; la cabeza MTP aporta ~1,3× de velocidad en CPU de clase móvil, lo que hace viable la generación interactiva en dispositivo.
- Chat offline en dispositivos sin conectividad: el GGUF Q4_K_M (repo de 3,3 GB) cabe en memoria de un móvil o portátil modesto y funciona sin red.
- Q&A sobre documentos en local: el autor evalúa tareas de document Q&A; el modelo puede resumir y extraer información de documentos sin enviar datos a terceros.
- Workflows y agentes en el borde: tareas multi-paso (extracción, resúmenes, clasificación) ejecutadas en CPU con latencia aceptable gracias a la decodificación especulativa.
- Integración en apps móviles con llama.rn: se pasa `speculative: { type: 'draft-mtp', n_max: 3 }` a `initLlama` para activar la aceleración sin cambiar el modelo.
- Servidor local con llama.cpp: `llama-server -m Qwen3.5-2B-MTP-Q4_K_M.gguf --spec-type draft-mtp --spec-draft-n-max 3` para prototipos y pruebas de inferencia en CPU.
- Evaluación de decodificación especulativa: útil como banco de pruebas para medir tasas de aceptación de borradores (65 % en CPU, 52 % en RTX 3070) y comparar cabezas MTP originales frente a ajustadas.

## Benchmarks y rendimiento

Datos publicados por el autor (llama.cpp, greedy y muestreo de Qwen, 32–48 prompts reales de app, 2 semillas, longitud de borrador 3):

| Hardware | Sin MTP | Con MTP | Aceptación de borradores |
|---|---|---|---|
| CPU, 6 hilos (proxy de móvil) | 17,2 tok/s | 22,0 tok/s (1,3×) | 65 % |
| RTX 3070 | 172 tok/s | 170 tok/s (1,0×) | 52 % |

Cabeza MTP ajustada por offgrid-ai (CPU, 6 hilos, mismos 32 prompts, greedy + 2 semillas muestreadas):

| | Cabeza original | Cabeza ajustada |
|---|---|---|
| tok/s | 21,8–21,9 | 22,9–23,3 (+5–6 %) |
| Aceptación de borradores | 64–65 % | 70 % |

En un conjunto de tareas held-out la ganancia es menor: aceptación 55,4 % → 56,2 % (documentos y workflows +3 puntos, chat igual); se espera +1–6 % según la tarea. La calidad se mantiene dentro del ruido en los conjuntos de desarrollo y held-out del autor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el repo ocupa 3,3 GB y el archivo principal es Q4_K_M, por lo que la inferencia cabe en unos pocos GB de memoria (el tamaño exacto de pesos no está verificado).
- GPU recomendadas: el autor prueba en RTX 3070 (sin ganancia con MTP); no se publican requisitos para A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, en tarjetas con memoria suficiente para un modelo Q4_K_M de 2B; no se especifica el mínimo exacto.
- Despliegue: llama.cpp (builds probados 13098 y b13385), llama-server, llama.rn 0.13+ para móvil; sin `--spec-type draft-mtp` se comporta como el archivo original.
- Latencia/throughput: 22,0 tok/s en CPU de 6 hilos con MTP (17,2 sin MTP); 170 tok/s en RTX 3070.
- Longitud de borrador óptima: 3 (4 igual o más lento en CPU y GPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| offgrid-ai/qwen3.5-2b-mtp-gguf | 2B (base Qwen3.5-2B) | No disponible | 22,0 tok/s CPU 6 hilos con MTP | Apache 2.0 | GGUF en HF |
| unsloth/Qwen3.5-2B-GGUF | 2B | No disponible | 17,2 tok/s CPU 6 hilos (sin MTP) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-2B (pesos originales) | 2B | No disponible | No disponible | Apache 2.0 | Peso oficial en HF |

La diferencia clave frente a la Q4_K_M de Unsloth es la conservación de la cabeza MTP (+36 MiB) y la aceleración en CPU; frente a los pesos originales, el formato GGUF permite ejecución en llama.cpp y móvil.

## Limitaciones y advertencias

- La ganancia de MTP es específica de CPU: en GPU rápida (RTX 3070) no hay mejora (1,0×).
- Las salidas pueden diferir en algunos tokens respecto a la ejecución sin MTP, porque la pasada por lotes redondea los números de forma ligeramente distinta; la verificación mantiene la respuesta del modelo completo.
- La cabeza ajustada solo mejora la velocidad, no la calidad; en tareas held-out la ganancia de aceptación es pequeña (55,4 % → 56,2 %).
- Requiere una versión reciente de llama.cpp (probado con builds 13098 y b13385); versiones antiguas no soportan `--spec-type draft-mtp`.
- El recuento de parámetros del repo no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No se detallan sesgos, idiomas soportados ni longitud de contexto en la información disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de la licencia (atribución y aviso de cambios).
- El modelo base Qwen3.5-2B es pequeño (2B), por lo que cabe esperar menor calidad en razonamiento complejo que modelos mayores; no hay benchmarks estándar publicados aquí para cuantificarlo.
- La variante con cabeza ajustada es experimental según el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/offgrid-ai/qwen3.5-2b-mtp-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF de referencia (Unsloth): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- App Offgrid AI (iPhone/iPad): https://apps.apple.com/app/id6819405146
- App Offgrid AI (Android): https://play.google.com/store/apps/details?id=es.offgridai.app
