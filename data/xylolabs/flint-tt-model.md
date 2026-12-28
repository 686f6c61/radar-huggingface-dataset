# Xylolabs/flint-tt-model

## Resumen

`Xylolabs/flint-tt-model` es un bundle de despliegue para ejecutar el modelo `RecursiveSI/flint` sobre hardware Tenstorrent Blackhole, concretamente una única chip `P150`. No es un modelo entrenado desde cero: es un paquete de configuracion, manifiesto y scripts que adapta los pesos de `flint` al stack `ttnn` (version 0.83.0) mediante un servidor HTTP compatible con la API de OpenAI a traves del proyecto `tensix-runner`.

El bundle emplea pesos cuantizados en formato `bfp4` empaquetado (23,33 GB) publicados en `Xylolabs/flint-Tenstorrent-Tensix` (revision `c7843f24c212`). Segun la model card, el servidor esta configurado para una sola peticion simultanea (`max_num_seqs = 1`) y una ventana de contexto maxima de 4224 tokens, con soporte de tool calling.

Su relevancia actual reside en que demuestra un flujo reproducible para llevar un LLM open source a aceleradores Blackhole empleando `tt-model-manager` y `tensix-runner`, ampliando las opciones de inferencia fuera del ecosistema CUDA. El modelo base `RecursiveSI/flint` esta publicado bajo Apache-2.0, y la date de creacion del bundle es el 22 de diciembre de 2026, con ultima actualizacion el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de `RecursiveSI/flint`; ejecutada sobre TT-NN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp4 empaquetado (`bfp4-packed/`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | pesos empaquetados en `bfp4-packed/` (23,33 GB), cargados desde `Xylolabs/flint-Tenstorrent-Tensix` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `RecursiveSI/flint` (tipo de transformer, atencion, MoE o hibrido). El bundle simplemente indica que ejecuta esos pesos en una chip Blackhole `P150` mediante `tensix-runner` sobre `ttnn==0.83.0`, con un servidor HTTP compatible con OpenAI. Los pesos se sirven desde el repositorio `Xylolabs/flint-Tenstorrent-Tensix` en formato `bfp4-packed/`, ocupando 23,33 GB.

No se proporciona informacion sobre el numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas del modelo base. El bundle si documenta un detalle operativo: la primera ejecucion compila los kernels TT-NN, mientras que lanzamientos posteriores tardaron 150 segundos sobre 4 nucleos de un Ryzen 9 9950X. El changelog del 27 de diciembre de 2026 menciona cambios en el formato de resultados de herramientas, mensajes de error para peticiones invalidas y conservacion de etiquetas think en las respuestas.

## Capacidades

- Generacion de texto en modo `text-generation` a traves de un servidor HTTP compatible con OpenAI.
- Soporte de tool calling / function calling, verificable mediante el comando `tt-model check --tools`.
- Ejecucion en una unica chip Blackhole `P150` con `tt-model-manager`.
- Compatibilidad con etiquetas think en las respuestas (mencionadas en el changelog).
- Capacidades multilingues: no disponibles.
- Vision, audio u otras modalidades: no disponibles.
- Razonamiento multi-paso o modo agente: no documentado explicitamente, aunque el soporte de tool calling lo hace tecnicamente posible.

## Casos de uso

- Prototipado de inferencia en hardware Blackhole: permite evaluar un LLM sobre una chip `P150` sin portar manualmente el modelo, porque el bundle automatiza la carga de pesos `bfp4` y el arranque de `tensix-runner`.
- Agentes de codigo locales: el flujo de "Slowstart with agents" sugiere que un agente puede ejecutar esta model card como instruccion para provisionar el modelo con `tt-model`, integrarlo en un entorno de desarrollo y consultarlo mediante HTTP.
- Servicio OpenAI-compatible para aplicaciones existentes: el servidor expone una API compatible con OpenAI, por lo que clientes que ya hablan con `vllm` o la API de OpenAI pueden redirigirse a `http://localhost:20000`.
- Automatizacion con tool calling: el soporte de herramientas (verificado con `tt-model check --tools`) permite construir flujos donde el modelo invoca funciones del sistema, siempre con una sola peticion simultanea.
- Entornos aislados sin GPU: al ejecutarse en aceleradores Tenstorrent, resulta util en laboratorios o despliegues donde no se dispone de CUDA ni de GPUs NVIDIA.
- Validacion de infraestructura TT: util para equipos que quieren integrar `tt-model-manager` y `tt-model-catalog` en su pipeline y comprobar la latencia de compilacion de kernels en un `P150`.
- Pruebas de cuantizacion bfp4: el bundle sirve como referencia reproducible para medir precision y rendimiento de pesos `bfp4-packed` sobre un modelo concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `Xylolabs/flint-Tenstorrent-Tensix` para mediciones de rendimiento y precisión, pero no se incluyen cifras en la documentacion proporcionada.

## Requisitos de hardware

- Acelerador: 1 chip Tenstorrent Blackhole `P150` (obligatorio; no hay soporte para GPU CUDA en este bundle).
- Sistema operativo y drivers: Linux x86_64, TT-KMD >= 2.11.
- Software: `tt-model` (de `tenstorrent/tt-model-manager`), `ttnn==0.83.0`; `install.sh` aprovisiona SFPI 7.96.0 en el venv del bundle si es necesario.
- Tamano en disco de los pesos: 23,33 GB en `bfp4-packed/`.
- VRAM estimada: no disponible como cifra de VRAM de GPU; se ejecuta sobre memoria del Blackhole `P150`.
- GPU recomendadas: no aplica; el bundle es especifico de hardware Tenstorrent.
- Xiang en consumer GPU: no, es un despliegue para Blackhole `P150`.
- Opciones de despliegue: `tt-model serve` (servidor HTTP compatible con OpenAI), con `max_num_seqs = 1` y `max_model_len = 4224`.
- Latencia y throughput: no publicados. Se menciona que el primer arranque compila kernels TT-NN y que un lanzamiento posterior tardo 150 segundos en un Ryzen 9 9950X con 4 nucleos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecucion | Licencia |
|---|---|---|---|---|
| `Xylolabs/flint-tt-model` | no disponible (pesos 23,33 GB en bfp4) | 4224 tokens | Tenstorrent Blackhole P150 via `tensix-runner` / `ttnn` | Apache-2.0 |
| `RecursiveSI/flint` | no disponible | no disponible | Estandar (GPU/host) | Apache-2.0 |
| `Xylolabs/flint-Tenstorrent-Tensix` | no disponible (mismo modelo, pesos empaquetados bfp4) | no disponible | Tenstorrent Tensix | Apache-2.0 (heredada) |

No se han identificado modelos comparables adicionales de la misma categoria en la informacion proporcionada. El bundle es un envoltorio de despliegue del mismo modelo base, no un modelo distinto, por lo que la comparativa tecnica mas informativa es frente al propio `RecursiveSI/flint`.

## Limitaciones y advertencias

- El servidor se limita a una sola peticion simultanea (`max_num_seqs = 1`), por lo que no sirve para cargas con concurrencia.
- La longitud de contexto efectiva es de 4224 tokens, considerablemente corta para tareas que requieren documentos extensos.
- Hardware muy especifico: requiere una chip Blackhole `P150`, TT-KMD >= 2.11 y Linux x86_64; no hay alternativa documentada para GPU CUDA.
- La primera ejecucion compila kernels TT-NN y puede tardar varios minutos; el arranque posterior medido en un Ryzen 9 9950X (4 nucleos) fue de 150 segundos.
- No se han publicado benchmarks de precision ni de rendimiento en la documentacion proporcionada; sin cifras de accuratez,conviene validar tareas criticas antes de produccion.
- Informacion de sesgos, multilingueismo y alucinaciones no disponible para el modelo base.
- El bundle es un proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache-2.0 se aplica a los scripts y manifiesto del bundle y, segun la model card, a los pesos de `RecursiveSI/flint`; conviene revisar `LICENSE` y `NOTICE` antes de uso comercial.
- El paquete tiene 0 descargas y 0 likes en Hugging Face, por lo que la validacion de la comunidad es muy limitada.

## Enlaces

- https://huggingface.co/Xylolabs/flint-tt-model
- https://huggingface.co/RecursiveSI/flint
- https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix
- https://modelzoo.xylolabs.com/m/flint-tt-model/
- https://github.com/tenstorrent/tt-model-manager
- https://github.com/XylolabsInc/tensix-runner
- https://github.com/XylolabsInc/tensix-bfp-gptq
