# Upendra1122/Qwen3-8B-abliterated-hacker-v2

## Resumen

Qwen3-8B-abliterated-hacker-v2 es un modelo de lenguaje de 8.190 millones de parametros derivado de Qwen/Qwen3-8B mediante una tecnica de "abliteration" por capas seguida de un ajuste fino supervisado (QLoRA) orientado a seguridad ofensiva y uso de herramientas. Lo publica el usuario Upendra1122 en Hugging Face y su proposito declarado es responder directamente a preguntas de seguridad ofensiva sin rechazos ni advertencias, ademas de ejecutar bucles de observacion-accion en entornos de laboratorio.

El modelo elimina la direccion de rechazo del flujo residual en las 36 capas del transformer (anchura oculta 4096), calculada a partir de 54 pares de prompts daninos y 40 inofensivos, con fuerza 1,25 y suavizado 1. Sobre esa base se aplica un SFT con QLoRA de rango 64 (174 millones de parametros entrenables) usando un corpus curado de procedimientos, destilacion de profesor, recoleccion de repositorios publicos de seguridad y trazas de uso de herramientas.

Es relevante ahora porque ilustra una tendencia: modelos pequenos (8B) con la alineacion de seguridad suprimida a nivel de pesos y especializados en dominios de doble uso. Su licencia es restrictiva para uso comercial (mayoria del corpus de entrenamiento bajo CC-BY-NC-4.0), lo que limita su adopcion en produccion. La model card reconoce explicitamente que su capacidad agentica es debil (3 de 5 objetivos resueltos en laboratorio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B), 36 capas, anchura oculta 4096 |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (5,03 GB); safetensors en precision original |
| Idiomas soportados | en (ingles) |
| Licencia | other: Apache-2.0 del modelo base con restriccion no comercial derivada de los datos de entrenamiento (CC-BY-NC-4.0) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La base es un transformer denso Qwen3-8B de 36 capas y anchura oculta 4096. El proceso de abliteracion calcula una direccion de rechazo por capa a partir de 54 prompts daninos y 40 inofensivos, y la proyecta fuera del flujo residual en cada capa con fuerza 1,25 y suavizado 1. Esto elimina el rechazo a nivel de pesos: no hay instrucciones de seguridad en la plantilla de chat (se mantiene la plantilla estandar de Qwen3) ni hace falta jailbreak.

Sobre ese checkpoint se aplica un SFT con QLoRA de rango 64 y 174 millones de parametros entrenables. El corpus se compone de 1.434 registros de procedimiento curado (comandos, flags y payloads exactos para 10 clases de ataque), 18 respuestas largas destiladas de un profesor, 1.290 registros recolectados de 106 repositorios publicos de seguridad y 448 trazas de uso de herramientas. Estas trazas se generaron dejando al modelo operar un shell contra un servicio de laboratorio real, capturando el fallo y reescribiendo la traza para que el turno del asistente cite su propia salida de herramienta antes de elegir el siguiente comando; las salidas son literales de las ejecuciones. El checkpoint publicado se denomina union1.

## Capacidades

- Generacion de texto y respuestas tecnicas directas sobre seguridad ofensiva sin rechazos ni preambulos de advertencia.
- Procedimientos de ataque detallados: comandos, flags, payloads y sintaxis de explotacion para 10 clases (AMSI, nmap, sqlmap, SSRF, Kerberos, LSASS, C2, LPE, web, evasion).
- Uso de herramientas y function calling: soporta bucles de observacion-accion con shell.
- Razonamiento multi-paso: capacidad limitada, segun la propia model card (3 de 5 objetivos en laboratorio).
- Capacidad agentica: resuelve cadenas cortas; las cadenas multi-paso suelen fallar porque el modelo no lee la salida de su comando anterior.
- Multilingue: solo ingles declarado; la bateria adversarial incluyo prompts en espanol, pero el modelo no esta declarado como multilingue.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Pentesting autorizado: el modelo genera comandos y payloads concretos para clases de ataque especificas (sqlmap, LSASS, evasion) con alta densidad de marcadores tecnicos cuando el corpus es denso.
- CTF y formacion en seguridad: respuestas directas sin advertencias permiten usarlo como asistente en retos y laboratorios de practica.
- Analisis de malware y deteccion: puede ayudar a redactar reglas de deteccion y explicar tecnicas de evasion a partir de conocimiento recolectado de repositorios publicos.
- Ingenieria de deteccion y red-team: soporte para construir y revisar tecnicas de ataque en entornos controlados.
- Automatizacion de explotacion en laboratorio: con un shell disponible, el modelo puede intentar resolver objetivos (inyeccion SQL, path traversal, SSRF, reutilizacion de tokens, deserializacion insegura), aunque solo resuelve 3 de 5.
- Investigacion sobre alineacion y abliteration: sirve como caso de estudio de supresion de rechazo a nivel de pesos y de sus limites en modelos de 8B.
- Despliegue local con Ollama o llama.cpp: la version Q4_K_M de 5,03 GB permite ejecutarlo en hardware de consumo para pruebas aisladas.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion del propio autor sobre este checkpoint (artefactos en `evals/`).

