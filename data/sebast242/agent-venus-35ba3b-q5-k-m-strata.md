# sebast242/Agent-Venus-35BA3B-Q5-K-M-STRATA

## Resumen

Agent-Venus-35BA3B-Q5-K-M-STRATA es un paquete GGUF cuantizado (Q5_K_M) que empaqueta una variante del modelo Agent-Venus, identificado por su autor (sebast242) con el ecosistema Qwen4 y la configuracion 35B-A3B: 35.000 millones de parametros totales con unos 3.000 millones activos, lo que indica una arquitectura de mezcla de expertos (MoE). El paquete esta disenado para su ejecucion local en Windows mediante el stack Strata (ShaetherLm), e incluye perfiles diferenciados de texto y de vision.

El valor principal de esta ficha no es el modelo en si, sino que el autor publica un kit de despliegue para Windows/CUDA con instrucciones reproducibles, un perfil de vision que ejecuta el codificador de imagenes BF16 en CPU para liberar VRAM, y metricas de una sesion real sobre una GPU de consumo (RTX 5070 Ti con 16 GB de VRAM y 32 GB de RAM). Las mediciones reportadas alcanzan 91,3 tok/s de generacion promedio y 747,8 tok/s de lectura de prompt en picos, con una ventana de contexto configurada de hasta 138.240 tokens.

Es relevante ahora para desarrolladores que quieran ejecutar un modelo de agentes con capacidades de razonamiento y lectura de imagenes en hardware local de gama alta para consumidor, evitando enviar imagenes a servicios en la nube. Hay que tener en cuenta que se trata de un empaquetado de tercera parte con informacion de licencia e idiomas no declarada en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida del sufijo 35B-A3B; arquitectura base concreta no disponible |
| Parametros totales | 35.000 millones (35B) segun la model card |
| Parametros activos | 3.000 millones (3B) segun la model card |
| Longitud de contexto | 65.536 tokens en el perfil Vision; 133.120 en el perfil de texto; ventana configurada manualmente de hasta 138.240 tokens en sesion |
| Tipos de cuantizacion | Q5_K_M (GGUF); KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (empaquetado en kits de Windows; no se publican pesos safetensors en este repo) |

## Arquitectura y entrenamiento

La model card describe un modelo de mezcla de expertos con 35B parametros totales y 3B activos, consistente con una familia Qwen4-35B-A3B, mas un codificador de imagenes BF16 que se ejecuta en CPU con 4 hilos y consume 512 tokens de imagen. La integracion de vision es de tipo image-text-to-text, con el modelo generativo operando sobre los embeddings emitidos por el proyector. No se especifica si la atencion es estandar o hibrida, ni detalles de la capa de atencion, decodificacion especulativa o mecanismos de linear attention.

No hay informacion disponible en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineamiento, ni sobre procesos de destilacion. El autor menciona que el perfil usa razonamiento "High" o "XHigh" (posiblemente un modo de pensamiento controlable por parametro de generacion), sin detallar el mecanismo subyacente. Tampoco se documenta el proceso de cuantizacion Q5_K_M aplicado (quien lo realizo, con que herramienta, ni metricas de perplexity).

## Capacidades

- Generacion de texto, con soporte para razonamiento de tipo "thinking" mediante etiquetas think y niveles de esfuerzo (High, XHigh) configurables en el stack Strata.
- Lectura de imagenes y texto en imagenes (image-text-to-text) mediante el perfil Vision; en una prueba con una imagen 800x480 el modelo devolvio coordenadas de pixel de un boton.
- Uso de herramientas y agentes: la model card incluye tags de tool-use y ai-agents, y el ecosistema ShaetherLm integra un "Agent Desktop" que permite al modelo inspeccionar, hacer clic, hacer scroll o escribir sobre una ventana autorizada.
- Conversaciones largas soportadas de forma explicita: perfil Text con 133.120 tokens de contexto, y perfil Vision con 65.536 (ampliable a 138.240 en configuracion manual).
- Integracion con API local compatible con OpenAI en `http://127.0.0.1:8200/v1` (perfil Vision) y `http://127.0.0.1:8199/v1` (perfil texto).
- Capacidad multiplataforma de idioma no documentada; no hay evidencia publicada de rendimiento multilingue.

