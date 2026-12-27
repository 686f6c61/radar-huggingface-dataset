# Xylolabs/Raon-1-mini-tt-model

## Resumen

Raon-1-mini-tt-model es un paquete de despliegue publicado por Xylolabs para ejecutar el modelo de generacion de texto KRAFTON/Raon-1-mini sobre aceleradores Tenstorrent Blackhole P150 mediante tensix-runner y ttnn 0.83.0. No se trata de un modelo entrenado desde cero, sino de una adaptacion (finetune/empaquetado) de los pesos base de KRAFTON a un backend de hardware especifico, con cuantizacion bfp4 empaquetada.

El paquete expone un servidor HTTP compatible con la API de OpenAI, gestionado a traves de tt-model-manager y con un manifiesto que automatiza la descarga de pesos (25,18 GB) y la compilacion de kernels. Su relevancia actual reside en que demuestra la portabilidad de un modelo de gran tamano a aceleradores alternativos a las GPU NVIDIA, algo escaso en el ecosistema open source.

La informacion disponible no detalla la arquitectura interna, el numero de parametros ni la longitud de contexto nativa del modelo base; las especificaciones que siguen se limitan a lo que el autor documenta en la model card, indicando explicitamente los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base KRAFTON/Raon-1-mini; backbone transformer inferido, no confirmado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens en el servidor (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp4 empaquetado (`bfp4m-packed/`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | pesos bfp4 empaquetados en Xylolabs/Raon-1-mini-Tenstorrent-Tensix (25,18 GB); formato original del modelo base no disponible |

## Arquitectura y entrenamiento

El paquete es una adaptacion de inferencia, no un modelo nuevo: apunta al checkpoint KRAFTON/Raon-1-mini y distribuye un entorno compilado para Blackhole P150 (un chip Blackhole) usando tensix-runner sobre `ttnn==0.83.0`, con un manifiesto y scripts de instalacion que provisionan SFPI 7.96.0 en el venv del bundle si es necesario. La cuantizacion aplicada es bfp4 (formato de bloque de punto flotante de Tenstorrent) empaquetada en `bfp4m-packed/`, con un total de 25,18 GB de pesos referenciados por el hash `6ede49629459`.

No se documenta en la informacion disponible nada sobre datos de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones de arquitectura del modelo base. El proceso de compilacion de kernels a `.tt-cache` es parte del flujo de despliegue: la primera ejecucion tarda 191 s en un chip de un TT-QuietBox 2 con cuatro nucleos de CPU, y las inferencias sobre longitudes nuevas de prompt tardan hasta 25 s la primera vez y hasta 2 s en repeticiones (con prompts de hasta 373 tokens).

## Capacidades

- Generacion de texto en un servidor HTTP compatible con la API de OpenAI, lo que permite integrarlo con clientes y librerias que hablan el protocolo de OpenAI.
- Soporte de tool calling declarado en el flujo de verificacion del bundle (`tt-model check --tools`), aunque no se detalla el formato exacto de llamadas a herramientas.
- Ejecucion en hardware Tenstorrent Blackhole P150 mediante tt-model-manager, con comandos de ciclo de vida (`pull`, `serve`, `check`, `stop`).
- Capacidades multilingues: no disponibles.
- Vision, audio, modo de razonamiento o thinking: no disponibles en la informacion proporcionada.
- Ejecucion secuencial de peticiones (`max_num_seqs = 1`), sin batching concurrente.

## Casos de uso

- Inferencia local sobre hardware Tenstorrent: desplegar generacion de texto en una estacion con Blackhole P150 sin depender de GPU NVIDIA, usando tt-model-manager para descargar el bundle y los pesos y exponer un endpoint compatible con OpenAI.
- Prototipado de aplicaciones con clientes OpenAI-compatibles: cualquier aplicacion que ya consuma la API de OpenAI puede apuntar a `http://localhost:20000` tras `tt-model serve`, cambiando solo la base URL y la clave.
- Evaluacion y benchmarking comparativo de backends: el flujo `tt-model check` con y sin herramientas permite validar de forma rapida que el servidor responde correctamente tras la compilacion inicial de kernels.
- Integracion en agentes de desarrollo: el prompt de arranque para agentes de codigo permite que un asistente autoconfigure el entorno (requisitos: Linux x86_64, TT-KMD >= 2.11, Blackhole P150) y levante el servicio.
- Generacion de texto con ventana de contexto moderada: tareas de resumen, clasificacion o conversacion de un solo turno con prompts de hasta 4224 tokens y cadenas de hasta 373 tokens de prompt verificadas en las pruebas de latencia.
- Entornos de investigacion con un unico usuario: al limitar `max_num_seqs = 1`, el modelo encaja en estaciones de trabajo donde el trafico es secuencial y la prioridad es validar la portabilidad del modelo base a Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la publicacion Xylolabs/Raon-1-mini-Tenstorrent-Tensix para informes de precision y mediciones, pero los numeros no se incluyen en la informacion proporcionada.

Datos de rendimiento de despliegue que si aparecen: compilacion inicial de kernels en `.tt-cache` de 191 s en un chip de TT-QuietBox 2 con cuatro nucleos de CPU; primera inferencia sobre una longitud de prompt nueva de hasta 25 s y hasta 2 s en repeticion, con prompts de hasta 373 tokens.

## Requisitos de hardware

- Acelerador obligatorio: un chip Tenstorrent Blackhole P150 (etiquetas `blackhole`, `p150`; el flujo de referencia usa un chip de un TT-QuietBox 2). No hay informacion de soporte para Wormhole, otros chasis Tenstorrent ni GPU convencionales.
- VRAM/ memoria: los pesos cuantizados en bfp4 empaquetado ocupan 25,18 GB; no se indica el presupuesto de memoria de trabajo ni si cabe en variantes de menor capacidad.
- GPU de consumo: no disponible; el bundle no esta pensado para RTX, A100 ni H100.
- Sistema: Linux x86_64, driver TT-KMD >= 2.11, tt-model-manager; SFPI 7.96.0 se instala en el venv del bundle si falta.
- Despliegue: `tt-model pull` + `tt-model serve --port 20000` sobre tensix-runner con `ttnn==0.83.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como backends de este paquete (la etiqueta `vllm` aparece en los tags del repositorio, sin mas detalle).
- Latencia y throughput: maxima concurrencia de 1 peticion (`max_num_seqs = 1`), contexto maximo 4224; latencias de arranque y primera generacion descritas arriba; throughput sostenido no disponible.

## Comparativa con modelos similares

| Aspecto | Raon-1-mini-tt-model | KRAFTON/Raon-1-mini (modelo base) | Otras adaptaciones a Tenstorrent |
|---|---|---|---|
| Parametros | no disponible | no disponible | no disponible |
| Contexto | 4224 tokens (limite del servidor) | no disponible | no disponible |
| Cuantizacion | bfp4 empaquetado | no disponible | no disponible |
| Licencia | apache-2.0 | apache-2.0 | no disponible |
| Hardware | Blackhole P150 | no disponible | no disponible |
| Rendimiento | benchmarks no disponibles | benchmarks no disponibles | no disponible |

No se dispone de datos de rendimiento ni de caracteristicas equivalentes de KRAFTON/Raon-1-mini en la informacion proporcionada como para emitir una comparativa cuantitativa; la tabla recoge unicamente los campos documentados.

## Limitaciones y advertencias

- Servidor OpenAI de una sola peticion simultanea (`max_num_seqs = 1`): no soporta batching concurrente ni cargas de produccion con varios usuarios.
- Contexto recortado a 4224 tokens en el servidor; prompts mas largos no estan soportados por esta configuracion.
- La primera puesta en marcha es lenta: compilacion de kernels de 191 s y hasta 25 s por la primera inferencia de cada longitud de prompt nueva, con el ejemplo de prompts de 373 tokens.
- Dependencia fuerte de un hardware y un stack concretos (Blackhole P150, TT-KMD >= 2.11, Linux x86_64, ttnn 0.83.0, SFPI 7.96.0); no hay evidencia de portabilidad a otros aceleradores o sistemas operativos.
- La model card agota rapidamente los datos: no hay informacion sobre idiomas, sesgos, riesgos de alucinacion, tamano real del modelo base ni evaluaciones de calidad. Cualquier uso en produccion requiere validacion propia.
- Licencia Apache-2.0 tanto para scripts como para los pesos (via KRAFTON/Raon-1-mini), pero la model card solo cita los archivos `LICENSE` y `NOTICE` del bundle; revisar los terminos del modelo base antes de uso comercial.
- Proyecto comunitario independiente: la propia ficha aclara que no esta afiliado ni respaldado por Tenstorrent Inc., y que Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio sin descargas ni likes en el momento de la consulta y sin fecha de actualizacion posterior a la creacion: el soporte de la comunidad es minimo.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Xylolabs/Raon-1-mini-tt-model
- Pesos para Tenstorrent Tensix: https://huggingface.co/Xylolabs/Raon-1-mini-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/400dfc5584eef7a2ea84ad40adff19a0afa6d3b6
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (logo del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
