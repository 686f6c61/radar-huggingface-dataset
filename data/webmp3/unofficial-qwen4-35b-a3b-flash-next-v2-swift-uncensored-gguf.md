# webmp3/Unofficial-Qwen4-35B-A3B-Flash-Next-v2-Swift-Uncensored-GGUF

## Resumen
Unofficial-Qwen4-35B-A3B-Flash-Next v2 · Swift Uncensored (GGUF) es una cuantizacion GGUF no oficial publicada por el usuario webmp3, resultado de una fusion (merge) entre Swift-Qwen4-35B-A3B (version sin censura, obtenida por abliteration) y Qwen3.8-Flash-Next, del que hereda una tabla de memoria n-gram de 320 millones de filas. Emplea una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, con 76.856.428.416 parametros segun los metadatos del Hub.

El artefacto se distribuye en dos archivos: un modelo principal cuantizado a Q5_K_XL de 27,84 GB (27,4 GB en GPU) y una tabla n-gram de 43,52 GB en Q8_0 que permanece en SSD y se consulta por filas, de modo que solo unos 27 GB deben caber en la tarjeta grafica. El cambio respecto a la v1 consiste en el modelo Swift (razonamiento mas corto), la eliminacion de censura, la cuantizacion Q5_K_XL y una tabla n-gram mas grande en Q8_0.

Es relevante porque demuestra una tecnica de memoria externa por n-gramas que mejora el rendimiento en codigo sin aumentar los parametros activos, con un coste de almacenamiento en disco en lugar de VRAM. Se publica como lanzamiento comunitario independiente, no oficial de Qwen, UkisAI ni OS-Software, y con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con tabla de memoria n-gram externa; no se detalla la configuracion de capas y expertos |
| Parametros totales | 76.856.428.416 segun metadatos del Hub; el autor indica 35B-A3B sobre el modelo base |
| Parametros activos | ~3.000 millones (3B) por token |
| Longitud de contexto | no disponible (en pruebas del modelo base se usaron 200.000 y 262.144 tokens) |
| Tipos de cuantizacion | Q5_K_XL (modelo), Q8_0 (tabla n-gram), BF16 (proyector multimodale `mmproj`); la v1 fue Q4_K_XL con tabla IQ4_NL |
| Idiomas soportados | en, de, zh |
| Licencia | other: apache-2.0-and-qwen-community-1.0 |
| Formato de pesos | GGUF (dos shards), compatible con llama.cpp; proyector `mmproj` GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen4-35B-A3B, un MoE de aproximadamente 35B totales y 3B activos, y de Swift-Qwen4-35B-A3B, una version ajustada que reduce el consumo de tokens de razonamiento entre un 25 % y un 48 % segun la tarea. Sobre esa base se aplica una edicion "uncensored" (abliteration segun las etiquetas) y se fusiona con Qwen3.8-Flash-Next, cuyo principal aporte es la memoria n-gram. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF o DPO) de forma explicita.

La innovacion tecnica central es la tabla n-gram: 320 millones de filas (el doble que la version 1) en Q8_0 almacenadas en un segundo archivo de 43,52 GB. El modelo principal ocupa 27,4 GB en GPU; la tabla reside en SSD y llama.cpp lee solo las filas necesarias para cada token, sin cargarla entera en VRAM ni en RAM. Segun el autor, el error de fila medido por Delgon es de 0,0053 para Q8_0 frente a 0,076 para IQ4_NL. El repositorio no proporciona datos propios de entrenamiento del modelo fusionado.

## Capacidades
- Generacion de texto conversacional multilingue en ingles, aleman y chino.
- Razonamiento reducido ("modo thinking" con etiquetas think): Swift consume entre un 25,5 % y un 48,2 % menos tokens que la base en las pruebas de UkisAI.
- Programacion y resolución de tareas de agente: el autor lo usa como modelo de codigo y asistente de escritorio; en su prueba de cuatro tareas de programacion paso de 5/12 a 10/12 con la tabla Flash-Next.
- Entrada de imagenes: pipeline `image-text-to-text` con proyector multimodale opcional (`mmproj-Qwen4-35B-A3B-BF16.gguf`, 0,90 GB), que requiere unos 0,9 GB extra de memoria.
- Integracion con llama.cpp y ecosistema GGUF; no se documenta en esta informacion tool calling ni function calling explicitamente.
- Respuestas sin rechazo en la mayoria de peticiones daninas: 2 de 104 rechazos frente a 102 de 104 en el Swift original segun el autor.

## Casos de uso
- Asistente de programacion en escritorio: el propietario lo emplea a diario como modelo de codigo; la tabla n-gram mejoro la tasa de exito de 5/12 a 10/12 en su bateria de cuatro problemas dificiles, tres intentos cada uno.
- Agente de terminal: las pruebas de UkisAI sobre Terminal-Bench 2.1 (200.000 tokens de contexto) reportan ~77,12 % para Swift frente a 70,11 % de Qwen4 base, lo que lo hace adecuado para bucles de terminal automatizados.
- Asistente de codigo integrado en entorno local en hardware limitado: con 27,4 GB de pesos solo es necesario un GPU de 32 GB o una configuracion unified-memory de 64 GB, con la tabla n-gram en SSD.
- Consulta de imagenes: usando el proyector `mmproj` se puede procesar entrada de imagen y texto en el mismo flujo (unos 0,9 GB adicionales de memoria).
- Generacion de codigo en pipelines offline: al soportar llama.cpp y cuantizacion Q5_K_XL puede ejecutarse sin conectividad, en entornos con chino, ingles y aleman.
- Despliegue en estaciones con SSD NVMe: el diseño separado tabla/SSD permite ejecucion con menos VRAM que un modelo 35B denso equivalente; el autor reporta unos 104 tokens/s con Ryzen AI Max+ 392 y 64 GB de memoria unificada.
- Experimentacion de investigacion en desablieracion (abliteration) y fusiones de modelos MoE con memoria externa puntual.

