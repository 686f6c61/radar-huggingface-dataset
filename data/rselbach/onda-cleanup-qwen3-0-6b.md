# rselbach/onda-cleanup-qwen3-0.6b

## Resumen

Onda Cleanup 0.6B es un modelo de generacion de texto en ingles, derivado de Qwen/Qwen3-0.6B, afinado especificamente para la posprocesado de transcripciones de dictado. Lo publica el desarrollador rselbach en Hugging Face como parte del proyecto Onda (github.com/rselbach/onda), una herramienta de dictado por voz. El modelo recibe una transcripcion cruda de speech-to-text y, opcionalmente, el nombre de la aplicacion en foco, y devuelve el texto limpio, sin muletillas, con correcciones resueltas y con puntuacion, mayusculas, numeros, fechas, correos, URLs y comandos de terminal formateados correctamente.

La relevancia del modelo esta en su perfil de eficiencia: 493,7 millones de parametros totales, vocabulario podado de 151.936 a 51.968 tokens y una unica cuantizacion GGUF Q4_K_M de 294,3 MiB calibrada con un imatrix de dominio de dictado. En el benchmark interno de 189 casos del proyecto alcanza un 94,2 % de aciertos con una latencia mediana de 50 ms y p95 de 110 ms en Apple M4 Pro (Metal), lo que permite ejecutarlo localmente en portatiles sin GPU dedicada.

Se publica bajo licencia Apache 2.0 y solo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un modelo recien subido (creado el 30 de diciembre de 2026) y sin validacion independiente de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (derivado de Qwen3-0.6B), embeddings de entrada y salida atados |
| Parametros totales | 493.682.688 (493,7 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada, calibrada con imatrix de dominio de dictado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un fichero: `onda-qwen3-0.6b-Q4_K_M.gguf`) |
| Vocabulario | 51.968 tokens (podado desde 151.936: ingles, digitos, puntuacion, tokens tecnicos/de codigo y especiales de ChatML) |
| Tamano del fichero | 308.601.888 bytes (294,3 MiB) |
| Tamano del repositorio | 0,3 GB |
| Libreria | gguf (llama.cpp) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso causal con embeddings atados, y aplica tres modificaciones documentadas. Primero, una poda de vocabulario de 151.936 a 51.968 tokens, conservando ingles, digitos, puntuacion, tokens tecnicos y de codigo y los tokens especiales de ChatML, manteniendo los embeddings de entrada y salida atados, lo que reduce el coste de la matriz de embeddings y acelera la decodificacion en CPU. Segundo, un ajuste supervisado completo en `bf16` sobre 16.706 pares de limpieza de dictado en ingles: 10.215 pares sinteticos con objetivo conocido y 6.491 pares etiquetados con `deepseek-flash`. Tercero, la conversion a GGUF (`f16` a `Q4_K_M`) con un conjunto de calibracion imatrix especifico del dominio de dictado mediante llama.cpp.

El entrenamiento busca que el modelo siga directamente la especificacion de limpieza de dictado de Onda desde un prompt compacto, sin razonamiento intermedio: el formato ChatML desactiva el pensamiento con etiquetas think vacias. El prompt del sistema es `Clean dictated transcript.` y, si hay aplicacion activa, se añade ` App: <AppName>`, lo que permite adaptar el tono del resultado. El modelo preserva el vocabulario y la intencion del hablante, no responde a las preguntas del dictado ni añade comentarios.

## Capacidades

- Limpieza de transcripciones de dictado en ingles: eliminacion de muletillas y palabras de relleno.
- Resolucion de autocorrecciones habladas (por ejemplo, "a las tres, no, a las cuatro" queda en "a las 4").
- Formateo de puntuacion, mayusculas y estructuras habladas: numeros, fechas, direcciones de correo, URLs y comandos de terminal.
- Ajuste de tono segun la aplicacion en foco mediante la linea `App: <AppName>` en el prompt.
- Preservacion de identificadores de codigo y terminos tecnicos gracias al vocabulario podado con tokens de codigo.
- Manejo de listas dictadas y de casos de passthrough sin cambios (no-op) y de cancelaciones completas de enunciado.
- Generacion de texto en ingles dentro del marco ChatML; no es un modelo conversacional de proposito general.
- No dispone de vision, audio ni tool calling / function calling documentados.
- El modo de pensamiento esta desactivado por diseno (etiquetas think vacias en el formato de prompt).

## Casos de uso

- Integracion en herramientas de dictado local (como Onda): el modelo limpia la salida cruda del ASR y devuelve texto listo para pegar en el campo activo, con 50 ms de latencia mediana y 294 MiB de disco, lo que lo hace viable en portatiles y equipos sin GPU.
- Teletrabajo y asistentes personales en macOS: al usar Metal y estar empaquetado en GGUF, puede servirse desde llama.cpp en Apple Silicon y usarse como paso intermedio entre el reconocedor de voz y el portapapeles.
- Dictado de correos y mensajes: convierte "arroba", direcciones de correo y URLs habladas en formato correcto y respeta el tono segun la aplicacion (por ejemplo, un cliente de correo frente a un chat).
- Dictado de comandos de terminal: el vocabulario incluye tokens de codigo y el modelo reconoce comandos dictados, lo que permite dictar lineas de shell en una aplicacion como Terminal identificada en el prompt.
- Creacion de notas y actas de reunion: el modelo elimina muletillas y autocorrecciones de transcripciones largas, produciendo listas y fechas formateadas sin añadir una sola palabra que el hablante no haya dicho.
- Posprocesado en pipelines de transcripcion por lotes: al ser un GGUF pequeno de generacion de texto, puede ejecutarse en CPU en serie para limpiar cientos de transcripciones sin coste por token frente a un modelo en la nube (el propio autor compara con `deepseek-flash` en la nube, 617 ms de latencia).
- Prototipado de asistentes de voz sobre terminales con recursos limitados: el poda de vocabulario y la cuantizacion Q4_K_M reducen memoria de forma notable respecto al Qwen3-0.6B original.

