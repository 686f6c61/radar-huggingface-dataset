# netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF

## Resumen

Qwen4-35B-A3B-hermes-adapted-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B con el adaptador Hermes de Harness Hub ya fusionado en los pesos. Lo publica NetProjects y esta pensado para llama.cpp y las aplicaciones construidas sobre el, de modo que no hace falta cargar ningun adaptador por separado. El modelo base es un transformer MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token, y el adaptador lo ajusta para operar como modelo de fondo del agente Hermes de Nous Research en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`).

La relevancia practica de esta publicacion es doble: por un lado, ofrece pesos listos para inferencia local en formatos que van de Q2_K_XL (27,7 GB) a Q8_0 (60,0 GB), con una matriz de importancia propia generada por NetProjects; por otro, el adaptador Hermes reduce el numero de tokens de salida por intento resuelto entre un 24 % y un 29 % en SWE-bench Pro y entre un 12 % y un 38 % en Terminal-Bench 2.1, segun las cifras que reporta Harness Hub sobre el modelo sin cuantizar.

El repositorio incluye tambien el proyector de vision en BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`) para entrada de imagen, y los archivos se distribuyen bajo licencia Apache 2.0. Los metadatos del Hub indican 56.376.690.560 parametros de pesos completos y un tamano total de repositorio de 286,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con capa MTP y tabla de n-gramas para decodificacion especulativa |
| Parametros totales | 35B en el modelo base (56.376.690.560 segun metadatos de pesos del Hub) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada; el autor prueba con 16K y sugiere `-c 32768` |
| Tipos de cuantizacion | Q2_K_XL, Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas `mmproj` BF16 para vision |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo mezcla de expertos con 35B parametros totales y 3B activos, desarrollado por el equipo Qwen. Incluye una capa MTP (multi-token prediction) y una tabla de n-gramas que el autor mantiene en el SSD con `--lazy-mode on`, lo que permite que un archivo ocupe menos memoria que su tamano en disco. El adaptador Hermes de Harness Hub se fusiona sobre los pesos BF16 del modelo base (revision `e45bb952`, con los pesos MTP actualizados) mediante la operacion W + (alpha/r)·B·A en float32 para las 40 proyecciones de atencion que entrena. La fusion se hizo sobre la revision `0f0d0679` del adaptador.

El adaptador entrena el modelo para funcionar como backend del agente Hermes en los niveles `low`, `high` y `xhigh` de esfuerzo de razonamiento. Segun Harness Hub, sobre el modelo sin cuantizar reduce los tokens de salida por intento resuelto un 24-29 % en SWE-bench Pro con cambios de precision de +2,6 / +2,6 / −0,7 puntos en `low` / `high` / `xhigh`, y un 12-38 % en Terminal-Bench 2.1 con cambios de −1,0 / −5,0 / −1,5 puntos. La cuantizacion se hizo con el conversor de llama.cpp, con una matriz de importancia propia de NetProjects (texto general de calibracion, 300 × 512 tokens). Los archivos `_XL` siguen el esquema por tensor de Unsloth para Qwen4 aplicado con llama.cpp estandar; el resto usa tipos estandar de llama.cpp.

## Capacidades

