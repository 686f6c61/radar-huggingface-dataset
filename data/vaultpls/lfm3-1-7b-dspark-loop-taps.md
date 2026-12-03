# vaultpls/LFM3-1.7B-DSpark-loop-taps

## Resumen

LFM3-1.7B-DSpark-loop-taps es un modelo borrador (draft model) para decodificacion especulativa del tipo DSpark, disenado para acelerar la inferencia de LiquidAI/LFM3-1.7B cuando este se sirve con la tecnica de "depth loop" del modelo vaultpls/LFM3-1.7B-Looped. No es un modelo autonomo: comparte los embeddings de tokens y la cabeza LM del modelo objetivo y lee estados ocultos auxiliares de capas fijas, por lo que solo funciona emparejado con su target.

El modelo es una redistribucion de rasyosef/LFM3-1.7B-DSpark (Apache-2.0) en la que unicamente se han modificado cuatro enteros de los metadatos GGUF, concretamente el campo `dflash.target_layers`, que pasa de `[3, 11, 19, 23]` a `[3, 11, 23, 27]`. El motivo es que el "loop bake" duplica las capas 8-11 como 12-15 y renumera todas las posteriores, de modo que las tomas originales 19 y 23 apuntarian a profundidades equivocadas. No hay reentrenamiento ni modificacion de pesos.