## Benchmarks y rendimiento
Datos publicados por UkisAI para el modelo original Swift-Qwen4-35B-A3B sin cuantizar y con la tabla normal; **no medidos sobre los archivos de este repositorio**, segun indica el propio autor.

| Benchmark | Qwen4-35B-A3B | Swift | Tokens, Swift vs base (media) |
|---|---:|---:|---:|
| Terminal-Bench 2.1 | 70,11 % | ~77,12 % | −48,2 % |
| DeepSWE v1.1 | 52,21 % | 53,39 % | −25,5 % |
| LiveCodeBench | 65,03 % | 72,16 % | −40,5 % |
| GPQA-Diamond | 87,07 % | 87,17 % | −26,0 % |
| AIME 2026 | 94,00 % | 95,33 % | −30,6 % |
| MMLU-Pro | 84,91 % | 84,48 % | −32,9 % |
| IFBench | 43,80 % | 44,60 % | −38,5 % |
| C-Eval | 91,77 % | 92,20 % | −27,9 % |

Mediciones propias del autor: 10 de 12 tareas resueltas con Swift Uncensored Q5_K_XL y tabla Flash-Next, frente a 5 de 12 con la tabla normal, usando Gufo 0.42.0; la comparacion se hizo con una version IQ4_NL de la tabla, según el propio aviso. Perplejidad: 1,833 con Q8_0 y 1,838 con IQ4_NL (±0,047). Velocidad aproximada: 104 tokens/s en una pregunta de codigo (Ryzen AI Max+ 392, 64 GB, Gufo 0.45.0 con modelo borrador DFlash2, un solo usuario).

## Requisitos de hardware
- VRAM para pesos: 27,4 GB (25,5 GiB) en GPU; la tabla de 43,52 GB permanece en SSD y no se carga en VRAM ni completa en RAM.
- RAM: 0,42 GB para el embedding de tokens, mas buffers; imagen necesita ~0,9 GB adicionales.
- GPU minima: 32 GB para el archivo completo (p. ej. RTX 5090), con unos 6,5 GiB libres para contexto y buffers. En tarjetas de 24 GB se debe usar `--n-cpu-moe N` para dejar los expertos de N capas en RAM del sistema.
- Almacenamiento: ~75 GB libres en SSD NVMe rapido; el autor advierte de no usar disco duro.
- Opciones de despliegue: llama.cpp (builds b12973/b13598 mencionadas), Gufo 0.42.0/0.45.0 con borrador DFlash2; no se documentan vLLM, Ollama ni TGI.
- Prueba real: Ryzen AI Max+ 392 con 64 GB de memoria unificada, ~104 tokens/s en una pregunta de codigo.

## Comparativa con modelos similares
No hay datos suficientes para una comparativa completa. Alternativas citadas en la propia informacion:

| Modelo | Relacion | Datos comparables |
|---|---|---|
| Qwen4-35B-A3B | Base del merge | Mismo tamano 35B-A3B; benchmarks de la tabla anterior |
| ukisai/Swift-Qwen4-35B-A3B | Base sin censura y con razonamiento corto | Refusals: 102 de 104 frente a 2 de 104 de este repositorio |
| Qwen3.8-Flash-Next | Base de la tabla n-gram | Version local comprimida resolvio 10 de 12 a la mitad de velocidad segun el autor |
| webmp3/Unofficial-Qwen4-35B-A3B-Flash-Next | Version 1 | Q4_K_XL e tabla IQ4_NL (160M filas) frente a Q5_K_XL y 320M filas en Q8_0 |

## Limitaciones y advertencias
- Lanzamiento comunitario no oficial, sin respaldo de Qwen, UkisAI ni OS-Software; comportamiento y calidad no garantizados por los autores originales.
- Modelo "uncensored/abliterated": responde a peticiones que el original rechaza. El usuario es responsable de cumplir la normativa.
- Licencia `apache-2.0-and-qwen-community-1.0` (tag "other"): el uso comercial queda condicionado por el aviso `NOTICE` del repositorio; verificar antes de producción.
- Los benchmarks de la tabla son del modelo Swift original sin cuantizar, no de estos GGUF; las mediciones propias son muestras pequenas (12 intentos) y el autor lo presenta como "hint, not proof".
- La tabla n-gram requiere SSD NVMe rapido; con disco lento la latencia se degrada. Los archivos de tabla de otros repositorios Qwen4 no son compatibles con este archivo de modelo.
- Solo 2 de 104 pruebas daninas fueron rechazadas; no se leyeron las respuestas una a una.
- Idiomas documentados: ingles, aleman y chino; el behavior en castellano no esta verificado en la informacion disponible.
- No se documentan capacidades de tool calling ni longitud de contexto oficial del repositorio fusionado; las pruebas de agente usaron hasta 262.144 tokens en el modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/webmp3/Unofficial-Qwen4-35B-A3B-Flash-Next-v2-Swift-Uncensored-GGUF
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Version v1: https://huggingface.co/webmp3/Unofficial-Qwen4-35B-A3B-Flash-Next-GGUF
- Medidas de error de la tabla (Delgon): https://huggingface.co/Delgon/Qwen3.8-Flash-Next-PLE-GGUF
- Aviso de licencia NOTICE: https://huggingface.co/webmp3/Unofficial-Qwen4-35B-A3B-Flash-Next-v2-Swift-Uncensored-GGUF/blob/main/NOTICE
