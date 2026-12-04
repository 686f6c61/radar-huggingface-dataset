# RajeshThokala/telugu-kids-story-gemma3-4b

## Resumen

Telugu kids story Gemma3 4B es un ajuste fino con LoRA del modelo google/gemma-3-4b-it de Google, especializado en la generación de cuentos infantiles en télugu. Lo desarrolla kids stories.AI (publicado en Hugging Face por RajeshThokala) y resuelve un problema concreto: que un modelo pequeño genere historias coherentes, íntegramente en télugu, con la longitud solicitada (2, 5 o 10 minutos de lectura) y adaptadas a la franja de edad del niño (de 3 a 10 años). Es relevante porque la mayoría de los modelos multilingües pequeños fallan al mantener el idioma y el formato en tareas tan específicas: el Gemma 3 4B sin ajustar solo produce el 0 % de historias correctas en el conjunto de prueba del autor.

El modelo parte de la arquitectura Gemma 3 (transformer decoder-only) con 4.551.515.648 parámetros totales, ajustado sobre la build MLX de 4 bits del modelo base. Se distribuye en dos formatos: un adaptador MLX para Apple Silicon y un GGUF con el adaptador fusionado para llama.cpp. La licencia es la Gemma Terms of Use y el único idioma declarado es el télugu (`te`).

