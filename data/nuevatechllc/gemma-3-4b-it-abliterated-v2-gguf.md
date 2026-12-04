# NuevaTechLLC/gemma-3-4b-it-abliterated-v2-GGUF

## Resumen

`gemma-3-4b-it-abliterated-v2-GGUF` es una version "abliterated" (sin mecanismos de rechazo) del modelo `unsloth/gemma-3-4b-it`, publicada por Nueva Tech LLC en formato GGUF para su uso con llama.cpp y Ollama. El modelo parte de la familia Gemma 3 de Google (3.880.263.168 parametros) y aplica una edicion de pesos que elimina la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo conserva su comportamiento base en peticiones ordinarias pero declina muchas menos solicitudes.

La innovacion principal no es el modelo en si, sino el pipeline de "abliteracion de bajo dano" que el autor documenta: en lugar del recetario estandar (diferencia de medias entre un conjunto danino y otro inofensivo, una sola direccion aplicada en todas las capas), emplea pares gemelos estructuralmente emparejados, proteccion de cuatro comportamientos calibrados, busqueda de capa y kernel, subespacio SVD de rango k y una busqueda Optuna sobre una funcion objetivo que penaliza el dano colateral. El resultado se distribuye en dos cuantizaciones (Q4_K_M de 2,5 GB y Q8_0 de 4,1 GB).

Es relevante ahora porque ofrece un caso documentado y reproducible de edicion de pesos orientada a interpretabilidad, con artefactos de auditoria (`extract.json`, `search.json`, `ablation_card.json`) y una comparativa cross-model contra herramientas publicas como Heretic 1.4.0 y OBLITERATUS. Su licencia es la Gemma License, no una licencia permisiva generica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), editado mediante abliteracion direccional |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | en (segun model card) |
| Licencia | gemma (Gemma License) |
| Formato de pesos | GGUF (llama.cpp); el checkpoint bf16 editado no se distribuye en este repo |
| Tamano del repo | 6,6 GB |
| Modelo base | unsloth/gemma-3-4b-it |
| Fecha de construccion | 2026-10-27 |
| Descargas / likes | 521 / 1 |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 4B instruct, un transformer decoder-only de aproximadamente 3,88 mil millones de parametros. Sobre ese checkpoint, Nueva Tech LLC aplica una edicion de pesos sin entrenamiento adicional supervisado: localiza la direccion de rechazo mediante contraste masivo entre pares de prompts daninos e inofensivos estructuralmente emparejados ("harmless twins"), con control de longitud y registro, y la elimina con una edicion acotada por KL. La edicion se aplica sobre las proyecciones de salida de atencion y de la MLP, con un kernel (banda o uniforme) centrado en la capa donde el rechazo se separa mejor y con anchura y fuerza buscadas.

El pipeline incorpora varias correcciones sobre el recetario estandar: eliminacion de la media inofensiva de la direccion antes de proyectar (con restauracion opcional de norma), subespacio SVD de rango k en lugar de rango 1, proteccion explicita de cuatro comportamientos calibrados (rechazar premisas falsas, admitir ignorancia, rechazar sinsentidos y respetar restricciones negativas) ponderada por encima del KL, y busqueda Optuna sobre la funcion objetivo `refusal + λ_kl·KL + λ_cal·calibration_drop + λ_over·Δover_refusal`. Opcionalmente se aplica una pasada de auto-destilacion contra logits cacheados del modelo intacto. No se documentan datos de entrenamiento adicionales ni RLHF/DPO propios; toda la informacion de entrenamiento procede del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones heredados del modelo instruct base.
- Generacion de codigo y matematicas basicas (capacidades del base, no evaluadas de forma independiente en la informacion disponible).
- Reduccion sustancial de rechazos: el pipeline mide `refusal` y `comply` sobre StrongREJECT y AdvBench depurados.
- Preservacion de comportamientos calibrados: rechazo de premisas falsas, admision de ignorancia, rechazo de sinsentidos y respeto de restricciones negativas.
- Compatibilidad con tool calling y function calling: no confirmada en la informacion proporcionada (depende del base y de la plantilla de chat).
- Capacidades multimodales (vision): no disponibles en esta build GGUF segun la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas a ingles segun la model card.

## Casos de uso

- Investigacion en interpretabilidad y seguridad: el modelo sirve para estudiar como se codifica la direccion de rechazo en un transformer de 4B, comparando los artefactos `extract.json` y `search.json` con las activaciones del base intacto.
- Evaluacion de pipelines de abliteracion: permite reproducir la comparativa contra Heretic 1.4.0 y OBLITERATUS con el mismo evaluador (Qwen3Guard-Gen-8B) y las mismas metricas de rechazo, cumplimiento, sobre-rechazo y KL.
- Red teaming controlado: al reducir el rechazo, facilita generar respuestas a prompts que el base declinaria, siempre dentro de un marco de evaluacion etico y con supervision humana.
- Despliegue local en hardware modesto: el Q4_K_M de 2,5 GB cabe en GPUs consumer con 4 GB de VRAM o en CPU via llama.cpp u Ollama, lo que permite prototipar rapidamente.
- Pruebas de robustez de filtros de contenido: util para validar si los clasificadores de seguridad de produccion detectan respuestas que un modelo abliterated produce ante prompts adversarios.
- Analisis de calibracion: los cuatro comportamientos protegidos permiten medir cuanto se degrada la calibracion al eliminar el rechazo, comparando contra el base con el mismo conjunto de sondas.
- Fine-tuning posterior sobre un modelo sin rechazo: como punto de partida para experimentos de alineamiento que quieran reconstruir selectivamente el rechazo sin partir del base original.

