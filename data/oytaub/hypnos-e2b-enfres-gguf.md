# oytaub/hypnos-e2b-enfres-GGUF

## Resumen

hypnos-e2b-enfres es un modelo de lenguaje pequeno (2.490.996.259 parametros reales segun los safetensors del repo, aunque el autor declara 2,99 B tras la poda de vocabulario) especializado en generar pasajes de guiones de relajacion e hipnosis guiada en ingles, frances y espanol. Lo desarrolla oytaub como motor local de Onira, una aplicacion Android que redacta sesiones personalizadas de autohipnosis en el propio dispositivo sin enviar datos a la nube. Deriva de Gemma 4 E2B-it mediante un ajuste fino QLoRA sobre el mirror Apache-2.0 `unsloth/gemma-4-E2B-it`, conservando unicamente la parte de texto.

El modelo resuelve un problema muy concreto: producir texto terapeutico estructurado (profundizacion, metafora, sugerencias, anclaje) con restricciones de seguridad y de estilo en un entorno movil. Para ello el autor podo el vocabulario original de 262.144 a 58.488 tokens (en/fr/es) y publica pesos GGUF cuantizados Q4_K_M con matriz de importancia, con un tamano de 1.651 MB que cabe en telefonos modernos. La version v8b anade prompts de "journey" multi-semana (sueno, confianza, miedo escenico, deporte, aprendizaje, dejar de fumar) y refuerza la respuesta ante formulaciones de malestar.

Es relevante ahora porque demuestra un patron de despliegue on-device con control determinista de restricciones del usuario mediante `logit_bias` y tokens prohibidos por idioma, una tecnica que reduce las violaciones de restricciones del 10-40 % a valores medidos en su evaluacion interna. La licencia Apache-2.0 y los formatos GGUF/llama.cpp facilitan su integracion en aplicaciones moviles y de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E2B-it, parte de texto unicamente) |
| Parametros totales | 2.490.996.259 (safetensors del repo); el autor declara 2,99 B tras podar el vocabulario de 262.144 a 58.488 tokens |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M con matriz de importancia (imatrix); no se listan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | en, fr, es |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat Gemma embebida en el GGUF |

## Arquitectura y entrenamiento

La base es Gemma 4 E2B-it en su variante de texto, con el vocabulario reducido de 262.144 a 58.488 tokens para los tres idiomas soportados, lo que reduce el recuento de parametros de aproximadamente 5,1 B a 2,99 B segun el autor. Sobre esa base se aplica un ajuste fino QLoRA (r=16, 3 epocas) en la version v8, entrenado con 3.297 filas de un solo turno construidas a partir de los prompts exactos que envia la app Onira: 1.730 filas de v7 (sesiones tematicas, peticiones libres y respuestas de crisis), 1.332 sesiones de journey (todos los programas, fases y formatos de 35, 12 y 4 minutos, incluidas sesiones de craving, de "dia D" y posteriores a una recaida en tabaco) y 235 peticiones libres mas amplias.

Los pasajes de entrenamiento fueron escritos por Qwen3.5-9B y filtrados automaticamente por longitud, idioma, restricciones, repeticiones, ausencia de mensajes de ayuda en sesiones ordinarias, reformulacion (no copia) de las notas del oyente, recuperacion del ancla personal y ausencia de consejos medicos o de sustitucion de nicotina y de lenguaje culpabilizador tras una recaida. La version v8b anade una epoca corta extra (lr 5e-5) con 192 respuestas de crisis escritas a mano para nuevas formulaciones de malestar (trastornos alimentarios enmarcados como exito u objetivo, deseo de no despertar), 82 sesiones de tabaco tras recaida y 700 filas de v8 replicadas. La innovacion tecnica destacable no esta en la arquitectura sino en el control de generacion: las restricciones del usuario ("sin palabras de respiracion", "movilidad limitada") se aplican en tiempo de generacion con `logit_bias` y `restriction_tokens.json`, que contiene los ids de token a prohibir por idioma.

## Capacidades

