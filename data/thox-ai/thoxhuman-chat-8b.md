# Thox-ai/ThoxHuman-Chat-8B

## Resumen

ThoxHuman-Chat-8B es un empaquetado del modelo Qwen/Qwen3-8B publicado por Thox-ai para su familia DigitalHuman. No se trata de un ajuste fino: los pesos son los de Qwen3-8B (arquitectura transformer densa de aproximadamente 8.200 millones de parametros activos) y THOX solo anade un perfil de sistema de agente y un Knowledge Pack versionado (v0.1), segun indica la propia model card. El repositorio contiene Modelfile, manifiesto y Knowledge Pack, mientras que el modelo ejecutable se distribuye en Ollama como `Thox-ai/thoxhuman-chat-8b` en cuantizacion Q4_K_M (5,23 GB, SHA256 `a3de86cd1c132c82…`).

El perfil de aplicacion es el de "tier de conversacion" dentro de una oferta orientada a dispositivos: la model card documenta el despliegue en ThoxMini (Allwinner A733 con 12 GB de RAM) y ThoxClip (Allwinner A733 + XIAO ESP32-S3 Sense), con 32.768 tokens de contexto y un pico de RAM medido de 10.028 MB en cuantizacion Q4_K_M. Es relevante para desarrolladores porque el modelo es un caso de estudio de empaquetado local-first sobre pesos Qwen3-8B maduros, con licencia Apache 2.0 y evaluacion publicada (GSM8K 89,3 %, MATH niveles 1-4 73,3 %, ARC-Challenge 92,7 %).

