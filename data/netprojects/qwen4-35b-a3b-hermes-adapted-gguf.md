# netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF

## Resumen

`netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF` es una coleccion de ficheros GGUF cuantizados del modelo Qwen4-35B-A3B con el adaptador Hermes de Harness Hub fusionado en los pesos. El modelo base es un transformer MoE de Qwen con 35.000 millones de parametros nominales y 3.000 millones activos por token (de ahi la nomenclatura A3B), y el adaptador ajusta su comportamiento para funcionar como cerebro del agente Hermes (NousResearch) en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`).

La relevancia de esta publicacion es practica: elimina la necesidad de cargar un adaptador LoRA por separado y ofrece variantes desde Q2_K (25,2 GB) hasta Q8_0 (60,0 GB), ademas de una proyeccion multimodal BF16 (`mmproj`) para entrada de imagen. Segun el autor del adaptador, el ajuste reduce entre un 24 % y un 29 % los tokens de salida por intento resuelto en SWE-bench Pro con una precision dentro de 3 puntos del modelo base, y entre un 12 % y un 38 % en Terminal-Bench 2.1, lo que abarata y acelera cargas agenticas de codigo.

El propietario del repositorio es el usuario `netprojects`, que publica builds propios de cuantizacion con metodologia LayerFit e `imatrix`. El repo acumula 21.485 descargas y 405,8 GB de tamano total. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con modulo de vision para entrada de imagen y pesos MTP incluidos en la revision del modelo base |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (denominacion comercial 35B-A3B del modelo base) |
| Parametros activos | 3B (denominacion A3B del modelo base; no se detalla el reparto exacto de expertos en la informacion disponible) |
| Longitud de contexto | No especificada en la model card; el ejemplo de ejecucion usa `-c 32768` y las mediciones de memoria se hacen con 16K |
| Tipos de cuantizacion | Q2_K, LayerFit-Q2_K_XL, LayerFit-Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0; vision en BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`) |
| Idiomas soportados | No disponible (la evaluacion KL se hizo sobre texto en cinco idiomas, sin detallar cuales) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj` separado para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de Qwen (familia Qwen4), con 35.000 millones de parametros nominales y 3.000 millones activos por token segun la nomenclatura A3B. El repositorio incluye tambien el modulo de vision en un fichero `mmproj` BF16 independiente, generado a partir de los pesos de vision originales de Qwen; el adaptador Hermes no modifica esa parte, por lo que el fichero de vision es el mismo que el del repo `netprojects/Qwen4-35B-A3B-GGUF`.

El adaptador de Harness Hub (`harness-hub/Qwen4-35B-A3B-hermes-adapted`, revision `0f0d0679`) fue fusionado sobre los pesos BF16 de `Qwen/Qwen4-35B-A3B` (revision `e45bb952`, con los pesos MTP actualizados) mediante la formula W + (alpha/r)·B·A en float32, aplicada a las 40 proyecciones de atencion que entrena. El ajuste se orienta a convertir el modelo en la capa de razonamiento del agente Hermes con tres niveles de esfuerzo (`low`, `high`, `xhigh`) configurables por peticion via `chat_template_kwargs`.

Las cuantizaciones se midieron con llama.cpp b12974. El autor publica divergencia KL media frente al BF16 fusionado sobre 49 ventanas de 512 tokens en cinco idiomas y 8 dominios: 0,057 para Q4_K_M, 0,094 para LayerFit-Q3_K_XL y 0,154 para LayerFit-Q2_K_XL. No se detalla el dataset de entrenamiento del modelo base ni del adaptador (numero de tokens, composicion, uso de RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno en llama.cpp y servidores compatibles.
- Razonamiento con esfuerzo configurable por peticion (`low`, `high`, `xhigh`), pensado para agentes.
- Tool calling / function calling: cada fichero paso una prueba de llama-server con una llamada a herramienta y devolucion del resultado.
- Entrada multimodal de imagen mediante `--mmproj mmproj-Qwen4-35B-A3B-BF16.gguf`; se verifico con dos imagenes distintas y una pregunta solo de texto.
- Flujos agenticos de varios pasos orientados a tareas de codigo (SWE-bench Pro, Terminal-Bench 2.1) segun los datos del autor del adaptador.
- Capacidades matematicas basicas: 48 de 50 respuestas correctas en GSM8K para Q4_K_M.
- Multilingue: la evaluacion KL usa texto en cinco idiomas, pero no se publica la lista concreta.

## Casos de uso

- Agentes de resolucion de incidencias en repositorios: el adaptador esta calibrado para el agente Hermes y reduce entre un 24 % y un 29 % los tokens de salida por intento resuelto en SWE-bench Pro, lo que abararta la ejecucion en bucles largos de parcheo de codigo.
- Automatizacion de tareas de terminal: los datos de Terminal-Bench 2.1 con menos tokens de salida (12-38 %) lo hacen adecuado para ejecutar comandos iterativos con presupuesto de contexto acotado.
- Asistentes conversacionales locales: al ser GGUF compatible con llama.cpp y `--lazy-mode on`, puede desplegarse en un Mac de 24 GB (Q2_K) o 32 GB (LayerFit-Q2_K_XL / Q3_K_XL) para un asistente de escritorio con contexto de 16K-32K.
- Revision de capturas y documentos tecnicos: la variante con `mmproj` BF16 anade unos 1 GB de memoria y permite preguntas sobre imagenes combinadas con texto en la misma conversacion.
- Pipelines de codigo con function calling: las pruebas de llama-server con devolucion de resultado de herramienta permiten integrarlo en orquestadores tipo agent loop con herramientas externas.
- Servidor de inferencia self-hosting detras de API compatible: la etiqueta `endpoints_compatible` y la ejecucion via `llama-server` facilitan su colocacion detras de un gateway propio en una GPU de 24-48 GB con Q4_K_M o Q4_K_XL.
- Clasificacion o resumen de texto con requisitos de minima huella: con Q2_K (25,2 GB en disco, 15 GB de pico con 16K de contexto) puede ejecutarse en equipos modestos para tareas no criticas de precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado en la informacion disponible. El autor del adaptador reporta cifras medidas sobre el modelo BF16 sin cuantizar, bajo el marco Hermes; `netprojects` indica explicitamente que no ha evaluado los ficheros GGUF en esas tareas.

| Tarea | Esfuerzo | Cambio de precision | Cambio en tokens de salida |
|---|---|---|---|
| SWE-bench Pro | low | +2,6 puntos | −24 % a −29 % por intento resuelto |
| SWE-bench Pro | high | +2,6 puntos | −24 % a −29 % por intento resuelto |
| SWE-bench Pro | xhigh | −0,7 puntos | −24 % a −29 % por intento resuelto |
| Terminal-Bench 2.1 | low | −1,0 puntos | −12 % a −38 % |
| Terminal-Bench 2.1 | high | −5,0 puntos | −12 % a −38 % |
| Terminal-Bench 2.1 | xhigh | −1,5 puntos | −12 % a −38 % |

| Metrica medida por `netprojects` | Q2_K | LayerFit-Q2_K_XL | LayerFit-Q3_K_XL | Q4_K_M | Q4_K_XL | Q6_K | Q8_0 |
|---|---|---|---|---|---|---|---|
| Tamano en disco | 25,2 GB | 28,0 GB | 30,9 GB | 35,2 GB | 38,8 GB | 51,3 GB | 60,0 GB |
| KL frente a BF16 | no disponible | 0,154 | 0,094 | 0,057 | no disponible | no disponible | no disponible |
| Aciertos GSM8K (sobre 50) | no disponible | no disponible | no disponible | 48 | no disponible | no disponible | no disponible |
| Memoria pico (contexto 16K) | 15 GB | 18 GB | 20 GB | 24 GB | 25 GB | 30 GB | 38 GB |

Las cifras de KL corresponden a 49 ventanas de 512 tokens en cinco idiomas y 8 dominios, medidas con llama.cpp b12974. El test GSM8K de 50 preguntas es reducido: el autor advierte que una diferencia de una o dos respuestas no es significativa.

## Requisitos de hardware

- VRAM/RAM para inferencia (pico con contexto de 16K segun el autor, en macOS con `--lazy-mode on` y la tabla de n-gramas en SSD): Q2_K 15 GB, LayerFit-Q2_K_XL 18 GB, LayerFit-Q3_K_XL 20 GB, Q4_K_M 24 GB, Q4_K_XL 25 GB, Q6_K 30 GB, Q8_0 38 GB. El fichero `mmproj` BF16 anade aproximadamente 1 GB.
- Equipos consumer validados por el autor: Mac de 24 GB (Q2_K), Mac de 32 GB (LayerFit-Q2_K_XL y LayerFit-Q3_K_XL), Mac de 48 GB (Q4_K_M, Q4_K_XL recomendado, Q6_K) y Mac de 64 GB (Q8_0).
- GPU dedicadas: no se publica ningun dato de VRAM en CUDA ni recomendaciones de A100, H100 o RTX 4090 en la informacion disponible. Con los tamanos de fichero, Q4_K_M y Q4_K_XL encajarian en una GPU de 24-48 GB, pero es una estimacion no verificada por el autor.
- Opciones de despliegue: llama.cpp con soporte para Qwen4 (el autor uso b12974), `llama-server` y aplicaciones construidas sobre llama.cpp. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Parametros de ejecucion recomendados: `--jinja --lazy-mode on -ngl 99 -c 32768` para el contexto; `--mmproj` para vision; `"chat_template_kwargs": {"reasoning_effort": "low"|"high"|"xhigh"}` para el nivel de razonamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hermes-adapted (Layered GGUF, este repo) | 35B nominales, 3B activos | No especificado (ejemplo a 32K) | −24 % a −29 % tokens en SWE-bench Pro; −12 % a −38 % en Terminal-Bench 2.1 frente al base | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, 3B activos | No disponible | Referencia sin adaptador: precision superior en 3 de 6 celdas evaluadas (+2,6 en low/high de SWE-bench Pro; −1,0 / −5,0 / −1,5 en Terminal-Bench 2.1) | Apache 2.0 (según el fichero LICENSE enlazado en la model card, no verificado en la informacion disponible) | Safetensors BF16, GGUF via netprojects/Qwen4-35B-A3B-GGUF |
| harness-hub/Qwen4-35B-A3B-hermes-adapted (adaptador sin fusionar) | 35B nominales, 3B activos + adaptador LoRA | No disponible | Mismas cifras que el modelo fusionado; requiere cargar el adaptador aparte | Apache 2.0 (según la model card) | Pesos del repo base + adaptador |
| Alternativas de otros fabricantes de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a las variantes del propio linaje Qwen4-35B-A3B presentes en la informacion proporcionada; no se han aportado datos de modelos de terceros con los que contrastar.

## Limitaciones y advertencias

- El autor del repositorio declara explicitamente que no ha medido los ficheros cuantizados en SWE-bench Pro ni Terminal-Bench 2.1: las mejoras de tokens se refieren al modelo BF16 sin cuantizar.
- Las metricas de calidad de cuantizacion solo cubren tres ficheros (LayerFit-Q2_K_XL, LayerFit-Q3_K_XL y Q4_K_M) y el test matematico es de 50 preguntas, insuficiente para distinguir diferencias de una o dos respuestas.
- Los datos de memoria pico estan medidos en macOS con `--lazy-mode on` y la tabla de n-gramas en SSD; en Linux o Windows sin esa modalidad el consumo puede acercarse al tamano del fichero.
- El modelo base es un MoE con 35.000 millones de parametros totales; el repo completo ocupa 405,8 GB, por lo que el espacio en disco y el ancho de banda de lectura del SSD condicionan la velocidad.
- No se detallan sesgos conocidos, composicion del dataset de entrenamiento ni tasas de alucinacion.
- No se especifica la lista de idiomas soportados; la evaluacion KL usa cinco idiomas sin nominarlos.
- En Terminal-Bench 2.1 el adaptador pierde precision en los tres niveles (−1,0, −5,0 y −1,5 puntos), con la caida mas marcada en `high`.
- La licencia Apache 2.0 se declara en el repositorio y apunta a un fichero `LICENSE`, pero no se acredita en la informacion disponible que los pesos del modelo base de Qwen compartan esa misma licencia.
- Las etiquetas de plantilla de chat y el comportamiento de razonamiento dependen de `--jinja` y del soporte de Qwen4 en la build de llama.cpp; versiones anteriores de llama.cpp no reconocen la arquitectura.
- El propietario del repositorio (`netprojects`) es un tercero que ya habia publicado con anterioridad alertas de seguridad sobre alguno de sus modelos en el Hub; en este repositorio no se menciona ningun aviso de ese tipo, pero conviene revisar el repo antes de desplegarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Fichero de vision: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF/blob/main/mmproj-Qwen4-35B-A3B-BF16.gguf
- Fichero Q2_K: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF/blob/main/Qwen4-35B-A3B-hermes-adapted-Q2_K.gguf
- Fichero LayerFit-Q2_K_XL: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF/blob/main/Qwen4-35B-A3B-hermes-adapted-LayerFit-Q2_K_XL.gguf
- Fichero LayerFit-Q3_K_XL: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF/blob/main/Qwen4-35B-A3B-hermes-adapted-LayerFit-Q3_K_XL.gguf
- Fichero Q4_K_M: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF/blob/main/Qwen4-35B-A3B-hermes-adapted-Q4_K_M.gguf
- Fichero Q4_K_XL: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF/blob/main/Qwen4-35B-A3B-hermes-adapted-Q4_K_XL.gguf
- Fichero Q5_K_M: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF/blob/main/Qwen4-35B-A3B-hermes-adapted-Q5_K_M.gguf
- Fichero Q6_K: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF/blob/main/Qwen4-35B-A3B-hermes-adapted-Q6_K.gguf
- Fichero Q8_0: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF/blob/main/Qwen4-35B-A3B-hermes-adapted-Q8_0.gguf
- Rama de versiones antiguas: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF/tree/older-files
- Adaptador Hermes: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo GGUF del modelo base: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Agente Hermes: https://github.com/NousResearch/hermes-agent
