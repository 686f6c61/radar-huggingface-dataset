# Xylolabs/ETA0-27B-tt-model

## Resumen

ETA0-27B-tt-model es un paquete de despliegue de terceros publicado por Xylolabs que permite ejecutar el modelo base OpenMOSS-Team/ETA0-27B (27.000 millones de parametros) sobre aceleradores Tenstorrent Blackhole. No es un modelo nuevo: es un bundle de scripts, manifiesto y pesos cuantizados en formato bfp4-packed (18,41 GB) que se sirve mediante un servidor HTTP compatible con la API de OpenAI, construido sobre tensix-runner, tensix-kernels y ttnn 0.83.0.

El interes practico del paquete es que demuestra la viabilidad de servir un modelo de 27B en hardware no-GPU (un chip Blackhole P150 de un solo die, o configuraciones p300/p300x2 de 2 y 4 chips) con un throughput de 21,13 tokens/s en un chip y 48,73 tokens/s en cuatro chips, con un consumo de 77,8 W y 261,0 W respectivamente.

El modelo base ETA0-27B es un transformer de texto con licencia Apache-2.0, y este bundle hereda esa licencia para los pesos. La ficha describe tanto el modelo base como las particularidades del despliegue en Tenstorrent, que es lo que distingue a este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base OpenMOSS-Team/ETA0-27B); bundle de despliegue sobre TT-NN |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor HTTP) |
| Tipos de cuantizacion | bfp4-packed (formato Tensix BFP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto; pesos heredan la licencia de OpenMOSS-Team/ETA0-27B) |
| Formato de pesos | bfp4-packed (18,41 GB), cargados desde Xylolabs/ETA0-27B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo base ETA0-27B es un transformer de 27.000 millones de parametros desarrollado por OpenMOSS-Team. La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, dimension de atencion, tipo de atencion, datos de entrenamiento, uso de RLHF/DPO o composicion del dataset). El bundle de Xylolabs no modifica el modelo: lo cuantiza a bfp4-packed y lo ejecuta en el stack de software de Tenstorrent.

La innovacion tecnica del paquete reside en la cadena de ejecucion: tensix-runner y tensix-kernels sobre ttnn 0.83.0 exponen un servidor HTTP compatible con OpenAI, y el primer arranque compila kernels TT-NN por longitud de prompt en un directorio `.tt-cache`. El peso cuantizado ocupa 18,41 GB, lo que permite cargar un modelo de 27B en un unico chip Blackhole P150.

## Capacidades

- Generacion de texto en modo servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling: el README incluye `tt-model check --tools` como verificacion.
- Servicio de un solo request simultaneo (`max_num_seqs = 1`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: el modelo base podria soportarlos, pero este bundle solo sirve texto; las entradas de imagen y audio no se enrutan por el endpoint HTTP.

## Casos de uso

- Prototipado en hardware Tenstorrent: evaluar el rendimiento real de un modelo de 27B en un chip Blackhole P150 antes de invertir en configuraciones p300 o p300x2, usando `tt-model serve` y las metricas de TTFT y tokens/s publicadas.
- Inferencia de baja potencia en edge: desplegar un modelo de 27B con 77,8 W de consumo en un chip P150 para entornos donde el consumo electrico es una restriccion dura (por ejemplo, estaciones de trabajo o equipos embebidos con QuietBox 2).
- Asistente de texto en un servidor local compatible con OpenAI: integrar el endpoint en aplicaciones existentes que ya hablan con la API de OpenAI sin cambiar el codigo cliente, aceptando la restriccion de un request simultaneo.
- Evaluacion de cuantizacion bfp4: comparar la divergencia KL y la precision de respuesta del modelo cuantizado frente al modelo base en fp16/bf16, usando los datos de referencia publicados en Xylolabs/ETA0-27B-Tenstorrent-Tensix.
- Pruebas de tool calling en pipelines de agentes: verificar con `tt-model check --tools` que el modelo responde correctamente a esquemas de funciones antes de integrarlo en un flujo de agente.
- Benchmark de escalado multi-chip: medir el escalado de throughput de 1 a 2 y 4 chips (21,13 -> 31,64 -> 48,73 tokens/s) para dimensionar una infraestructura de inferencia basada en Blackhole.

## Benchmarks y rendimiento

Rendimiento medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0), con ISL 512 y OSL 128, un usuario:

| Perfil | Chips | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 508,4 | 1.007,0 | 21,13 | 77,8 | 3,593 |
| p300 | 2 | 322,0 | 1.590,1 | 31,64 | 141,7 | 4,254 |
| p300x2 | 4 | 235,5 | 2.173,8 | 48,73 | 261,0 | 5,015 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El README remite a Xylolabs/ETA0-27B-Tenstorrent-Tensix para datos de divergencia KL y precision de respuesta.

## Requisitos de hardware

- VRAM/ memoria del acelerador: 18,41 GB de pesos en bfp4-packed; cabe en un unico chip Blackhole P150.
- GPU/acelerador recomendado: Tenstorrent Blackhole P150 (1 chip), p300 (2 chips) o p300x2 (4 chips); el entorno de referencia es QuietBox 2 con 4x Blackhole p300c a 180 W TDP.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, tt-model-manager, ttnn 0.83.0. El script `install.sh` instala SFPI 7.96.0 en el venv del bundle si es necesario.
- No es compatible con GPU consumer NVIDIA/AMD: el bundle esta atado al stack TT-NN de Tenstorrent.
- Despliegue: `tt-model pull`, `tt-model serve` (servidor HTTP compatible con OpenAI en el puerto 20000), `tt-model check`, `tt-model stop`.
- Latencia y throughput: TTFT de 508,4 ms (1 chip) a 235,5 ms (4 chips); generacion de 21,13 a 48,73 tokens/s segun configuracion.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| ETA0-27B-tt-model (este) | 27B | 4224 | Apache-2.0 | Tenstorrent Blackhole | Bundle bfp4, servidor OpenAI, 1 request |
| OpenMOSS-Team/ETA0-27B | 27B | no disponible | Apache-2.0 | GPU generica | Modelo base sin cuantizar |
| Xylolabs/ETA0-27B-Tenstorrent-Tensix | 27B | no disponible | Apache-2.0 | Tenstorrent Blackhole | Pesos bfp4-packed y metricas de calidad |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor de un solo request (`max_num_seqs = 1`): no apto para cargas concurrentes sin desplegar varias instancias.
- Contexto limitado a 4224 tokens (`max_model_len = 4224`), muy por debajo de los modelos actuales de contexto largo.
- Solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP, aunque el modelo base pudiera soportarlas.
- La primera ejecucion compila kernels TT-NN por longitud de prompt, lo que introduce latencia inicial y consume espacio en `.tt-cache`.
- Dependencia fuerte del stack Tenstorrent (TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0) y de Linux x86_64; no hay soporte para GPU convencional.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones de calidad en la informacion disponible; el modelo base es de terceros y sus sesgos no estan documentados aqui.
- Uso comercial: los scripts y el manifiesto son Apache-2.0; los pesos siguen la licencia Apache-2.0 de OpenMOSS-Team/ETA0-27B, por lo que el uso comercial esta permitido con las obligaciones habituales de atribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-tt-model
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Pesos cuantizados: https://huggingface.co/Xylolabs/ETA0-27B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
