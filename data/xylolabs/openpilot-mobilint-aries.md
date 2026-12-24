# Xylolabs/openpilot-Mobilint-ARIES

## Resumen

openpilot-Mobilint-ARIES es una coleccion de paquetes compilados en formato `.mxqpack` (cuantizacion W8A16O16) de 36 checkpoints procedentes de [commaai/openpilot](https://github.com/commaai/openpilot), empaquetados para ejecutarse en la NPU ARIES MLA100 de Mobilint. La publica Xylolabs (ID `Xylolabs/openpilot-Mobilint-ARIES`) el 20 de diciembre de 2026 y reune 43 paquetes que cubren versiones de openpilot desde `v0.8.2` hasta la version **Scarab** del 14 de diciembre de 2026.

No se trata de un modelo generativo de lenguaje, sino de un conjunto de redes de vision y politica para conduccion autonoma y monitorizacion del conductor (driver monitoring, DM). El problema que resuelve es la ejecucion en tiempo real de dichos modelos sobre hardware de borde, delegando las capas densas (convoluciones y lineales, entre el 88,7 % y el 99,8 % de los MACs) en la NPU MLA100 y dejando el resto de operadores en CPU del host.

Su relevancia actual radica en que ofrece artefactos ya compilados para el stack `aries-open-compiler` (commits `15c10f6`/`292988b`/`5c629f6`) y `aries-open-runtime` (`4497e29`), con metricas de latencia y similitud coseno frente a ONNX Runtime FP32 sobre 30 fotogramas reales de un Kia EV6, lo que permite evaluar el despliegue sin recompilar el pipeline. El tamaño total del repositorio es de 1,6 GB y la licencia del empaquetado es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de vision y politica de openpilot (convoluciones densas y capas lineales sobre NPU MLA100; operadores restantes en CPU del host) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16O16 (int8 en pesos, int16 en activaciones y salidas), formato `.mxqpack` |
| Idiomas soportados | no disponibles (los tags incluyen `region:us`) |
| Licencia | MIT |
| Formato de pesos | `.mxqpack` (paquetes compilados con `aries-open-compiler` para `aries-open-runtime`) |

## Arquitectura y entrenamiento

Los artefactos contenidos en el repositorio corresponden a los modelos originales de commaai/openpilot, que combinan redes de vision para interpretacion de la escena y redes de politica para la trayectoria longitudinal y lateral, mas redes especificas de monitorizacion del conductor. Segun la model card, las convoluciones densas y las capas lineales representan entre el 88,7 % y el 99,8 % de las MACs y se ejecutan en la NPU MLA100; el resto de operadores se ejecutan en la CPU del host y consumen la mayor parte del tiempo por fotograma. No se documenta en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento, ni si hubo RLHF o DPO, dado que la model card no describe el procedimiento de entrenamiento de los checkpoints originales.

La innovacion tecnica principal es el propio flujo de compilacion y empaquetado: el compilador `aries-open-compiler` transforma los modelos a `.mxqpack` con cuantizacion W8A16O16 y el runtime `aries-open-runtime` los ejecuta sobre el dispositivo `/dev/aries0`. La validacion se realiza comparando contra ONNX Runtime FP32 sobre 30 fotogramas reales de un Kia EV6, con similitud coseno por encima de 0,9973 en todos los casos publicados. La model card advierte que los ficheros de conduccion de Springbock y Scarab son identicos, ya que comma renombro el modelo.

## Capacidades

- Interpretacion de escena para conduccion autonoma: redes de vision (por ejemplo Filet o Fish Vision, North Dakota) que procesan fotogramas de camara y producen la salida de percepcion.
- Politica de trayectoria: redes como Steam Powered Policy (`v0.10.0`) orientadas a la salida de control, con 410,76 FPS y un 99,7 % de MACs ejecutadas en la NPU.
- Monitorizacion del conductor (DM): modelos como Super Leicht 2 (`v1.0`) y `v0.8.2`, orientados a estado del conductor.
- Ejecucion en tiempo real sobre NPU de borde MLA100 con cuantizacion int8/W8A16O16.
- Compatibilidad con el runtime `aries-open-runtime` y la CLI `aries-rt` para lanzar inferencia sobre `/dev/aries0`.
- Cobertura de versiones: 36 checkpoints, 43 paquetes, desde `v0.8.2` hasta Scarab (`2026-12-14`).
- No disponible: generacion de texto, razonamiento, tool calling, agentes, capacidades multilingues, vision generativa, audio o modo de razonamiento; no se trata de un modelo de lenguaje.

## Casos de uso

- Evaluacion de hardware de borde MLA100 con openpilot: descargar un paquete y lanzarlo con `aries-rt pack-onnx <ruta> --device /dev/aries0 --iters 25` para medir latencia, FPS y similitud frente a ONNX Runtime FP32 antes de integrar el modelo en un prototipo.
- Despliegue de monitorizacion del conductor en vehiculo: los paquetes de `dmonitoring/` (Super Leicht 2 a 12,99 FPS y 76,92 ms de mediana; `v0.8.2` a 14,46 FPS y 69,13 ms) permiten mantener la supervision de cabina con una precision coseno de 0,9993-1,0000.
- Prototipado de politica de conduccion en lazo cerrado: Steam Powered Policy, con 2,41 ms de mediana y 410,76 FPS, es adecuada para experimentacion en la que el bloque de politica no debe ser el cuello de botella frente a la percepcion.
- Estudio comparativo de versiones del stack de openpilot: al incluir desde `v0.8.2` hasta Scarab, permite medir regresiones de latencia y precision entre versiones (por ejemplo, Filet o Fish Vision a 13,82 FPS frente a North Dakota a 12,71 FPS) sin recompilar.
- Integracion en bancos de pruebas de conduccion autonoma de codigo abierto: el runtime `aries-open-runtime` y los paquetes `mxqpack` simplifican la reproduccion de mediciones sobre fotogramas reales (EV6) como referencia de calidad numerica.
- Analisis de reparto NPU/CPU: los datos de la model card (por ejemplo, North Dakota con 25,03 ms en NPU y 53,66 ms en operadores de host) permiten dimensionar el trabajo de optimizacion de los operadores residuales en la CPU.

## Benchmarks y rendimiento

Los resultados siguientes los publica la model card y corresponden a la MLA100 con `aries-open-driver` 1.15.0. La similitud coseno se calcula frente a ONNX Runtime FP32 sobre 30 fotogramas reales de un Kia EV6 ejecutados en la tarjeta; FPS se define como 1000 / media en milisegundos.

| Modelo | Tarea | Fichero | FPS | Mediana (ms) | Llamada NPU / ops host (ms) | MACs en NPU | Coseno EV6 |
|---|---|---|---:|---:|---:|---:|---:|
| Scarab (`2026-12-14`) | Conduccion | `driving/scarab/driving_scarab_w8a16.mxqpack` | 7,81 | 128,39 | 26,53 / 101,51 | 95,5 % | 0,9990 |
| Filet o Fish Vision (`v0.9.8`) | Conduccion | `driving/filet-o-fish/driving_filet-o-fish_vision_w8a16.mxqpack` | 13,82 | 72,27 | 22,39 / 49,96 | 94,6 % | 0,9973 |
| Steam Powered Policy (`v0.10.0`) | Conduccion | `driving/steam-powered/driving_steam-powered_policy_w8a16.mxqpack` | 410,76 | 2,41 | 1,28 / 1,16 | 99,7 % | 0,9997 |
| North Dakota (`v0.9.7`) | Conduccion | `driving/north-dakota/driving_north-dakota_w8a16.mxqpack` | 12,71 | 78,54 | 25,03 / 53,66 | 94,9 % | 0,9979 |
| Super Leicht 2 (`v1.0`) | DM | `dmonitoring/super-leicht-2/dmonitoring_super-leicht-2_w8a16.mxqpack` | 12,99 | 76,92 | 40,09 / 36,89 | 97,1 % | 0,9993 |
| `v0.8.2` (`d70becde`) | DM | `dmonitoring/v0-8-2-d70becde/dmonitoring_v0-8-2_w8a16.mxqpack` | 14,46 | 69,13 | 46,16 / 23,00 | 88,7 % | 1,0000 |

El resto de paquetes (hasta los 43 totales) y las notas de temporizacion estan en `BENCHMARKS.md` y `MANIFEST` del repositorio.

## Requisitos de hardware

- Acelerador obligatorio para los paquetes `mxqpack`: NPU ARIES MLA100 de Mobilint, accesible como `/dev/aries0`.
- Repositorio de 1,6 GB en disco; cada paquete se descarga de forma selectiva con `hf download --include`.
- No se especifican requisitos de VRAM ni de GPU convencionales: la inferencia se ejecuta en la NPU MLA100 mas CPU del host para los operadores no soportados.
- No se documenta compatibilidad con GPU de consumo, A100, H100 ni RTX 4090; no disponible.
- Despliegue mediante `aries-open-runtime` (version del driver `aries-open-driver` 1.15.0 en las pruebas) y CLI `aries-rt pack-onnx`; no disponible para vLLM, llama.cpp, Ollama o TGI, ya que no son modelos de lenguaje.
- Latencia y throughput publicados: desde 410,76 FPS (2,41 ms de mediana) en Steam Powered Policy hasta 7,81 FPS (128,39 ms) en Scarab; en todos los casos, los operadores de host consumen la mayor parte del tiempo por fotograma.

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion disponible. Los paquetes aqui publicados corresponden a checkpoints de openpilot en formato `.mxqpack`; no se dispone de resultados de otros runtime o cuantizaciones para realizar la comparativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openpilot-Mobilint-ARIES (Scarab, conduccion) | no disponible | no disponible | 7,81 FPS; coseno 0,9990 frente a ORT FP32 | MIT | Hugging Face (Xylolabs) |
| openpilot-Mobilint-ARIES (Super Leicht 2, DM) | no disponible | no disponible | 12,99 FPS; coseno 0,9993 | MIT | Hugging Face (Xylolabs) |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento, tool calling ni capacidades multilingues.
- El rendimiento esta ligado al hardware MLA100 y al runtime `aries-open-runtime`; no se ha validado sobre GPU ni sobre otras NPUs.
- Limitacion de ejecucion: los operadores no soportados por la NPU se ejecutan en CPU del host y dominan el tiempo por fotograma (hasta 101,51 ms de 128,39 ms en Scarab).
- Sesgos y riesgos de alucinacion no documentados; se trata de modelos de percepcion y control, con riesgo inherente de decisiones erróneas en conduccion.
- Uso en vehiculo real: los datos de FPS y similitud proceden de 30 fotogramas de un Kia EV6 y de una comparacion numerica, no de pruebas en carretera ni de homologacion.
- Restriccion de licencia: MIT en el empaquetado y en los modelos de origen de Comma.ai; se debe conservar el aviso de copyright. No se especifican restricciones adicionales de uso comercial.
- Descargo de marca: proyecto comunitario independiente, no afiliado ni patrocinado por Mobilint, Inc.; ARIES y Mobilint son marcas de Mobilint.
- Los ficheros de conduccion de Springbock y Scarab son identicos (renombrado por comma), por lo que no deben contarse como versiones distintas.
- Verbosidad y tamano: 43 paquetes y 1,6 GB; conviene descargar solo los subdirectorios necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-Mobilint-ARIES
- Modelo de origen: https://github.com/commaai/openpilot
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio de compilacion/cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `BENCHMARKS.md` en el repositorio de Hugging Face
- Manifiesto de paquetes: `MANIFEST` en el repositorio de Hugging Face