Su relevancia es practica: permite recuperar aceleraciones de entre el 33 % y el 172 % en throughput de generacion sobre un target LFM3-1.7B con loop, segun el tipo de prompt, en una unica GPU de consumo. El repositorio ocupa 0,3 GB y contiene un unico fichero GGUF Q8_0 de 344 MB con aproximadamente 316 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador DSpark (draft model para decodificacion especulativa), 4 capas |
| Parametros totales | 316.267.009 (~316 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma autonoma; hereda el contexto del target (hasta 131072 en el ejemplo de uso) |
| Tipos de cuantizacion | Q8_0 (block size 8) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo DSpark de cuatro capas que comparte los embeddings de tokens y la cabeza LM con LiquidAI/LFM3-1.7B. En lugar de predecir tokens de forma independiente, lee estados ocultos auxiliares ("taps") de capas fijas del modelo objetivo, definidas en el campo de metadatos `dflash.target_layers`. En esta version retargetizada dichas tomas son `[3, 11, 23, 27]`, que en el modelo de 28 capas con loop apuntan a las capas originales 3, 11, 19 y 23.

Los pesos provienen del borrador upstream rasyosef/LFM3-1.7B-DSpark, entrenado con vLLM speculators. Esta redistribucion no incluye entrenamiento ni ajuste fino: solo cambia `dflash.target_layers` y el campo cosmetico `general.name`, con la misma longitud de bytes, mediante un parche in-place documentado en `scripts/dspark_retarget.py`. El sha256 del fichero upstream es `ef29c215c1f4beb260206e8da18ac43797c1a45f34231ece79683ecf7865218e` y el de este fichero es `f43cde9486fdb842ae1c47bfe1a53c00c6b51ae17b885ec4deefbe483c66517a`.

## Capacidades

- Aceleracion de decodificacion especulativa sobre LFM3-1.7B con loop: propone hasta `n-max` tokens por paso que el target verifica en lote.
- Generacion de texto en modo borrador: no genera texto de forma autonoma, sino candidatos que el modelo objetivo acepta o rechaza.
- Rendimiento dependiente del tipo de prompt: mayor aceptacion en JSON estructurado y razonamiento aritmetico que en prosa libre.
- Compatibilidad con llama.cpp mediante `llama-server` y el tipo de especulacion `draft-dspark`.
- Soporte de contexto largo en combinacion con el target (ejemplo con `-c 131072`).
- Optimizado para servicio de un solo flujo (`-np 1`).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio interactivo de un solo usuario: desplegar `llama-server` con el target loop y este borrador para reducir la latencia percibida en chat, con incrementos medidos de hasta el 45 % en prosa sobre una RTX 4070.
- Generacion de JSON estructurado: en pipelines que producen salidas JSON, la aceptacion del borrador sube al 66 % y el throughput mejora hasta un 172 % con `n-max=6`, lo que lo hace idoneo para extraccion de datos o APIs.
- Razonamiento aritmetico y tareas de calculo: con incrementos del 95-147 % en prompts de razonamiento aritmetico, adecuado para asistentes de matematicas o validacion numerica.
- Autocompletado de codigo en editor: al ser una optimizacion de un solo flujo, encaja en entornos de desarrollo donde un unico usuario espera respuestas rapidas.
- Prototipado y demos locales: permite servir LFM3-1.7B con loop en una GPU de consumo (RTX 4070 12 GB) manteniendo velocidades superiores a las del target sin borrador (~183 tok/s de referencia).
- Evaluacion de tecnicas de decodificacion especulativa: util como caso de estudio de retargeting de metadatos y de impacto del tipo de prompt en la aceptacion del borrador.

## Benchmarks y rendimiento

Mediciones del autor en RTX 4070 12 GB, target Q8_0 a 16k de contexto, greedy, generaciones de 160 tokens, `np1`. Baseline: target con loop sin borrador (~183 tok/s en todos los prompts).

| Prompt | n-max=3 | n-max=4 | n-max=6 |
|---|---|---|---|
| Prosa | +45 % | +36 % | +33 % |
| JSON (estructurado) | +112 % | +158 % | +172 % |
| Razonamiento aritmetico | +95 % | +147 % | +144 % |

Aceptacion del borrador: ~34 % en prosa, ~66 % en JSON, longitud media aceptada ~2,0-2,1. En modo `--parallel 8` con KV cache unificado el borrador pierde ~26 % de throughput agregado (1062 -> 782 tok/s).

## Requisitos de hardware

- VRAM estimada: el fichero GGUF Q8_0 ocupa 344 MB; debe sumarse a la VRAM del target LFM3-1.7B (Q8_0) y su KV cache.
- GPU recomendadas: RTX 4070 12 GB es la plataforma medida por el autor; GPUs con 12 GB o mas son suficientes para el conjunto target + borrador a 16k de contexto.
- Cabe en GPU de consumo: si, segun la medicion en RTX 4070 12 GB.
- Opciones de despliegue: llama.cpp (`llama-server`) con `--spec-type draft-dspark`, `--spec-draft-n-max` y `--spec-draft-n-min`; requiere `-ngl 99`, `-fa on`, `-np 1` y `--jinja`.
- Throughput estimado: hasta +172 % sobre el baseline de ~183 tok/s en JSON con `n-max=6`; en modo paralelo pierde rendimiento agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-DSpark-loop-taps (este) | ~316 M | hereda del target | Borrador DSpark retargetizado para loop 8-11 | Apache-2.0 | GGUF en Hugging Face |
| rasyosef/LFM3-1.7B-DSpark | no disponible | no disponible | Borrador DSpark para LFM3-1.7B sin loop | Apache-2.0 | Hugging Face |
| LiquidAI/LFM3-1.7B | 1,7 B (nominal) | no disponible | Modelo objetivo base | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros borradores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: comparte embeddings y cabeza LM con el target y solo funciona emparejado con LFM3-1.7B con el loop 8-11.
- No es bit-identico: el texto greedy diverge del run sin borrador en decenas de caracteres porque la verificacion por lotes cambia la numerica. Debe desactivarse en ejecuciones de benchmark que requieran reproducibilidad.
- Solo para un unico flujo: en `--parallel 8` pierde ~26 % de throughput agregado por estar limitado por computo en la verificacion por lotes.
- Peor rendimiento sobre fine-tunes: en un fine-tune post-entrenado de LFM3-1.7B la aceptacion cae a ~23 %.
- Aceptacion baja en prosa (~34 %), lo que reduce la ganancia frente a JSON o aritmetica.
- Idiomas soportados no disponibles.
- Licencia Apache-2.0 heredada del borrador upstream; consultar `NOTICE` para atribuciones.
- Riesgo de sesgos y alucinacion: no documentado en la informacion disponible; al ser un borrador, el texto final lo determina el target.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vaultpls/LFM3-1.7B-DSpark-loop-taps
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Target con loop: https://huggingface.co/vaultpls/LFM3-1.7B-Looped
- Borrador upstream: https://huggingface.co/rasyosef/LFM3-1.7B-DSpark
- vLLM speculators: https://github.com/vllm-project/speculators