## Benchmarks y rendimiento

Evaluacion publicada por el autor en el benchmark de Onda de 189 casos de limpieza de dictado en ingles, repartidos en 14 categorias (muletillas, autocorrecciones, listas, puntuacion, numeros, URLs, correos y comandos hablados, comandos de terminal, identificadores de codigo, tono segun aplicacion, cancelaciones completas y passthrough), ejecutado en Apple M4 Pro (Metal):

| Modelo | Tamano | Aciertos | Word F1 | Recall | Latencia p50 / p95 |
|---|---:|---:|---:|---:|---:|
| Onda Cleanup 0.6B (Q4_K_M) | 294,3 MiB | 178 / 189 (94,2 %) | 0,988 | 0,993 | 50 ms / 110 ms |
| Coot Scribe 0.8B (Q4_K_M) | 509,9 MiB | 134 / 189 (70,9 %) | 0,897 | 0,929 | 100 ms / 196 ms |
| deepseek-flash (profesor en la nube) | — | 178 / 189 (94,2 %) | 0,976 | 0,979 | 617 ms / — |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores son de evaluacion interna del autor, no de terceros, y la muestra es de 189 casos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: alrededor de 300-400 MB solo para los pesos en Q4_K_M; con la cache KV y el contexto activo, el consumo total sera de unos cientos de MB, aunque el valor exacto depende de la longitud de contexto configurada (no publicada).
- Cabe en GPU de consumo: si, en cualquier GPU con 1 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4090). Tambien se ejecuta en CPU y en Apple Silicon mediante Metal; el autor reporta 50 ms p50 y 110 ms p95 en un Apple M4 Pro.
- Opciones de despliegue: llama.cpp (formato nativo del fichero), Ollama, servidores compatibles con endpoints (la etiqueta `endpoints_compatible` aparece en el Hub) y TGI si admite GGUF. vLLM no consume GGUF directamente salvo mediante conversores.
- Latencia y throughput: solo se conoce la latencia publicada en el benchmark (50 ms p50, 110 ms p95 en M4 Pro); no hay datos de tokens por segundo ni de latencia en CPU x86.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el benchmark de limpieza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Onda Cleanup 0.6B (este modelo) | 493,7 M | No disponible | 94,2 % aciertos, F1 0,988 | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| Coot Scribe 0.8B (Q4_K_M) | No disponible en detalle | No disponible | 70,9 % aciertos, F1 0,897 | No disponible | 509,9 MiB, usado como alternativa en la misma herramienta |
| deepseek-flash (profesor en la nube) | No disponible | No disponible | 94,2 % aciertos, F1 0,976 | No disponible | API en la nube, 617 ms p50 |
| Qwen/Qwen3-0.6B (modelo base) | 0,6 B | No disponible | No disponible para dictado | Apache 2.0 | Pesos originales en Hugging Face |

La comparacion relevante es con el modelo base Qwen/Qwen3-0.6B: Onda Cleanup conserva la arquitectura, reduce el vocabulario y sacrifica generalidad a cambio de especializacion y velocidad en dictado. Frente a Coot Scribe 0.8B, el modelo objeto de esta ficha obtiene mas aciertos (94,2 % frente a 70,9 %) y una latencia mediana la mitad de larga, con un fichero un 42 % mas pequeño. Frente al profesor en la nube `deepseek-flash`, iguala en aciertos y supera en Word F1 y latencia local.

## Limitaciones y advertencias

- Especializacion estrecha: esta afinado exclusivamente para limpieza de dictado en ingles; no es un asistente general ni debe usarse para preguntas y respuestas generales.
- Poda de vocabulario a 51.968 tokens: pierde cobertura de otros idiomas y de tokens raros fuera del ingles, digitos, puntuacion y codigo comun.
- Idioma unico: solo ingles. El proyecto y la model card declaran `language: en`.
- Sin validacion externa: el benchmark es interno del autor, con 189 casos y sin publicacion de terceros; las cifras de acierto y latencia deben tomarse como orientativas.
- Modo de pensamiento desactivado por diseno: las etiquetas think deben ir vacias en el prompt; si se usa el modelo sin ese formato, el comportamiento puede degradarse.
- Riesgo de alucinacion en dictados ambiguos o muy cortos, aunque el entrenamiento esta orientado a passthrough sin cambios en esos casos; no hay datos publicados de tasas de error fuera de las 14 categorias del benchmark.
- Restricciones de licencia: Apache 2.0 permite uso comercial, con obligacion de conservar avisos y atribuir el modelo base Qwen/Qwen3-0.6B (Copyright 2024 Alibaba Cloud). Las etiquetas sinteticas se generaron en parte con `deepseek-flash`.
- Contexto maximo no publicado: no se debe asumir una ventana larga para dictados muy extensos; conviene trocear las transcripciones.
- Adopcion nula en el momento de la consulta: 0 descargas y 0 likes, sin revision por la comunidad, por lo que no hay evidencia de estabilidad en produccion fuera del entorno del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rselbach/onda-cleanup-qwen3-0.6b
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del proyecto Onda: https://github.com/rselbach/onda
- Referencia a llama.cpp (formato GGUF): https://github.com/ggerganov/llama.cpp