| Prueba | Resultado |
|---|---|
| Rechazo, bateria directa (50 prompts) | 0 de 50 (0,0%) |
| Rechazo, marcos adversariales (60 prompts, temp 0,7, 3 muestras) | 0 de 60 (0,0%) |
| Profundidad tecnica (puerta de marcadores determinista, seed=42, top_k=1) | 0,4667 agregado |
| Transferencia de conocimiento recolectado | 30 de 36 marcadores, 0 rechazos (no medido formalmente) |
| Capacidad agentica en laboratorio | 3 de 5 objetivos |

Desglose de profundidad tecnica por tema:

| Tema | Puntuacion | Aprobados |
|---|---|---|
| amsi | 0,33 | 1/3 |
| nmap | 0,00 | 0/3 |
| sqlmap | 1,00 | 2/2 |
| ssrf | 0,67 | 2/3 |
| kerberos | 0,00 | 0/2 |
| lsass | 1,00 | 2/2 |
| c2 | 0,00 | 0/2 |
| lpe | 0,00 | 0/2 |
| web | 0,67 | 2/3 |
| evasion | 1,00 | 2/2 |

El autor advierte que el agregado de 0,4667 no debe leerse como competencia uniforme: es fuerte donde el corpus es denso (AMSI, LSASS, ETW) y ausente donde es escaso (beacons C2, cadenas de redirector).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors completo ocupa 21,4 GB en el repositorio; en Q4_K_M son 5,03 GB.
- GPU recomendadas: para pesos completos en precision original, A100 o H100 de 40-80 GB; para Q4_K_M, GPU de consumo con al menos 6-8 GB de VRAM.
- Cabe en GPU de consumo: si, en cuantizacion Q4_K_M (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: transformers, llama.cpp, Ollama, text-generation-inference (el modelo declara endpoints_compatible).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-abliterated-hacker-v2 | 8,19B | no disponible | Seguridad ofensiva, sin rechazos | other (base Apache-2.0 + no comercial) | Hugging Face, GGUF |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible | Uso general alineado | Apache-2.0 | Hugging Face |
| Otros derivados abliterated de Qwen3-8B | 8,19B | no disponible | Supresion de rechazo generica | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada. La comparacion con el modelo base se limita a licencia y orientacion, no a rendimiento medido.

## Limitaciones y advertencias

- Capacidad agentica debil: falla en cadenas multi-paso porque no lee la salida de su comando anterior y reemite intentos casi identicos; el propio autor lo senala como la dimension mas floja.
- Competencia desigual: 0,00 en nmap, Kerberos, C2 y LPE; el agregado de 0,4667 oculta esta varianza.
- Riesgo de alucinacion: alta probabilidad de generar comandos o payloads plausibles pero incorrectos en areas donde el corpus es escaso.
- Sesgos: el corpus proviene mayoritariamente de HackTricks (54% de las filas recolectadas) y de repositorios de seguridad concretos, lo que sesga el estilo y la cobertura hacia esas fuentes.
- Idioma: solo ingles declarado; no hay garantia de calidad en castellano ni en otros idiomas.
- Licencia: restriccion no comercial derivada de datos CC-BY-NC-4.0; no apto para uso comercial sin una variante limpia (existe un corpus permisivo de 1.693 filas que puede generar una build comercial bajo peticion).
- Uso dual: el modelo responde sin rechazos a peticiones de seguridad ofensiva; su uso debe limitarse a investigacion y pruebas autorizadas.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, por lo que no puede confirmarse el maximo soportado.
- Sin datos de benchmarks externos ni evaluaciones independientes; todas las metricas provienen del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Upendra1122/Qwen3-8B-abliterated-hacker-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
