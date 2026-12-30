# qubix-ai/qubix-3.5

## Resumen

Qubix 3.5 es un empaquetado multimodal (visión-lenguaje) publicado por qubix-ai que combina el modelo de lenguaje Qwen3.5-0.8B cuantizado en Q4_K_M con su proyector visual F16 correspondiente, ambos en formato GGUF. No es un modelo entrenado desde cero: se trata de un proyecto de redistribución que renombra los metadatos (`general.name`, `general.author`, `general.organization`) y conserva sin cambios los tensores, el tokenizador y el resto de campos originales del modelo upstream de Qwen.

Su propósito declarado es actuar como componente de percepción visual para flujos de trabajo de escritorio de Qubix: el modelo interpreta entradas de imagen que le entrega la capa de escritorio y devuelve descripciones o respuestas en texto. El modelo en sí no controla el cursor, no pulsa controles ni ejecuta comandos; esa orquestación queda fuera de su alcance.

Resulta relevante por su tamaño reducido (752.393.024 parámetros según los metadatos del Hub, unos 703 MiB en GGUF combinado) y porque se distribuye con un lanzador `run.py` para llama.cpp y un endpoint compatible con OpenAI, lo que facilita pruebas locales en CPU. No obstante, el repositorio tiene 0 descargas y 0 likes, y la propia model card reconoce que la integración con el escritorio de Qubix y la entrada de vídeo no se han probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje Qwen3.5-0.8B + proyector visual F16); detalles internos de capas no disponibles |
| Parametros totales | 752.393.024 (metadatos del Hub); el GGUF de lenguaje Q4_K_M pesa 532.517.216 bytes y el proyector F16 204.987.296 bytes |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la model card; el lanzador admite `--ctx-size` (ejemplo de 8192) |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; F16 para el proyector visual (etiqueta `imatrix` en el repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (licencia del modelo base; consultar la model card upstream para los términos autoritativos) |
| Formato de pesos | GGUF (`qubix3.5-q4_k_m.gguf` y `mmproj-F16.gguf`); el repositorio declara `transformers` como librería y pipeline `image-text-to-text` |

## Arquitectura y entrenamiento

El modelo es un empaquetado de Qwen3.5-0.8B, un modelo multimodal de la familia Qwen3.5 que se presenta con pipeline `image-text-to-text` y etiquetas `vision-language` y `multimodal`. La arquitectura concreta (número de capas, tipo de atención, dimensión de embeddings) no se detalla en la información disponible; los archivos GGUF provienen de `unsloth/Qwen3.5-0.8B-GGUF`, con cuantización Q4_K_M para el modelo de lenguaje y precisión F16 para el proyector visual.

No se publican datos de entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. La model card indica que los nombres, formas, tipos y bytes de los tensores se verificaron sin cambios respecto a los archivos upstream, y que el único cambio son los campos de identidad de los metadatos GGUF (`general.name` = "Qubix 3.5", `general.author` = "Qubix", `general.organization` = "Qubix"), mientras que `general.basename` se conserva como `Qwen3.5-0.8B`.

Se menciona que la plantilla de chat por defecto de Qwen3.5 puede colocar el razonamiento interno en `reasoning_content` en lugar de `content`; por ello se recomienda desactivar el modo de pensamiento mediante `"enable_thinking": false` en `chat_template_kwargs` para obtener respuestas en el campo `content`. La model card hace referencia a etiquetas think para ese razonamiento interno.

## Capacidades

- Generación de texto conversacional mediante llama.cpp y endpoint compatible con OpenAI.
- Comprensión de imagen (image-text-to-text): se verificó con una imagen de un cuadrado rojo y un círculo azul y el modelo respondió correctamente describiendo ambas formas.
- Entrada de imagen a través de ítems `image_url` (URL o data URI) en la API compatible con OpenAI.
- Razonamiento interno opcional (etiquetas think), desactivable con `enable_thinking: false`.
- Lanzador local `run.py` con opciones de offload a GPU (`--gpu-layers`), tamaño de contexto (`--ctx-size`), hilos (`--threads`), puerto y ruta a `llama-server`.
- Control de tokens de imagen: mínimo de 1024 y máximo de 2116 por defecto en el lanzador.
- No se ha probado la entrada de vídeo ni la integración con el escritorio de Qubix.

## Casos de uso

- Descripción local de capturas de pantalla: el modelo recibe una imagen vía `image_url` y devuelve una descripción textual; encaja por su tamaño (unos 703 MiB en GGUF) y porque funciona en CPU con llama.cpp b13368.
- Asistente de escritorio con percepción visual: un orquestador captura la pantalla, la pasa al modelo y usa la respuesta para decidir la siguiente acción; el modelo solo interpreta, no actúa.
- Clasificación o extracción de información a partir de imágenes simples: formularios, diagramas o iconos, aprovechando el pipeline `image-text-to-text` y el endpoint compatible con OpenAI.
- Prototipado de flujos multimodales en local: gracias a `run.py` y llama.cpp se puede montar un servidor en `http://127.0.0.1:8080` sin infraestructura cloud.
- Pruebas de integración en pipelines de desarrollo: sustituir un modelo multimodal más grande por este GGUF de 0,8B para validar contratos de API y plantillas de chat antes de escalar.
- Evaluación de cuantización Q4_K_M con proyector F16: comparar calidad de descripción de imágenes frente al modelo upstream sin cuantizar en un entorno controlado.
- Automatización de documentación visual: generar pies de foto o resúmenes de imágenes en un flujo por lotes en CPU, dado el reducido consumo de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta una prueba de humo cualitativa de entrada de imagen y que la generación de texto completó en CPU; no incluye MMLU, HumanEval, GSM8K ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el GGUF combinado ocupa 737.504.512 bytes (unos 703,4 MiB), por lo que la inferencia cabe holgadamente en GPUs de consumo; no se publican cifras de VRAM en uso.
- GPU recomendadas: no disponibles; la model card no especifica modelos concretos. Se indica que el lanzador permite offload con `--gpu-layers 99`.
- Cabe en GPU de consumo: sí, por tamaño de pesos; no se detallan modelos concretos.
- Despliegue: llama.cpp (probado en Windows x64 con build b13368, versión 1.2.0-dev, commit 7b923e60a) mediante `run.py` y `llama-server`; también se declara `transformers` como librería y `endpoints_compatible` en las etiquetas.
- Latencia y throughput: no disponibles; solo consta que la generación de texto completó en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qubix 3.5 | 752.393.024 | No disponible | Apache-2.0 | GGUF (Q4_K_M + mmproj F16) | Empaquetado de Qwen3.5-0.8B; 0 descargas; solo prueba de humo de imagen |
| Qwen/Qwen3.5-0.8B | No disponible en esta ficha | No disponible | Apache-2.0 | No disponible | Modelo base original; referencia autoritativa |
| unsloth/Qwen3.5-0.8B-GGUF | No disponible en esta ficha | No disponible | Apache-2.0 (según upstream) | GGUF | Origen de los archivos GGUF; cuantizaciones adicionales no detalladas |

No se dispone de datos de rendimiento comparativo para ninguno de los tres en la información proporcionada.

## Limitaciones y advertencias

- No es el modelo original de Qwen: es un empaquetado con metadatos renombrados; la autoridad sobre términos y comportamiento reside en la model card de `Qwen/Qwen3.5-0.8B`.
- La entrada de vídeo no está soportada ni probada; la model card indica que requeriría una prueba end-to-end separada.
- La integración con el escritorio de Qubix no se ha probado.
- El modelo no ejecuta acciones de escritorio: no mueve el cursor, no pulsa controles ni ejecuta comandos.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones; el tamaño de 0,8B y la cuantización Q4_K_M limitan la fiabilidad en tareas complejas.
- Idiomas soportados no disponibles.
- Longitud de contexto máxima no documentada; el lanzador usa `--ctx-size` (ejemplo de 8192) pero no se confirma el límite real.
- La plantilla de chat puede devolver el razonamiento en `reasoning_content`; si no se desactiva `enable_thinking`, el campo `content` puede quedar vacío.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día (30 de diciembre de 2026): madurez y mantenimiento no verificables.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos upstream por si existen condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qubix-ai/qubix-3.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- GGUF upstream: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- llama.cpp (runtime probado, build b13368): no se proporciona enlace en la información disponible
