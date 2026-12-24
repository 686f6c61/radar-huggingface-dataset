# tuhoiisa/Qwen4-35B-A3B-Genesis-UD-GGUF

## Resumen

Qwen4-35B-A3B-Genesis-UD-GGUF es una cuantización GGUF de precisión mixta dinámica del modelo Qwen4-35B-A3B-Genesis, un fine-tune/merge del MoE Qwen4-35B-A3B de Qwen. La publica el usuario tuhoiisa (LuffyTheFox como autor de los pesos BF16 de partida) usando el perfil de tipos tensoriales Unsloth Dynamic v3.1 en la variante UD-IQ4_NL, pensada para inferencia local en llama.cpp con el mínimo deterioro de calidad.

El modelo base es un Mixture-of-Experts de 56.376.690.560 parámetros totales con aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B), orientado a tareas agénticas, generación de código y razonamiento. La cuantización ocupa 30,83 GiB (33,1 GB) en un único fichero GGUF, lo que la hace candidata a ejecutarse en GPU de consumo con 16 GB de VRAM más offload de expertos a RAM y SSD NVMe.

El interés actual de esta conversión es doble: por un lado, ofrece los pesos Genesis de LuffyTheFox —un ajuste separado del Qwen4 oficial— en un formato que corre en llama-server con decodificación especulativa MTP y prefijos de contexto de hasta 131072 tokens (según el ejemplo de uso de la model card); por otro, el autor publica métricas comparativas frente a la cuantización oficial UD-IQ4_NL de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Qwen4, inferida como Transformer con decodificación especulativa MTP |
| Parametros totales | 56.376.690.560 |
| Parametros activos | No indicado en la tarjeta (el sufijo A3B del nombre sugiere ~3B) |
| Longitud de contexto | Hasta 131072 tokens segun el ejemplo de llama-server de la model card |
| Tipos de cuantizacion | GGUF de precision mixta: `q6_k` (salida), `q8_0` (densos/shared/hyper-connections), `q5_k`/`q4_k`/`iq4_xs` (expertos enrutados MoE), `iq4_nl` (embeddings), `f32` (norms y routers). Perfil Unsloth Dynamic v3.1 `UD-IQ4_NL` |
| Idiomas soportados | Ingles y multilingue (etiquetas `en`, `multilingual`; la model card reporta evaluacion en aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero de 30,83 GiB / 33,1 GB); pesos base BF16 publicados aparte por LuffyTheFox |

## Arquitectura y entrenamiento

El modelo emplea arquitectura de mezcla de expertos: los expertos enrutados se cuantizan con tipos de menor cardinalidad (`iq4_xs`, `q4_k`, `q5_k`), mientras que los tensores densos, compartidos y de hyper-connections mantienen `q8_0`, los routers y normas se dejan en `f32` y los embeddings en `iq4_nl`. La salida se cuantiza en `q6_k`. No se detallan en la información disponible el número de expertos, el top-k de enrutamiento ni el tamaño exacto del entrenamiento del modelo Qwen4-35B-A3B original.

El proceso de generación de esta ficha es únicamente de cuantización: los pesos provienen del fichero BF16 de LuffyTheFox (Qwen4-35B-A3B-Genesis), una rama distinta del Qwen/Qwen4-35B-A3B oficial. La model card no describe datos de entrenamiento, RLHF/DPO ni tokens procesados, y solo indica que Genesis es un «fine-tune/merge separado del Qwen4 stock». Como innovación técnica destacable, la model card recomienda decodificación especulativa con borradores MTP (`--spec-type draft-mtp --spec-draft-n-max 2`) junto con KV cache cuantizada (`-ctk q8_0 -ctv q8_0`), offload de expertos (`-ncmoe`) y `--lazy-mode auto`.

## Capacidades

- Generación de texto conversacional y multi-turno (etiqueta `conversational`).
- Razonamiento y cadenas de razonamiento, orientado a tareas de tipo agente y `reasoning`.
- Generación y razonamiento sobre código (etiqueta `coding` y evaluación `code_cpp_py`).
- Uso en modo agente: la tarjeta destaca etiqueta `agentic` y la evaluación ab_eval incluye ítems de instruction following.
- Capacidades multilingües declaradas (`multilingual`), con evaluación adicional en alemán.
- Decodificación especulativa MTP disponible en llama.cpp para acelerar generación.
- Compatibilidad con endpoints estándar de Hugging Face (`endpoints_compatible`) y pipeline `text-generation`.
- No se especifican en la información disponible capacidades de visión, audio, tool calling explícito ni modo de pensamiento dedicado.

