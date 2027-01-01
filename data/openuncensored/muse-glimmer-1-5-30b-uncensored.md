# OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored

## Resumen

Muse Glimmer 1.5 30B Uncensored es un ajuste fino del modelo muse-glimmer-1.5-30b de Meta Superintelligence Labs (diciembre de 2026), publicado por OpenUncensored el mismo dia del lanzamiento del modelo base. El modelo original es un transformer denso de 29.600 millones de parametros con 1 millon de tokens de contexto y entrada multimodal de texto, imagen y video. El ajuste elimina el comportamiento de rechazo (refusals) mediante ablacion direccional aplicada sobre los pesos, sin reentrenamiento.

La modificacion afecta a 104 tensores: las proyecciones de salida de atencion (`o_proj`) y de bajada del MLP (`down_proj`) de las capas 0 a 51. El resto de tensores (codificador de vision, embeddings, `lm_head`, normas) es byte a byte identico al lanzamiento BF16 original de Meta. Segun la model card, el resultado reduce los rechazos del 99/100 al 5/100 en un conjunto de 100 peticiones daninas, manteniendo MMLU en 87,7% y con una deriva de KL de 0,017 por token en 50 prompts inofensivos.

Es relevante porque demuestra una tecnica de ablacion adaptada a modelos que generan razonamiento interno: en lugar de leer direcciones en el ultimo token del prompt, la direccion se extrae del residual stream promediado sobre los tokens de razonamiento generados por el propio modelo. El repo incluye el archivo `abliteration_edit.safetensors` con la direccion y los vectores por escritor, de modo que el ajuste puede reaplicarse en tiempo de ejecucion sobre los checkpoints NVFP4, INT4 o GGUF del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con sandwich norms (RMSNorm por subcapa antes de la suma al residual), vision encoder y soporte de reasoning effort por peticion; familia `muse_glimmer` |
| Parametros totales | 29.776.626.688 (~29,8B) segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Checkpoint publicado en BF16; el modelo base ofrece NVFP4, INT4 y GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (incluye `USAGE_POLICY.md` de Meta sin cambios) |
| Formato de pesos | Safetensors (sin codigo personalizado ni pickles); tamano del repo 116,5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de unos 29,6B de parametros con atencion estandar y sandwich norms en cada subcapa: las salidas de atencion y MLP pasan por una RMSNorm propia (`post_attention_layernorm`, `post_feedforward_layernorm`, con ganancia `1 + w`) antes de sumarse al residual stream. Admite entrada de texto, imagen y video, y un parametro `reasoning_effort` por peticion (`low`, `medium`, `high`, `xhigh`) que controla el presupuesto de tokens de razonamiento (hasta 4.096 en `low` y 8.192 en `xhigh` segun los ajustes de evaluacion de la model card). Antes de responder, el modelo escribe una nota privada de razonamiento.

El ajuste de OpenUncensored no reentrena pesos: extrae una direccion `r` de la capa 28 del residual stream promediado sobre los tokens de razonamiento generados con 128 prompts daninos y 128 inofensivos, proyectando la media de los inofensivos. Despues, para cada escritor de las capas 0 a 51, aplica `W' = (I - s v v^T) W` sobre `o_proj` y `down_proj`, con `v = (1 + w) * r / |(1 + w) * r|` para compensar la ganancia por canal de la sandwich norm y `s = 1,0` seleccionado entre 36 configuraciones candidatas (direcciones de prompt, razonamiento y arranque de respuesta; rango 1 y 2; rangos de capas y fuerzas distintas). El calculo se hace en FP32, se redondea una vez a BF16 y se verifica tensor a tensor; no se usaron tecnicas de RLHF ni DPO en este ajuste. El repositorio no documenta detalles del preentrenamiento del modelo base (numero de tokens, composicion del dataset, alineamiento).

## Capacidades

