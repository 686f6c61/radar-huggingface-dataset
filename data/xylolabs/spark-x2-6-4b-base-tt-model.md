# Xylolabs/Spark-X2.6-4B-Base-tt-model

## Resumen

Spark-X2.6-4B-Base-tt-model es un paquete de despliegue creado por Xylolabs para ejecutar el modelo base XHToken/Spark-X2.6-4B-Base sobre hardware Tenstorrent Blackhole `P150`. No se trata de un modelo entrenado desde cero, sino de una distribucion lista para servir en el acelerador Blackhole mediante un servidor HTTP compatible con la API de OpenAI. El paquete incluye scripts de instalacion, un manifiesto y una cache de kernels TT-NN compilados para la longitud de cada prompt.

El modelo subyacente tiene 4B parametros segun su nomenclatura. La distribucion pesa 8,91 GB en cuantizacion `bfp8`, lo que corresponde a aproximadamente 8 bits por parametro. Se sirve con `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, con commits fijados en `install.sh` para reproducibilidad.

Su relevancia radica en que permite ejecutar un modelo de 4B en un chip Blackhole `P150` con un flujo de instalacion gestionado por `tt-model` (parte de `tt-model-manager` de Tenstorrent). La actualizacion del 27 de diciembre de 2026 incorpora reconocimiento de llamadas a herramientas y resultados en formato propio, asi como errores claros ante peticiones invalidas. El proyecto es independiente y no esta afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base XHToken/Spark-X2.6-4B-Base; no se especifica si es transformer, MoE o hibrida) |
| Parametros totales | 4B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len`) en el servidor incluido |
| Tipos de cuantizacion | `bfp8` (formato bloques flotantes de 8 bits de Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto) y apache-2.0 (pesos, heredados del modelo base) |
| Formato de pesos | `bfp8/` sobre `ttnn`, cargados desde el repo Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix (commit `b58a1ec74275`) |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo base XHToken/Spark-X2.6-4B-Base. El paquete tt-model no describe capas, atenciones ni composicion del dataset de entrenamiento. Lo unico que se puede afirmar es que el modelo tiene 4B parametros y que se sirve cuantizado en `bfp8` sobre el stack TT-NN de Tenstorrent.

La model card indica que el modelo esta pensado para ejecutarse en un chip Blackhole `P150` con `ttnn==0.83.0` y las herramientas `tensix-runner` y `tensix-kernels`. El repo permite modo "thinking" mediante `"chat_template_kwargs": {"enable_thinking": true}`, desactivado por defecto. El propio autor advierte que es un modelo base pretrained sin chat template, por lo que las continuaciones puras deben ir por `/v1/completions`. No se documentan tecnicas como RLHF, DPO, decodificacion especulativa o attention linear. Tampoco se conoce si el modelo base emplea etiquetas think internas.

## Capacidades

- Generacion de texto en modalidad de continuacion (es un modelo base, sin chat template).
- Soporte de tool calling: la actualizacion del 2026-12-27 incorpora reconocimiento de llamadas a herramientas y resultados en el formato propio del modelo.
- Modo thinking opcional mediante `enable_thinking: true` en `chat_template_kwargs`.
- Servidor HTTP compatible con la API de OpenAI (`/v1/completions` y `/v1/chat/completions`), con deteccion de peticiones mal formadas y errores explicitos.
- Cache de kernels TT-NN por longitud de prompt en `.tt-cache`, lo que permite reutilizar compilaciones entre peticiones.
- Gestion mediante `tt-model` (`pull`, `serve`, `check`, `stop`).
- Capacidades multilingues: no disponible.
- Capacidades de codigo, matematicas, vision o audio: no disponible.

## Casos de uso

- Continuacion de texto en investigacion: el modelo es base pretrained, por lo que se puede usar `/v1/completions` para tareas de completado puro, como evaluar perplejidad o generar textos tecnicos a partir de prefijos.
- Pruebas de conceptos de inferencia en Blackhole: util para equipos que quieran validar el stack `ttnn==0.83.0` y los drivers TT-KMD >= 2.11 antes de pasar a modelos mayores, gracias a su tamano manejable de 4B en `bfp8`.
- Integracion en pipelines vLLM: el pipeline `text-generation` y el modulo `spark2_5` permiten conectar el servidor HTTP con clientes compatibles con OpenAI sin reescribir el codigo de aplicacion.
- Evaluacion de tool calling en hardware Tenstorrent: la actualizacion del 27 de diciembre anade reconocimiento de llamadas a herramientas y respuestas en formato propio, lo que sirve para medir fiabilidad de agentes en `P150`.
- Generacion asistida con modo thinking: activando `enable_thinking` se obtienen respuestas razonadas (si el modelo base lo soporta) para tareas de resumen o analisis con prompts cortos (hasta 4224 tokens).
- Despliegue en edge o entornos con restriccion energetica: el hardware QuietBox 2 con 4x Blackhole `p300c` de 180 W TDP y un chip P150 para esta configuracion sugiere escenarios con cuota de potencia estricta donde no se quiere una GPU dedicada.
- Banco de pruebas de kernels: el repo publica metricas de throughput (pp y tg) y energia por token, por lo que es un caso comodo para comparar configuraciones de bfp8 (por ejemplo, d4096 frente a la configuracion estandar).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, KL divergence o answer-check) en la informacion disponible dentro de esta ficha; la model card remite a Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix para esos datos.

