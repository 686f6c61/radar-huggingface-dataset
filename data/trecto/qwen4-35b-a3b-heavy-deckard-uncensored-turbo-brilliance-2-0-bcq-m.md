# Trecto/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M

## Resumen

Trecto/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M es una cuantizacion en formato BCQ-M (nivel medio) del fine-tune uncensored/abliterated de DavidAU sobre la arquitectura Qwen4-35B-A3B. El modelo original es un MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, y este repositorio solo cambia el formato de pesos: no reentrena ni modifica los pesos en logica de modelo, sino que aplica la receta `--preset bcq-m` propietaria de Trecto.

Su relevancia reside en que BCQ es un formato nativo para la placa AMD BC-250 (con tarjeta grafica integrada basada en RDNA y memoria unificada), gestionado mediante el runtime PreonStar (`p36`) con backend Vulkan. No es un GGUF: no funciona en llama.cpp ni en Ollama, y requiere una version concreta de PreonStar. Incluye soporte multimodal via modulo de vision y una cabeza MTP (multi-token prediction) para decodificacion especulativa.

El modelo base (Deckard 2.0) elimina las capas de rechazo del Qwen4 original y anade la plantilla de chat Turbo-Brilliance 2.0 con modos de razonamiento configurables. Con 223 descargas y 0 likes en el momento de redactar esta ficha, es un artefacto muy niche.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion indexada hibrida (linear_attn + self_attn) segun metadatos `indexed_attention` de Qwen4 |
| Parametros totales | 20.480.458.752 (metadatos Hub de pesos completos); el nombre indica 35B-A3B, discrepancia no resuelta |
| Parametros activos | ~3.000 millones (segun nombre A3B, no confirmado en model card) |
| Longitud de contexto | 65.536 tokens en el ejemplo de arranque (`-c 65536`), no confirmado como maximo oficial |
| Tipos de cuantizacion | BCQ-M (nivel medio, receta `--preset bcq-m`); variante opcional Q8_0 para PLE (tabla n-gram, 20,27 GiB en mmap de host) y vision en q6r (338 MiB) o q8r (444 MiB) |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | BCQ v3 (propietario de Trecto, no GGUF); vision en safetensors; PLE en GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-35B-A3B: un transformer MoE con atencion hibrida compuesta por capas `linear_attn` (atencion lineal) y `self_attn` (atencion estandar), ademas de expertos compartidos, hyper-connections y una cabeza MTP (multi-token prediction) para decodificacion especulativa. El `config.json` usa `"indexed_attention"` (nombre canonico en transformers 5.26+).

Auditoria tensor a tensor del repositorio frente al Qwen4 stock (1.466 tensores, weight_map identica): shards 1-10 (tabla PLE de n-gramas) son identicos bit a bit al stock; shards 11-33 tienen 675 tensores modificados y 671 sin cambios. Cambian los 80/80 expertos, 150/270 de `linear_attn`, 40/90 de `self_attn`, 402 tensores de shared experts y hyper-connections, `embed_tokens` y 2 de 17 proyecciones `ple`. Permanece identico bit a bit `lm_head`, `mtp` (31/31, version previa al 2026-12-07), los 333 tensores de vision, los 40 del router y los 81 de `norm_hc`. El fine-tune de DavidAU aplica abliteration y un ajuste especifico para seguir instrucciones que el Qwen4 stock rechaza; la model card indica que DavidAU incluye una cabeza MTP actualizada de 2026-12-07, pero el checkpoint de este repo en realidad arrastra la version previa.

La cuantizacion BCQ-M aplica la receta `--preset bcq-m`, compartida con otros repos como Qwen4-35B-A3B-BCQ-M y Qwen4-35B-A3B-Unbound-2.0-BCQ-M. El autor no detalla el algoritmo interno de BCQ, aunque los tags (`xcoal`, `bcq`) y el repo `bcq-quant` apuntan a un esquema de compresion propio del proyecto PreonStar. No hay informacion disponible sobre datos de entrenamiento del modelo base ni sobre el token count empleado por DavidAU.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto declarado de hasta 65.536 tokens.
- Razonamiento con modos configurables via la plantilla Turbo-Brilliance 2.0: etiquetas `{REASON:...}` incluyendo `{REASON:007}`, `{REASON:x007}` y `{REASON:xhigh}`.
- Multimodalidad (image-text-to-text) mediante modulo de vision BCQ-nativo (`q6r` o `q8r`, compatibles tambien con mmproj GGUF).
- Decodificacion especulativa via la cabeza MTP (`--mtp-draft 5 --mtp-margin 1.0` en el ejemplo de arranque).
- Multilingue amplio: 16 idiomas declarados (ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi).
- Sin capas de seguridad activas: el modelo acepta instrucciones que el Qwen4 stock declina (uncensored/abliterated).
- No se documentan en la model card capacidades de tool calling, function calling, agentes ni audio.

## Casos de uso

