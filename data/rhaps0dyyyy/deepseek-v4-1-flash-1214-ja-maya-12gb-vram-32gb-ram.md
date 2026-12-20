# rhaps0dyyyy/DeepSeek-V4.1-Flash-1214-JA-maya-12GB-VRAM-32GB-RAM

## Resumen

DeepSeek-V4.1-Flash-1214-JA-maya-12GB-VRAM-32GB-RAM es un paquete de configuracion no oficial publicado por el usuario rhaps0dyyyy para ejecutar el modelo DeepSeek-V4.1-Flash-1214 (publicado el 12 de diciembre de 2026) en un PC con Windows, GPU RTX 5070 de 12 GB de VRAM y 32 GB de RAM. No contiene pesos: el repositorio ocupa unos 0,3 MB y solo incluye listas de tokens prohibidos, parches del motor, ficheros de configuracion, una interfaz de chat HTML y resultados de evaluacion.

El objetivo concreto es evitar que la salida en japones mezcle caracteres hangul (coreano) o hanzi simplificados (chino). Para ello aplica un sesgo de logits que prohibe 14.895 tokens (identificados por contener hangul, bytes iniciales de hangul o kanji no presentes en cp932 ni JIS X 0213) y parchea el motor Project Maya v1.2.31 para convertir el sesgo -100 en -infinito, de modo que esos tokens nunca se seleccionen.

Es relevante porque demuestra una tecnica practica de control de idioma en modelos grandes cuantizados a 1 bit (Maya-XS, unos 283 GB de GGUF) ejecutados en hardware de consumo mediante offload a RAM y SSD, con un impacto medido en perplejidad de solo 0,034 % en japones y 0,007 % en C++.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base DeepSeek-V4.1-Flash-1214; el paquete no describe la arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (limite configurado con `--max-context 32768`) |
| Tipos de cuantizacion | Maya-XS, cuantizacion de 1 bit (GGUF, ~283 GB) |
| Idiomas soportados | Japones y ingles (coreano y chino deliberadamente bloqueados) |
| Licencia | MIT (repositorio, modelo base, Maya-XS GGUF y Project Maya) |
| Formato de pesos | GGUF (Maya-XS, descargado por separado); el repositorio no incluye pesos |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica los pesos: usa el GGUF Maya-XS de DeepSeek-V4.1-Flash-1214 sin cambios (sin poda de expertos ni fine-tuning). La arquitectura subyacente del modelo base no se detalla en la informacion disponible; el paquete trabaja sobre el motor de inferencia Project Maya (`maya-ds4`), que expone parametros como `--ssd-cache`, `--dspark`, `--reserve-mib`, `--max-context` y `--vision`, lo que indica gestion de expertos con offload a RAM/SSD y un drafter para decodificacion especulativa.

Las innovaciones tecnicas del paquete son dos. Primero, un parche `DS4_DEFAULT_BIAS` que carga una lista de 14.895 tokens prohibidos en todas las peticiones y convierte cualquier valor -100 o menor en -infinito (el motor original solo restaba 100). Segundo, una extension de `--ppl` que calcula perplejidad con y sin la lista de prohibicion en la misma pasada, para validar el impacto. La lista se genero con `bias/make_ban.py` y se reutiliza del modelo anterior porque el tokenizador de 1214 es identico al de 1017 (vocabulario de 129.280 tokens, 127.741 merges).

## Capacidades

- Generacion de texto y razonamiento en japones e ingles, con modo de pensamiento activado en las evaluaciones.
- Generacion de codigo en C++ y Python: 10/10 y 10/10 en problemas de code_contests de dificultad 1200-1900.
- Soporte de tool calling: 3/3 en las pruebas de llamada a herramientas.
- Capacidad de vision desactivada por defecto (`--vision off`) para liberar memoria; el modelo base la soporta.
- Control de idioma: bloqueo estricto de hangul y de kanji no japoneses en la salida.
- Servidor compatible con las APIs de OpenAI (puerto 8080), Anthropic y Ollama.
- Interfaz de chat web incluida (HTML unico en `http://127.0.0.1:8090/chat.html`) que inyecta un system prompt para corregir la identidad del modelo.

## Casos de uso

- Asistencia en japones en equipos de consumo: ejecutar un modelo de gran tamano en una RTX 5070 de 12 GB y 32 GB de RAM con offload a SSD, obteniendo japones limpio sin mezcla de coreano o chino.
- Generacion de codigo C++ y Python en local: el modelo resuelve problemas de dificultad 1200-1900 con 10/10 de acierto y un consumo de 127.706 tokens para 20 problemas, adecuado para entornos sin acceso a la nube.
- Integracion en pipelines mediante API compatible con OpenAI: el servidor en el puerto 8080 permite sustituir llamadas a APIs comerciales por inferencia local en herramientas que ya hablan ese protocolo.
- Agentes con tool calling: las 3/3 pruebas de llamada a funciones y el contexto de 32.768 tokens permiten flujos multi-paso con invocacion de herramientas.
- Chat de escritorio en japones: la interfaz HTML incluida y el system prompt forzado evitan que el modelo se identifique como Claude o Google, un fallo observado en el modelo base.
- Evaluacion de tecnicas de logit bias: el parche `--ppl` permite medir el coste de prohibir tokens sobre perplejidad (5,3810 frente a 5,3791 en japones; 1,6285 frente a 1,6284 en C++), util para investigar control de idioma en modelos cuantizados.

