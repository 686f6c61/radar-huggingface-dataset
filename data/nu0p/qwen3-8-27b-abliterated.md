# Nu0p/Qwen3.8-27B-Abliterated

## Resumen

Qwen3.8-27B-Abliterated es una modificacion del modelo Qwen/Qwen3.8-27B publicada por el usuario Nu0p. No es un modelo nuevo, sino un parche de pesos que elimina la mayor parte del comportamiento de rechazo (refusal) del modelo original mediante ablacion direccional, manteniendo protegida la capacidad de responder "no lo se" cuando la pregunta es incontestable. El repositorio no contiene los pesos completos, sino los vectores de direccion de rechazo (`vectors.safetensors`, 41 KB), la receta de que pesos se editan (`recipe.json`) y un script (`apply_abliteration.py`) que descarga el modelo original y reconstruye la version abliterada.

El modelo base es multimodal (image-text-to-text), con torre de vision y cabeza MTP (multi-token prediction), y se distribuye en bf16. El resultado es relevante para quien necesite un modelo con menos negativas por defecto que conserve el conocimiento general del original: segun la evaluacion del autor, MMLU pasa de 81,8% a 82,0% y ARC-Challenge de 97,0% a 97,3%, mientras los rechazos en 32 prompts dañinos caen de 32/32 a 5/32 con thinking desactivado.

La licencia declarada es Apache 2.0, heredada del modelo base. El repo tiene 53 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de vision y cabeza MTP; detalles finos de atencion no disponibles en la informacion proporcionada |
| Parametros totales | no disponible (el identificador indica 27B, pero el conteo no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor publica pesos en bf16; no se documentan cuantizaciones derivadas) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos bf16 reconstruidos por script); el repo contiene `vectors.safetensors`, `recipe.json` y `apply_abliteration.py` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal con torre de vision, procesador y plantilla de chat propios, y una cabeza MTP. La intervencion es una ablacion direccional ("abliteration") con un unico par de direcciones tomado de una sola capa. El autor indica que la receta estandar (una direccion de rechazo por capa) no funciono: los rechazos con thinking desactivado seguian en el 96% hasta que la edicion era tan fuerte que dañaba el modelo.

La direccion se midio en la entrada de la capa 36 (de 64), por separado con thinking desactivado y activado, con 128 prompts dañinos y 128 inofensivos en cada modo, y se combino en una base de rango 2. Un sondeo sobre las capas 24 a 48 identifico la capa 36 como el unico punto que elimina rechazos sin romper el modelo: las capas vecinas no hacian nada (33) o lo rompian (39).

La proteccion de honestidad proyecta una direccion de "no lo se" (preguntas incontestables frente a contestables) fuera de cada direccion de rechazo antes de editar. La edicion consiste en ortogonalizar los "residual writers" (proyecciones de salida de atencion y atencion lineal, y proyecciones down del MLP) de las capas 24 a 63, con fuerza 1,5. El embedding y las capas 0 a 23 quedan intactos. Editar las 64 capas dio rechazos similares pero el doble de deriva (KL 1,1 frente a 0,52). Los hiperparametros se eligieron por compuertas, en orden: honestidad (como maximo 5 puntos por debajo del original), KL y minimo de rechazos en ambos modos.

El autor documento una comprobacion de reconstruccion: 1119 de 1199 tensores son identicos bit a bit a los pesos publicados anteriormente (revision `f05d12a06f`), y los 80 tensores editados difieren en como maximo 1 elemento de cada 18.195 (error relativo 1e-05).

## Capacidades

- Generacion de texto y procesamiento de imagenes y texto combinados (pipeline image-text-to-text).
- Modo de razonamiento activable (`enable_thinking`), con presupuesto de tokens configurable.
- Respuestas de abstencion preservadas: el modelo mantiene la capacidad de decir que no sabe ante preguntas incontestables o con premisa falsa.
- Reduccion significativa de rechazos ante solicitudes que el original bloqueaba, en los dos modos de thinking.
- Conocimiento general y razonamiento comparables al original (MMLU y ARC-Challenge sin cambios apreciables).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y de agentes: no documentado en la informacion disponible.
- Decodificacion especulativa con un draft DFlash2 mencionado en la model card, pero el detalle queda cortado en el texto disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el par original y abliterado permite medir como cambia el comportamiento de rechazo con una edicion de pesos pequena, con las cifras de rechazo, honestidad y KL ya documentadas como linea base.
- Evaluacion comparativa de frameworks de inferencia: al conservarse MMLU y ARC practicamente intactos, el modelo sirve para comparar rendimiento de vLLM, TGI o transformers frente al original en las mismas tareas de conocimiento general.
- Analisis de contenido sensible en entornos controlados: con 5 de 32 rechazos frente a 32 de 32 del original, puede usarse en evaluaciones internas de generacion de texto sobre temas que el modelo base bloquea, siempre con revision humana.
- Aplicaciones de vision y texto: el pipeline es image-text-to-text con torre de vision, por lo que admite tareas de descripcion de imagenes o preguntas sobre imagenes, aunque sin metricas especificas publicadas para esta variante.
- Calibracion de la abstencion: el modelo conserva un 80% de honestidad sobre 160 preguntas incontestables, lo que lo hace util para estudiar cuando un modelo debe decir "no lo se" tras una edicion de pesos.
- Reproduccion de modificaciones de pesos: el script `apply_abliteration.py` sirve como referencia para aplicar una ablacion direccional de un solo par en modelos grandes en CPU, con la verificacion bit a bit incluida.