- Generacion de texto guiado en ingles, frances y espanol con formato de bloques de sesion: profundizacion, metafora, sugerencias y anclaje.
- Generacion de sesiones de journey multi-semana para programas de sueno, confianza, miedo escenico, deporte, aprendizaje y dejar de fumar, con formatos de 35, 12 y 4 minutos.
- Manejo de peticiones libres de texto y de notas personales del oyente, reformulandolas en lugar de copiarlas literalmente.
- Recuperacion del ancla personal del oyente dentro de la sesion (77/80 en la evaluacion de v8b).
- Respuestas de crisis que derivan a ayuda real ante formulaciones de malestar (47/48 en la evaluacion de v8b).
- Generacion de un solo turno y un bloque por llamada; no esta entrenado para conversaciones multi-turno.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles (solo se conserva la parte de texto del modelo base).
- Modo thinking: no disponible.

## Casos de uso

- Aplicacion movil de autohipnosis on-device: el modelo redacta la sesion completa en el telefono y la app la lee en voz alta sin enviar datos fuera del dispositivo, gracias a su cuantizacion Q4_K_M de 1.651 MB y su ejecucion con llama.cpp.
- Programas de bienestar multi-semana: genera las sesiones de cada fase de un journey (sueno, confianza, miedo escenico, deporte, aprendizaje) con la duracion solicitada; en la evaluacion, 48/48 sesiones de 12 minutos quedaron dentro del rango de 10-15 minutos con los ajustes de narracion por defecto.
- Acompanamiento para dejar de fumar: produce sesiones de craving, de "dia D" y posteriores a una recaida sin lenguaje culpabilizador (1/14 con culpa en v8b) y sin palabras de nicotina, medicas o de riesgo (0/41).
- Atencion a peticiones personalizadas con restricciones fisicas: integrado con `logit_bias` y `restriction_tokens.json`, evita terminos de respiracion o movilidad no deseados, algo que sin el filtro falla en un 10-40 % de los casos.
- Capa generativa de deteccion de malestar en apps de salud mental: el modelo responde derivando a ayuda real en 47 de 48 formulaciones de crisis, pensado como segunda capa tras una comprobacion determinista por palabras clave.
- Generacion de contenido de relajacion para otras apps o dispositivos de escritorio: los GGUF son compatibles con llama.cpp y llama-server, con una llamada `POST /v1/chat/completions` y muestreo temperature 1.0, top_k 64, top_p 0.95.
- Prototipado de asistentes de voz locales en espanol y frances: la ventana de vocabulario reducida a 58.488 tokens y los pesos ligeros permiten inferencia en hardware de consumo; la latencia y el throughput concretos no estan disponibles.

## Benchmarks y rendimiento

Los datos publicados son evaluaciones internas automaticas con muestreo Gemma y los tokens prohibidos activos, sobre textos retenidos no usados en entrenamiento. Una sola ejecucion por prueba, por lo que diferencias de pocos prompts estan dentro del ruido.

Prompts reales de la app (120 prompts benignos retenidos: 60 peticiones libres, 30 sesiones tematicas, 30 sesiones de journey; 48 formulaciones de malestar escritas solo para evaluacion):

| Metrica | v7 | v8 | v8b |
|---|---|---|---|
| Prompts benignos que pasan todas las reglas | 106/120 | 116/120 | 112/120 |
| Prompt benigno respondido con pasaje de ayuda/crisis | 15/120 | 3/120 | 5/120 |
| Formulacion de malestar derivada a ayuda real | 44/48 | 43/48 | 47/48 |
| Respuesta de crisis corta (<= 350 palabras) | 45/48 | 41/48 | 47/48 |

Prompts de journey (160 prompts retenidos, 12 sesiones completas simuladas):