## Benchmarks y rendimiento

Evaluacion del autor con pensamiento activado, contexto de 32K y temperatura 0,6 / top_p 0,95 / top_k 20:

| Prueba | 1214 (este paquete) | 1017 (anterior) |
|---|---|---|
| C++ (code_contests, dificultad 1200-1800, 10 problemas) | 10/10 | 9/10 |
| Python (dificultad 1200-1900, 10 problemas) | 10/10 | 9/10 |
| Japones (5 problemas, respuesta y razonamiento) | 0 caracteres hangul o chinos | 0 caracteres |
| Tool calling (3 problemas) | 3/3 | 3/3 |
| Tokens de salida en 20 problemas de codigo | 127.706 | 216.949 |
| Tiempo total de 28 problemas | 4,3 horas | 11,0 horas |

Perplejidad con y sin lista de prohibicion (4.000 posiciones por texto):

| Texto | Sin prohibicion | Con prohibicion | Probabilidad media eliminada |
|---|---|---|---|
| Japones | 5,3810 | 5,3791 | 0,034 % |
| C++ | 1,6285 | 1,6284 | 0,007 % |

Velocidad en RTX 5070 con 14 GB en RAM y DSpark activado: generacion de 8,3 a 10,8 tok/s; prefill de 16 a 32 tok/s en japones y de 50 a 130 tok/s en codigo. El problema mas largo consumio 14,3K tokens frente a un limite de unos 23,8K. El motor uso unos 16,5 GB de working set y dejo unos 4,9 GB de RAM libre en el sistema.

## Requisitos de hardware

- VRAM: 12 GB en la GPU (RTX 5070); el motor reserva 900 MiB con `--reserve-mib 900` para el escritorio.
- RAM: 32 GB; `--ssd-cache 14` limita a 14 GB los expertos en RAM y el resto se lee del GGUF por mmap y SSD.
- Almacenamiento: NVMe Gen4 recomendado; el GGUF Maya-XS ocupa unos 283 GB (5 ficheros Maya-XS mas el drafter `dspark/dspark-xs2.*`).
- Entorno probado: Ryzen 7 7700, RTX 5070 12 GB, 32 GB de RAM, Windows 11, CUDA 13.0, MSVC (VS2022 BuildTools) y Ninja.
- Despliegue: motor Project Maya v1.2.31 (commit 3c63a56c) parcheado y compilado como `maya-ds4.exe`; servidor API compatible con OpenAI, Anthropic y Ollama en el puerto 8080; interfaz web en el 8090.
- Throughput: 8,3-10,8 tok/s de generacion; prefill de 16-32 tok/s en japones y 50-130 tok/s en codigo.
- No cabe en GPU de consumo sin offload: el modelo requiere RAM y SSD adicionales; no se documenta despliegue con vLLM, llama.cpp u Ollama, solo con Project Maya.

## Comparativa con modelos similares

| Aspecto | Este paquete (1214 JA Maya) | 1017-JA-Coder-strata (anterior) | Maya-XS GGUF sin parchear |
|---|---|---|---|
| Modelo base | DeepSeek-V4.1-Flash-1214 | DeepSeek-V4.1-Flash-1017 | DeepSeek-V4.1-Flash-1214 |
| Motor | Project Maya `maya-ds4` | Strata | Project Maya `maya-ds4` |
| Contexto | 32.768 tokens | No disponible | Configurable |
| Control de idioma | Lista de 14.895 tokens con -infinito | Lista equivalente | Sin control |
| Codigo C++/Python | 10/10 y 10/10 | 9/10 y 9/10 | No disponible |
| Tokens en 20 problemas de codigo | 127.706 | 216.949 | No disponible |
| Licencia | MIT | MIT | MIT |

## Limitaciones y advertencias

- No se pueden escribir textos en coreano ni en chino: los tokens hangul y los kanji no japoneses estan bloqueados con -infinito.
- Solo se han evaluado C++, Python y japones; el resto de tareas e idiomas no esta verificado.
- Sin system prompt, el modelo puede identificarse erroneamente como Claude o Google; la interfaz incluida lo corrige con un prompt fijo.
- La cuantizacion de 1 bit (Maya-XS) provoca ocasionalmente degradacion del lenguaje.
- El campo `reasoning_tokens` de la evaluacion es null porque el motor no lo devuelve; hay que usar `completion_tokens`.
- El motor consume unos 16,5 GB de working set y deja unos 4,9 GB de RAM libre; con muchas pestanas de navegador el sistema se ralentiza.
- El repositorio no incluye pesos: sin descargar los 283 GB del GGUF Maya-XS no es funcional.
- El paquete es no oficial y no tiene relacion con DeepSeek, Project Maya ni Strata; se distribuye sin garantia (MIT).
- Las etiquetas de razonamiento del modelo no se exponen de forma separada en las estadisticas del motor.

## Enlaces

- Repositorio: https://huggingface.co/rhaps0dyyyy/DeepSeek-V4.1-Flash-1214-JA-maya-12GB-VRAM-32GB-RAM
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF Maya-XS (pesos): https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF (revision 44a69fda)
- Motor Project Maya: https://github.com/mw00/project-maya
- Version anterior: https://huggingface.co/rhaps0dyyyy/DeepSeek-V4.1-Flash-1017-JA-Coder-strata
