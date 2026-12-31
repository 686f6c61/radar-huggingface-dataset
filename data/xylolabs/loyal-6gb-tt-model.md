# Xylolabs/loyal-6gb-tt-model

## Resumen

`loyal-6gb-tt-model` es un paquete de despliegue publicado por Xylolabs que sirve el modelo de texto `LoyalAI/loyal-6gb` (pesos ternarios, variante de la familia Qwen3.5 segun las etiquetas del repositorio) sobre un único chip Tenstorrent Blackhole P150 mediante un servidor HTTP compatible con la API de OpenAI. No es un modelo entrenado desde cero por Xylolabs, sino un bundle de inferencia: scripts, manifiesto y kernels que descargan los pesos ternarios y los ejecutan con `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`.

El interés del proyecto es que demuestra ejecución de matmuls ternarios en formato `bfp2` (block floating point de 2 bits) sobre aceleradores Tensix de Tenstorrent, una alternativa a GPU NVIDIA para inferencia de modelos de ~6 GB de pesos comprimidos. El repositorio incluye integración con `tt-model-manager` y el catálogo `tt-model-cache`/`tt-model-catalog`, además de soporte de tool calling y un modo de razonamiento (etiquetas think) desactivable por petición.

La información pública del modelo es escasa: la model card se centra en el despliegue (requisitos de hardware, comandos, changelog), no en arquitectura, datos de entrenamiento ni benchmarks propios. Este ficha recoge únicamente los datos disponibles y marca el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5 segun la etiqueta `qwen3_5`; detalles internos no disponibles) |
| Parametros totales | no disponible (pesos ternarios en `ternary-bfp2c/`: 8,92 GB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | Ternaria en `bfp2` (block floating point de 2 bits); fidelidad de matmul HiFi2 por defecto, HiFi4 opcional |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto: Apache-2.0, copyright 2026 Jiyong Youn / Xylolabs Inc.; pesos: Apache-2.0 segun el modelo base) |
| Formato de pesos | Ternario `ternary-bfp2c/` (8,92 GB), servido en Tenstorrent Blackhole; existe tambien una variante GGUF (`loyal-6gb.gguf`) usada como referencia de paridad |
| Modelo base | LoyalAI/loyal-6gb (revision `5a1e0aadca6e`) |
| Repositorio de pesos | Xylolabs/loyal-6gb-Tenstorrent-Tensix (revision `cc46b2eb57cd`) |
| Hardware objetivo | 1 chip Tenstorrent Blackhole P150 (benchmarks de rendimiento medidos en p300c) |
| Runtime | `ttnn==0.83.0`, `tensix-runner`, `tensix-kernels`, `tt-model-manager` |
| Servidor | HTTP compatible OpenAI, `max_num_seqs = 1` |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, el número de parámetros, los datos de entrenamiento ni si hubo RLHF o DPO. Lo único que se deduce de las etiquetas y del texto es que el modelo base pertenece a la familia Qwen3.5 y que sus pesos están cuantizados en formato ternario `bfp2c` (block floating point de 2 bits), lo que reduce el almacenamiento a 8,92 GB.

La innovación técnica relevante está en la capa de ejecución: las matmuls ternarias se ejecutan en los núcleos Tensix del chip Blackhole a fidelidad HiFi2 por defecto, con opción de HiFi4 mediante la variable de entorno `TENSIX_TERNARY_FIDELITY=hifi4`. En el primer arranque se compilan kernels TT-NN por longitud de prompt en el directorio `.tt-cache`. El paquete fija commits concretos de `tensix-runner` y `tensix-kernels` en `install.sh` y provisiona SFPI 7.96.0 en el entorno virtual del bundle.

## Capacidades

- Generación de texto en modo instruct/chat con plantilla de chat propia del modelo base.
- Modo de razonamiento ("thinking") mediante etiquetas think, desactivado por defecto y activable con `"chat_template_kwargs": {"enable_thinking": true}` en la petición.
- Tool calling / function calling: el bundle expone `tt-model check --tools` como verificación y el changelog del 2026-12-30 indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Streaming de respuestas: el changelog indica que los streams conservan las listas y ocultan las cadenas de parada.
- Compatibilidad con la API HTTP de OpenAI para su uso desde clientes y frameworks estándar.
- Capacidades multilingües: no disponible.

## Casos de uso

