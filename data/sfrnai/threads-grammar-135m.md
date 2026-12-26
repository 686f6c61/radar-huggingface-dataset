# SFRNai/Threads-Grammar-135M

## Resumen

Threads-Grammar-135M es un modelo de 135 millones de parametros desarrollado por SFRNai, especializado en correccion gramatical y reescritura de mensajes de texto cotidianos en ingles. Es un ajuste fino (finetune) de SmolLM2-135M de Hugging Face TB y forma parte de la familia "Threads Models" del autor. Su proposito es corregir mayusculas, puntuacion, ortografia, frases mal separadas y errores gramaticales frecuentes en mensajes de telefono, disenado para ejecutarse integramente en el dispositivo (on-device) dentro del teclado SFRN FreeBoard, sin acceso a red.

El modelo resuelve el problema de la correccion ligera de texto informal de forma local, sin depender de APIs en la nube, lo que lo hace relevante para aplicaciones de teclado, privacidad y latencia baja en entornos con recursos muy limitados. Mantiene la misma arquitectura y tokenizer que SmolLM2-135M, con un formato de prompt basado en identificadores de token especificos y un pipeline de decodificacion externo que combina busqueda por haz, reglas de guarda y un selector basado en puntuaciones de modelos de lenguaje.

La relevancia actual radica en que demuestra que un modelo de 135M parametros puede alcanzar un 94,4% de coincidencia exacta en un conjunto de pruebas sellado de 1.000 mensajes de telefono, lo que abre la puerta a correccion gramatical de bajo coste en moviles y dispositivos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (identica a SmolLM2-135M, mismos nombres y formas de tensores) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (los pesos se distribuyen en safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza exactamente la arquitectura y el tokenizer de SmolLM2-135M: un transformer decoder-only de 134.515.008 parametros, sin modificaciones estructurales, de modo que el archivo de pesos emplea los mismos nombres y formas de tensores que el modelo base. No se describe en la informacion disponible ninguna innovacion arquitectonica adicional (decodificacion especulativa, atencion lineal, MoE o hibridacion).

El entrenamiento se realizo con datos generados internamente por el autor: pares de errores generados y pares escritos a mano. Segun la model card, no se emplearon conjuntos de datos publicos de correccion para el entrenamiento. Los pesos actuales (25 de diciembre de 2026) incorporan entrenamiento adicional con frases de estilo de aprendiz (learner-style) generadas internamente, lo que mejora el rendimiento en escritura de aprendices pero reduce ligeramente el resultado en el test de mensajes de telefono respecto a los pesos anteriores (24 de diciembre de 2026). No se indica si hubo RLHF, DPO u otras tecnicas de alineacion. El pipeline completo de inferencia que acompaña a los pesos incluye busqueda por haz (4 candidatos), guardia de reglas, un selector basado en la puntuacion del modelo mas 0,6 veces la puntuacion del SmolLM2-135M original (con +1 si no hay cambios) y dos comprobaciones con modelos de lenguaje; el codigo del pipeline no esta incluido en el repositorio y los pesos por si solos obtienen puntuaciones inferiores.

## Capacidades

- Generacion de texto en ingles orientada a reescritura y correccion gramatical.
- Correccion de mayusculas, puntuacion, ortografia y errores gramaticales comunes en mensajes informales.
- Union de frases mal separadas (run-together sentences).
- Funcionamiento on-device sin acceso a red, pensado para teclados y aplicaciones moviles.
- Ejecucion con un formato de prompt especifico por identificadores de token: `[1] messy text [2] clean text [0]`; se alimenta `[1] + messy + [2]` y se decodifica hasta `[0]`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Modo de pensamiento o vision/audio: no disponible.

## Casos de uso

- Correccion en teclados moviles: integrar el modelo en un teclado tipo SFRN FreeBoard para corregir automaticamente el texto antes de enviarlo, sin conexion a red y con privacidad total, aprovechando su tamano de 135M parametros para ejecucion local.
- Reescritura de mensajes de chat: limpiar puntuacion y mayusculas en mensajes informales de aplicaciones de mensajeria antes de publicarlos, usando el formato de prompt por identificadores de token.
- Preprocesado de texto para analisis posterior: normalizar mensajes de usuario antes de alimentar un pipeline de procesamiento de lenguaje natural, reduciendo ruido ortografico y gramatical.
- Asistencia a estudiantes de ingles: corregir frases de estilo de aprendiz, ya que los pesos actuales se entrenaron especificamente con frases de este tipo para mejorar en escritura de aprendices.
- Prototipado de bajo coste en investigación: servir como modelo base ligero para experimentos de correccion gramatical en dispositivos con recursos limitados, al estar bajo licencia Apache 2.0 y derivar de SmolLM2-135M.
- Filtrado y revisión de contenido generado: como paso previo en pipelines de generacion de texto para corregir errores ortograficos en salidas de modelos pequenos en entornos sin conexion.

## Benchmarks y rendimiento

| Test | Puntuacion |
|---|---|
| JFLEG test (scorer oficial) | 55.2 GLEU |
| CoNLL-2014 (scorer oficial) | 33.5 F0.5 |
| Test sellado, 1.000 mensajes de telefono, coincidencia estricta de frase completa | 944 / 1.000 = 94.4% |

Los pesos anteriores (24 de diciembre de 2026, commit anterior del repositorio) obtuvieron 953 / 1.000 en el test sellado y 53.8 GLEU en JFLEG test. Los resultados anteriores corresponden al pipeline completo (busqueda por haz, guardia de reglas, selector y comprobaciones con modelos de lenguaje); los pesos por si solos obtienen puntuaciones inferiores. No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 134.515.008 parametros en safetensors (repo de 1,1 GB), la inferencia en precision completa requiere aproximadamente 0,5-1 GB de memoria, y en cuantizacion de 4 bits aproximadamente 0,1-0,2 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, por su tamano de 135M parametros es apto para GPU de consumo e incluso CPU; no se indican modelos concretos.
- Opciones de despliegue: no disponible en la model card; al ser compatible con la arquitectura SmolLM2-135M y formato safetensors, es desplegable en frameworks estandar de transformers, aunque el autor no detalla opciones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Threads-Grammar-135M | 134.515.008 | no disponible | Apache 2.0 | Correccion gramatical en ingles on-device |
| SmolLM2-135M (modelo base) | 135M | no disponible | Apache 2.0 | Modelo de lenguaje general en ingles |
| Alternativas de correccion gramatical de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento con otros modelos de correccion gramatical en la informacion proporcionada; el unico dato comparativo es frente a los propios pesos anteriores del mismo modelo (953/1.000 y 53.8 GLEU frente a 944/1.000 y 55.2 GLEU).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; al tratarse de un modelo de reescritura, puede introducir cambios no deseados en el texto, por lo que el autor emplea un pipeline de guardia de reglas y comprobaciones con modelos de lenguaje.
- Limitacion de idioma: solo soporta ingles; no se debe usar para otros idiomas.
- Limitacion de contexto: la longitud de contexto no esta indicada en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las redistribuciones y modelos derivados deben conservar el archivo `NOTICE` y acreditar "Threads Models by SFRNai"; ademas, es un derivado de SmolLM2-135M de Hugging Face TB (Apache 2.0).
- Caveat de produccion: los pesos por si solos obtienen puntuaciones inferiores; el rendimiento reportado (94,4% en el test sellado) corresponde al pipeline completo, cuyo codigo no esta incluido en el repositorio. El modelo requiere el formato de prompt exacto por identificadores de token `[1]`, `[2]`, `[0]` para funcionar correctamente.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que su validacion externa es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/SFRNai/Threads-Grammar-135M
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
