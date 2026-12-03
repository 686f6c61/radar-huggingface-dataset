# x1250x/Qwen3.8-Flash-Strata

## Resumen

Qwen3.8-Flash-Strata es un conjunto de pesos requantizados y empaquetados para el motor de inferencia Strata, derivado del modelo base Qwen3.8-Flash-Next (publicado por unsloth en formato GGUF). No se trata de un GGUF convencional de llama.cpp: es un par de artefactos (`--native` + `--pack`) que solo carga el motor Strata, por lo que herramientas como llama-server, LM Studio o ComfyUI no pueden abrirlo. El autor, x1250x, lo publica como respaldo reproducible de la configuración con la que ejecuta el modelo en un equipo Strix Halo (Ryzen AI Max+ 395, gfx1151, 128 GB de memoria unificada).

El modelo subyacente es un transformer con mezcla de expertos (MoE) de 512 expertos con enrutamiento top-10 más un experto compartido, e incorpora gated delta net, atención dispersa QSA y PLE, además de capacidades multimodales de visión, modo de razonamiento híbrido y un contexto nativo de 262.144 tokens. Con 176.943.899.520 parámetros totales y un repositorio de 99,8 GB, está pensado para despliegues en hardware con memoria unificada grande más que para GPU de consumo convencionales.

La relevancia de esta ficha es doble: por un lado documenta una cadena de requantización medida paso a paso (con perplejidad y ganancias de prefill/decode cuantificadas); por otro, advierte de que el formato es propietario del motor Strata y no es portable a otros runners. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con gated delta net, QSA sparse attention y PLE; multimodal (vision) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible (MoE de 512 expertos, top-10 + shared; numero exacto de parametros activos no publicado) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | Requantizacion propia en cadena: o_proj en IQ4_NL + imatrix, expertos gate/up en IQ3_S, routers ffn_gate_inp en Q8_0; draft MTP en Q2_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF no estandar para el motor Strata (`--native` + `--pack`); no compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 512 expertos y enrutamiento top-10 más un experto compartido. Incorpora tres innovaciones arquitectónicas citadas en la model card: gated delta net (capa de estado recurrente con compuerta), QSA sparse attention (atención dispersa con formato de selección `f16x2`) y PLE. Es multimodal con soporte de visión y dispone de modo de razonamiento híbrido. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

El trabajo de este repositorio no es de entrenamiento sino de requantización medida. Partiendo del `UD-IQ4_XS` de unsloth, el autor aplica cinco pasos midiendo perplejidad en cada uno: `o_proj` en IQ4_NL + imatrix (PPL 1,5912 frente a 1,5928); expertos gate/up copiados en IQ3_S en lugar de inflados a IQ4_NL (10 GiB menos residentes con PPL idéntica de 1,5941 y prefill −4,9 %); fusión de `hc_*_inject` en `hc_*_down` (prefill −5,2 %, decode +15 % a 40k); gate y up de expertos en un único tensor `ffn_gate_up_exps` (re-prefill −2,8 %, PPL idéntica); y routers `ffn_gate_inp` de F32 a Q8_0 (verificación de decode −2,3 % a 40k, PPL 1,5919). Además se incluye un draft MTP para decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno con contexto nativo de 262.144 tokens.
- Razonamiento híbrido (hybrid thinking, con etiquetas think) para tareas que requieren cadena de pensamiento.
- Procesamiento de visión (multimodal) mediante el flag `--vision` del motor Strata.
- Mezcla de expertos con 512 expertos y enrutamiento top-10, orientada a eficiencia computacional en inferencia.
- Decodificación especulativa mediante draft MTP (`--spec`/`--mtp`), con ventana configurable.
- Soporte de caché de conversaciones en slots (4 slots, 8 GiB) para atender sesiones concurrentes.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en hardware de memoria unificada grande: el set está calibrado para un Strix Halo con 128 GB unificados, con 77,9 GiB al cargar y 87,2 GiB con la caché llena, lo que permite ejecutar un MoE de 177B parámetros en un equipo de escritorio sin GPU dedicada de gran VRAM.
- Asistente conversacional de contexto largo: con 262.144 tokens nativos y 2 slots de KV int8, adecuado para sesiones que acumulan documentación extensa o historiales de conversación muy largos.
- Análisis de documentos con visión: el flag `--vision` habilita el procesamiento de imágenes junto con texto, útil para extracción de información de capturas, diagramas o documentos escaneados.
- Razonamiento con thinking mode: tareas que se benefician de cadenas de razonamiento explícitas, como análisis técnico o resolución de problemas estructurados, activando el modo híbrido del modelo base.
- Servicio de inferencia con concurrencia moderada: la configuración de producción documentada (4 slots de caché de conversaciones, `STRATA_BATCH_DECODE_SHARE 0.67`, batch MTP) está pensada para atender varias sesiones simultáneas con throughput estable.
- Reproducción de benchmarks de cuantización: el repositorio sirve como referencia para quien quiera replicar la cadena de requantización y las mediciones de perplejidad y velocidad documentadas.
- Investigación en decodificación especulativa: el draft MTP incluido permite experimentar con `--mtp-window` y medir el impacto en decode a distintas profundidades de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye mediciones de producción del autor en su hardware:

