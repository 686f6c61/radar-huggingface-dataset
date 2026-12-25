# Xylolabs/GLM-5.4-EXL3-2.25bpw

## Resumen

GLM-5.4-EXL3-2.25bpw es una cuantizacion EXL3 (ExLlamaV3) de GLM-5.4, el modelo flagship de Z.ai construido sobre la arquitectura Loop Transformer, en la que 28 de sus 78 capas se ejecutan dos veces por token. El modelo base declara 754.000 millones de parametros (el Hub reporta 106.323.639.298 parametros en los metadatos de pesos) y esta disenado para tareas de razonamiento, agentica y coding generalizado. Esta version cuantizada, publicada por Xylolabs, reduce los pesos BF16 a aproximadamente 2,25 bits por peso en un repositorio de 212,8 GB.

El interes inmediato de este release es que permite servir localmente un modelo de escala frontera con un presupuesto de memoria de unos 219 GB de VRAM, repartibles entre varias GPU NVIDIA. Segun la model card, en dos NVIDIA H200 alcanza unos 20 tokens por segundo con una longitud de secuencia de 32.768 tokens. Incluye el modelo de texto, sin vision ni MTP.

Es relevante ahora porque las cuantizaciones EXL3 de muy baja precision (2,25 bpw) empiezan a ser viables con divergencia KL controlada frente al BF16 (KL de 0,0846 en respuestas generadas y 0,1943 en WikiText-2, con 92,5 % de acuerdo top-1), lo que abre la puerta a ejecucion local de modelos MoE-loop de gran tamano donde antes solo cabia inferencia en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (MoE con capas repetidas: 28 de 78 capas se ejecutan dos veces por token) |
| Parametros totales | 754.000 millones (modelo base GLM-5.4); 106.323.639.298 en metadatos de pesos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo de TabbyAPI (maxima nativa no disponible) |
| Tipos de cuantizacion | EXL3 a ~2,25 bits por peso (unica variante publicada en este repo) |
| Idiomas soportados | Ingles (en) y chino (zh) segun metadatos; la model card evalua tambien texto en coreano |
| Licencia | GLM-5.4 License (license: other, license_name: glm-5.4) |
| Formato de pesos | safetensors con cuantizacion EXL3, libreria exllamav3 |

## Arquitectura y entrenamiento

GLM-5.4 emplea la denominada Loop Transformer, una arquitectura en la que el modelo no apila un numero fijo de capas unicas sino que reutiliza un bloque de capas: 28 de las 78 capas se recorren dos veces por cada token. Segun Z.ai, este diseno le permite alcanzar niveles de capacidad comparables a modelos de 2 a 3 billones de parametros con 754.000 millones de parametros. Los metadatos del repositorio etiquetan el modelo como MoE y como looped-model. El modelo base es zai-org/GLM-5.4-BF16 y esta cuantizado desde esa version BF16 (revision `a546af7b52`), conservando solo el modelo de texto: se excluyen la torre de vision y el modulo MTP (multi-token prediction).

La model card de esta cuantizacion no detalla el corpus de entrenamiento, el numero de tokens vistos, ni si hubo RLHF o DPO. Si se documenta el modo de razonamiento: el modelo piensa antes de responder y ese esfuerzo puede reducirse pasando `reasoning_effort: "low"` en `chat_template_kwargs` a la API compatible con OpenAI de TabbyAPI. La innovacion tecnica principal de este artefacto es la compresion a ~2,25 bpw manteniendo una divergencia KL medida de 0,0846 frente al BF16 en respuestas generadas por el propio modelo, 0,0666 en un segundo conjunto de respuestas, 0,1943 en WikiText-2 y 0,1295 en texto retenido en coreano y codigo, con un 92,5 % de coincidencia top-1 y 27 de 27 respuestas de calidad aceptable en nueve preguntas cortas.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento activado antes de responder.
- Razonamiento multi-paso y capacidad de ajustar el esfuerzo de razonamiento mediante `reasoning_effort`.
- Coding generalizado: el modelo base se presenta como el inicio de la "generalized coding" en la linea GLM-5.
- Orientacion agentica: etiquetado como `reasoning` y, segun el modelo base, apto para tareas de ingenieria agentica.
- Multilingue limitado a ingles y chino oficialmente; la evaluacion menciona ademas texto en coreano.
- Servible a traves de una API compatible con OpenAI (TabbyAPI en el puerto 5000).
- Sin capacidades multimodales en este artefacto: no incluye vision ni MTP.

## Casos de uso

- Servicio local de un modelo de escala frontera con presupuesto de memoria: dos H200 de 141 GB permiten cargar los 219 GB de VRAM necesarios y servir a unos 20 tokens por segundo con ventana de 32.768 tokens, lo que posibilita un asistente conversacional interno sin costes variables de API ni exfiltracion de datos.
- Generacion y revision de codigo en pipelines internos: el modelo base esta orientado a coding generalizado y el artefacto se expone mediante API compatible con OpenAI, por lo que puede conectarse a herramientas de revision de PR, generacion de tests o refactorizacion automatica en CI/CD.
- Razonamiento economico o matematico por lotes: activar el modo de razonamiento y procesar tareas offline donde la latencia importa menos que la exactitud, controlando el coste de tokens con `reasoning_effort: "low"` cuando no hace falta cadena de pensamiento larga.
- Documentacion tecnica bilingue ingles-chino: el modelo soporta oficialmente ambos idiomas, lo que permite traducir, resumir o redactar documentacion tecnica entre los dos idiomas sin depender de dos modelos distintos.
- Agentes multi-paso autoalojados: al soportar conversaciones de 32.768 tokens y modo de razonamiento, puede sostener bucles agenticos con historial largo en entornos con requisitos de residencia de datos.
- Evaluacion comparativa de truncadores y cuantizaciones: los ficheros adjuntos (accuracy-by-size.csv, BENCHMARKS.md) permiten usar este repo como referencia para medir el impacto de EXL3 a 2,25 bpw frente a otros formatos (IQ3_S GGUF) en tareas reales.
- I+D en arquitecturas con bucles: investigadores interesados en Loop Transformers pueden inspeccionar y servir una version cuantizada del modelo sin necesidad de acceso al BF16 completo (754B parametros en BF16 exigiria mas de 1,5 TB en disco).

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de la cuantizacion (divergencia KL y acuerdo top-1 frente al BF16), no resultados de benchmarks tipicos como MMLU o HumanEval.

