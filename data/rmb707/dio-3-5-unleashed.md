# rmb707/Dio-3.5-Unleashed

## Resumen

Dio 3.5 Unleashed es un adaptador LoRA publicado por rmb707 sobre el modelo cuantizado Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF de ISTA-DASLab. Se trata de un modelo de generacion de texto de 30.000 millones de parametros, comprimido a aproximadamente 2,5 bits por peso mediante la tecnica GSQ-RCO, con un adaptador LoRA de rango 16 y 148 MB orientado a desarrollo de videojuegos, generacion de codigo y matematicas.

El modelo esta disenado para ejecutarse en una unica GPU consumer de 12 GB, con un consumo de VRAM de 8,30 GB para el modelo base y 0,15 GB para el adaptador LoRA. Segun la model card del autor, alcanza 59/60 en MATH-500 (niveles 4-5) y 52/60 en LiveCodeBench 2025, y mantiene recall perfecto (3/3) en ventanas de contexto de hasta 378.537 tokens sobre una RTX 3080 Ti.

Su relevancia radica en demostrar que es posible obtener mejoras sustanciales de eficiencia y precision en tareas de codigo y matematicas mediante un LoRA pequeno sobre un modelo fuertemente cuantizado, sin necesidad de hardware de datacenter. El autor distribuye scripts de arranque que verifican sumas SHA-256 y lanzan un servidor local con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante especifica en la informacion disponible) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 384K tokens verificados; 128K en configuracion diaria |
| Tipos de cuantizacion | Base en IQ2_XS (~2,5 bpw, GSQ-RCO); LoRA en Q8_0; draft model en Q3_K_S |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA y draft model); base en GGUF del repositorio ISTA-DASLab |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Muse Glimmer 1.5 30B, cuantizado por ISTA-DASLab mediante GSQ-RCO (una variante de cuantizacion a ~2,5 bits por peso). Sobre esa base, rmb707 ha entrenado un adaptador LoRA de rango 16, con 148 MB en formato Q8_0, disenado para cargarse a escala 1.0. El adaptador ha sido calibrado exclusivamente para el archivo de cuantizacion IQ2_XS del modelo base, segun advierte el autor.

El entrenamiento se ha orientado a tres dominios: matematicas de nivel alto (MATH-500 niveles 4-5), programacion competitiva (LiveCodeBench 2025) y tareas de desarrollo de videojuegos (12 tareas con comprobaciones automaticas). El autor reporta reducciones de tokens generados del 26,1% en matematicas y del 14,1% en codigo, sin perdida de precision en el primer caso y con una mejora de +5 problemas resueltos en la categoria Hard de LiveCodeBench. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO.

El sistema soporta un parametro `reasoning_effort` (low, medium, high, xhigh) por peticion, asi como un modelo draft opcional (`dflash-Muse-Glimmer-1.5-30B-Q3_K_S.gguf`, 1.205 MB) que predice hasta 15 tokens de antemano para decodificacion especulativa, verificados por el modelo principal. Tambien se mencionan kernels personalizados que mejoran el rendimiento respecto a llama.cpp estandar.

## Capacidades