Se trata de una versión temprana (noviembre de 2026) todavía en entrenamiento con más historias, orientada a una aplicación de cuentacuentos, no a un asistente general. El modelo responde con un formato fijo de cuatro secciones etiquetadas (título, cuerpo, moraleja y nota para el progenitor), aunque con un prompt plano puede omitir las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajuste fino con LoRA |
| Parametros totales | 4.551.515.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los ejemplos de despliegue usan `-c 8192`) |
| Tipos de cuantizacion | 4 bits en MLX (base `mlx-community/gemma-3-4b-it-4bit`); GGUF Q4_K_M |
| Idiomas soportados | Télugu (`te`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | Adaptador MLX y GGUF (adaptador fusionado) |
| Modelo base | google/gemma-3-4b-it |
| Entrada y salida | Texto a texto (la entrada de imagen de Gemma 3 no se utiliza) |
| Tamano del repo | 11,7 GB |
| Fecha de publicacion | Noviembre de 2026 (actualizado en diciembre de 2026) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA sobre `mlx-community/gemma-3-4b-it-4bit`, la build de 4 bits del Gemma 3 4B instruct de Google. Gemma 3 es un transformer decoder-only; el ajuste no modifica la arquitectura, solo los pesos del adaptador. El modelo base incorpora entrada de imagen, pero este ajuste la descarta: el pipeline es exclusivamente texto a texto.

Los datos de entrenamiento son 297 cuentos en télugu, cada uno emparejado con la petición que responde, con partición de 253 para entrenamiento, 22 para validación y 22 para prueba. Por longitud: 161 cuentos de 2 minutos, 70 de 5 minutos y 15 de 10 minutos. Por franja de edad: 32 para 3-5 años, 105 para 6-7 y 109 para 8-10. Por tradición, predominan los cuentos populares télugu (99), seguidos de Tenali Ramakrishna; también se cubren Ramayana, Panchatantra, Jataka, Mahabharata, Akbar y Birbal, Hitopadesha, Bhagavatam, Vikramarka y Bhetala e historias populares indias. No se distribuye texto de los cuentos con el modelo. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovación destacable no es arquitectónica sino de formato: el modelo aprende a producir cuatro secciones etiquetadas (`TITLE:`, `BODY:`, `MORAL:`, `PARENT_NOTE:`) y a respetar rangos de longitud en palabras télugu (131-280 para 2 minutos, 341-728 para 5 minutos, 682-1456 para 10 minutos). El autor advierte que el prompt de entrenamiento propio de la aplicación no está incluido en el repositorio; con un prompt plano el modelo sigue escribiendo en télugu pero puede omitir las etiquetas.

## Capacidades

- Generación de cuentos infantiles en télugu con título, cuerpo, moraleja y nota para el progenitor o docente.
- Control de longitud por tiempo de lectura: 2, 5 o 10 minutos, con rangos de palabras aceptados.
- Adaptación a la edad del niño en tres bandas: 3-5, 6-7 y 8-10 años.
- Personalización por tema y lección (valentía, honestidad, amabilidad, compartir, etc.).
- Selección de tradición narrativa y personajes: cuentos populares télugu, Tenali Ramakrishna, Ramayana, Panchatantra, Jataka, Mahabharata, Akbar y Birbal, Hitopadesha, Bhagavatam, Vikramarka y Bhetala.
- Uso del nombre del niño dentro de la historia.
- Capacidades multilingües: no disponibles; el modelo está entrenado y evaluado únicamente en télugu.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; es un generador de una sola tarea.
- Modo thinking, visión o audio: no disponible (la entrada de imagen del modelo base no se usa).

## Casos de uso

- Aplicación de cuentos para dormir: el modelo recibe una petición con la edad, el tema y la longitud, y devuelve una historia completa en télugu con moraleja, lista para ser leída en voz alta por un progenitor o sintetizada con TTS.
- Aula infantil en escuelas télugu: un docente solicita un cuento de 5 minutos sobre un valor concreto para la franja 6-7 años; el formato con nota para el docente facilita la preparación de la actividad.
- Reescritura de tradiciones indias para niños: el modelo permite pedir versiones simplificadas de Ramayana, Panchatantra o Tenali Ramakrishna en télugu hablado sencillo, con personajes nombrados.
- Personalización con el nombre del niño: la historia puede dirigirse al niño por su nombre, lo que encaja en aplicaciones de suscripción con perfiles familiares.
- Investigación sobre modelos pequeños para lenguas indias: sirve como caso de estudio de ajuste LoRA con 253 ejemplos para una tarea de formato y idioma estrictos, con métricas de éxito claras.
- Generación de contenido editorial para apps de cuentacuentos: un editor puede generar borradores de 2, 5 o 10 minutos por tema y tradición, y revisar la sección de moraleja y nota antes de publicar.
- Despliegue local en Apple Silicon: el adaptador MLX permite ejecutar el modelo en un Mac sin GPU dedicada, útil para prototipos y demos sin coste de API.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 72 historias de prueba (22 de test más ampliaciones), comparando con el Gemma 3 4B sin ajustar y con la release del 12 de noviembre de 2026:

| Metrica | Este modelo | Release 12 nov 2026 | Gemma 3 4B sin ajustar |
|---|---|---|---|
| Historias totalmente correctas | 47 de 72 (65 %) | 43 de 72 | 0 de 72 |
| Télugu en todas las secciones | 72 de 72 | no disponible | 26 de 72 |
| Longitud solicitada respetada | 47 de 72 | no disponible | 2 de 72 |
| Historias de 2 minutos en télugu | 24 de 24 | no disponible | 4 de 24 |
| Historias de 2 minutos con longitud correcta | 23 de 24 | no disponible | 2 de 24 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son evaluaciones propias del autor sobre el conjunto de prueba de su tarea, no comparables con benchmarks generales.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 4.551 millones de parámetros; en 4 bits (MLX o GGUF Q4_K_M) ocupa aproximadamente 2,5-3 GB de pesos, más overhead de contexto y KV cache. Con 8 GB de memoria unificada o VRAM debería caber; 16 GB ofrece margen para contextos largos.
- GPU recomendadas: cualquier GPU con 8 GB o más para la versión Q4_K_M; en Apple Silicon, Macs con chip M1 o superior y al menos 8 GB de memoria unificada mediante MLX.
- Cabe en GPU de consumo: sí, en RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090 y equivalentes con la cuantización Q4_K_M.
- Opciones de despliegue: `mlx-lm` en Apple Silicon con el adaptador; `llama.cpp` / `llama-server` con el GGUF (endpoint compatible con la API de OpenAI); herramientas construidas sobre llama.cpp (por ejemplo Ollama, si acepta el GGUF).
- Latencia y throughput: no disponibles. Los ejemplos del autor usan `-c 8192`, temperatura 0,7, top-p 0,9, penalización de repetición 1,1 sobre los últimos 192 tokens y hasta 1.100 tokens nuevos para 2 minutos, 2.500 para 5 y 4.400 para 10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Telugu kids story Gemma3 4B | 4.551 M | no disponible | Télugu | Gemma Terms of Use | Hugging Face (MLX + GGUF) |
| google/gemma-3-4b-it | 4.551 M (aprox.) | no disponible en la informacion | Multilingue | Gemma Terms of Use | Hugging Face |
| Gemma 3 4B sin ajustar (referencia del autor) | 4.551 M | no disponible | Multilingue | Gemma Terms of Use | Hugging Face |

La comparación relevante es con el modelo base: en la evaluación del autor, el Gemma 3 4B sin ajustar obtiene 0 de 72 historias totalmente correctas frente a 47 de 72 del ajuste, y solo 26 de 72 mantienen el télugu en todas las secciones. No se dispone de datos de otros ajustes comparables de cuentos en télugu en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de una sola tarea: no es un asistente general y fue entrenado con un único formato de respuesta.
- El prompt de entrenamiento de la aplicación no está incluido en el repositorio; con prompts planos puede omitir las etiquetas de sección.
- El conjunto de entrenamiento es pequeño (253 historias), lo que limita la variedad y puede provocar repetición de tramas o fórmulas.
- Riesgo de alucinación en detalles culturales o religiosos de las tradiciones citadas; conviene revisión humana antes de publicar.
- El 35 % de las historias de prueba no fueron totalmente correctas según el propio autor (longitud, idioma o palabras bloqueadas).
- Solo se declara télugu; no hay garantía de calidad en otros idiomas.
- Sesgos conocidos: no documentados en la información disponible; el corpus se limita a tradiciones indias y a un rango de edad concreto.
- Licencia Gemma Terms of Use: hay que revisar las restricciones de uso comercial y las obligaciones de atribución antes de integrarlo en un producto.
- Versión temprana en entrenamiento: el autor advierte que sigue entrenándose con más historias y que el comportamiento puede cambiar.
- La entrada de imagen de Gemma 3 no se utiliza; no debe esperarse capacidad multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RajeshThokala/telugu-kids-story-gemma3-4b
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Build MLX de 4 bits del base: https://huggingface.co/mlx-community/gemma-3-4b-it-4bit
- Licencia Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Repositorio mlx-lm: no disponible en la informacion (referenciado como `mlx-lm` en la model card)
- Repositorio llama.cpp: no disponible en la informacion (referenciado como `llama.cpp` en la model card)