Rendimiento de inferencia medido en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 129.2 | 3963.7 | 45.42 | 58.2 | 1.206 | 1 chip, bfp8 (d4096: 43.73) |

Aclaracion de siglas segun la tabla original: ISL es la longitud de prompt, OSL la de salida, pp la velocidad de prefill y tg la de generacion.

## Requisitos de hardware

- Hardware objetivo: 1 chip Tenstorrent Blackhole `P150`; tambien se ha medido en QuietBox 2 con 4x Blackhole `p300c` (180 W TDP).
- Sistema operativo: Linux x86_64.
- Drivers y firmware: TT-KMD >= 2.11; `install.sh` instala SFPI 7.96.0 en el entorno virtual del bundle si es necesario.
- Software: `ttnn==0.83.0`, `tt-model` (tt-model-manager), `tensix-runner` y `tensix-kernels` con commits fijados en `install.sh`.
- VRAM o memoria equivalente: el paquete pesa 8,91 GB en `bfp8`; no se detalla la huella de memoria activa ni el margen necesario sobre DDR del chip.
- GPU consumer: no aplica; el modelo esta empaquetado para acelerador Blackhole, no para GPU NVIDIA o AMD.
- Opciones de despliegue: servidor HTTP OpenAI-compatible integrado en `tt-model serve` (puerto 20000 por defecto), con `max_num_seqs = 1` y `max_model_len = 4224`.
- Latencia y throughput: TTFT de 129,2 ms, prefill de 3963,7 tok/s y generacion de 45,42 tok/s con 1 usuario, ISL 512 y OSL 128. El consumo medido es de 58,2 W y 1,206 J/tok.
- Compilacion inicial: el primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia de arranque la primera vez que se ejecuta cada longitud.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion disponible. Como referencia estructural, este paquete se posiciona frente a otras alternativas de despliegue para modelos 4B:

| Aspecto | Spark-X2.6-4B-Base-tt-model | Alternativas en GPU (vLLM/llama.cpp) | Alternativas en Blackhole sin paquete |
|---|---|---|---|
| Parametros | 4B | 4B tipicamente | 4B tipicamente |
| Contexto | 4224 (`max_model_len`) | variable segun configuracion | depende del stack |
| Cuantizacion | bfp8 | GGUF, AWQ, GPTQ, FP8 | bfp8 |
| Licencia | Apache-2.0 | variable | Apache-2.0 (pesos) |
| Disponibilidad | paquete listo para `tt-model` | amplia | requiere integracion manual |
| Rendimiento publicado | 45,42 tok/s tg, 3963,7 tok/s pp en P150 | no disponible en esta ficha | no disponible en esta ficha |

Los nombres de los modelos concretos de la columna "Alternativas en GPU" no estan en la informacion disponible, por lo que no se ofrece una comparacion nominal.

## Limitaciones y advertencias

- El modelo base es pretrained y no tiene chat template; las interacciones conversacionales requieren adaptaciones propias o usar `/v1/completions`.
- El servidor embebido tiene `max_num_seqs = 1`: no soporta batching concurrente. Para cargas con varios usuarios hay que escalar con varias instancias o esperar versiones futuras.
- La longitud de contexto efectiva esta limitada a 4224 tokens por `max_model_len`.
- Las respuestas pueden contener tokens de control huerfanos como el token de inicio de frase, segun la propia model card; el autor indica que se corregira en la siguiente build.
- La primera ejecucion compila kernels TT-NN por cada longitud de prompt nueva en `.tt-cache`, lo que provoca latencia de arranque no trivial.
- Hardware restringido: solo Linux x86_64 con Blackhole `P150` y TT-KMD >= 2.11; no es ejecutable en GPU convencional sin reempaquetado.
- El proyecto no esta afiliado ni patrocinado por Tenstorrent Inc., y usa sus marcas registradas bajo titularidad de la compania.
- No se detallan sesgos, idiomas soportados ni calidad del modelo base; aplique las precauciones habituales de modelos pretrained de 4B en produccion.
- Licencia Apache-2.0 en scripts y pesos; sin restricciones comerciales explicitas, pero conviene revisar XHToken/Spark-X2.6-4B-Base para condiciones adicionales no recogidas en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-tt-model
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