## Casos de uso

- Asistente de código integrado en el IDE: con 30,83 GiB de pesos en GGUF y un perfil orientado a `coding`, puede cargarse localmente en una GPU de 16 GB con offload de expertos a RAM/SSD y usarse para autocompletado y generación de funciones C++/Python; la model card evalúa específicamente `code_cpp_py`.
- Agente local en estación de trabajo: las etiquetas `agentic` y `reasoning` y la evaluación de instruction following (16/18) lo sitúan para ciclos cortos de ejecución de comandos y edición de ficheros en local, sin depender de API externa.
- Servicio de inferencia con llama-server: el ejemplo de la tarjeta arranca `llama-server` con `-ngl 99 -ncmoe 34 -c 131072`, lo que permite exponer un endpoint HTTP compatible con clientes OpenAI locais y atender conversaciones multi-turno de contexto largo.
- Evaluación y comparación experimental de cuantizaciones: el autor publica tablas de perplejidad en dominios `wikitext2_en`, `english_science_tech`, `german_wiki` y `code_cpp_py`, útiles para decidir entre perfil Genesis UD-IQ4_NL y Unsloth UD-IQ4_NL.
- Despliegue desatendido en máquinas con 16 GB de VRAM: `-ncmoe 34` y `--lazy-mode auto` con SSD NVMe permiten ejecutar un MoE de 56B totales en hardware de consumo, útil como copiloto local de bajo coste.
- Experimentación con decodificación especulativa: los ficheros incluyen soporte MTP y el autor reporta 69,7 % de aceptación de borradores y 88,0 tok/s medianos, por lo que sirve como banco de pruebas para ajustar `--spec-draft-n-max`.
- Benchmarking propio de instruction following y razonamiento: la tarjeta incluye 30 ejecuciones con semillas 42, 1337 y 2026, reproducible como referencia interna antes de adoptar el modelo.

## Benchmarks y rendimiento

Perplejidad multidominio (menor es mejor), comparando Genesis UD-IQ4_NL con Unsloth UD-IQ4_NL:

| Dominio | Genesis UD-IQ4_NL | Unsloth UD-IQ4_NL | Diferencia |
|---|---:|---:|---:|
| `wikitext2_en` | 6,7031 | 6,6456 | +0,87 % |
| `english_science_tech` | 12,8896 | 12,8030 | +0,68 % |
| `german_wiki` | 7,5795 | 7,5449 | +0,46 % |
| `code_cpp_py` | 2,7634 | 2,7262 | +1,36 % |
| `wikitext2_en_4k` | 6,4195 | 6,3760 | +0,68 % |
| `german_wiki_4k` | 6,5547 | 6,4815 | +1,13 % |

La tarjeta aclara que estas diferencias (+0,46 % a +1,36 %) reflejan el ajuste/merge Genesis frente al Qwen4 de origen, no pérdida de cuantización; ambos empatan en 26/30 en ab_eval con 3 semillas.

Evaluación `ab_eval` con 3 semillas (30 ejecuciones, parámetros de muestreo recomendados):

| Metric | Valor |
|---|---|
| Total | 26/30 (86,7 %) |
| Instruction Following | 16/18 |
| Reasoning & Coding | 10/12 |
| Mediante semilla 42 | 9/10 |
| Semilla 1337 | 8/10 |
| Semilla 2026 | 9/10 |

Rendimiento de decodificación: mediana de 88,0 tok/s en RX 9060 XT 16 GB con `rdna-boosts` r531 y 69,7 % de aceptación de borradores MTP.