- Generacion de texto y razonamiento en tres niveles de esfuerzo configurables por peticion (`reasoning_effort`: `low`, `high`, `xhigh`).
- Capacidad de vision: entrada de imagen y texto mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` (pipeline `image-text-to-text`).
- Soporte de tool calling y function calling: el autor verifico en cada archivo una llamada a herramienta con el resultado devuelto.
- Uso como agente: el adaptador esta especificamente ajustado para el agente Hermes de Nous Research y tareas de tipo SWE-bench y Terminal-Bench.
- Razonamiento multi-paso y ejecucion de tareas de terminal, segun los benchmarks reportados por Harness Hub.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama-server usando `--jinja`.

## Casos de uso

- Agente de codigo autonomo: el modelo puede ejecutar bucles de edicion y verificacion en repositorios reales; el adaptador Hermes reduce un 24-29 % los tokens de salida por intento resuelto en SWE-bench Pro, lo que abarata el coste por tarea en pipelines de agentes.
- Automatizacion de terminal y operaciones: con el ajuste para Terminal-Bench 2.1, es adecuado para agentes que interpretan salida de shell, ejecutan comandos y corrigen errores, con un 12-38 % menos de tokens de salida.
- Asistente de desarrollo en local: al ser un MoE de 3B activos, la variante Q4_K_XL (38,8 GB, 25 GB de pico con 16K de contexto) cabe en un Mac de 48 GB y permite trabajar sin enviar codigo a la nube.
- Analisis de imagenes y documentos: con el `mmproj` BF16 (0,9 GB adicionales) se pueden pasar imagenes junto a preguntas de texto, por ejemplo capturas de pantalla de errores o diagramas tecnicos.
- Atencion al cliente con tool calling: el soporte de function calling verificado permite conectar el modelo a APIs de consulta de pedidos o tickets y devolver el resultado al modelo en la misma conversacion.
- Razonamiento con presupuesto variable: la seleccion de `reasoning_effort` por peticion permite usar `low` para consultas sencillas y `xhigh` para tareas complejas, ajustando coste y latencia sin cambiar de modelo.
- Despliegue en estaciones de trabajo con GPU consumer: las variantes Q2_K_XL (27,7 GB, 17 GB de pico) y Q3_K_XL (30,9 GB, 20 GB de pico) caben en equipos de 32 GB, lo que habilita prototipos de agentes en hardware de gama alta de consumo.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de Harness Hub sobre el modelo sin cuantizar bajo Hermes. NetProjects indica explicitamente que no ha evaluado los archivos cuantizados.

| Benchmark | Nivel | Cambio de precision vs. base | Reduccion de tokens de salida |
|---|---|---|---|
| SWE-bench Pro | low | +2,6 puntos | 24-29 % |
| SWE-bench Pro | high | +2,6 puntos | 24-29 % |
| SWE-bench Pro | xhigh | −0,7 puntos | 24-29 % |
| Terminal-Bench 2.1 | low | −1,0 puntos | 12-38 % |
| Terminal-Bench 2.1 | high | −5,0 puntos | 12-38 % |
| Terminal-Bench 2.1 | xhigh | −1,5 puntos | 12-38 % |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia con 16K de contexto, segun las mediciones del autor: Q2_K_XL 17 GB, Q3_K_XL 20 GB, Q4_K_M 23 GB, Q4_K_XL 25 GB, Q5_K_M 26 GB, Q6_K 30 GB, Q8_0 38 GB. El proyector de vision anade unos 0,9-1 GB.
- Encaje por equipo segun el autor: 32 GB Mac para Q2_K_XL y Q3_K_XL; 48 GB Mac para Q4_K_M, Q4_K_XL (recomendado), Q5_K_M y Q6_K; 64 GB Mac para Q8_0.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, las variantes Q2 a Q4 son las unicas plausibles en GPU consumer de 24 GB o mas con descarga parcial a RAM, y las variantes Q5 a Q8 requieren GPUs de 48 GB o superiores (A6000, A100 80GB, H100) o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp y llama-server (el autor uso el build b12974 con soporte de Qwen4), con `--jinja`, `--lazy-mode on`, `-ngl 99` y `-c 32768`; el `mmproj` se anade con `--mmproj`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de memoria: la tabla de n-gramas permanece en el SSD con `--lazy-mode on`, por lo que el pico de memoria es inferior al tamano del archivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF | 35B totales / 3B activos | No disponible (pruebas a 16K, recomendado 32K) | Apache 2.0 | GGUF | Adaptador Hermes fusionado; 7 cuantizaciones; vision via mmproj |
| harness-hub/Qwen4-35B-A3B-hermes-adapted | 35B totales / 3B activos | No disponible | Apache 2.0 | Pesos sin cuantizar (BF16) | Modelo base de esta ficha; requiere cargar el adaptador o usar la version fusionada |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Apache 2.0 | Pesos originales | Modelo base sin el ajuste para Hermes; sin la reduccion de tokens de salida reportada |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | No disponible | Apache 2.0 | GGUF | Cuantizaciones GGUF del modelo base sin adaptador; referencia para el esquema `_XL` |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada, salvo los cambios de precision y tokens reportados por Harness Hub frente al modelo base.

## Limitaciones y advertencias

- Los benchmarks de Harness Hub se midieron sobre el modelo sin cuantizar; NetProjects no ha evaluado los archivos GGUF, por lo que la perdida de precision por cuantizacion es desconocida.
- En Terminal-Bench 2.1 el nivel `high` pierde 5,0 puntos de precision frente al base, y en `xhigh` se pierden 0,7 puntos en SWE-bench Pro y 1,5 en Terminal-Bench 2.1; conviene validar el nivel de esfuerzo elegido en la tarea concreta.
- El adaptador no modifica la parte de vision: el proyector `mmproj` es el mismo del repositorio Qwen4 GGUF de NetProjects, hecho con los pesos de vision originales de Qwen.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- La licencia Apache 2.0 permite uso comercial, pero NetProjects declara no estar afiliado a Alibaba Group, al equipo Qwen, a Harness Hub, a Nous Research ni a Unsloth.
- Requiere un build de llama.cpp con soporte de Qwen4 (el autor uso b12974); versiones anteriores pueden no cargar la capa MTP ni la tabla de n-gramas.
- El repositorio ocupa 286,6 GB en total; descargar todas las variantes no es necesario, basta con el archivo y el `mmproj` que se vayan a usar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre estos archivos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Modelo base con adaptador fusionado: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente Hermes (Nous Research): https://github.com/NousResearch/hermes-agent
- Repositorio Qwen4 GGUF de NetProjects: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Sitio del cuantizador: https://netprojects.com
