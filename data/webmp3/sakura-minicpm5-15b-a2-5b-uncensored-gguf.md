# webmp3/Sakura-MiniCPM5-15B-A2.5B-Uncensored-GGUF

## Resumen

Sakura-MiniCPM5-15B-A2.5B-Uncensored-GGUF es una cuantizacion GGUF de tipo comunitario del modelo MiniCPM5-15B-A2.5B-Uncensored, un ajuste fino sin censura (uncensored) del modelo openbmb/MiniCPM5-15B-A2.5B. La publica el usuario webmp3 en Hugging Face bajo licencia Apache 2.0 y esta pensada para ejecucion local en hardware de consumo mediante llama.cpp, Ollama o LM Studio, ya que reduce los pesos originales en bfloat16 (unos 30 GB) a ficheros de entre 5,6 GB y 10,7 GB segun la cuantizacion.

El modelo subyacente emplea una arquitectura de mezcla de expertos (MoE) identificada como `minicpm5_moe`, con 15.002.556.640 parametros totales y una activacion de aproximadamente 2.500 millones de parametros por token (de ahi el sufijo A2.5B). Esta relacion entre parametros totales y activos permite un coste de inferencia por token cercano al de un modelo denso de 2,5B, pero con la capacidad representacional de un modelo mucho mayor. Los idiomas declarados son ingles y chino.

La relevancia de esta publicacion es practica: ofrece cuatro niveles de cuantizacion K-quants con hashes SHA-256 verificables y una tabla de asignacion tarjeta/fichero, lo que facilita el despliegue en GPUs de 8, 12 y 16 GB. No obstante, el autor no aporta benchmarks de calidad, perplejidad ni pruebas en GPU real, por lo que la ficha debe leerse con esa cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `minicpm5_moe` (transformer con mezcla de expertos) |
| Parametros totales | 15.002.556.640 (15,0 B) |
| Parametros activos | aproximadamente 2,5 B por token (sufijo A2.5B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de servidor usa `-c 8192`) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M (GGUF); origen en bfloat16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (los originales del modelo base estan en safetensors, bfloat16) |

## Arquitectura y entrenamiento

La arquitectura declarada es `minicpm5_moe`: un transformer con capas de mezcla de expertos que reparte los 15.000 millones de parametros totales entre varios expertos, de los cuales solo se activa una fraccion por token, resultando en unos 2.500 millones de parametros activos. El modelo base es openbmb/MiniCPM5-15B-A2.5B, sobre el que webmp3 aplica un ajuste fino orientado a eliminar la censura (uncensored). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste fino.

El proceso de cuantizacion esta documentado con detalle: los safetensors originales se convirtieron a un GGUF intermedio en bfloat16 (no publicado, SHA-256 `498c81a7fd5de674a2705bb0612898120798eaa60f2a584213558890a9dbc8bf`) usando el script oficial `convert_hf_to_gguf.py` de llama.cpp en la revision `9a811bab3c4242226acfcdff4b75e64d590a1e0f`, y a partir de ese fichero se generaron las cuatro cuantizaciones por recuantizacion de GGUF existente. No se ejecuto calibracion con matriz de importancia, y el autor advierte que llama.cpp mantiene algunos tensores (por ejemplo, los pesos de normalizacion) en mayor precision de la nominal. El modelo base declara un interruptor de razonamiento (`enable_thinking`) y ajustes de muestreo propios que deben consultarse en su model card.

## Capacidades

- Generacion de texto en ingles y chino; el modelo base MiniCPM5 esta orientado a tareas generales de lenguaje.
- Razonamiento con modo de pensamiento conmutable mediante el parametro `enable_thinking` heredado del modelo base.
- Ajuste fino sin censura: menor rechazo a contenido sensible, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido inapropiado.
- Inferencia local eficiente gracias a la activacion de solo unos 2,5 B de parametros por token.
- Compatibilidad con la API OpenAI de `llama-server`, lo que permite integrarlo en aplicaciones que hablan el protocolo de OpenAI.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de vision, audio o multimodalidad: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no documentadas en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: con el fichero Q4_K_M (9,1 GB, 8,5 GiB en tarjeta) cabe en una GPU de 12 GB dejando unos 3,5 GiB para contexto y buffers, lo que permite ejecutar el modelo en un equipo de sobremesa sin servidores dedicados.
- Prototipado de asistentes conversacionales en ingles o chino: `llama-server` expone una API compatible con OpenAI en `http://127.0.0.1:8080/v1`, de modo que se puede conectar Open WebUI, Jan o SillyTavern sin adaptar el codigo de la aplicacion.
- Experimentacion con contenido sin filtros: el ajuste uncensored es adecuado para investigacion sobre comportamiento de modelos, red teaming controlado o generacion de ficcion adulta, siempre que se respeten las normativas aplicables.
- Evaluacion comparativa de cuantizaciones: los cuatro ficheros con hashes verificables permiten medir el impacto de Q2_K frente a Q5_K_M en una misma tarea y decidir el equilibrio precision/memoria para un caso concreto.
- Generacion de texto por lotes en equipos modestos: con Q2_K (5,6 GB, 5,2 GiB en tarjeta) el modelo cabe en una GPU de 8 GB, util para tareas de clasificacion, resumen o reescritura en entornos con hardware limitado.
- Base para ajuste fino posterior o destilacion: al estar bajo Apache 2.0 y en formato GGUF, sirve como punto de partida para experimentos de cuantizacion adicional o para comparar el comportamiento del modelo sin censura frente al original openbmb.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no reclama ninguna puntuacion de codigo, perplejidad o calidad salvo la prueba de carga y generacion de texto de cada fichero en llama.cpp. Tampoco se aportan datos de latencia ni throughput, y el autor indica que no se han realizado pruebas en GPU real.

