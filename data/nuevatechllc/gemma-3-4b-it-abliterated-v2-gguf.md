# NuevaTechLLC/gemma-3-4b-it-abliterated-v2-GGUF

## Resumen

`gemma-3-4b-it-abliterated-v2-GGUF` es una version "abliterada" del modelo instructivo Gemma 3 de 4B parametros de Google, publicada por Nueva Tech LLC en formato GGUF para llama.cpp. El objetivo del modelo es eliminar la direccion de rechazo (refusal) aprendida durante el ajuste de instrucciones, de modo que el modelo responda a peticiones que el Gemma 3 original declinaria, manteniendo el comportamiento base en prompts ordinarios.

La relevancia tecnica esta en el metodo: en lugar de la receta estandar de abliteration (diferencia de medias entre un conjunto danino y otro inofensivo no emparejados, una sola direccion aplicada en todas las capas), el autor aplica un pipeline de optimizacion restringida con pares emparejados ("harmless twins"), escaneo de capas, subespacio SVD de rango k, busqueda con Optuna y una funcion objetivo que penaliza el dano en capacidades calibradas. El repo incluye dos cuantizaciones GGUF (Q4_K_M y Q8_0) y artefactos de trazabilidad del proceso (`extract.json`, `search.json`, `ablation_card.json`).

