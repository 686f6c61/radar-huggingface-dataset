# tarun7r/maya-tts-bench

## Resumen

`tarun7r/maya-tts-bench` no es un modelo de aprendizaje automatico, sino un repositorio de herramientas de benchmark y pruebas de carga (load testing) para el sistema de sintesis de voz Maya2 TTS. Lo publica el usuario `tarun7r` en Hugging Face y su funcion es generar conjuntos de textos sinteticos y ejecutar barridos de saturacion en bucle cerrado contra un servidor TTS desplegado localmente.

El repositorio contiene tres scripts principales: `make_reply_texts.py`, que genera un conjunto de textos JSONL en 12 idiomas con una distribucion ponderada segun el trafico de produccion; `make_texts.py`, un helper heredado que extrae textos de un CSV de benchmark existente detectando el idioma por el script Unicode; y `sweep_e2.sh`, que ejecuta un barrido de saturacion E2 con carriles de 16 a 256 conexiones concurrentes.

Es relevante para equipos que necesiten evaluar la capacidad y latencia de un servidor TTS bajo carga realista, especialmente en escenarios multilingues con contenido de ventas y recargas. No contiene pesos de modelo, no tiene pipeline definido ni licencia declarada, y sus 0 descargas y 0 likes reflejan que es un artefacto interno de trabajo mas que un recurso publico consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de herramientas, no modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 12 idiomas en la generacion de textos: hi, mr, bn, te, kn, gu, ta, or, pa, en, ml, as |
| Licencia | no disponible |
| Formato de pesos | no disponible (contiene scripts Python y shell; los textos se generan en JSONL) |

## Arquitectura y entrenamiento

Este repositorio no entrena ni contiene un modelo. Su "arquitectura" es un conjunto de utilidades de medicion: un generador de textos sinteticos que usa el tokenizador del propio modelo Maya2 (localizado en la cache de Hugging Face, con opcion de sobrescritura mediante `--tokenizer`) para imponer longitudes en tokens, y un orquestador de pruebas de carga que lanza `maya3.bench.load_ws` con carriles crecientes.

El generador `make_reply_texts.py` construye respuestas sinteticas de agente de voz saliente sin datos reales de clientes ni numeros de telefono. La mezcla de idiomas esta ponderada segun la distribucion de llamadas en produccion (hi 60,4; mr 7,6; bn 7,0; te 5,7; kn 4,5; gu 4,4; ta 2,9; or 2,6; pa 2,0; en 0,9; ml/as 0,5). Las plantillas de frases incluyen importes en rupias, fechas, OTP, volumenes de datos y URLs, con el objetivo de estresar el normalizador de texto del sistema TTS. Los valores por defecto son `--min-tokens 75 --max-tokens 400 --sentences 2,3,4,5,6`, que reproducen la forma de respuesta documentada en el handoff (caracteres p50 ~193, p90 ~291, p99 ~358).

El barrido `sweep_e2.sh` ejecuta `maya3.bench.load_ws` en carriles de 16, 32, 64, 96, 128, 160, 192, 224 y 256 durante `$DUR` segundos (180 por defecto), con tramas binarias, y escribe `$OUT/run_<lanes>.json` por cada nivel. Los parametros `LANES`, `DUR`, `OUT`, `TEXTS` y `URL` son configurables.

## Capacidades

- Generacion de conjuntos de textos sinteticos en JSONL para pruebas de carga TTS.
- Distribucion multilingue ponderada por trafico de produccion en 12 idiomas.
- Control de longitud en tokens mediante el tokenizador del modelo objetivo.
- Inyeccion de entidades que estresan normalizadores: importes (₹), fechas, OTP, volumenes de datos y URLs.
- Deteccion de idioma por script Unicode en el helper heredado `make_texts.py`.
- Barrido de saturacion en bucle cerrado con carriles de 16 a 256 conexiones.
- Registro de resultados por nivel de carril en ficheros JSON.
- Ejecucion en segundo plano con `nohup` y volcado de logs.
- No incluye capacidades de inferencia, generacion de audio ni tool calling.

## Casos de uso

- Pruebas de capacidad de un servidor TTS: `sweep_e2.sh` permite identificar el punto de saturacion del servidor `maya3.server` en `127.0.0.1:8080` midiendo latencia y throughput a carriles crecientes de 16 a 256 conexiones.
- Validacion de normalizacion de texto: las plantillas con importes, fechas, OTP y URLs permiten comprobar que el normalizador del TTS pronuncia correctamente entidades numericas y alfanumericas en varios idiomas.
- Benchmark multilingue ponderado: la mezcla hi 60,4 / mr 7,6 / bn 7,0 reproduce la distribucion real de llamadas, de modo que las metricas reflejan el coste esperado en produccion y no un reparto uniforme irreal.
- Regresion de rendimiento en CI: los JSON por carril permiten comparar ejecuciones entre versiones del servidor y detectar degradaciones de latencia o throughput.
- Dimensionamiento de infraestructura: los resultados del barrido informan la eleccion de GPU y el numero de workers necesarios para absorber picos de llamadas salientes.
- Pruebas de estabilidad prolongadas: con `DUR` configurable se pueden ejecutar cargas sostenidas para detectar fugas de memoria o degradacion progresiva en el servidor TTS.
- Generacion de datos de prueba sin riesgo de privacidad: al ser textos sinteticos sin datos reales de clientes ni telefonos, se pueden usar en entornos de desarrollo y staging sin cumplimiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio proporciona la infraestructura para ejecutarlos, pero no incluye resultados numericos de latencia ni throughput.

## Requisitos de hardware

- El repositorio en si no requiere GPU; son scripts Python y shell.
- Requiere un servidor `maya3.server` accesible en `127.0.0.1:8080` para ejecutar el barrido.
- Requiere `aiohttp` instalado en el entorno virtual y un fichero de entorno `env_maya2.sh`.
- Requiere acceso a la cache de Hugging Face para localizar el tokenizador del modelo (o pasar `--tokenizer`).
- La GPU necesaria la determina el servidor TTS objetivo, no este repositorio; no disponible en la informacion proporcionada.
- No se especifican opciones de despliegue como vLLM, llama.cpp u Ollama, ya que no se sirve un modelo desde este repositorio.

## Comparativa con modelos similares

No disponible. No se conocen herramientas comparables de benchmark TTS en la informacion proporcionada, y este repositorio no es un modelo, por lo que una comparativa de parametros, contexto o licencia no aplica.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, no genera audio y no puede usarse para inferencia TTS.
- Sin licencia declarada: el uso comercial o la redistribucion quedan en un limbo legal hasta que el autor la especifique.
- Sin pipeline ni idiomas declarados en metadatos de Hugging Face, aunque la model card documenta 12 idiomas en la generacion de textos.
- Dependencia estricta de `maya3.server` en `127.0.0.1:8080` y de la estructura de directorios `/data/maya`, lo que limita la portabilidad.
- El helper `make_texts.py` se conserva solo como referencia y depende de un CSV de benchmark previo con formato concreto.
- Los textos son sinteticos y ponderados por una distribucion de produccion concreta; no cubren necesariamente otros dominios ni acentos.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026: sin validacion externa ni mantenimiento demostrado.
- Riesgo de que la ruta del tokenizador en la cache de Hugging Face cambie entre versiones, rompiendo la generacion de textos si no se usa `--tokenizer`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tarun7r/maya-tts-bench
- Documento de handoff referenciado en la model card: `docs/LOAD-TEST-HANDOFF-tts-capacity.md` (no disponible como enlace publico en la informacion proporcionada)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la busqueda web.