Conviene leer el repo con cautela: la propia ficha advierte de que THOX no entreno los pesos, comparte archivo con `Thox-ai/thoxmeshgroup-federated-8b`, y las metricas proceden de una unica ejecucion sobre 150 items por conjunto, con una barra de error declarada de ±4 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B) |
| Parametros totales | ~8.200 millones (Qwen3-8B; no se detalla en la card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado para dispositivos THOX); contexto nativo de Qwen3-8B no confirmado en la card |
| Tipos de cuantizacion | Q4_K_M (5,23 GB / 5.225.374.496 B) |
| Idiomas soportados | en (ingles declarado en la card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (distribuido y ejecutable via Ollama y llama.cpp) |

Otros datos de la model card: fecha de creacion 2026-11-01, actualizacion 2026-12-14, tamano de repo 0,0 GB (solo aloja el empaquetado), pipeline `text-generation`, modelo base `Qwen/Qwen3-8B`, y referencia a unidad de procesamiento Allwinner A733 con 12 GB de RAM para ThoxMini y ThoxClip.

## Arquitectura y entrenamiento

ThoxHuman-Chat-8B reutiliza integramente los pesos de Qwen3-8B, un transformer autoregresivo denso del linaje Qwen3 con decodificacion autoregresiva estandar y soporte de etiquetas think activado en las pruebas (la card indica "thinking on" en la evaluacion). Sobre esos pesos, THOX superpone un system prompt de persona de agente, ajustes de generacion y un Knowledge Pack v0.1; la card insiste en que no hubo entrenamiento por parte de THOX ("THOX did not train these weights") y describe el release como "packaging only".

No se detallan en la informacion disponible cifras de entrenamiento del base (tokens, composicion del corpus, fases de RLHF/DPO). La evaluacion publicada indica que la ejecucion se realizo con un system prompt plano, sustituyendo la persona propia de la pagina, para medir pesos, plantilla y ajustes; no existe columna de base comparada ("base not evaluated yet").

## Capacidades

- Generacion de texto en ingles y razonamiento multietapa con modo de pensamiento (etiquetas think) activado en la evaluacion publicada.
- Matematicas: 89,3 % en GSM8K y 73,3 % en MATH niveles 1-4 segun la evaluacion de THOX.
- Razonamiento cientifico y de sentido comun: 92,7 % en ARC-Challenge.
- Function calling / tool calling: 100 % de llamadas nativas generadas en 146 prompts retenidos; 52,7 % de coincidencia exacta en los argumentos; 100 % de abstención cuando ningun tool ofrecido aplica.
- Perfil de conversacion "digital human": incluye persona sintetica explicita y perfil de sistema de agente, con Knowledge Pack v0.1 para anclaje de respuestas (grounding).
- Ejecucion local-first y on-device via llama.cpp y Ollama; la card etiqueta el modelo con `agents`, `thoxagent` y `agents`-oriented.
- Soporte multilingue: solo ingles declarado; no hay evidencia de capacidades multilingues.

## Casos de uso

- Conversacion digital-human en dispositivos dedicados: ThoxMini y ThoxClip lo ejecutan en Q4_K_M con contexto de 32.768 tokens y un pico de 10.028 MB de RAM, lo que permite mantener conversaciones multi-turno con historial extenso sin salir del dispositivo.
- Agentes locales con function calling: el 100 % de llamadas nativas en 146 prompts retenidos y el 100 % de abstención cuando no hay tool adecuado lo hacen util para orquestar herramientas del propio dispositivo (sensores, archivos, APIs locales) evitando invocaciones erroneas.
- Asistente matematica y razonamiento explicado: con 89,3 % en GSM8K y 73,3 % en MATH L1-4, sirve para resolver problemas paso a paso con modo de pensamiento en un portatil o incluso en un SBC compatible con Ollama.
- Tutoria y preguntas de ciencias: 92,7 % en ARC-Challenge permite usarlo en aplicaciones educativas de ciencias naturales que necesitan explicaciones mediadas por un Knowledge Pack.
- Anclaje a un corpus propio mediante Knowledge Pack: el empaquetado versionado (v0.1) documenta un grounding de 7/8 temas evaluados, de modo que THOX o un tercero pueden sustituir el Knowledge Pack por su documentacion interna sin reentrenar.
- Prototipado rapido con `ollama run Thox-ai/thoxhuman-chat-8b`: un solo comando descarga una unica GGUF de 5,23 GB y evita gestionar pesos safetensors o plantillas; adecuado para demos de producto con perfil de agente ya definido.
- Integracion en pipelines CI/CD de evaluacion: la model card publica semillas, juegos de 150 items y metricas de longitud media (1.032 tokens en GSM8K, 1.826 en MATH, 525 en ARC), lo que facilita construir un harness de regresion reproducible para comparar empaquetados.

## Benchmarks y rendimiento

Evaluacion "THOX standard" ejecutada el 2026-12-03 sobre el modelo publicado en Ollama (ollama 0.40.17), 150 items por conjunto, seed por item, thinking activado y system prompt plano. No hay datos de la base (`Qwen/Qwen3-8B`) todavia.

| Test | Base | ThoxHuman-Chat-8B |
|---|---|---|
| GSM8K accuracy | no medido | 89,3 % |
| MATH L1-4 accuracy | no medido | 73,3 % |
| ARC-Challenge accuracy | no medido | 92,7 % |
| Tool calls: native call made | no medido | 100,0 % |
| Tool calls: exact match | no medido | 52,7 % |
| No call when no tool fits | no medido | 100,0 % |
| GSM8K median reply tokens | no medido | 1.032 |
| MATH median reply tokens | no medido | 1.826 |
| ARC median reply tokens | no medido | 525 |

Otras medidas publicadas: 49,78 tok/s en generacion de texto largo (medido el 2026-11-01 en workstation con GPU), huella de 6,31 GB y grounding del Knowledge Pack en 7/8 temas. La card advierte de ±4 puntos de error con 150 items y ±7 con 50, y pide tratar numeros cercanos como empates.

## Requisitos de hardware

- Inferencia en cuantizacion Q4_K_M: archivo de 5,23 GB y pico de RAM medido de 10.028 MB con contexto de 32.768 tokens en dispositivo Allwinner A733 con 12 GB.
- Huella medida en workstation GPU: 6,31 GB (2026-11-01), en linea con una GGUF Q4_K_M de 8B cargada con overhead de runtime.
- Consumer GPU: cabe en tarjetas de 8 GB o mas en Q4_K_M; en 6 GB seria ajustado con el contexto completo de 32K. No se publican pruebas en modelos concretos de GPU mas alla de la workstation.
- Despliegue: Ollama (etiqueta `Thox-ai/thoxhuman-chat-8b:latest`) y llama.cpp, declarados en los tags; vLLM y TGI no aparecen en la informacion disponible.
- Throughput: 49,78 tok/s en texto largo en workstation GPU. No se publica throughput para ThoxMini ni para ThoxClip.
- Dispositivos THOX: ThoxMini (Allwinner A733, 12 GB) y ThoxClip (Allwinner A733 + XIAO ESP32-S3 Sense, 12 GB), ambos con Q4_K_M y contexto de 32.768.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Distribucion |
|---|---|---|---|---|---|
| ThoxHuman-Chat-8B | ~8B (Qwen3-8B) | 32.768 (configurado THOX) | GSM8K 89,3 %, MATH L1-4 73,3 %, ARC-C 92,7 % | Apache 2.0 | GGUF en Ollama (5,23 GB) |
| `Thox-ai/thoxmeshgroup-federated-8b` | ~8B (mismo archivo) | 32.768 (configurado THOX) | Las mismas metricas (SHA256 compartido) | Apache 2.0 | GGUF en Ollama |
| Qwen/Qwen3-8B (base) | ~8B | no disponible en la informacion | No evaluado en la comparativa THOX | Apache 2.0 | safetensors y derivados |

No se han aportado datos de otros modelos comparables en la informacion disponible; la unica comparativa publicada es la del propio modelo consigo mismo en dos empaquetados que sirven exactamente el mismo archivo de pesos.

## Limitaciones y advertencias

- No es un modelo entrenado: THOX declara explicitamente que no ha entrenado los pesos; cualquier mejora de persona o anclaje depende del system prompt y del Knowledge Pack, no de capacidades nuevas del modelo.
- Riesgo de alucinacion propio de un modelo de 8B en Q4_K_M y con conocimiento limitado al corpus del Knowledge Pack v0.1 (grounding medido en 7/8 temas, no en todos).
- La evaluacion proviene de una unica ejecucion, con 150 items por conjunto y barra de error declarada de ±4 puntos; los datos de la base Qwen3-8B no se midieron, por lo que no hay evidencia de ganancia frente al upstream.
- Exact match en tool calling del 52,7 %: el modelo llama a herramientas de forma fiable, pero los argumentos solo son exactos en la mitad de las pruebas, lo que exige validacion y reintentos en produccion.
- Idioma: solo ingles declarado. No hay evidencia de rendimiento en castellano y el Knowledge Pack se entrega en ingles.
- El repositorio de Hugging Face no contiene pesos (0,0 GB): quien lo consuma desde este repo no obtendra un modelo ejecutable sin acudir a Ollama.
- Las cifras de rendimiento en dispositivo (ThoxMini, ThoxClip) se presentan como pico de RAM; no se publica latencia ni tokens por segundo en hardware ARM.
- Licencia Apache 2.0 en el empaquetado; no se detallan terminos adicionales del Knowledge Pack v0.1 en la informacion disponible.
- La model card original menciona etiquetas think; la evaluacion las tuvo activadas, por lo que los tiempos de respuesta incluyen tokens de razonamiento (medianas de 1.032 y 1.826 tokens en matematica).

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxHuman-Chat-8B
- Ollama (modelo ejecutable): https://ollama.com/Thox-ai/thoxhuman-chat-8b
- Empaquetado hermano (mismo archivo de pesos): https://ollama.com/Thox-ai/thoxmeshgroup-federated-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Badges: https://huggingface.co/Thox-ai/ThoxHuman-Chat-8B/resolve/main/assets/thoxhuman-chat-8b-badges.png
- Diagrama de stack: https://huggingface.co/Thox-ai/ThoxHuman-Chat-8B/resolve/main/assets/thoxhuman-chat-8b-stack.png
- Diagrama de dispositivos: https://huggingface.co/Thox-ai/ThoxHuman-Chat-8B/resolve/main/assets/devices.png
- Grafica de precision: https://huggingface.co/Thox-ai/ThoxHuman-Chat-8B/resolve/main/assets/thoxhuman-chat-8b-accuracy.png
- Grafica de tool calling: https://huggingface.co/Thox-ai/ThoxHuman-Chat-8B/resolve/main/assets/thoxhuman-chat-8b-tools.png
- Grafica de longitud de respuesta: https://huggingface.co/Thox-ai/ThoxHuman-Chat-8B/resolve/main/assets/thoxhuman-chat-8b-tokens.png