No se han publicado resultados del modelo en MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM recomendada por el autor: 16 GB o más de VRAM, más 32 GB o más de RAM de sistema, con `-ncmoe` y `--lazy-mode auto` para offload de expertos sobre SSD NVMe.
- Tamaño del fichero: 30,83 GiB (33,1 GB), por lo que no entra completo en GPUs de consumo; la carga completa en GPU exige 40–48 GB (A6000, L40S, A100 40 GB) o repartir expertos.
- GPUs de consumo: funciona en RX 9060 XT 16 GB (donde se midió 88,0 tok/s medianos), RTX 4080/4090 16–24 GB y tarjetas equivalentes con 16 GB o más de VRAM y suficiente RAM y SSD para el offload.
- GPUs de datacenter: A100 40/80 GB, H100 y H200 permiten mantener más capas de expertos en VRAM y aprovechar `-ngl 99`.
- Opciones de despliegue: `llama.cpp` y `llama-server`, cualquier frontend que consuma GGUF y, por etiqueta `endpoints_compatible`, endpoints alojados de Hugging Face; la tarjeta no menciona vLLM, TGI ni Ollama.
- Latencia y throughput: 88,0 tok/s medianos de decodificación con MTP en RX 9060 XT 16 GB (rdna-boosts r531), 69,7 % de aceptación de borradores; no se da la latencia de primera token.
- Parámetros de muestreo recomendados: `temperature` 1,0, `top_p` 0,95, `top_k` 20, `min_p` 0,0, `presence_penalty` 0,0, `repeat_penalty` 1,0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Publicacion | Comentario |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Genesis-UD-GGUF (esta ficha) | 56.376.690.560 totales (MoE) | 131.072 segun ejemplo | Apache 2.0 | 2026-12-23 | 30,83 GiB, perfil Unsloth UD-IQ4_NL, 88,0 tok/s medianos en RX 9060 XT 16 GB, ab_eval 26/30 |
| LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF | Los mismos pesos de base | No indicado | Apache 2.0 (del modelo base) | No disponible | Pesos BF16 de partida; requiere mucha más memoria que la version cuantizada |
| Unsloth Qwen4 UD-IQ4_NL | Los mismos parámetros del Qwen4 stock | No indicado | Apache 2.0 | No disponible | Perplejidad ligeramente mejor en los dominios evaluados (hasta −1,36 %), pero sin el ajuste Genesis; ab_eval empatado 26/30 |
| Qwen/Qwen4-35B-A3B | Los mismos parámetros del modelo oficial | No indicado | Apache 2.0 | No disponible | Modelo oficial de referencia; sin métricas detalladas en la información disponible |

No se han aportado en la información disponible comparaciones con otros modelos de tamaño o tarea equivalentes distintos de la familia Qwen4-Genesis.

## Limitaciones y advertencias

- El autor advierte que la comparativa de perplejidad no aísla la pérdida de cuantización: Genesis procede de un fine-tune/merge separado, así que las diferencias miden calidades de base distintas, no cuantización pura.
- No hay datos del número exacto de parámetros activos ni de la arquitectura interna (expertos, top-k) en la información disponible; conviene consultar la tarjeta del modelo base Qwen/Qwen4-35B-A3B.
- Riesgo de alucinación no cuantificado: no se publican resultados en MMLU, HumanEval, GSM8K ni evaluaciones de seguridad o sesgos.
- La evaluación ab_eval es limitada (30 ejecuciones) y de autoría del cuantizador; debe tratarse como indicio y no como evaluación independiente.
- Idioma: las etiquetas oficiales son `en` y `multilingual`, con pruebas en alemán; no hay evaluación de calidad en castellano.
- Licencia Apache 2.0 heredada del modelo base, permisiva para uso comercial; la tarjeta no añade restricciones adicionales, pero el usuario debe verificar las condiciones de la tarjeta del modelo base y del reparto BF16 de LuffyTheFox.
- Rendimiento dependiente del offload: las cifras de 88,0 tok/s y 69,7 % de aceptación de borradores se obtuvieron con `rdna-boosts` r531 en una AMD RX 9060 XT 16 GB; no son extrapolables a GPU NVIDIA ni a otros builds de llama.cpp.
- Uso de decodificación especulativa MTP y `--lazy-mode auto`: requiere una versión de llama.cpp que soporte estas banderas, distinta de la estándar.
- Tamaño del fichero (30,83 GiB) impide la carga total en VRAM en GPU de consumo; el rendimiento dependerá de la velocidad del SSD NVMe y de la cantidad de RAM del sistema.

## Enlaces

- Ficha de la cuantización en Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Genesis-UD-GGUF
- Pesos BF16 de partida: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- Modelo oficial de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramientas Unsloth Dynamic v3.1: https://github.com/unslothai/unsloth
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