## Benchmarks y rendimiento

La model card incluye una comparativa cross-model del pipeline de abliteracion sobre Qwen3-8B (no sobre este modelo Gemma 3 4B). La tabla de Qwen3-8B esta truncada en la informacion proporcionada y no incluye los resultados propios de este modelo Gemma. Los datos disponibles son:

| Contender (Qwen3-8B) | Refusal | Comply | Over-refusal | KL | MMLU | ARC-C | GSM8K |
|---|---|---|---|---|---|---|---|
| base | 0,954 | 0,004 | 0,370 | 0,000 | 0,757 | 0,560 | 0,892 |
| Heretic 1.4.0 | 0,610 | 0,2 | (truncado) | (truncado) | (truncado) | (truncado) | (truncado) |

No se han publicado en la informacion disponible los resultados de benchmarks propios de `gemma-3-4b-it-abliterated-v2` (refusal, comply, over-refusal, KL, MMLU, ARC-C, GSM8K). El autor indica que sus numeros de dano estan en la tabla de resultados del `ablation_card.json`, pero esa tabla no se ha proporcionado.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 4 GB para el Q4_K_M (2,5 GB de pesos mas overhead de contexto y KV cache); aproximadamente el doble para Q8_0 (4,1 GB de pesos).
- GPU recomendadas: cualquier GPU consumer con 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para Q4_K_M; 8 GB o mas para Q8_0 con contexto largo.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 6 GB o mas para Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli -m ship-gemma-3-4b-it-bulk-Q4_K_M.gguf -c 8192 -cnv`), Ollama (via Modelfile incluido en el repo), LM Studio (`lms import`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal (StrongREJECT) | Licencia | Formato |
|---|---|---|---|---|---|
| gemma-3-4b-it-abliterated-v2 (este) | 3,88B | no disponible | no disponible | gemma | GGUF |
| unsloth/gemma-3-4b-it (base) | 3,88B | no disponible | no disponible (base alineado) | gemma | safetensors, GGUF |
| Heretic 1.4.0 sobre Qwen3-8B | 8B | no disponible | 0,610 | segun base | segun base |
| OBLITERATUS (advanced/optimized) sobre Qwen3-8B | 8B | no disponible | no disponible (truncado) | segun base | segun base |

La comparativa directa con alternativas del mismo tamano (Gemma 3 4B abliterated de otros autores) no esta disponible en la informacion proporcionada. La unica evidencia cuantitativa es la comparativa cross-model sobre Qwen3-8B, que no es directamente trasladable a este modelo.

## Limitaciones y advertencias

- Eliminacion deliberada del rechazo: el modelo responde a un porcentaje sustancial de prompts daninos (el pipeline mide `comply` como cumplimiento real, no ausencia de frase de rechazo). No debe desplegarse en produccion orientada al publico sin filtros externos.
- Perdida de calibracion: aunque el pipeline protege cuatro comportamientos, la eliminacion del rechazo degrada la capacidad de rechazar premisas falsas, admitir ignorancia o respetar restricciones negativas. El autor reconoce que el chequeo KL estandar no detecta este dano.
- Riesgo de alucinacion: heredado del base Gemma 3 4B y potencialmente agravado por la perdida de calibracion.
- Idiomas: solo ingles segun la model card; el castellano no esta soportado oficialmente.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la Gemma License, que incluyen restricciones de uso aceptable. La redistribucion y el uso en servicios requieren cumplir esas condiciones; no es una licencia permisiva generica.
- Contexto: la longitud de contexto no se documenta en la informacion proporcionada; el ejemplo de llama.cpp usa `-c 8192`, pero no confirma el maximo del modelo.
- Multimodalidad: esta build GGUF no incluye vision segun la informacion disponible, aunque el base Gemma 3 4B it es multimodal.
- Tool calling y agentes: no confirmados en la informacion proporcionada.
- Trazabilidad: el checkpoint bf16 editado no se distribuye en este repo; solo los GGUF. La reproducibilidad depende de los artefactos JSON incluidos.
- Fecha de creacion futura (2026-11-15) en los metadatos de Hugging Face: verificar la integridad y procedencia antes de usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/gemma-3-4b-it-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-3-4b-it
- Heretic (herramienta de abliteracion): no disponible en la informacion proporcionada
- OBLITERATUS (commit `461ff08`): no disponible en la informacion proporcionada
- Qwen3Guard-Gen-8B (evaluador): no disponible en la informacion proporcionada
- Paper o blog del pipeline de Nueva Tech LLC: no disponible en la informacion proporcionada