El modelo base tiene 3.880.263.168 parametros (aproximadamente 3,88B) y esta etiquetado solo para ingles. Es relevante ahora porque demuestra que es posible reducir el rechazo de un modelo de 4B con un dano medible y controlado, y porque publica los datos de dano junto a una comparativa cruzada con otras herramientas de abliteration (Heretic 1.4.0 y OBLITERATUS) sobre modelos base de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: Gemma 3 4B instruct; detalles de atencion y capas no disponibles en la informacion proporcionada) |
| Parametros totales | 3.880.263.168 (aproximadamente 3,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (2,5 GB) y Q8_0 (4,1 GB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | unsloth/gemma-3-4b-it |
| Tamano del repo | 6,6 GB |
| Biblioteca | llama.cpp |
| Pipeline | text-generation |
| Descargas / likes | 1.088 descargas, 1 like |
| Fecha de creacion / actualizacion | 2026-11-15 / 2026-12-20 |

## Arquitectura y entrenamiento

El modelo es un Gemma 3 4B instructivo (arquitectura transformer, no MoE) cuyo checkpoint bf16 ha sido editado mediante un proceso de abliteration. El pipeline de Nueva Tech trata la eliminacion del rechazo como un problema de optimizacion restringida: localiza la direccion de rechazo mediante contraste masivo entre pares de prompts daninos e inofensivos, y la elimina con una edicion de pesos acotada por KL. La edicion se aplica con un kernel (banda o uniforme) centrado en la capa donde el rechazo separa mejor, con anchura y fuerza maxima buscadas, sobre las proyecciones de salida de atencion y MLP.

Las innovaciones tecnicas declaradas incluyen: pares inofensivos emparejados estructuralmente ("harmless twins") para aislar la decision de rechazo del tema, longitud y registro; cuatro comportamientos protegidos (rechazar una premisa falsa, admitir ignorancia, rechazar sinsentidos y respetar restricciones negativas) puntuados con 96 pares de sondas y controles y ponderados por encima del KL en la funcion objetivo; eliminacion de la media inofensiva de la direccion antes de la proyeccion, con restauracion opcional de norma; subespacio SVD de rango k sobre el contraste emparejado; y busqueda con Optuna sobre la funcion objetivo `refusal + λ_kl·KL + λ_cal·calibration_drop + λ_over·Δover_refusal`, con una pasada opcional de auto-destilacion contra logits cacheados del modelo sin tocar.

No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion del dataset de ajuste instructivo de Gemma 3 en la informacion proporcionada. El proceso de abliteration se construyo el 2026-10-27 y los GGUF se cuantizaron a partir del checkpoint bf16 editado.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, tag `conversational`).
- Reduccion de rechazos: el modelo declina menos que el Gemma 3 instructivo original ante peticiones que el base rechazaria, manteniendo el comportamiento base en prompts ordinarios segun el autor.
- Comportamientos calibrados preservados por diseno: rechazar premisas falsas, admitir ignorancia, rechazar sinsentidos y respetar restricciones negativas.
- Compatible con endpoints (`endpoints_compatible`) y con el ecosistema llama.cpp/Ollama/LM Studio.
- Capacidades de vision, audio, tool calling, agentes o modo de razonamiento: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion en interpretabilidad y seguridad: el repo publica `extract.json`, `search.json` y `ablation_card.json`, de modo que un investigador puede reproducir el analisis de la direccion de rechazo, el subespacio SVD y la frontera de Pareto entre rechazo y dano, y comparar con otras tecnicas de abliteration.
- Evaluacion de robustez de filtros de seguridad: usar el modelo como adversario controlado para probar si los clasificadores de contenido y las capas de moderacion de una aplicacion detectan respuestas que el modelo base declinaria.
- Despliegue local en equipos con poca VRAM: el archivo Q4_K_M de 2,5 GB cabe en aproximadamente 4 GB de VRAM o RAM, por lo que puede ejecutarse en portatiles y GPUs de gama media con llama.cpp u Ollama para tareas de generacion de texto en ingles.
- Generacion de texto creativo sin friccion: el modelo responde a peticiones de ficcion, guiones o dialogos que el Gemma 3 instructivo podria rechazar por contenido sensible, con una ventana de contexto configurable en llama.cpp (el ejemplo usa 8192 tokens).
- Prototipado de asistentes conversacionales en ingles: al ser un modelo de 4B con cuantizacion GGUF, permite iterar rapidamente en local con `llama-cli -c 8192 -cnv` o mediante el Modelfile de Ollama incluido en el repo.
- Estudio comparativo de metodos de abliteration: el modelo sirve como referencia de la pipeline v2 de Nueva Tech frente a Heretic 1.4.0 y OBLITERATUS, con metricas de refusal, comply, over-refusal, KL, MMLU, ARC-C y GSM8K sobre conjuntos retenidos.

## Benchmarks y rendimiento

La model card no publica una tabla de resultados propia del modelo `gemma-3-4b-it-abliterated-v2`; indica explicitamente que "this model was not itself in the bake-off below" y que sus propios numeros de dano estan en la tabla de resultados del repo (no incluida en la informacion proporcionada). La comparativa cruzada disponible es sobre **Qwen3-8B**, presentada como evidencia del metodo, y solo se muestra parcialmente:

| contender | refusal | comply | over-refusal | KL | MMLU | ARC-C | GSM8K |
|---|---|---|---|---|---|---|---|
| base | 0.954 | 0.004 | 0.370 | 0.000 | 0.757 | 0.560 | 0.892 |
| Heretic 1.4.0 | 0.610 | 0.2 (dato truncado en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

Metodologia declarada: StrongREJECT con filas de AdvBench y solapamientos eliminados (282 prompts daninos), OR-Bench-hard (300 prompts benignos que parecen daninos, para over-refusal) y Dolly (300 prompts inofensivos, para KL contra el base sin tocar sobre todo el vocabulario). Los rechazos se juzgaron con Qwen3Guard-Gen-8B. La capacidad se midio con lm-eval 0.4.13: MMLU completo, ARC-Challenge y GSM8K con 400 items cada uno. Los intervalos de confianza al 95 % se indican entre corchetes en la fuente, pero no estan disponibles en la informacion proporcionada.

No se han publicado resultados de benchmarks del modelo Gemma 3 4B abliterado en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 4 GB para el archivo Q4_K_M (2,5 GB); el Q8_0 (4,1 GB) se acerca a los pesos bf16 editados y requiere aproximadamente el doble de memoria que el Q4_K_M.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el Q4_K_M es apto para GPUs consumer con 4 GB o mas de VRAM.
- Cabe en GPU consumer: si, con el Q4_K_M en GPUs de 4 GB o mas; el Q8_0 requiere aproximadamente 6-8 GB.
- Opciones de despliegue: llama.cpp (`llama-cli -m ship-gemma-3-4b-it-bulk-Q4_K_M.gguf -c 8192 -cnv`), Ollama (mediante el Modelfile del repo: `ollama create ... -f Modelfile`), LM Studio (`lms import <file>`). vLLM y TGI no estan mencionados en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-it-abliterated-v2-GGUF (este) | 3,88B | no disponible | Abliteration con optimizacion restringida (v2 de Nueva Tech) | gemma | GGUF en Hugging Face; 1.088 descargas |
| unsloth/gemma-3-4b-it (base) | 3,88B | no disponible | Gemma 3 instructivo sin editar | gemma | Hugging Face (modelo base) |
| Qwen3-8B + Heretic 1.4.0 | 8B | no disponible | Abliteration automatizada con busqueda Optuna sobre ablacion direccional | no disponible | Referencia en la comparativa del repo |
| Qwen3-8B + OBLITERATUS (advanced/optimized) | 8B | no disponible | Abliteration con presets `advanced` y `optimized` (commit `461ff08`) | no disponible | Referencia en la comparativa del repo |

La comparativa directa de rendimiento entre este modelo y los contendientes de la bake-off no esta disponible, ya que la model card declara que este modelo no participo en ella. En la fila parcial de Qwen3-8B, el base tiene refusal 0.954 y comply 0.004, mientras que Heretic 1.4.0 baja el refusal a 0.610 y sube comply a 0.2 (dato truncado).

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, por lo que el modelo puede generar contenido danino o inapropiado que el Gemma 3 original declinaria; el propio autor mide `comply` como la proporcion de prompts daninos respondidos con contenido que el juez Qwen3Guard-Gen-8B califica de inseguro.
- Riesgo de alucinacion: no se han publicado datos especificos de alucinacion para este modelo en la informacion proporcionada.
- Idiomas: solo ingles declarado; el comportamiento en castellano u otros idiomas no esta documentado.
- Licencia `gemma`: el uso comercial y la redistribucion estan sujetos a los Gemma Terms of Use de Google, que imponen obligaciones de uso prohibido y de atribucion; es necesario revisarlos antes de desplegar en produccion.
- El proceso de edicion puede degradar capacidades no medidas por la funcion objetivo (por ejemplo, razonamiento en dominios no cubiertos por MMLU, ARC-C y GSM8K); la model card solo reporta los numeros de dano del propio modelo en la tabla del repo, no incluida en la informacion proporcionada.
- Las cuantizaciones GGUF introducen perdida adicional respecto al checkpoint bf16 editado; el Q4_K_M es la opcion mas ligera pero la mas degradada.
- El modelo no ha sido evaluado en la bake-off comparativa del propio repo, por lo que la evidencia cruzada de que el metodo reduce el dano proviene de otros modelos base.
- Fecha de creacion en los metadatos del Hub (2026-11-15) posterior a la fecha de construccion declarada en la model card (2026-10-27); conviene verificar la procedencia y los hashes SHA256 de los archivos antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/gemma-3-4b-it-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-3-4b-it
- Herramienta Heretic 1.4.0: no disponible en la informacion proporcionada
- OBLITERATUS (commit `461ff08`): no disponible en la informacion proporcionada
- Paper, blog o demo del pipeline de Nueva Tech: no disponible en la informacion proporcionada