- **Asistente local sobre hardware Tenstorrent:** desplegar un modelo de generación de texto en una máquina Linux x86_64 con un Blackhole P150 sin dependencia de GPUs NVIDIA, usando `tt-model serve` y consumiéndolo con cualquier cliente OpenAI.
- **Agentes con tool calling en un solo chip:** el servidor soporta llamadas a herramientas con tipos de argumento preservados y modo thinking opcional, útil para flujos de agente de corta duración con ventana de 4224 tokens.
- **Prototipado de cuantización ternaria:** el bundle permite evaluar en hardware real cómo afecta la cuantización `bfp2` frente a la referencia `loyal-6gb.gguf`, comparando salidas y velocidad de prefill/decode.
- **Evaluación de fidelidad numérica en Tensix:** comparar los modos HiFi2 (por defecto) y HiFi4 activando `TENSIX_TERNARY_FIDELITY=hifi4`, relevante para estudiar el impacto de la precisión de matmul en la calidad de salida.
- **Integración en pipelines de automatización con `tt-model-manager`:** usar los comandos `tt-model pull --with-weights`, `serve`, `check` y `stop` para orquestar el ciclo de vida del modelo en entornos gestionados.
- **Procesamiento de texto de longitud moderada con latencia predecible:** el límite `max_num_seqs = 1` y `max_model_len = 4224` favorece casos de uso serie (resumen, clasificación, reescritura) donde no se necesita concurrencia alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la página del repositorio de pesos `Xylolabs/loyal-6gb-Tenstorrent-Tensix` para las cifras de prefill y decode medidas en un chip Blackhole p300c y la comprobación de paridad frente a `loyal-6gb.gguf`; esos datos no aparecen incluidos en la información proporcionada.

## Requisitos de hardware

- **Hardware obligatorio:** un chip Tenstorrent Blackhole P150, sistema Linux x86_64 con TT-KMD >= 2.11. No se ejecuta en GPU convencional ni en CPU según la documentación disponible.
- **Memoria:** los pesos ternarios en `ternary-bfp2c/` ocupan 8,92 GB; el bundle no detalla el presupuesto exacto de memoria del dispositivo más allá de encajar en un P150.
- **Compilación en primer arranque:** los kernels TT-NN se compilan por longitud de prompt en `.tt-cache`, por lo que la primera ejecución de cada longitud añade latencia.
- **Opciones de despliegue:** `tt-model-manager` (`tt-model pull`, `serve`, `check`, `stop`) con servidor HTTP compatible OpenAI en el puerto configurable (20000 en el ejemplo). Existe además una variante `loyal-6gb.gguf` para entornos GGUF, aunque la card no detalla su runtime.
- **Concurrencia y latencia:** el servidor fija `max_num_seqs = 1`, es decir, una única petición simultánea; las cifras concretas de throughput no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Repositorio | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| loyal-6gb-tt-model | Xylolabs/loyal-6gb-tt-model | no disponible (pesos de 8,92 GB ternarios) | 4224 | Apache-2.0 | Tenstorrent Blackhole P150 |
| loyal-6gb (base) | LoyalAI/loyal-6gb | no disponible | no disponible | Apache-2.0 | no especificado en la información proporcionada |
| loyal-6gb-Tenstorrent-Tensix | Xylolabs/loyal-6gb-Tenstorrent-Tensix | no disponible | no disponible | no especificado en la información proporcionada | Tenstorrent Blackhole (benchmarks en p300c) |

No se dispone de datos de rendimiento ni de especificaciones para modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- **Hardware muy específico:** requiere Blackhole P150 y TT-KMD >= 2.11; no es ejecutable en GPU NVIDIA, AMD o CPU sin pasar por la variante GGUF.
- **Sin concurrencia:** `max_num_seqs = 1` impide servir varias peticiones simultáneas; para cargas de producción con tráfico real hay que escalar en número de dispositivos o encolar peticiones.
- **Ventana de contexto reducida:** 4224 tokens, insuficiente para tareas de contexto largo o documentos extensos.
- **Inferencia ternaria:** el uso de `bfp2` introduce error numérico frente a pesos en punto flotante de mayor precisión; el autor ofrece HiFi4 como mitigación, pero no hay datos publicados sobre el impacto en calidad.
- **Primer arranque lento:** la compilación de kernels TT-NN por longitud de prompt en `.tt-cache` puede añadir segundos o minutos de latencia inicial.
- **Idiomas y sesgos no documentados:** la model card no indica idiomas soportados, sesgos conocidos ni tasas de alucinación.
- **Documentación mínima:** no hay benchmarks propios en la card ni descripción de arquitectura o datos de entrenamiento, lo que dificulta evaluar el modelo sin consultar el repositorio del modelo base.
- **Licencia:** Apache-2.0 permite uso comercial según el texto de la licencia; los pesos heredan la licencia de `LoyalAI/loyal-6gb` (Apache-2.0 según la card). Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc. y este es un proyecto comunitario no afiliado ni patrocinado.
- **Soporte de "thinking":** el razonamiento está desactivado por defecto; si se activa, aumenta el consumo de tokens dentro de la ventana de 4224.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/loyal-6gb-tt-model
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Pesos ternarios para Tenstorrent: https://huggingface.co/Xylolabs/loyal-6gb-Tenstorrent-Tensix
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/loyal-6gb-tt-model/
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
