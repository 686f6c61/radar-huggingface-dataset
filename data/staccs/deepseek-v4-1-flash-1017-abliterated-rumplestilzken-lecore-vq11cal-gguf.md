# staccs/DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF es una cuantizacion vectorial en formato GGUF del modelo DeepSeek-V4.1-Flash-1017 en su variante abliterated, publicada por el usuario staccs. El modelo base, abliterated por rumplestilzken, parte de la arquitectura de mezcla de expertos (MoE) de DeepSeek, con 106.804.403.562 parametros totales segun los metadatos del Hub. El paquete pesa 319,8 GB en total y el archivo de pesos principal suma 103,43 GB (96,3 GiB).

La relevancia de esta ficha no esta en una mejora de capacidades, sino en la cuantizacion vectorial lecore-vq11cal, presentada como un "open bake" con metricas de recuperacion frente al modelo fuente: perplejidad 2,821 a 2k de contexto y una concordancia top-1 del 80,5% con el original. El modelo es "uncensored" por la ablacion de direcciones de rechazo y esta orientado a generacion de texto en ingles, aunque la model card solo declara `en` y la tabla oficial marca los idiomas como no disponibles.

Es un artefacto muy experimental: requiere un servidor especifico (`ds4-server`), no funciona con llama.cpp estandar y añade shards Engram de ~203 GB adicionales. Su uso en produccion requiere evaluacion previa rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) segun etiquetas; detalles de capas no disponibles |
| Parametros totales | 106.804.403.562 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se evaluan metricas a 2k y 16k) |
| Tipos de cuantizacion | lecore-vq11cal, lecore VQ (cuantizacion vectorial) |
| Idiomas soportados | no disponible en la informacion de la model card (etiqueta `en` en el Hub) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo unico de 103,43 GB) |

## Arquitectura y entrenamiento

El modelo procede de DeepSeek-V4.1-Flash-1017, del que se indica arquitectura MoE y una cifra de parametros totales de 106.804.403.562 (el numero de parametros activos no se detalla). Sobre esa base, rumplestilzken aplico una ablacion ("abliterated") para retirar las direcciones de rechazo en los pesos, dando lugar a la variante sin censura. Posteriormente staccs aplico una cuantizacion vectorial denominada lecore-vq11cal, descrita como un "open bake" pendiente de validacion ("circuits mode: pending bake").

No se especifican en la informacion disponible los datos de entrenamiento, el numero de tokens vistos, la composicion del dataset, ni si hubo RLHF, DPO o un proceso de calibracion posterior. La model card si documenta parametros de distractores y cierre de probabilidad frente al modelo fuente en el conjunto de test de WikiText-2: perplejidad 2,821 a 2k y 2,950 a 16k, KL media 0,592 y mediana 0,046, concordancia top-1 del 80,5% a 2k. Incluye metricas de "junk mass" en tokens reservados del tokenizador (maximo 8,34e-05) para controlar la fuga de tokens de control.

## Capacidades

- Generacion de texto en ingles con contexto de hasta al menos 16k tokens en las evaluaciones.
- Capacidad de razonamiento ("thinking" en la card) que puede activarse o desactivarse; se recomienda desactivarla para uso como agente.
- Modo sin censura por ablacion de reclamos de rechazo (uncensored).
- Integracion con API compatible con OpenAI a traves de `ds4-server`.
- Compatible con frameworks de agentes como Hermes Agent.
- No se documentan capacidades de vision, audio, tool calling formal, multi-step reasoning o matematicas especificas.

## Casos de uso

- Investigacion academica sobre cuantizacion extrema: uso del modelo y de su modelo fuente como pareja para medir degradacion de distribuciones (KL, perplejidad, top-1) y validar metodologias de cuantizacion vectorial, gracias a las metricas publicadas en WikiText-2.
- Generacion creativa y de ficcion sin filtros: la variante abliterated permite escribir contenido que otros modelos rechazan, por lo que puede usarse en entornos controlados de redaccion creativa literaria o narrativa intensa.
- Pruebas de alineacion y seguridad: servir como modelo de referencia "uncensored" en estudios comparativos de seguridad de LLMs frente a la versión original alineada.
- Despliegue local en hardware grande con memoria unificada: su tamano encaja en sistemas con 128 GB de memoria unificada (p. ej., Strix Halo) siempre que se use el cargador especifico, lo que permite experimentar sin GPU de datacenter.
- Agentes de codigo y automatizacion en local: con la API OpenAI-compatible de `ds4-server` y el modo reasoning off, puede integrarse en pipelines internos que requieren privacidad total, aceptando el coste de throughput bajo.
- Prototipado de un servidor LLM interno sin API externa: la licencia MIT y el formato GGUF simplifican la distribucion en entornos de investigacion, sujeto a la evaluacion de riesgo de contenido.