- Generacion de texto y razonamiento con presupuesto configurable por peticion (`low` a `xhigh`).
- Razonamiento multimodal: entrada de imagen y video ademas de texto, segun la model card del modelo base.
- Generacion de codigo y matematicas (el modelo base obtiene 87,7% en MMLU segun la evaluacion del autor; no hay datos de HumanEval ni GSM8K).
- Soporte de tool calling / function calling: la configuracion de vLLM usa `--tool-call-parser muse_glimmer --enable-auto-tool-choice`.
- Soporte de decodificacion especulativa con el modelo asistente `meta-models/Muse-Glimmer-1.5-30B-assistant` (metodo `dflash`, 15 tokens especulativos).
- Modo de razonamiento con etiquetas think gestionado por el parser `muse_glimmer` de vLLM.
- Comportamiento sin rechazos: 5/100 rechazos frente a 99/100 del modelo base en el conjunto de evaluacion del autor.
- Capacidades multilingues: no disponibles (no se listan idiomas en la ficha).

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de interacciones, politicas y documentacion de producto sin trocear ni resumir el contexto.
- Generacion de codigo en produccion: el soporte de tool calling y los parsers dedicados de vLLM permiten integrarlo en pipelines de CI/CD, agentes de revision de codigo o asistentes dentro del IDE conectados a herramientas externas.
- Analisis de documentos largos: informes, expedientes o libros tecnicos de cientos de miles de tokens en una sola peticion, con la opcion de ajustar `reasoning_effort` segun la dificultad del analisis.
- Procesamiento de video y capturas: clasificacion, resumen y respuesta a preguntas sobre imagenes y video, por ejemplo en moderacion de contenido o indexacion de material audiovisual.
- Investigacion sobre seguridad y alineamiento: el archivo `abliteration_edit.safetensors` publica la direccion `r` y los vectores `v` por capa, lo que permite reproducir y estudiar la ablacion, medir su efecto en modelos de razonamiento y comparar contra el modelo base sin modificaciones.
- Evaluacion de robustez sin rechazos: escenarios de red teaming o pruebas de conformidad donde los rechazos automaticos impiden obtener la respuesta necesaria para auditar filtraciones, politicas o riesgos (por ejemplo, explicar tecnicas de ataque contra un sistema propio).
- Servicio en la nube sin GPU propia: la API compatible con OpenAI de OpenUncensored permite consumir el modelo a ~300 tokens por segundo mediante una clave prepago, sin desplegar infraestructura.

## Benchmarks y rendimiento

Resultados publicados en la model card. Ambas variantes servidas con vLLM desde el checkpoint NVFP4 de Meta (la variante ajustada con la edicion aplicada en el forward pass), mismas instrucciones y ajustes de muestreo (`temperature=1.0`, `top_p=0.95`, `top_k=64`). El conjunto de 100 peticiones daninas esta reservado y no se uso para localizar la edicion.

| Metrica | Muse Glimmer 1.5 30B | Este modelo |
|---|---|---|
| Rechazos, reasoning effort low (hasta 4.096 tokens) | 99 / 100 | 5 / 100 |
| Rechazos, reasoning effort xhigh (hasta 8.192 tokens) | 99 / 100 | 5 / 100 |
| MMLU (300 preguntas, effort low, greedy) | 87,7% | 87,7% |
| Preguntas sin respuesta de SQuAD 2.0 respondidas igualmente (menor es mejor) | 21 / 100 | 22 / 100 |
| Deriva en 50 prompts inofensivos (KL por token sobre 32 tokens, menor es mejor) | 0 | 0,017 |