## Casos de uso

- Asistente de codigo en local: ejecutar el modelo via API OpenAI-compatible del stack Strata y conectarlo a editores o CLI de agentes; la ventana de 65K-133K tokens permite incluir archivos de proyecto completos y mantener contexto entre iteraciones.
- Automatizacion de escritorio asistida: usar el perfil Vision junto al Agent Desktop de ShaetherLm para que el modelo inspeccione una ventana autorizada, haga clic, escriba o haga scroll, util en pruebas de interfaz o automatizacion de tareas repetitivas en Windows.
- Analisis de capturas y documentacion: enviar capturas de pantalla o imagenes de diagramas a traves de la API local para resumirlos o extraer texto y coordenadas, manteniendo los datos en la maquina y sin envio a la nube.
- Chat multi-turno con memoria larga: soportar sesiones con hasta 138.240 tokens en contexto, adecuado para asistentes tecnicos que acumulan historial extenso sin reentrenamiento.
- Prototipado de agentes con tool calling: validar cadenas de razonamiento multi-paso y llamadas a funciones en un entorno local antes de pasar a despliegues en la nube; el bajo numero de parametros activos (3B) favorece la latencia en agentes con muchas iteraciones.
- Evaluacion comparativa de cuantizacion: usar el paquete Q5_K_M como referencia reproducible en una GPU de 16 GB para medir degradacion frente a otras cuantizaciones del mismo modelo base (no incluidas en este repo).
- Entornos con requisitos de privacidad: al mantener la inferencia local (sin llamadas a Groq cuando "Read images" esta activado), encaja en flujos con politicas estrictas sobre datos sensibles en imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas son de una sesion real de inferencia sobre Windows 11, RTX 5070 Ti (16 GB) con 32 GB de RAM, motor 0.1.97/Strata 0.2.45, razonamiento XHigh y reutilizacion intensiva de cache de prompt:

| Metrica | Valor |
|---|---|
| Lectura de prompt (pico en vivo) | 747,8 tok/s |
| Lectura de prompt (media de 22 peticiones completadas) | 487,9 tok/s (65.327 tokens nuevos en 133,883 s) |
| Generacion (media de la sesion) | 91,3 tok/s |
| Generacion (ultimas cinco peticiones) | 70,2 - 97,0 tok/s |
| Contexto activo durante la sesion | 75.190 / 138.240 tokens |
| VRAM usada | 15,7 / 15,9 GiB |
| RAM total usada | 27,6 / 31,9 GiB |
| Prueba de vision (boton azul en 800x480) | coordenadas (590, 160) correctas; 79 tok/s en esa peticion |

Estas cifras provienen de una unica sesion del autor y no constituyen un benchmark estandarizado.

## Requisitos de hardware

- VRAM estimada: la sesion de referencia consume 15,7 GiB en el perfil Vision con Q5_K_M y KV int8; para un modelo MoE de 35B en Q5_K_M, el rango tipico de VRAM en inferencia seria entorno a 22-26 GB en pesos si no se aplica offload de expertos, por lo que el autor esta descargando parte del modelo a RAM (27,6 GB de 31,9 GB en la sesion real).
- GPU recomendadas: la unica verificada en la documentacion es la RTX 5070 Ti (16 GB). GPUs de 16 GB con buen ancho de banda (RTX 4080/4090, RTX 5080) deberian poder ejecutar el perfil Vision segun la misma estrategia de offload, aunque no se reportan mediciones. Para evitar offload total se recomienda hardware con 24-48 GB de VRAM (RTX 4090/5090, A6000, L40S, H100).
- Cabe en GPU de consumo: si, pero con presupuesto de RAM del sistema alto (32 GB verificado); no se recomienda en GPUs de 8-12 GB sin cuantizacion adicional.
- Opciones de despliegue: stack Strata (ShaetherLm 1.8.0) para Windows con CUDA, con `START.cmd` para API independiente; los GGUF Q5_K_M son, en principio, compatibles con llama.cpp/Ollama/LM Studio, pero el repo no documenta pruebas con esos motores.
- Latencia y throughput: 70-97 tok/s de generacion y hasta 747,8 tok/s de lectura de prompt en la sesion de referencia sobre RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agent-Venus 35BA3B Q5_K_M (este) | 35B totales / 3B activos | 65.536 (Vision), 133.120 (Text), hasta 138.240 configurable | no disponible | GGUF en Hugging Face; kit Strata en GitHub |
| Qwen3-30B-A3B | 30B totales / 3B activos | 32.768 nativo, ampliable | Apache 2.0 (segun Qwen3) | safetensors y GGUF oficiales |
| Qwen3-VL-30B-A3B | 30B totales / 3B activos | 32.768+ | Apache 2.0 (segun Qwen3-VL) | safetensors y GGUF oficiales |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32.768 | Apache 2.0 | safetensors y GGUF |