## Benchmarks y rendimiento

Metricas frente al modelo fuente no cuantizado (rumplestilzken/DeepSeek-V4.1-Flash-1017-abliterated), evaluadas en WikiText-2:

| Metrica | 2k contexto | 16k contexto |
|---|---:|---:|
| Perplejidad | 2,821 | 2,950 |
| KL media vs fuente | 0,592 | 0,591 |
| KL mediana vs fuente | 0,046 | 0,093 |
| Concordancia top-1 con fuente | 80,5% | 78,4% |
| "Junk mass" en ids reservados (media) | 1,91e-07 | 2,46e-07 |
| "Junk mass" en ids reservados (max) | 8,34e-05 | 8,92e-05 |
| Masa de escape fuera del top-50 | 0,0340 | 0,0315 |
| Jaccard del conjunto top-p 0,95 | 0,683 | 0,624 |

Como referencia, la version anterior lecore-vq10sh12: perplejidad 3,615, KL media 0,797, top-1 74,5% a 2k.

## Requisitos de hardware

- VRAM minima: la cuantizacion lecore-vq11cal ocupa 96,95 GiB totales (96,32 GiB de pesos). No cabe en GPU de 24 GB ni 36 GB.
- Cabe en sistemas con 128 GB de memoria unificada (p. ej., Strix Halo), segun la tabla de la model card.
- Requiere ademas ~203 GB de shards Engram, lo que eleva los requisitos de almacenamiento y memoria.
- GPU recomendadas: Radeon 8060S (gfx1151, HIP SDK 7.2) es la unica plataforma medida y soportada por `ds4-server`; no hay datos de soporte para CUDA, ROCm en GPU discretas, MLX o MPS (en PRs abiertos y sin tokens generados).
- No funciona en estandares de inferencia habituales: no es compatible con llama.cpp estandar; requiere `ds4-server` de staccs/ds4-winhip.
- Opciones de despliegue: ds4-server (Windows con HIP nativo) expone API OpenAI en `http://127.0.0.1:8008/v1`. vLLM, Ollama y TGI no estan soportados segun la informacion disponible.
- Latencia y throughput medidos en la build anterior vq10sh12 sobre Radeon 8060S: prefill 135-190 tok/s, decode 14-17 tok/s. El tiempo hasta la primera respuesta es de ~6 minutos (carga mas ~110 s de warm-up); una sola peticion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este (staccs/...lecore-vq11cal) | 106,8B (MoE) | no disponible (evaluado a 16k) | MIT | GGUF, requiere ds4-server |
| modelo base (rumplestilzken/DeepSeek-V4.1-Flash-1017-abliterated) | mismos parametros subyacentes | no disponible | no disponible | pesos sin cuantizar |
| staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12 | mismos parametros | no disponible | MIT | GGUF (version anterior, PPL 3,615) |

## Limitaciones y advertencias

- Modelo experimental: el propio autor indica "pending bake" y que el circuito no esta probado en los pesos de este commit; la validez tecnica de la cuantizacion no esta cerrada.
- Requiere el cargador propietario `ds4-server`; falla en llama.cpp estandar y no hay portabilidad demostrada a ROCm, MLX, MPS ni CUDA.
- La cuantizacion vectorial produce tokens reservados con masa no nula (hasta 8,34e-05) y riesgo de "word salad" a contextos de 14k+ con T=1.0 sin truncado; se recomienda temperature 0,6, top_p 0,95, min_p 0,05.
- Riesgo de bucles de repeticion: sin `DS4_SERVER_DEFAULT_MAX_TOKENS` puede repetir hasta el final del contexto.
- Latencia y throughput bajos (14-17 tok/s en decode) y una sola peticion simultanea.
- Se requiere hardware con ~100 GB de memoria de pesos + ~203 GB de shards Engram; inviable en GPU consumer convencional.
- Abliterated = ausencia de filtros de rechazo; en produccion exige politicas de moderacion externas.
- Soporte de idiomas declarado vacio en la model card; la etiqueta del Hub es `en`. No hay datos de rendimiento fuera del ingles.
- Licencia MIT permite uso comercial, pero el modelo base y los shards Engram pueden tener terminos propios no detallados; revisar antes de desplegar.
- No se proporcionan resultados de MMLU, HumanEval o GSM8K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF
- Modelo base: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1017-abliterated
- Version anterior: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF
- Cargador / servidor: https://huggingface.co/staccs/ds4-winhip
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Radio de la comunidad: https://fullstacc.fun