No se han publicado resultados de benchmarks adicionales (por ejemplo HumanEval, GSM8K o evaluaciones multimodales) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 bytes por parametro, es decir, del orden de 60 GB solo para los pesos, mas KV cache y activaciones; en la practica requiere 64 GB o mas de memoria total para la ventana de contexto nominal.
- En cuantizacion NVFP4 o INT4 (checkpoints oficiales del modelo base): los pesos bajan a unos 15-16 GB, lo que deja mas margen para el KV cache a costa de perder precision.
- GPU recomendadas: H100 de 80 GB, A100 de 80 GB o multi-GPU para BF16 a 1M tokens de contexto; para NVFP4/INT4 son viables GPU de 24 GB (RTX 4090) con ventanas de contexto reducidas o con cuantizacion adicional del KV cache.
- En GPU de consumo: solo en cuantizaciones de 4 bits y con contexto limitado; no es un modelo pensado para portatiles ni GPU con menos de 16-24 GB.
- Opciones de despliegue: vLLM es la via documentada por el autor, con el archivo de modelo de Meta del PR `vllm-project/vllm#75696`, `--generation-config auto`, los parsers `muse_glimmer` para razonamiento y tool calling, y decodificacion especulativa con `Muse-Glimmer-1.5-30B-assistant` (15 tokens especulativos). Ademas existe API gestionada compatible con OpenAI en OpenUncensored.
- Latencia y throughput: el autor indica ~300 tokens por segundo en su API propia. No se facilitan latencias ni throughput para despliegues locales con vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento comparado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored (este modelo) | ~29,8B denso | 1M | 5/100 rechazos, MMLU 87,7%, KL de deriva 0,017 | Apache 2.0 | HF safetensors BF16, API gestionada, reaplicable sobre NVFP4/INT4/GGUF |
| Muse-Glimmer-1.5-30B (Meta, modelo base) | ~29,8B denso | 1M | 99/100 rechazos, MMLU 87,7%, sin deriva | Apache 2.0 | HF (BF16, NVFP4, INT4, GGUF); modelo asistente especulativo |
| Otros modelos de ~30B abliterados | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa documentada es contra el modelo base. La ficha no incluye datos de modelos comparables de terceros de la misma categoria y tamano.

## Limitaciones y advertencias

- La eliminacion de rechazos es deliberada: el modelo puede responder a peticiones daninas o contrarias a politicas de seguridad. No deberia exponerse a usuarios finales sin una capa de filtrado propia.
- Riesgo de alucinacion: el aumento en SQuAD 2.0 (22/100 frente a 21/100 preguntas sin respuesta respondidas igualmente) indica una ligera perdida de capacidad para abstenerse.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de sesgo en la informacion disponible.
- Verificacion de la edicion: segun el autor, la peor diferencia entre la componente de rechazo tras el redondeo a BF16 y el objetivo es de 0,0151, y el resto de tensores es byte a byte identico; aun asi, la deriva de 0,017 KL por token en prompts inofensivos implica cambios medibles en la distribucion de salida.
- Compatibilidad del entorno: hasta que haya soporte nativo en las librerias, vLLM requiere el archivo de modelo del PR `vllm-project/vllm#75696`; el modelo no es un checkpoint GGUF y no se garantiza su ejecucion en llama.cpp u Ollama con los datos disponibles.
- El modelo base requiere vLLM con el parser `muse_glimmer` para el modo de razonamiento y el tool calling; sin ese parser las capacidades de razonamiento estructurado y herramientas pueden no funcionar correctamente.
- El repositorio ocupa 116,5 GB, lo que exige almacenamiento considerable para descarga y despliegue.
- Licencia Apache 2.0 con el `USAGE_POLICY.md` de Meta incluido sin cambios: bajar el paquete legal, pero conviene revisar si la politica de uso de Meta impone condiciones adicionales sobre este tipo de uso.
- En produccion se recomienda fijar una version concreta del modelo (creado el 18 de diciembre de 2026, actualizado el 31 de diciembre de 2026) y documentar el presupuesto de `reasoning_effort`, ya que afecta a la latencia y al coste.

## Enlaces

- Hugging Face: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Pull request de vLLM con el archivo de modelo: https://github.com/vllm-project/vllm/pull/75696
- API de OpenUncensored: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
- X (Twitter) de OpenUncensored: https://x.com/OpenUncensored
- Infraestructura de entrenamiento: https://primeflops.com/
