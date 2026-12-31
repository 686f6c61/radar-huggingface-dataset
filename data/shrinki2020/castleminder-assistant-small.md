# shrinki2020/castleminder-assistant-small

## Resumen

CastleMinder assistant small es el modelo base para la versión ligera de la aplicación CastleMinder, un fine-tuning de `google/gemma-4-E2B-it` distribuido por el usuario `shrinki2020`. El problema que resuelve es acotado y práctico: transformar una solicitud en lenguaje natural (en inglés o ruso) en un formulario estructurado corto que la app lee, pensado para teléfonos que no pueden ejecutar el modelo grande.

Técnicamente es un ajuste LoRA fusionado ya en los pesos (no requiere adaptadores separados) y convertido al formato LiteRT-LM `.litertlm` con compresión de 4 bits, con un tamaño de repositorio de 2,6 GB. El modelo se manda en inglés y ruso, ambos idiomas presentes en el dataset de instrucciones (1.355 ejemplos inventados, sin datos personales reales).

Es relevante ahora porque muestra el patrón de despliegue de modelos pequeños en móvil: partir de un modelo instructivo base con licencia Apache 2.0, afinar con un volumen mínimo de datos sintéticos para una tarea estrecha y exportar a un runtime de inferencia en dispositivo (LiteRT-LM 0.19.0 o superior). No está documentado ni validado como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base `google/gemma-4-E2B-it` es el punto de partida; la model card no detalla la arquitectura) |
| Parametros totales | No disponible (el nombre de la base sugiere ~2B efectivos, no confirmado en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compresión de 4 bits en formato `.litertlm` |
| Idiomas soportados | Inglés y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM `.litertlm` (requiere LiteRT-LM 0.19.0 o superior) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; el punto de partida es `google/gemma-4-E2B-it`, y sobre él se aplicó un fine-tuning con LoRA que se fusionó posteriormente en los pesos, de modo que no hay adaptadores externos que cargar por separado.

El entrenamiento consistió en 1.355 mensajes de ejemplo inventados en inglés y ruso, sin datos de personas reales, orientados específicamente a transformar peticiones en mensajes estructurados cortos para la app CastleMinder. No se documentan número de tokens totales, composición del dataset, técnicas de alineamiento (RLHF/DPO) ni innovaciones técnicas adicionales.

## Capacidades

- Formateo estructurado de peticiones: convierte una solicitud en lenguaje natural en una salida corta estructurada que la app CastleMinder interpreta.
- Multilingüe limitado a dos idiomas: inglés y ruso.
- Ejecución en dispositivo móvil mediante LiteRT-LM (requiere versión 0.19.0 o superior).
- Texto únicamente: el archivo no incluye módulo de imagen ni de audio.
- No está probado como modelo de chat generalista; su uso previsto es la tarea específica de la app.

## Casos de uso

- Asistente de la app CastleMinder en móviles de gama media o baja: el modelo convierte la petición del usuario en el formulario estructurado que la aplicación espera, gracias a que el formato `.litertlm` de 4 bits cabe en un repositorio de 2,6 GB.
- Procesamiento de intenciones en aplicaciones móviles sin conexión: sirve como capa de parseo de lenguaje natural a instrucciones (comando → estructura) en inglés y ruso.
- Prototipado de pipelines de función llamable en móvil: utilizar la salida estructurada del modelo como entrada a una función concreta del cliente.
- Evaluación de despliegues en dispositivo con LiteRT-LM: banco de pruebas para medir si un modelo de ~2B cuantizado a 4 bits es suficiente para una tarea estrecha.
- Generación de comandos o consultas cortas con esquema fijo: por su entrenamiento en salidas cortas estructuradas, encaja en tareas de extracción que se validan contra un esquema.
- Limpieza y normalización de texto en dos idiomas: como capa intermedia antes de pasarlo a otro componente de la app.
- Demostración docente sobre fine-tuning mínimo con LoRA fusionado: muestra cuánto tiempo y datos mínimos (1.355 ejemplos) bastan para especializar un modelo instructivo en una transformación muy acotada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesado se distribuye en 4 bits y el repo suma 2,6 GB; se desaconseja un cálculo exacto de VRAM porque no se informa de la arquitectura ni del número exacto de parámetros.
- GPU recomendadas: no disponible; el modelo está destinado a teléfonos móviles, no a GPU de servidor.
- Cabe en GPU de consumo: no es su objetivo; para inferencia en PC habría que reconvertir el formato `.litertlm` y volver a un formato estándar como safetensors/GGUF, cosa no documentada por el autor.
- Opciones de despliegue: LiteRT-LM 0.19.0 o superior en el dispositivo; no se documentan rutas para vLLM, llama.cpp, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CastleMinder assistant small | No disponible (~2B según nombre base) | No disponible | Apache 2.0 | Hugging Face, formato `.litertlm` | Fine-tune de `google/gemma-4-E2B-it`, en inglés y ruso |
| `google/gemma-4-E2B-it` | ~2B (según nombre) | No disponible | Apache 2.0 | Hugging Face | Modelo base instructivo, generalista |
| `google/gemma-4-E2B` | ~2B (según nombre) | No disponible | Apache 2.0 | Hugging Face | Variante base sin ajuste instructivo |
| Gemma 4 de mayor tamaño | No disponible | No disponible | Apache 2.0 | Hugging Face | Variante mencionada por el autor como referencia para dispositivos más potentes |

## Limitaciones y advertencias

- Sesgos conocidos: no están documentados; el entrenamiento con 1.355 ejemplos sintéticos en inglés y ruso puede heredar los sesgos del modelo base y los del generador de los ejemplos.
- Riesgo de alucinación: hay que tratar cada salida como una propuesta estructurada y validarla contra el esquema antes de ejecutar acciones en la app; no se reportan pruebas de robustez.
- Idioma: solo inglés y ruso; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Modalidad: solo texto; no incluye imagen ni audio.
- Licencia: Apache 2.0, uso comercial permitido, pero conviene revisar los términos del modelo base (`google/gemma-4-E2B-it`) antes de redistribuir.
- Formato: `.litertlm` obliga a LiteRT-LM 0.19.0 o superior; no es convertible a GGUF o safetensors sin intervención manual del autor.
- Uso generalista: la model card advierte explícitamente de que el modelo no está probado como chat generalista; no es adecuado para ese fin.
- Tamaño de la muestra: 1.355 ejemplos es un volumen muy pequeño; la tasa de acierto fuera de la distribución entrenada es incierta.
- Repo sin métricas: 0 descargas y 0 likes en Hugging Face; no hay comunidad que haya reportado comportamiento real.

## Enlaces

- Hugging Face: https://huggingface.co/shrinki2020/castleminder-assistant-small
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- LiteRT-LM (runtime de inferencia en dispositivo): no se ha encontrado un enlace en la información disponible.
