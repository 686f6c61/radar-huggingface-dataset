# Xylolabs/KORMo-Web-11B-tt-model

## Resumen

KORMo-Web-11B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo KORMo-VL/KORMo-Web-11B sobre un acelerador Tenstorrent Blackhole P150 mediante el stack TT-NN (ttnn 0.83.0). No se trata de un modelo entrenado desde cero: es un bundle de inferencia con scripts, manifiesto y pesos precompilados en formato bfp8 (13,27 GB) que expone el modelo base a través de un servidor HTTP compatible con la API de OpenAI.

El modelo base, KORMo-Web-11B, es un modelo de 11.000 millones de parámetros orientado a tareas web y entrenado para emitir acciones de navegador (por ejemplo, llamadas de tipo `click`). El bundle sirve únicamente la parte de texto (texto de entrada, texto de salida) y está pensado para entornos Linux x86_64 con una Blackhole P150, TT-KMD >= 2.11 y el gestor `tt-model` de Tenstorrent.

Su relevancia actual es de nicho pero concreta: ofrece una vía reproducible para ejecutar un modelo de 11B en hardware Tenstorrent sin GPU NVIDIA, con cuantización bfp8 nativa del acelerador y servidor compatible con OpenAI. El proyecto es una iniciativa comunitaria independiente, sin afiliación con Tenstorrent Inc., y se publica bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (el tag `llava_onevision` sugiere una base tipo LLaVA-OneVision, sin confirmacion del autor) |
| Parametros totales | 11B (segun el nombre del modelo base, KORMo-Web-11B) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 (pesos empaquetados en `bfp8-packed/`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y manifiesto: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos: Apache-2.0 segun el modelo base) |
| Formato de pesos | Pesos precompilados para TT-NN en `bfp8-packed/` (13,27 GB), cargados desde Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base KORMo-Web-11B: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o cabezas de atencion. El tag `llava_onevision` apunta a que el modelo base deriva de la familia LLaVA-OneVision, pero el bundle `tt-model` sirve exclusivamente la parte de texto, por lo que las capacidades de vision del modelo original no estan expuestas en esta distribucion.

Tampoco se publican datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo unico que indica la model card es que KORMo-Web esta entrenado para acciones de navegador: si se le ofrece otra herramienta, puede seguir respondiendo con una llamada `click`, igual que el modelo original. La innovacion tecnica del bundle es de despliegue: compilacion de kernels TT-NN, cuantizacion bfp8 para Tensix y un servidor HTTP compatible con OpenAI con `max_num_seqs = 1` y `max_model_len = 4224`.

## Capacidades

- Generacion de texto (entrada de texto, salida de texto; la parte de vision del modelo base no se sirve en este bundle).
- Llamadas a herramientas (tool calling): la model card confirma que las llamadas a herramientas conservan los tipos de los argumentos y que el streaming mantiene las listas y oculta las cadenas de parada.
- Comportamiento orientado a agentes web: el modelo base esta entrenado para emitir acciones de navegador, como llamadas `click`.
- Modo de razonamiento opcional: desactivado por defecto; se activa por peticion con `"chat_template_kwargs": {"enable_thinking": true}` (etiquetas think).
- Servidor HTTP compatible con OpenAI para integracion directa con clientes existentes.
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Automatizacion de navegador con agentes: el modelo puede recibir el estado de una pagina y emitir acciones como `click` mediante tool calling, lo que permite construir agentes web que operen sobre el DOM o capturas descritas en texto.
- Integracion en pipelines con clientes OpenAI: al exponer un endpoint compatible con la API de OpenAI en el puerto 20000, se puede conectar a librerias y frameworks que ya hablan ese protocolo sin escribir adaptadores nuevos.
- Despliegue en hardware Tenstorrent sin GPU NVIDIA: el bundle esta pensado para una Blackhole P150 con TT-KMD >= 2.11, lo que permite evaluar cargas de 11B en aceleradores Tensix en lugar de CUDA.
- Pruebas de cuantizacion bfp8: util para medir el impacto de la cuantizacion bfp8 nativa de Tensix frente a FP16/BF16 en tareas de generacion de texto y llamadas a herramientas.
- Prototipado de agentes de un solo hilo: con `max_num_seqs = 1` y 4224 tokens de contexto, encaja en escenarios de un unico usuario o tareas secuenciales donde no se requiere concurrencia alta.
- Evaluacion comparativa de stacks de inferencia: sirve como referencia para comparar el rendimiento de TT-NN frente a vLLM en GPU con el mismo modelo base y la misma ventana de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix para mediciones de rendimiento y precisión, pero no incluye cifras en esta ficha.