- Inferencia local en hardware AMD BC-250: es el caso de uso disenado, con backend Vulkan en PreonStar y cuantizacion BCQ-M especifica para esa placa, que no puede ejecutar GGUF de este tamano sin swap.
- Investigacion sobre modelos abliterated: permite estudiar la transferibilidad del procedimiento de abliteration comparando el repo contra el Qwen4 stock con la misma auditoria tensor a tensor que publica el autor.
- Analisis de imagenes en entornos con presupuesto de VRAM bajo: el modulo de vision q6r ocupa 338 MiB y reduce el coste de encoder de imagen ~2x respecto al mmproj GGUF de 586 MiB.
- Generacion de codigo y texto sin filtros de contenido para pipelines internos que ya disponen de su propia capa de moderacion (el autor advierte que no debe exponerse a usuarios finales sin moderacion).
- Experimentos de decodificacion especulativa con MTP: el ejemplo de arranque (`--mtp-draft 5 --mtp-margin 1.0`) permite medir throughput con y sin cabeza de draft en Qwen4.
- Chat multilingue europeo: los idiomas es, fr, de, it, pt y pl estan cubiertos, lo que sirve para pruebas de calidad multilingue en idiomas europeos.
- Entornos de investigacion que necesitan ejecutar un MoE de ~20-35B sin GPUs NVIDIA: el stack PreonStar + BCQ es una alternativa auditable frente a GGUF+llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye datos de MMLU, HumanEval, GSM8K ni comparativas numericas. Solo se documentan el ejemplo de arranque con contexto de 65.536 tokens, `--mtp-draft 5` y el ratio del encoder de imagen (~2x mas rapido que el mmproj GGUF), sin valores absolutos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en cifras exactas. El repo pesa 48,1 GB; el modelo apunta a placas con memoria unificada (BC-250) donde el sistema y el modelo comparten RAM. El PLE opcional Q8_0 anade 20,27 GiB en mmap de host.
- GPU recomendadas: la placa objetivo declarada es AMD BC-250 con backend Vulkan (runtime PreonStar). No se documentan resultados con GPU NVIDIA ni con otras AMD.
- Cabe en GPU consumer: no hay informacion sobre ejecucion en RTX 4090, 3090 u otras consumer. El formato BCQ no esta soportado por llama.cpp, vLLM ni Ollama, asi que el abanico es PreonStar y solo PreonStar.
- Opciones de despliegue: PreonStar `p36`, commit `4882b3d` o posterior (bucketed head), `9c7d94e` o posterior (Q8_0 PLE) y `v2026.12.24` o posterior para autodeteccion de la plantilla jinja. Arranque tipico: `./p36-server --vulkan -m <dir> -c 65536 --mtp-draft 5 --mtp-margin 1.0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M | 20,48B en metadata Hub (nombre 35B-A3B) | 65.536 (arranque) | BCQ-M | Apache-2.0 | Solo PreonStar V1.0, abliterated |
| DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x | 35B-A3B (nombre) | No disponible | Safetensors (modelo base) | No disponible en la ficha | Fine-tune uncensored original; fuente del audited checkpoint |
| Trecto/Qwen4-35B-A3B-BCQ-M | No disponible | No disponible | BCQ-M | Apache-2.0 | Sin abliteration; misma receta `bcq-m` |
| Trecto/Qwen4-35B-A3B-Unbound-2.0-BCQ-M | No disponible | No disponible | BCQ-M | Apache-2.0 | Otro fine-tune abliterated; comparte `ple/`, `mtp` y `vision` bit a bit |

## Limitaciones y advertencias

- Modelo uncensored/abliterated: no aplica filtros de rechazo de Qwen stock. La model card advierte explicitamente que no debe exponerse a usuarios finales sin una capa de moderacion propia. Riesgo significativo de contenido inapropiado o peligroso en produccion.
- Riesgo de alucinacion: no se documentan evaluaciones de fiabilidad o factualidad; al ser un fine-tune que altera pesos de atencion y expertos, la degradacion respecto al Qwen4 stock es plausible aunque no cuantificada.
- Requisito de runtime rigido: no es GGUF. Solo funciona en PreonStar con versiones minimas de commit concretas. La autodeteccion de la plantilla jinja requiere `v2026.12.24` o superior. Esto invalida vLLM, TGI, llama.cpp, Ollama y la mayoria de stacks estandar.
- Discrepancia de parametros: los metadatos del Hub reportan 20.480.458.752 pesos, mientras que el nombre comercial indica 35B-A3B. No hay explicacion del autor.
- MTP desactualizado: la model card reconoce que la cabeza MTP del checkpoint corresponde al Qwen4 stock previo al 2026-12-07, mientras que DavidAU anuncia una MTP actualizada en esa fecha. La decodificacion especulativa puede rendir peor de lo anunciado.
- Discrepancia en la auditoria: la card dice que los 31 tensores `mtp` son identicos al stock y a la vez dice que DavidAU trae la actualizacion del 2026-12-07; ambas afirmaciones no son reconciliables sin mas datos.
- Vision opcional: por defecto el script de descarga recomendado excluye `ple/ple_ngram_q8_0.gguf` y `vision/*`, por lo que el modelo arranca sin multimodalidad ni PLE Q8_0 salvo descarga explicita.
- Comunidad muy pequena: 223 descargas y 0 likes en el momento de redactar, sin discusiones tecnicas salvo un PR upstream citado. No hay validacion independiente de calidad o estabilidad.
- Licencia Apache-2.0 heredada del Qwen4 base, pero el autor de la cuantizacion no anade terminos adicionales documentados; el uso comercial queda sujeto solo a lo que permite Apache-2.0.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Repositorio del runtime PreonStar: https://github.com/Trecto34/PreonStar
- Repositorio de la cuantizacion BCQ: https://github.com/Trecto34/bcq-quant
- Documentacion de la placa AMD BC-250 en PreonStar: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
- PR upstream sobre la plantilla Turbo-Brilliance: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x/discussions/6
- Cuantizacion hermana sin abliteration: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Cuantizacion hermana Unbound 2.0: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-2.0-BCQ-M
