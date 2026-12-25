# Xylolabs/KV1-1.2B-tt-model

## Resumen

KV1-1.2B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base klein-ml/KV1-1.2B sobre un chip Tenstorrent Blackhole P150 (una sola instancia) mediante el runtime tensix-runner, los kernels tensix-kernels y ttNN 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. No se trata de un modelo entrenado desde cero: los pesos provienen de Xylolabs/KV1-1.2B-Tenstorrent-Tensix (revision 34cdd8f41fd3), cuantizados en formato bfp8 con un total de 2,35 GB.

El modelo resuelve un problema de infraestructura: llevar un LLM de 1.200 millones de parametros a aceleradores Tensix (Blackhole) con un flujo reproducible de descarga, arranque y verificacion mediante la herramienta tt-model del proyecto tt-model-manager de Tenstorrent. La arquitectura del modelo subyacente se etiqueta como lfm2 (familia LFM2), lo que sugiere un transformer compacto orientado a eficiencia en inferencia, aunque la model card no detalla capas, atencion ni datos de entrenamiento.

Su relevancia es acotada pero concreta: es un ejemplo operativo de exportacion cuantizada (bfp8) para hardware no-GPU, con soporte de tool calling verificado en el arranque (`tt-model check --tools`) y un limite declarado de 4.224 tokens de contexto efectivo en el servidor. La ventana de contexto reducida, el servicio mono-peticion (`max_num_seqs = 1`) y la desactivacion de la cache KV de 2 bits del modelo original lo sitúan en escenarios de inferencia puntual, no en produccion de alta concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como lfm2 en los tags del repositorio) |
| Parametros totales | 1,2B (segun el identificador del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 (pesos de 2,35 GB); cache KV en BF16 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (licencia de los pesos, heredada de klein-ml/KV1-1.2B); scripts y manifiesto del bundle bajo Apache-2.0 |
| Formato de pesos | bfp8 (carpeta `bfp8/`); exportacion para ttNN 0.83.0 |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo: no hay datos sobre numero de capas, dimension del modelo, tipo de atencion ni sobre el corpus de entrenamiento, tokens procesados, composicion del dataset o si se aplico RLHF/DPO. Los unicos indicios son los tags `lfm2` (familia arquitectonica) y `base_model: klein-ml/KV1-1.2B` (fine-tuning o derivacion del checkpoint base), ademas del identificador KV1-1.2B, que apunta a un modelo de 1.200 millones de parametros.

La innovacion tecnica relevante de esta publicacion es la exportacion: los pesos se cuantizan en bfp8 (formato de coma flotante de bloque de 8 bits usado por los Tensix) y se ejecutan sobre ttNN 0.83.0 mediante tensix-runner y tensix-kernels. La primera ejecucion compila los kernels de TT-NN (8 minutos en 4 nucleos de un Ryzen 9 9950X, segun la model card) y las siguientes arrancan en unos 33 segundos. El modelo original entrena una cache KV de 2 bits, pero en esta exportacion esta desactivada (`kv1_enabled: false`) y la cache almacena claves y valores en BF16, lo que incrementa el consumo de memoria frente a la configuracion nativa.

## Capacidades

- Generacion de texto autoregresiva en un servidor HTTP compatible con la API de OpenAI.
- Tool calling / function calling: la model card incluye una comprobacion especifica (`tt-model check --tools`).
- Razonamiento encadenado y generacion de codigo o texto tecnico dentro de la ventana de 4.224 tokens, sin datos publicados sobre su calidad.
- Capacidad multilingue: no disponible.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Vision, audio o multimodalidad: no disponible; el pipeline declarado es exclusivamente `text-generation`.
- Ejecucion en un unico chip Blackhole P150 con peso de 2,35 GB en bfp8.

## Casos de uso

- Inferencia local sobre aceleradores Tenstorrent: un equipo que ya dispone de una placa Blackhole P150 puede levantar un endpoint compatible con OpenAI en tres comandos (`tt-model pull`, `tt-model serve`, `tt-model check`) y evaluar modelos generativos sin depender de GPUs NVIDIA.
- Prototipado de pipelines con tool calling: el servidor expone una interfaz de chat completions con función de llamadas a herramientas, util para pruebas de agentes de un solo paso en entornos aislados.
- Validacion de cuantizacion bfp8: investigadores que estudian el impacto de bfp8 frente a BF16 en modelos de 1,2B pueden usar esta exportacion como referencia reproducible, con el flujo fijado por commits en `install.sh` y ttNN 0.83.0.
- Generacion de texto corto en entornos de borde (edge) con hardware Tensix: resumenes, extraccion de campos o clasificacion de textos que quepan en 4.224 tokens, sin concurrencia.
- Base para fine-tuning o adaptacion posterior: al estar publicado el checkpoint base (klein-ml/KV1-1.2B) y esta variante, es viable comparar salidas entre el modelo original y la exportacion cuantizada para tareas concretas.
- Integracion en pruebas de regresion de software de inferencia: el endpoint OpenAI-like permite reutilizar clientes existentes (por ejemplo, los SDK de OpenAI) para comprobar compatibilidad de API en hardware alternativo.
- Demostraciones y benchmarking de tt-model-manager: util para equipos que evaluan la madurez del stack de Tenstorrent, con el matiz de que el rendimiento debe consultarse en el repositorio hermano (Xylolabs/KV1-1.2B-Tenstorrent-Tensix).

## Benchmarks y rendimiento

La model card no incluye cifras de MMLU, HumanEval, GSM8K ni similares, y remite a Xylolabs/KV1-1.2B-Tenstorrent-Tensix para los informes de precision y benchmarks, que no se proporcionan en la informacion disponible.

| Metrica | Valor |
|---|---|
| Accuracy / benchmarks de calidad | no disponible (publicados en el repositorio hermano) |
| Tiempo de primera compilacion | 8 minutos en 4 nucleos de Ryzen 9 9950X |
| Tiempo de arranque posterior | 33 segundos |
| Petciones simultaneas | 1 (`max_num_seqs = 1`) |
| Contexto maximo servido | 4224 tokens |

## Requisitos de hardware

- Acelerador obligatorio: un chip Tenstorrent Blackhole P150 (1 chip por instancia).
- Sistema operativo y kernel: Linux x86_64, TT-KMD version 2.11 o superior.
- Memoria de pesos: 2,35 GB en bfp8, cargados desde Xylolabs/KV1-1.2B-Tenstorrent-Tensix (revision 34cdd8f41fd3).
- Cache KV: BF16, con la cache KV de 2 bits del modelo desactivada en esta exportacion.
- No se indica compatibilidad con GPUs NVIDIA ni AMD; el backend es tensix-runner/tensix-kernels sobre ttNN 0.83.0.
- Despliegue mediante tt-model-manager (`tt-model pull`, `serve`, `check`, `stop`) y servidor HTTP compatible con OpenAI.
- No se proporcionan datos de latencia por token ni throughput (tokens/s) en la informacion disponible.
- Provisionado de SFPI 7.96.0 en el entorno virtual del bundle si es necesario, segun `install.sh`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-tt-model | 1,2B | 4224 | no disponible | lfm1.0 (pesos) + Apache-2.0 (scripts) | Tenstorrent Blackhole P150 |
| klein-ml/KV1-1.2B (modelo base) | 1,2B | no disponible | no disponible | lfm1.0 | no disponible |
| Xylolabs/KV1-1.2B-Tenstorrent-Tensix | 1,2B | no disponible | informes publicados en el repositorio | lfm1.0 | Tenstorrent Blackhole |

La comparacion con modelos de la misma familia de tamano (por ejemplo, otros modelos de 1B-2B de codigo abierto) no se incluye porque no hay datos de rendimiento del modelo en la informacion disponible que permitan hacer una comparacion justa.

## Limitaciones y advertencias

- Servicio mono-peticion: `max_num_seqs = 1`; no es apto para cargas concurrentes ni para produccion de alta demanda.
- Contexto muy reducido: 4224 tokens, insuficiente para tareas con historiales largos o documentos extensos.
- La cache KV de 2 bits entrenada por el modelo KV1 esta desactivada (`kv1_enabled: false`); la cache usa BF16, lo que aumenta el uso de memoria del dispositivo.
- Primer arranque lento: 8 minutos de compilacion de kernels TT-NN en 4 nucleos de Ryzen 9 9950X, antes de poder servir peticiones.
- Dependencia fuerte del stack: ttNN 0.83.0, commits fijados de tensix-runner y tensix-kernels, TT-KMD 2.11 o superior y mesa Blackhole P150; cualquier versionado distinto puede romper el despliegue.
- Idiomas soportados y posibles sesgos: no disponibles en la documentacion; sin informacion sobre evaluaciones de sesgo ni de alucinacion.
- Licencia de los pesos lfm1.0: deben revisarse sus condiciones antes de cualquier uso comercial; los scripts del bundle son Apache-2.0, pero no cubren los pesos.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Repositorio recien creado (21 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta: sin evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio del bundle en Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-tt-model
- Pesos y benchmarks: https://huggingface.co/Xylolabs/KV1-1.2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager de Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- Licencia lfm1.0: https://huggingface.co/Xylolabs/KV1-1.2B-Tenstorrent-Tensix/blob/34cdd8f41fd3448fb95507fe8fe36d18bfccded4/LICENSE