- Generacion de texto en ingles con soporte de razonamiento ajustable mediante `reasoning_effort`.
- Generacion de codigo, con enfasis en programacion competitiva y tareas de desarrollo de juegos (Godot, Roblox, Blender mencionados en la evaluacion).
- Razonamiento matematico de nivel avanzado (niveles 4-5 de MATH-500).
- Recuerdo de informacion a largo plazo en contextos de hasta 378.537 tokens.
- Modo sin censura declarado (etiqueta "uncensored").
- Ejecucion local mediante llama.cpp con soporte de plantillas Jinja (`--jinja`).
- Soporte de decodificacion especulativa con modelo draft opcional.
- No se menciona soporte explicito de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Desarrollo de scripts para Godot, Roblox o Blender: el modelo fue entrenado y evaluado especificamente en tareas de desarrollo de juegos, y puede generar funciones de comportamiento, scripts de fisica y reglas de juego adaptadas a las APIs de esos motores.
- Programacion competitiva asistida: con 52/60 problemas resueltos en LiveCodeBench 2025 y 15/20 en dificultad Hard, es adecuado para practicar problemas de algoritmo y estructuras de datos en local sin enviar codigo a servicios externos.
- Tutoria de matematicas avanzadas: con 59/60 en MATH-500 niveles 4-5 y una reduccion del 26% en tokens generados, sirve para resolver y explicar problemas de calculo, algebra y probabilidad de forma concisa.
- Asistente local de programacion en GPU de 12 GB: el consumo de 8,30 GB + 0,15 GB permite desplegarlo en una RTX 3060 de 12 GB o RTX 3080 Ti manteniendo la privacidad del codigo fuente.
- Analisis de repositorios largos o ficheros extensos: con recall verificado de 3/3 en 378.537 tokens, permite revisar documentos tecnicos muy largos, ficheros de codigo extensos o historiales de chat en una sola pasada.
- Chat local sin censura para prototipado: la etiqueta "uncensored" lo hace adecuado para generar contenido creativo o de personaje en entornos de desarrollo de videojuegos sin filtros corporativos.
- Servidor de chat local ligero: los scripts `start.sh` y `start.ps1` levantan `llama-server` en `http://127.0.0.1:8080` con verificacion SHA-256, adecuado para equipos con una sola GPU consumer.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre una RTX 3080 Ti (12 GB). "Before" es el mismo modelo cuantizado sin el adaptador LoRA y con los mismos ajustes.

| Benchmark | Dio 3.5 | Antes (base sin LoRA) | Cambio |
|---|---:|---:|---:|
| MATH-500 (niveles 4-5, 60 problemas) | 59/60 (78.738 tok) | 59/60 (106.524 tok) | -26,1% tokens |
| LiveCodeBench 2025 (60 problemas) | 52/60 (145.236 tok) | 48/60 (169.026 tok) | +4 resueltos, -14,1% tokens |
| — LiveCodeBench Easy (20) | 20/20 | 20/20 | Igual |
| — LiveCodeBench Medium (20) | 17/20 | 18/20 | -1 |
| — LiveCodeBench Hard (20) | 15/20 | 10/20 | +5 |
| Tareas de desarrollo de juegos (12, todas las comprobaciones) | 10/12 (96,7% medio) | 10/12 (96,9% medio) | Igual |

Recall en contexto largo (RTX 3080 Ti, 24 de diciembre de 2026, tres hechos sinteticos insertados al inicio, medio y final):

| Longitud del prompt | Ventana | Hechos encontrados | Velocidad de prefill | Tiempo de prefill | Velocidad de decode | Draft |
|---:|---:|---:|---:|---:|---:|---|
| 92.337 tok | 96K | 3/3 | 1.036,5 tok/s | 1m 29s | 121,4 tok/s | Si |
| 242.697 tok | 256K | 3/3 | 822,2 tok/s | 4m 55s | 20,9 tok/s | No |
| 378.537 tok | 384K | 3/3 | 685,7 tok/s | 9m 12s | 16,1 tok/s | No |

Velocidad de decode en tokens/segundo (mediana, RTX 3080 Ti): llama.cpp estandar 42,2 tok/s en pregunta corta y 39,6 tok/s tras 7.000 tokens de codigo; con draft model 43,6 tok/s (solo se muestra la primera fila en la informacion disponible). El autor reporta 45,5 / 41,4 tok/s con sus kernels personalizados y 49,5 / 56,6 tok/s con draft model.

Notas del autor: el resultado de LiveCodeBench no es significativo estadisticamente (test exacto de McNemar, p = 0,29). Las tareas de juegos se evaluaron con un comprobador sintactico, no ejecutando los motores. No se debe evaluar con HumanEval ni MBPP porque 40 y 160 problemas respectivamente estaban en el banco de practicas del entrenamiento.

