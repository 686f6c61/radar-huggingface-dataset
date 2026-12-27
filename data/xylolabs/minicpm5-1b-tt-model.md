# Xylolabs/MiniCPM5-1B-tt-model

## Resumen

MiniCPM5-1B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo openbmb/MiniCPM5-1B (1B parametros, licencia Apache-2.0) sobre un acelerador Tenstorrent Blackhole P150. No se trata de un modelo entrenado desde cero, sino de una adaptacion de inferencia: los pesos se sirven en formato bfp8 (1,53 GB) mediante los repositorios tensix-runner, tensix-kernels y ttnn 0.83.0, expuestos a traves de un servidor HTTP compatible con la API de OpenAI.

El paquete esta orientado a desarrolladores que quieren probar modelos pequenos de texto en hardware Tenstorrent sin escribir kernels propios. Incluye un manifiesto, install.sh y el flujo de gestion tt-model (pull, serve, check, stop) que aprovisiona el entorno Linux x86_64 con TT-KMD >= 2.11.

Su interes practico radica en las cifras publicadas por el autor: con ISL 512 y OSL 128 sobre un solo chip Blackhole P150 se miden 29,9 ms de TTFT, 17.133,5 tokens/s de prefill (pp) y 253,79 tokens/s de generacion (tg) con un consumo de 60 W y 0,216 J/token. Es una referencia concreta del rendimiento de LLM de 1B en silicio Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (heredada de openbmb/MiniCPM5-1B) |
| Parametros totales | 1B (segun nombre del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (max_model_len del servidor de inferencia) |
| Tipos de cuantizacion | bfp8 (formato de pesos y activacion de Tenstorrent Blackhole); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos y scripts del bundle) |
| Formato de pesos | cache TT-NN compilada (.tt-cache) + pesos bfp8 (1,53 GB) |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: reempaqueta los pesos de openbmb/MiniCPM5-1B para el stack nativo de Tenstorrent. Los pesos se cargan desde Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix (revision 855e7421b9be, directorio bfp8/, 1,53 GB), compilados con tensix-runner y tensix-kernels sobre ttnn 0.83.0. El servidor resultante es un HTTP compatible con OpenAI, con max_num_seqs = 1 y max_model_len = 4224.

La innovacion tecnica esta en el tooling de ejecucion: tt-model-manager gestiona descarga, arranque y parada; install.sh instala SFPI 7.96.0 en el entorno virtual del bundle; y en el primer lanzamiento se compilan los kernels TT-NN por longitud de prompt en .tt-cache. La model card menciona ejemplos de bfloat8 (bfp8) sobre Tensix y da una cifra de d4096 de 210,17 dentro del perfil p150. No se detallan datos de entrenamiento, dataset ni tecnicas de alineacion del modelo base.

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation).
- Soporte de tool calling, expuesto con tt-model check --tools y mejorado en la actualizacion del 27/12/2026 (resultados de herramientas en formato nativo del modelo, etiquetas think preservadas en las respuestas).
- Uso como agente multietapa via terminal, con prompts como "Run Xylolabs/MiniCPM5-1B-tt-model in tt-model".
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento, codigo y matematicas: determinados por el modelo base MiniCPM5-1B; no se especifican aquí.
- Servidor HTTP compatible con OpenAI para integracion con clientes existentes.

## Casos de uso

- Pruebas de concepto de LLM de 1B sobre Tenstorrent Blackhole: un desarrollador instala tt-model, descarga el bundle y valida en minutos que su hardware P150 ejecuta generacion con un endpoint OpenAI.
- Desarrollo de copilotos para agentes de codigo: el modelo se usa como backend de un agente que ejecuta tt-model check --tools y consulta herramientas via el protocolo OpenAI.
- Benchmarking energetico en edge/datacenter alternativo: las metricas J/token (0,216) y consumo 60 W permiten comparar con GPU consumer en tareas de generacion.
- Inferencia local on-premise con baja latencia: TTFT de 29,9 ms a ISL 512 es adecuada para asistentes de texto corto en una sola peticion concurrente.
- Prototipado de aplicaciones que solo necesitan prompts de hasta 4k tokens, como resumen, clasificacion o extraccion estructurada.
- Educacion e investigacion: material reproducible para estudiar el stack TT-NN, la compilacion de kernels y el formato bfp8 sin partir de cero.
- Fine-tuning y ajuste posterior del modelo base, exportando a bfp8 y publicando en el catalogo tt-model.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 29,9 | 17.133,5 | 253,79 | 60,0 | 0,216 | 1 chip bfp8; d4096: 210,17 |

Mediciones realizadas por el autor en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). No se publican resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card remite a Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix para divergencia KL y precision de respuesta.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole P150 (1 chip). No se documenta ejecucion en CPU ni en GPU en esta ficha.
- Host Linux x86_64 con TT-KMD >= 2.11.
- Pesos en bfp8 de 1,53 GB; el espacio adicional en disco proviene de los kernels compilados en .tt-cache.
- Consumo medido: 60 W en el perfil p150 (ISL 512, OSL 128, un usuario).
- Software: tt-model-manager, tensix-runner, tensix-kernels y ttnn 0.83.0; install.sh provisiona SFPI 7.96.0.
- Latencia y throughput estimados: TTFT 29,9 ms, 253,79 tok/s en generacion, hasta 17.133,5 tok/s en prefill.
- No cabe en GPU consumer: el bundle esta orientado a Tenstorrent Blackhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Estado |
|---|---|---|---|---|---|
| MiniCPM5-1B-tt-model | 1B | 4224 | Apache-2.0 | Blackhole P150 | Publicado en HF |
| openbmb/MiniCPM5-1B | 1B (no disponible el detalle exacto) | no disponible | Apache-2.0 | CPU/GPU generica | No disponible |
| Modelos de 1B en GPU consumer | no disponible | no disponible | no disponible | RTX 4090, etc. | No disponible |

La comparativa con modelos de la misma categoria y documents sobre contexto/rendimiento del base no estan disponibles en la informacion proporcionada. El diferencial del modelo es la ejecucion nativa en Tenstorrent con metricas de eficiencia energetica documentadas.

## Limitaciones y advertencias

- Servidor OpenAI de una sola peticion concurrente: max_num_seqs = 1, max_model_len = 4224. No es apto para cargas multi-usuario sin replicar el servicio.
- Primer arranque lento: compila kernels TT-NN por longitud de prompt en .tt-cache.
- Hardware muy especifico: requiere Blackhole P150, kernel driver TT-KMD >= 2.11 y Linux x86_64.
- Idiomas y sesgos del modelo base: no documentados en esta informacion; riesgo de alucinacion propio de un LLM de 1B con contexto corto.
- Licencia Apache-2.0: permite uso comercial de pesos y scripts, pero el proyecto no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas.
- Revision de pesos sujeta a cambios: el changelog del 27/12/2026 corrige formato de resultados de herramientas y errores de peticiones; la version del bundle debe revisarse antes de produccion.
- Metrica d4096 y divergencia KL se publican en otro repositorio; sin ellas no hay validacion numerica de calidad en este paquete.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-tt-model
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Pesos Tenstorrent: https://huggingface.co/Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Assets de la marca Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