## Requisitos de hardware

- VRAM estimada (pesos en tarjeta, sin contar contexto ni buffers): Q2_K 5,2 GiB; Q3_K_M 6,7 GiB; Q4_K_M 8,5 GiB; Q5_K_M 9,9 GiB.
- GPU de 8 GB: usar Q2_K, que deja unos 2,8 GiB para contexto y buffers.
- GPU de 12 GB: Q4_K_M es la opcion recomendada (unos 3,5 GiB libres); Q5_K_M tambien cabe con unos 2,1 GiB libres; Q3_K_M deja unos 5,3 GiB.
- GPU de 16 GB o mas: Q5_K_M, con el mayor margen para contexto largo.
- GPU profesionales (A100, H100): no evaluadas en la informacion proporcionada; el modelo cabe holgadamente y permitiria contextos muy largos, pero no hay datos de rendimiento.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/webmp3/...:Q4_K_M`), LM Studio, KoboldCpp y cualquier frontend compatible con la API OpenAI (Open WebUI, Jan, SillyTavern, Continue).
- Requisito critico: la build de llama.cpp debe soportar la arquitectura `minicpm5_moe`; las versiones antiguas fallaran al cargar el fichero.
- Latencia y throughput: no disponibles; el autor no realizo mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sakura-MiniCPM5-15B-A2.5B-Uncensored-GGUF | 15,0 B totales, ~2,5 B activos | no disponible | Apache 2.0 | GGUF (Q2_K a Q5_K_M) | Cuantizacion comunitaria sin benchmarks de calidad |
| webmp3/MiniCPM5-15B-A2.5B-Uncensored | 15,0 B totales, ~2,5 B activos | no disponible | Apache 2.0 | safetensors (bfloat16) | Modelo original sin cuantizar, ~30 GB |
| openbmb/MiniCPM5-15B-A2.5B | 15,0 B totales, ~2,5 B activos | no disponible | Apache 2.0 | safetensors | Modelo base oficial con censura y model card completa |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay MMLU, HumanEval, GSM8K ni perplejidad, por lo que no se puede afirmar que la cuantizacion preserve la calidad del original.
- Sin pruebas en GPU real: el autor indica que las asignaciones tarjeta/fichero son estimaciones teoricas basadas en el tamano del fichero.
- El ajuste uncensored reduce los rechazos del modelo, lo que puede producir contenido ofensivo, inexacto o inapropiado; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en las cuantizaciones mas agresivas (Q2_K) por la perdida de precision.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La cuantizacion Q2_K, aunque permite ejecutar en 8 GB, degrada la calidad de forma notable frente a Q4_K_M o Q5_K_M; el autor no cuantifica esa perdida.
- La longitud de contexto no se especifica; el ejemplo de servidor usa 8192 tokens, pero no confirma el maximo soportado.
- Compatibilidad dependiente de la version de llama.cpp: Ollama y LM Studio solo funcionaran con builds que incluyan `minicpm5_moe`, y el autor no las ha probado.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin censura puede infringir normativas locales o los terminos de la plataforma donde se despliegue.
- El fichero GGUF intermedio en bfloat16 no se publica, lo que impide reproducir exactamente la cuantizacion a partir de el, aunque se proporciona su SHA-256.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/webmp3/Sakura-MiniCPM5-15B-A2.5B-Uncensored-GGUF
- Modelo original sin cuantizar: https://huggingface.co/webmp3/MiniCPM5-15B-A2.5B-Uncensored
- Modelo base oficial: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Model card del modelo base en la revision exacta usada: https://huggingface.co/webmp3/MiniCPM5-15B-A2.5B-Uncensored/blob/8e1b031a5cbe22fd98c1014b38b976b2a74ddab7/README.md
- Repositorio de llama.cpp (requerido para la arquitectura `minicpm5_moe`): https://github.com/ggml-org/llama.cpp