| Metrica | Valor |
|---|---|
| KL, respuestas A (generadas por el modelo) | 0,0846 |
| KL, respuestas B (generadas por terceros) | 0,0666 |
| KL, WikiText-2 | 0,1943 |
| KL, texto retenido (coreano y codigo) | 0,1295 |
| Acuerdo top-1 con BF16 | 92,5 % |
| Respuestas aceptables | 27/27 |
| Tamano del fichero | 212,7 GB |

Las respuestas se evaluaron con nueve preguntas cortas en ingles, coreano y codigo, repetidas tres veces cada una y servidas desde TabbyAPI. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 219 GB de GPU memory con la configuracion de TabbyAPI indicada en la model card (max-seq-len 32768, cache-size 32768).
- GPU recomendadas: dos NVIDIA H200 (141 GB cada una) como escenario medido en la model card; el modelo reparte la carga automaticamente entre las tarjetas disponibles. Cualquier combinacion con al menos ~219 GB de VRAM total deberia poder cargarlo, aunque la model card no certifica configuraciones concretas.
- GPU de consumo: no cabe en una RTX 4090, RTX 3090 ni similares; el requisito de memoria supera ampliamente las tarjetas de consumo de 24-48 GB.
- Opciones de despliegue: unicamente ExLlamaV3 y TabbyAPI en esta version. La model card indica que ExLlamaV3 sin parchear no carga el modelo todavia y recomienda instalar la rama `glm-5.4` del fork de Xylolabs (commit `497da54f675b6aba4a3a30a0d455cef43dab3c9c`) sobre la instalacion de TabbyAPI.
- Rendimiento observado: unos 20 tokens por segundo sobre dos H200. No hay datos de latencia ni throughput para otras configuraciones.
- Software requerido: git, Python 3.10 a 3.14 y drivers CUDA/NVIDIA compatibles con exllamav3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-EXL3-2.25bpw (este) | 754B totales (106B en metadatos de pesos) | 32.768 tokens en config de ejemplo | KL 0,0846 vs BF16; 92,5 % top-1; ~20 tok/s en 2x H200 | GLM-5.4 License | Hugging Face (0 descargas, 0 likes) |
| GLM-5.4-BF16 (base) | 754B | no disponible | Referencia de fidelidad (KL 0 por definicion) | GLM-5.4 License | Hugging Face (zai-org) |
| IQ3_S GGUF de Xylolabs (mencionado) | no disponible | no disponible | Usado solo como fuente de respuestas A en la evaluacion | GLM-5.4 License | no disponible |
| GGUF de otro publicador (mencionado) | no disponible | no disponible | Usado solo como fuente de respuestas B en la evaluacion | no disponible | no disponible |

No se dispone de mas datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,25 bpw introduce perdida medible de fidelidad: KL de 0,1943 en WikiText-2 y 92,5 % de acuerdo top-1, lo que supone que en aproximadamente 1 de cada 13 tokens el modelo cuantizado se desvia del BF16.
- El modelo base razona antes de responder por defecto; sin ajustar `reasoning_effort` la latencia aumenta significativamente.
- Distribucion de idiomas de entrenamiento y sesgos no se documentan en la informacion disponible; el artefacto solo declara ingles y chino (con una evaluacion cualitativa en coreano).
- No incluye vision ni MTP, por lo que no puede usarse para tareas multimodales ni para decodificacion especulativa basada en MTP.
- Licencia GLM-5.4 con `license: other`; se debe revisar el archivo LICENSE antes de cualquier uso comercial, ya que la model card no resume sus restricciones.
- Requiere la rama `glm-5.4` de exllamav3 de Xylolabs y ExLlamaV3 sin parchear no carga el modelo; esto implica dependencia de un fork y de un commit concreto.
- Sin resultados de benchmarks (MMLU, HumanEval, GSM8K etc.) en la model card; el rendimiento solo se ha validado con divergencia KL y nueve preguntas cortas, lo que es insuficiente para caracterizar tareas agenticas en produccion.
- Repositorio recien publicado (0 descargas, 0 likes, creado el 25/12/2026), sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-2.25bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Fork de ExLlamaV3 con soporte GLM-5.4: https://github.com/XylolabsInc/exllamav3/tree/glm-5.4
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Blog de GLM-5.4: https://z.ai/blog/glm-5.4
- Informe tecnico (arXiv:2602.15763): https://arxiv.org/abs/2602.15763
- API de Z.ai: https://docs.z.ai/guides/llm/GLM-5.4
- SGLang: https://github.com/sgl-project/sglang
- Cookbook de SGLang para GLM-5.4: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- vLLM: https://github.com/vllm-project/vllm
- Recetas de vLLM para GLM-5.4: https://recipes.vllm.ai/zai-org/GLM-5.4
- TokenSpeed: https://github.com/lightseekorg/tokenspeed
- Documentacion de Transformers para glm_loop: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
- BENCHMARKS.md: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-2.25bpw/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-2.25bpw/blob/main/accuracy-by-size.csv
- Repositorio de Tensorix/Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