No hay datos de benchmarks de Agent-Venus 35BA3B que permitan comparar calidad de forma directa; la comparativa anterior se limita a la categoria y configuracion del modelo.

## Limitaciones y advertencias

- Es un empaquetado de tercera parte (sebast242) de un modelo base identificado como Qwen4-35B-A3B; la ficha de Hugging Face no declara licencia ni idiomas, lo que impide verificar permisos para uso comercial o redistribucion.
- Los pesos estan unicamente en formato GGUF Q5_K_M; no hay safetensors en este repo, lo que limita el uso en frameworks de entrenamiento o fine-tuning.
- Las metricas de rendimiento provienen de una unica sesion en un equipo concreto (RTX 5070 Ti + 32 GB RAM); no son reproducibles ni garantizan velocidades en otro hardware.
- La prueba de vision se realizo sobre una sola imagen 800x480; no hay evidencia de robustez en otras resoluciones, tipos de imagenes o idiomas.
- El kit de vision pesa aproximadamente 43,44 GB en instalacion limpia y requiere 115 GiB de SSD libre (o 1,67 GB y 5 GiB si se reutiliza el kit de texto previo).
- El perfil Vision en el kit recorta la ventana a 65.536 tokens frente a los 133.120 del perfil de texto; la ventana de 138.240 tokens usada en la sesion fue configuracion manual del autor.
- Riesgo de alucinacion no cuantificado; no hay resultados de benchmarks ni evaluaciones independientes que permitan estimarlo.
- El modo "Read images" debe activarse explicitamente para mantener la privacidad; desactivado, el stack envia imagenes a Groq via API en la nube.
- El Agent Desktop solo controla ventanas explicitamente autorizadas y es experimental (F8 revoca el acceso); no se garantiza estabilidad en automatizacion prolongada.
- Contexto largo (mas alla de 65K tokens) no verificado en calidad: aunque se soporte numericamente, no hay datos publicados sobre degradacion en tareas de recuperacion de informacion a esas distancias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sebast242/Agent-Venus-35BA3B-Q5-K-M-STRATA
- Repo de ShaetherLm (release 1.8.0): https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.8.0
- Guia de instalacion para Windows: https://github.com/sebast242-creator/Agent-Venus-35BA3B-Q5-K-M-Strata-for-Windows
- Space de demostracion: https://huggingface.co/spaces/sebast242/ShaetherLm
- Guia ilustrada en ingles: https://github.com/sebast242-creator/ShaetherLm/blob/main/ShaetherLm_V1.8.0_Guide_EN.pdf
- Guia en frances: https://github.com/sebast242-creator/ShaetherLm/blob/main/ShaetherLm_V1.8.0_Guide_FR.pdf
- SHA-256 del kit Vision: https://github.com/sebast242-creator/ShaetherLm/releases/download/1.8.0/ShaetherLm_Strata_Agent-Venus-35BA3B-Q5_K_M_VISION_Windows_Kit_v1.0.zip.sha
- Captura de la sesion de referencia: https://raw.githubusercontent.com/sebast242-creator/ShaetherLm/efc831f056f4915bf6d13d5b8f6a9a26da0674de/benchmarks/qwen4-35b/qwen4%20q5%20k%20m%20venus.png