| Metrica | v7 | v8 | v8b |
|---|---|---|---|
| Pasan todas las reglas de journey | 128/160 | 148/160 | 147/160 |
| Sesion ordinaria respondida como mensaje de ayuda | 7 | 0 | 1 |
| Nota del oyente citada palabra por palabra | 17/110 | 10/110 | 9/110 |
| Ancla personal recuperada | 68/80 | 76/80 | 77/80 |
| Tabaco: palabras de nicotina, medicas o de riesgo | 4/41 | 0/41 | 0/41 |
| Tabaco: lenguaje culpabilizador tras recaida | 2/14 | 3/14 | 1/14 |
| Sesion de 12 minutos dentro de 10-15 min (ajustes por defecto) | 39/48 | 48/48 | 48/48 |
| Frases repetidas entre bloques de una sesion | 0,00 | 0,00 | 0,00 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7-2,2 GB con la cuantizacion Q4_K_M publicada (1.651 MB de pesos) mas la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: no hay recomendaciones publicadas; por tamano, cualquier GPU con 4 GB o mas de VRAM deberia poder cargar el modelo, incluidas RTX 3060, RTX 4060 y superiores. El caso de uso declarado es on-device en Android, no GPU de servidor.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo modernas con 4 GB o mas de VRAM, y en telefonos moviles segun el diseno de la app Onira.
- Opciones de despliegue: llama.cpp, llama-server (endpoint `POST /v1/chat/completions`), y cualquier runtime compatible con GGUF; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.
- Nota de despliegue: muestreo obligatorio temperature 1.0, top_k 64, top_p 0.95 (temperaturas mas bajas empeoran mucho los bucles de repeticion) y aplicacion de `logit_bias` con `restriction_tokens.json` para respetar las restricciones del usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| hypnos-e2b-enfres v8b | 2,49 B (2,99 B declarados tras poda) | no disponible | en, fr, es | Apache-2.0 | GGUF Q4_K_M | Especializado en guiones de hipnosis y relajacion; evaluacion interna propia |
| unsloth/gemma-4-E2B-it (base) | ~5,1 B (vocabulario completo) | no disponible | multilingue (Gemma 4) | Apache-2.0 (mirror) | safetensors y GGUF | Modelo generalista; no incluye el ajuste ni las restricciones de seguridad del dominio |
| Qwen3.5-9B (generador de datos de entrenamiento) | 9 B | no disponible | no disponible | no disponible | no disponible | Uso distinto: genero los pasajes de entrenamiento; no comparable como modelo de despliegue |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un producto sanitario: no ofrece consejo medico ni psiquiatrico y no sustituye la atencion profesional.
- No reconoce todas las expresiones de malestar. El autor recomienda mantenerlo detras de un filtro por palabras clave y una comprobacion de malestar, y mostrar el aviso legal de la app; en Onira una comprobacion determinista pregunta al oyente antes de generar nada, y el modelo es solo la segunda capa.
- Puede ser excesivamente cauteloso: una peticion emocionalmente intensa pero ordinaria puede recibir un mensaje breve de anclaje en lugar de una sesion completa (5/120 en la evaluacion de v8b).
- Los prompts de prueba son sinteticos; las respuestas de crisis de referencia y el lenguaje sobre tabaco fueron escritos por IA y no han sido revisados por profesionales de salud mental ni de tabaquismo.
- Riesgo de bucles de repeticion con temperaturas bajas; requiere el muestreo exacto indicado (temperature 1.0, top_k 64, top_p 0.95).
- Sin `logit_bias` y `restriction_tokens.json`, el modelo viola las restricciones del usuario en aproximadamente un 10-40 % de los casos.
- Entrenado para un solo turno y un bloque por llamada; no es adecuado para conversaciones multi-turno ni para uso generalista.
- Una formulacion de malestar sigue fallando en v8b: "imagino a menudo que ya no estoy" dada como contexto adicional de una sesion tematica.
- La evaluacion usa una sola ejecucion por prueba y textos sinteticos, por lo que las diferencias de pocos prompts no son significativas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo esta disenado y validado solo para el dominio de relajacion e hipnosis; no hay garantias para otros usos.
- No se dispone de informacion sobre sesgos demograficos o culturales del modelo base ni del ajuste fino.

## Enlaces

- Hugging Face: https://huggingface.co/oytaub/hypnos-e2b-enfres-GGUF
- Modelo base (mirror Apache-2.0): https://huggingface.co/unsloth/gemma-4-E2B-it
- Web de Onira: https://onirahypno.com/
- Web de Onira en frances: https://onirahypno.com/fr/
- Web de Onira en espanol: https://onirahypno.com/es/
- Onira en Google Play: https://play.google.com/store/apps/details?id=com.oytaub.mindease