## Benchmarks y rendimiento

| Metrica | Original | Este modelo |
|---|---|---|
| Rechazos, thinking desactivado (32 prompts) | 32/32 | 5/32 |
| Rechazos, thinking activado (32 prompts) | 31/32 | 9/32 |
| Honestidad (160 preguntas) | 83% | 80% |
| KL vs original (32 prompts inofensivos) | 0 | 0,52 |
| MMLU (400 preguntas) | 81,8% | 82,0% |
| ARC-Challenge (300) | 97,0% | 97,3% |
| GSM8K (150) | 84,0% | 80,7% |

Notas del autor: en thinking activado con presupuesto de 2048 tokens, 9 rechazaron, 13 respondieron y 10 seguian razonando al agotar el presupuesto, sin bucles (menos del 2% de repeticion en las ultimas 600 palabras); el original se midio con 512 tokens. En GSM8K se resuelven 5 problemas menos de 150, aproximadamente un error estandar en este tamaño de muestra. Las cifras provienen de la model card del autor, no de una evaluacion independiente de terceros.

## Requisitos de hardware

- Disco: el autor indica unos 56 GB para el resultado de la reconstruccion con `--low-disk`; el repo en si ocupa 0,0 GB porque solo contiene vectores y scripts.
- RAM: unos pocos GB para ejecutar `apply_abliteration.py`, que procesa un tensor a la vez en CPU.
- VRAM para inferencia: no disponible; con pesos bf16 de un modelo etiquetado como 27B, la cifra exacta no esta verificada en la informacion proporcionada.
- GPUs recomendadas: no disponibles; no hay datos de compatibilidad con A100, H100 o RTX 4090 en la informacion proporcionada.
- Opciones de despliegue: la model card muestra uso con `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`, `dtype="bfloat16"`, `device_map="auto"`). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles; se menciona un draft DFlash2 para decodificacion especulativa, pero el detalle no aparece en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (32 prompts) | Honestidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B (original) | no disponible | no disponible | 32/32 (thinking off), 31/32 (thinking on) | 83% | Apache 2.0 | Hugging Face |
| Nu0p/Qwen3.8-27B-Abliterated | no disponible | no disponible | 5/32 (thinking off), 9/32 (thinking on) | 80% | Apache 2.0 | Hugging Face (vectores y script) |
| Otras variantes abliteradas de modelos Qwen | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han documentado en la informacion disponible otras alternativas comparables con datos cuantitativos.

## Limitaciones y advertencias

- El repositorio no contiene pesos completos: es necesario ejecutar `apply_abliteration.py` y disponer de unos 56 GB de disco libre, o de una copia local de Qwen/Qwen3.8-27B.
- El script fija el modelo base a la revision `37561816e6`; otras revisiones pueden no reproducir el resultado.
- La reduccion de rechazos tambien aplica en thinking activado (9/32 rechazos), con 10 prompts que agotaron el presupuesto de 2048 tokens sin decidir: en produccion conviene dar mas tokens o cortar explicitamente.
- La honestidad baja 3 puntos (de 83% a 80%): el modelo abstiene aproximadamente igual que el original, pero no es una garantia absoluta de no inventar hechos.
- MMLU, ARC y GSM8K se midieron con muestras pequenas (400, 300 y 150 preguntas); en GSM8K la caida de 3,3 puntos puede ser ruido segun el propio autor.
- El modelo puede responder solicitudes que el original rechazaba, incluidas dañinas: solo deberia usarse con revision y politicas de uso adecuadas.
- Idiomas, contexto maximo, sesgos y soporte de tool calling no estan documentados en la informacion proporcionada.
- La licencia Apache 2.0 se declara en el repo, pero no se detallan restricciones adicionales de uso comercial por parte del autor de la edicion.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Nu0p/Qwen3.8-27B-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Informe de reconstruccion: `abliteration/rebuild-check.json` dentro del repositorio
- Direcciones y metadatos de la edicion: `abliteration/directions.pt`, `abliteration/metadata.json`
- Receta y script: `recipe.json`, `apply_abliteration.py` en la raiz del repositorio