| Metrica | Valor |
|---|---|
| Memoria al cargar | 77,9 GiB |
| Memoria con cache de conversaciones llena | 87,2 GiB |
| Prefill (39,5k tokens) | 561 t/s |
| Decode a 40k de profundidad | 35-41 t/s |
| MemAvailable a 262.144 tokens de contexto | ~24 GiB |
| Perplejidad tras requantizacion | 1,5912-1,5941 (segun paso) |
| Mejora de prefill (fusion hc_*) | −5,2 % |
| Mejora de decode a 40k (fusion hc_*) | +15 % |

## Requisitos de hardware

- VRAM/memoria estimada: 77,9 GiB al cargar y 87,2 GiB con caché de conversaciones llena, según las mediciones del autor con KV int8 y 2 slots a 262.144 tokens.
- Hardware de referencia: Strix Halo (Ryzen AI Max+ 395, gfx1151, 128 GB de memoria unificada). El autor deja ~24 GiB de `MemAvailable` sobre el escritorio sin cargas a contexto máximo.
- GPU dedicadas: no disponible. No se documentan pruebas en A100, H100 ni RTX 4090; el tamaño del set (99,8 GB de repo, 90,5 GB el archivo nativo) hace inviable su carga en GPU de consumo de 24 GB.
- Cabe en GPU de consumo: no, según los datos disponibles; requiere memoria unificada de gran capacidad o múltiples GPU con suficiente VRAM agregada.
- Opciones de despliegue: exclusivamente el motor Strata, con la invocación documentada (`strata --pack ... --native ... --mmap-experts --expert-cache 24576 --mtp ... --kv int8 --vision --batch-mtp`). No es compatible con vLLM, llama.cpp, Ollama, TGI, LM Studio ni ComfyUI.
- Latencia y throughput: prefill de 561 t/s a 39,5k tokens y decode de 35-41 t/s a 40k de profundidad, medidos en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Strata | 176,9B | 262.144 | Strata (`--native` + `--pack`) | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.8-Flash-Next-GGUF (base) | no disponible | no disponible | GGUF estandar | no disponible | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con el modelo base del que deriva. No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoría para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Formato no portable: no es un GGUF de llama.cpp; llama-server, LM Studio y ComfyUI no pueden abrirlo y lo interpretarán como corrupto. Solo funciona con el motor Strata.
- Dependencia de un motor específico: la carga requiere la invocación exacta documentada en `qwen38flash.json`, con rutas y flags concretos (`--mmap-experts`, `--expert-cache`, `--mtp-window`, `--kv int8`, `--vision`, `--batch-mtp`).
- Requisitos de memoria elevados: 77,9-87,2 GiB en uso, lo que limita el despliegue a equipos con memoria unificada grande o configuraciones multi-GPU.
- Requantización agresiva: los expertos gate/up están en IQ3_S y los routers en Q8_0; aunque el autor reporta perplejidad estable, puede haber degradación en tareas sensibles a la precisión de pesos.
- Idiomas soportados no documentados: no se especifica qué lenguas cubre el modelo ni su calidad relativa.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales de los modelos generativos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base de unsloth y de Qwen3.8-Flash-Next, ya que el repo solo declara la suya propia.
- Ausencia de benchmarks estándar: las únicas métricas son las de producción del autor en su hardware, no comparables directamente con otras implementaciones.
- Repositorio con 0 likes y 647 descargas: ecosistema pequeño, lo que reduce la validación comunitaria y el soporte ante problemas.

## Enlaces

- Hugging Face: https://huggingface.co/x1250x/Qwen3.8-Flash-Strata
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Papers, blogs, repos y demos adicionales: no disponible en la información proporcionada.