## Requisitos de hardware

- VRAM para inferencia: 8,30 GB (modelo base en IQ2_XS) + 0,15 GB (LoRA en Q8_0) + 1,21 GB opcional para el modelo draft.
- GPU recomendadas por el autor: una unica GPU de 12 GB, con resultados reportados sobre RTX 3080 Ti. RTX 3060 de 12 GB tambien encaja por VRAM, aunque el autor no publica cifras para esa tarjeta.
- Cabe en GPU consumer: si, en cualquier GPU con >= 12 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`, version b13707 o superior), con scripts `start.sh` (Linux) y `start.ps1` (Windows) provistos por el autor.
- Sin GPU: ejecucion en CPU posible segun la model card, pero con tiempos de "minutos por linea".
- Latencia y throughput reportados: 42,2 a 49,5 tok/s en pregunta corta y 39,6 a 56,6 tok/s tras 7.000 tokens de codigo sobre RTX 3080 Ti, segun configuracion (kernels personalizados y modelo draft).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dio 3.5 Unleashed (LoRA sobre Muse Glimmer 1.5 30B GSQ-RCO) | 30B (~2,5 bpw) | Hasta 384K verificados | MATH-500: 59/60; LiveCodeBench 52/60 | Apache 2.0 | Hugging Face, llama.cpp |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (modelo base) | 30B (~2,5 bpw) | No disponible en la informacion aportada | MATH-500: 59/60; LiveCodeBench 48/60 ("Before") | No especificada en la informacion disponible | Hugging Face |
| Modelos comparables de 30B en tareas de codigo | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se dispone de datos verificables sobre el modelo base del propio autor. No se han proporcionado cifras de otros modelos de la misma categoria, por lo que el resto de la comparativa queda como no disponible.

## Limitaciones y advertencias

- El adaptador LoRA solo esta calibrado para el archivo IQ2_XS del modelo base GSQ-RCO. No se ha probado con otras cuantizaciones y usarlo con otro archivo es desaconsejado por el autor.
- El resultado de LiveCodeBench (+4 resueltos sobre 60) no es estadisticamente significativo (p = 0,29); debe interpretarse como senal, no como prueba.
- Las tareas de desarrollo de juegos se evaluaron con comprobadores sintacticos automaticos, sin ejecutar Godot, Roblox ni Blender.
- No se debe evaluar en HumanEval ni MBPP: 40 y 160 problemas de esos benchmarks estaban en el banco de practicas del entrenamiento, por lo que sus resultados estarian contaminados.
- El modelo solo declara soporte de ingles. No se reporta rendimiento en otros idiomas.
- La etiqueta "uncensored" implica que el modelo puede producir contenido que no pasaria filtros de seguridad estandar; debe usarse con cautela en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible. En contextos muy largos la velocidad de decode cae a 16 tok/s a 378K tokens, lo que puede ser insuficiente para tiempo real.
- La ejecucion en CPU es posible pero impractica (minutos por linea).
- El modelo base esta cuantizado a ~2,5 bits por peso, lo que puede introducir degradaciones frente a una ejecucion en precision completa no documentada.
- El repositorio declara "alcance del recuento de parametros sin verificar"; el dato de 30B proviene del nombre del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rmb707/Dio-3.5-Unleashed
- Modelo base: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Web del proyecto: https://norfbay.ai/dio
- Resultados de benchmarks: https://norfbay.ai/results/dio
- Descripcion del proceso de entrenamiento: https://norfbay.ai/results/making
- Repositorio de codigo, kernels y ejecuciones: https://github.com/rmb707/dio
- Salidas en bruto de los benchmarks: https://github.com/rmb707/dio/tree/main/receipts
- Resultados de velocidad: https://github.com/rmb707/dio/blob/main/receipts/speed/kernels.json
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