Datos operativos conocidos: la primera ejecucion compila los kernels TT-NN; el siguiente arranque tardo 3 minutos en 4 nucleos de un Ryzen 9 9950X. El servidor es de peticion unica (`max_num_seqs = 1`, `max_model_len = 4224`). No hay cifras de latencia ni de throughput (tokens/s) publicadas.

## Requisitos de hardware

- Acelerador obligatorio: 1 chip Tenstorrent Blackhole P150.
- Sistema operativo: Linux x86_64.
- Requisito de driver: TT-KMD >= 2.11.
- Software: `tt-model` (tenstorrent/tt-model-manager), `ttnn==0.83.0`, `tensix-runner` y `tensix-kernels` con commits fijados en `install.sh`; SFPI 7.96.0 se aprovisiona en el venv del bundle si hace falta.
- Peso en disco: 13,27 GB de pesos en `bfp8-packed/`.
- No cabe en GPU de consumo: el bundle no se ejecuta sobre CUDA ni sobre GPU consumer; requiere hardware Tenstorrent.
- Despliegue: `tt-model pull Xylolabs/KORMo-Web-11B-tt-model --with-weights`, `tt-model serve ... --port 20000`, `tt-model check "..."`, `tt-model stop ...`.
- Latencia y throughput: no disponibles; el arranque tras compilacion tarda unos 3 minutos en 4 nucleos de un Ryzen 9 9950X.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables en la informacion proporcionada para construir una comparativa fiable.

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| KORMo-Web-11B-tt-model | 11B | 4224 tokens | Apache-2.0 | Tenstorrent Blackhole P150 |
| KORMo-VL/KORMo-Web-11B | 11B | No disponible | Apache-2.0 | GPU / CPU (segun despliegue) |
| Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix | 11B | No disponible | Apache-2.0 | Tenstorrent Tensix |
| Alternativas de 11B en GPU | No disponible | No disponible | No disponible | CUDA |

## Limitaciones y advertencias

- Solo texto: el bundle sirve la parte de texto del modelo base; las capacidades de vision sugeridas por el tag `llava_onevision` no estan expuestas.
- Contexto corto: 4224 tokens, inferior a la mayoria de modelos contemporaneos, lo que limita conversaciones largas y entradas extensas.
- Sin concurrencia: `max_num_seqs = 1` implica una sola peticion en vuelo; no es adecuado para servir a multiples usuarios en produccion.
- Sesgo hacia navegacion: el modelo esta entrenado para acciones de navegador y puede responder con una llamada `click` aunque se le ofrezca otra herramienta, tal como advierte la model card.
- Riesgo de alucinacion: no se han publicado evaluaciones de precision ni de tasas de alucinacion; el modelo no incluye garantias al respecto.
- Idioma: no hay informacion sobre idiomas soportados; no se puede asumir un buen rendimiento en castellano.
- Licencia: Apache-2.0 en scripts y manifiesto; los pesos siguen la licencia del modelo base (Apache-2.0). El proyecto es comunitario y no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Entorno rigido: requiere Linux x86_64, driver TT-KMD >= 2.11 y una Blackhole P150; no hay ruta de despliegue alternativa documentada.
- Primera ejecucion lenta: compilacion de kernels TT-NN con arranques posteriores de unos 3 minutos.
- Modo de razonamiento desactivado por defecto: hay que activarlo explicitamente por peticion con `enable_thinking`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-tt-model
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Pesos en formato Tenstorrent: https://huggingface.co/Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/kormo-web-11b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (repositorio de assets): https://github.com/XylolabsInc/tensix-bfp-gptq
