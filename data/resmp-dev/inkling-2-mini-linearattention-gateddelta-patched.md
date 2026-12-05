# RESMP-DEV/Inkling-2-Mini-LinearAttention-GatedDelta-Patched

## Resumen

Inkling-2-Mini-LinearAttention-GatedDelta-Patched es un artefacto experimental publicado por RESMP-DEV que realiza un retrofit estructural sobre los pesos oficiales de `thinkingmachines/Inkling-2-Mini`. Concretamente, sustituye las cuatro capas de atencion completa del modelo base (capas 5, 11, 17 y 23) por una recurrencia no lineal basada en la regla delta con compuerta (gated delta rule), manteniendo intactas el resto de componentes: capas de ventana deslizante, torre de vision, expertos enrutados, compuertas de mensaje del bucle y cabeza MTP.

El modelo base es un transformer MoE con arquitectura `inkling2_loop`: 24 capas fisicas, un nucleo de bucle entre las capas 6 y 17 que se ejecuta tres veces por forward, y un total de 26.383.040.288 parametros. El parche anade 454.944 parametros nuevos (113.736 por capa parcheada) en precision BF16, y elimina el sesgo de posicion relativa y los sumideros de atencion aprendidos de las capas sustituidas.

La relevancia de este checkpoint es puramente metodologica: demuestra que es posible reemplazar atencion completa por atencion lineal con estado recurrente de tamano constante, eliminando por completo la KV cache de esas capas (0 bytes por token), y publica la ruta de "curacion" (healing) para que otros puedan entrenar el parche. No es un modelo utilizable en produccion: el checkpoints no ha sido entrenado y su calidad es mediblemente peor que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (transformer MoE con nucleo de bucle, 24 capas fisicas, 3 pasadas de bucle); parche con recurrencia gated delta rule en capas 5, 11, 17 y 23 |
| Parametros totales | 26.383.040.288 (26,38 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (artefacto desquantizado y entrenable); el checkpoint base esta cuantizado en NVFP4/MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Parametros nuevos del parche | 454.944 (113.736 por capa parcheada) |
| KV cache de capas parcheadas | 0 bytes por token (estado recurrente de tamano constante) |
| Precision del artefacto | BF16 |
| Repositorio | 52,8 GB |
| Descargas | 244 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` emplea la arquitectura `inkling2_loop`, un diseno MoE con 24 capas fisicas donde el nucleo de bucle (capas 6 a 17) se ejecuta tres veces por forward pass. Esto significa que las capas parcheadas 11 y 17 se visitan en las posiciones 11/29/41 y 17/35/47 respectivamente, mientras que las capas 5 y 23 se visitan una sola vez. El estado de la recurrencia se reinicia al inicio de cada visita (`state_mode: reset`), aunque el modo `carry` permite mantenerlo entre pasadas del bucle dentro de un mismo forward.

El parche sustituye cada capa de atencion completa por el operador `gated_delta`, una recurrencia lineal con compuerta basada en la regla delta y estado de tamano constante. El operador reutiliza bit a bit las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las capas originales, asi como las convoluciones cortas y las normas. Sin embargo, no utiliza el sesgo de posicion relativa, los sumideros de atencion aprendidos ni la normalizacion de query con escala logaritmica de las capas reemplazadas; esa perdida funcional es precisamente lo que la fase de healing debe recuperar. La compuerta de salida del operador esta inicializada a cero, de modo que el parche sin entrenar equivale a una ablacion de atencion: las capas parcheadas no contribuyen hasta que la compuerta se entrene para abrirse.

El artefacto no ha recibido ningun paso de preentrenamiento continuado, SFT ni RL. El convertidor verifico la preservacion tensor a tensor contra una copia cargada independientemente del checkpoint base: 1099 tensores preservados con 0 discrepancias y diferencia absoluta maxima de 0.0 (identicos bit a bit), 24 tensores anadidos (los parametros gated delta de las capas 5, 11, 17 y 23) y 16 tensores eliminados (`relative_position_bias.*` y `sink_proj.weight` de las cuatro capas parcheadas). El artefacto se recargo mediante el codigo remoto del Hub (`AutoModelForImageTextToText`, `trust_remote_code=True`) y produjo logits identicos al modelo en memoria (diferencia absoluta maxima de 0.0). La tolerancia de recarga se midio perturbando cada peso BF16 en una unidad en el ultimo lugar y observando el cambio resultante en los logits: 3.3228 para este artefacto, frente a un desplazamiento de 9.640 causado por el propio parche.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno (heredadas del modelo base, degradadas por el parche sin entrenar).
- Procesamiento de imagen y texto (`image-text-to-text`), gracias a la torre de vision intacta.
- Soporte de tool calling y function calling (heredado del modelo base, segun los tags del modelo base; no verificado en este artefacto).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base, no verificadas).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: eliminacion total de KV cache en las capas parcheadas mediante estado recurrente de tamano constante, lo que reduce el coste de memoria a largo plazo de esas capas a un valor fijo independiente de la longitud de secuencia.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision: si, torre de vision intacta.

## Casos de uso

- Investigacion sobre atencion lineal: el artefacto sirve como banco de pruebas reproducible para estudiar como afecta la sustitucion de atencion completa por recurrencia gated delta en un transformer MoE con bucle, midiendo la degradacion en cross-entropy antes y despues del healing.
- Desarrollo de tecnicas de healing: el checkpoint publica la ruta de entrenamiento para que terceros puedan aplicar preentrenamiento continuado o SFT sobre los 454.944 parametros nuevos y recuperar la funcionalidad perdida, comparando estrategias de inicializacion y tasas de aprendizaje.
- Auditoria de preservacion de pesos: el `patch_manifest.json` y la prueba tensor a tensor permiten verificar la integridad de conversiones de checkpoints, un caso de uso util para pipelines de publicacion de modelos derivados.
- Estudio de eficiencia de memoria: al eliminar la KV cache de las capas parcheadas (0 bytes por token), el artefacto permite medir el ahorro de memoria en inferencia con secuencias largas, aunque la calidad no sea apta para produccion.
- Comparacion de operadores recurrentes: el artefacto hermano `latent_kv` (SVD de rango 512 en capas 11 y 17) permite comparar dos estrategias de sustitucion de atencion (recurrencia gated delta frente a KV latente de bajo rango) sobre el mismo modelo base y las mismas metricas.
- Docencia y divulgacion: como ejemplo didactico de retrofit estructural y de como medir la degradacion de un parche sin entrenar mediante cross-entropy en ventanas de 512 tokens sobre tres dominios de texto (model card, prosa inglesa y runbook tecnico).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente mediciones de cross-entropy en nats sobre ventanas de 512 tokens, calculadas con el propio desplazamiento de etiquetas del modelo sobre el artefacto BF16:

| Variante | Texto de model card | Prosa inglesa plana | Texto de runbook tecnico |
|---|---|---|---|
| Base `thinkingmachines/Inkling-2-Mini` | 1.5442 | 2.5663 | 2.0159 |
| Este artefacto (`gated_delta`, salida con compuerta a cero) | 1.8332 | 2.8222 | 2.5312 |
| Artefacto hermano (`latent_kv`, SVD rango 512, capas 11 y 17) | 1.6001 | 2.5737 | 2.0734 |

Los tres textos son la propia model card del artefacto, un parrafo fijo en ingles y el runbook de este repositorio; el modelo base es la referencia para cada columna. El artefacto hermano `latent_kv` parte mucho mas cerca del base porque su KV latente de bajo rango se inicializa por SVD a partir de las proyecciones de clave y valor originales, mientras que la compuerta del `gated_delta` arranca a cero.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52,8 GB solo para pesos (26,38 mil millones de parametros x 2 bytes), mas overhead de activaciones, estado recurrente y cache de atencion de las capas no parcheadas.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 26-27 GB; en 4 bits: aproximadamente 13-14 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 sin offloading; A100 40 GB o RTX 6000 Ada 48 GB requeririan cuantizacion u offloading parcial.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; en cuantizacion de 4 bits podria caber en RTX 4090 o RTX 3090 (24 GB), aunque no hay datos verificados de que el codigo remoto soporte cuantizacion de este artefacto.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `AutoModelForImageTextToText` (unico metodo documentado por el autor). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el uso de codigo remoto personalizado hace improbable el soporte directo en estos motores sin adaptacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| `RESMP-DEV/Inkling-2-Mini-LinearAttention-GatedDelta-Patched` | 26,38 mil millones | no disponible | Apache 2.0 | Experimental, sin entrenar | Parche gated delta en 4 capas; 0 bytes de KV cache en capas parcheadas |
| `thinkingmachines/Inkling-2-Mini` (base) | 26,38 mil millones | no disponible | no disponible | Entrenado | Referencia de calidad; checkpoint NVFP4/MXFP8 |
| Artefacto hermano `latent_kv` (SVD rango 512) | 26,38 mil millones | no disponible | no disponible | Experimental, sin entrenar | Sustitucion por KV latente de bajo rango en capas 11 y 17; cross-entropy mas cercana al base |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: los parametros nuevos estan en sus valores de inicializacion y la compuerta de salida esta a cero, por lo que las capas parcheadas no contribuyen y la calidad es peor que la del modelo base.
- No debe usarse en produccion bajo ninguna circunstancia; el propio autor lo advierte explicitamente.
- La degradacion medida en cross-entropy es de aproximadamente 0,29 nats en texto de model card, 0,26 nats en prosa inglesa y 0,52 nats en texto tecnico, respecto al modelo base.
- Perdida funcional: el operador no utiliza el sesgo de posicion relativa, los sumideros de atencion aprendidos ni la normalizacion de query con escala logaritmica de las capas reemplazadas.
- Sesgos conocidos: no disponibles (no se han realizado evaluaciones de sesgo sobre este artefacto).
- Riesgo de alucinacion: no evaluado; al ser un artefacto sin entrenar, la generacion de texto sera degradada y potencialmente incoherente.
- Limitaciones de contexto o idioma: no disponibles; los idiomas soportados no se documentan.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el artefacto no es funcional sin entrenamiento previo; ademas, el modelo base puede tener sus propias restricciones no documentadas en esta ficha.
- Requiere `trust_remote_code=True` y un modulo de codigo remoto autocentenido (`modeling_inkling2_loop_patched.py`), lo que implica riesgos de seguridad y compatibilidad con versiones futuras de `transformers`.
- La tolerancia de recarga medida (3.3228) depende de la maquina: en otro equipo el mismo convertidor produjo una diferencia de 2.5917 por el orden de reduccion en el matmul de expertos enrutados, lo que ilustra la sensibilidad numerica del artefacto.
- El repositorio ocupa 52,8 GB, lo que exige espacio de almacenamiento considerable y ancho de banda para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/RESMP-DEV/Inkling-2-Mini-LinearAttention-GatedDelta-Patched
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
