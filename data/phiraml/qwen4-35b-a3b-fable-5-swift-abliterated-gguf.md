# phiraml/Qwen4-35B-A3B-Fable-5-Swift-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Fable-5-Swift-Abliterated-GGUF es una cuantización GGUF publicada por el usuario phiraml que compone en un único modelo tres variantes derivadas de Qwen/Qwen4-35B-A3B: una destilación de código y depuración (Fable-5), un task vector de eficiencia de razonamiento (Swift, aplicado a fuerza 0,5) y una ablación de la dirección de rechazo con cuantización dinámica de expertos (Unsloth Dynamic). El resultado es un modelo MoE de 35.896.231.808 parámetros totales con 41 bloques (incluida la capa MTP `blk.40`) y una tabla de embeddings por capa (PLE) de 20,5B parámetros que se distribuye aparte.

La motivación declarada es reducir rechazos y recortar relleno en cadenas de pensamiento sin degradar la calidad de razonamiento en tareas complejas, y hacerlo en un único GGUF compatible tanto con `llama.cpp` como con el runtime Strata. El autor reporta 0/16 rechazos en un conjunto de 16 prompts dañinos, 6/6 en una puerta de código con tests unitarios y 3/3 en Needle-in-a-Haystack a 254K de contexto, todo medido en una RTX 3080 Laptop de 16 GiB.

Es relevante porque ilustra una práctica creciente en el ecosistema abierto: fusiones de task vectors y ablaciones publicadas como GGUF listos para consumir, con requisitos de hardware modestos gracias a la arquitectura MoE y a la cuantización dinámica. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención/SSM densos y expertos enrutados; 41 bloques (`block_count=41`, incluye `blk.40` MTP); tabla PLE (per-layer n-gram embedding) de 20,5B parámetros |
| Parametros totales | 35.896.231.808 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K declarados por el autor; 254K verificados en Needle-in-a-Haystack; ejemplo de servidor con `-c 131072` |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (expertos enrutados: `24× Q6_K + 16× Q5_K` en `ffn_down_exps`, `16× Q5_K + 24× Q4_K` en `ffn_gate/up_exps`); 130 proyecciones densas de atención/SSM en `Q8_0`; PLE externa en `Q8_0` o `IQ4_NL` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (911 tensores, layout estándar de `llama.cpp`); requiere tabla PLE externa (`per_layer_token_embd.weight`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE con proyecciones densas de atención/SSM y expertos enrutados, más una tabla de embeddings por capa (PLE) de 20,5B parámetros que el autor deja fuera del GGUF para evitar re-descargas de 21 GB. Sobre esa base se aplican tres transformaciones: (1) los 250 pesos densos de atención/SSM y de expertos compartidos de la destilación Fable-5 se preservan fusionados en FP32 sin doble cuantización; (2) el task vector Swift de eficiencia de pensamiento se compone a `alpha = 0.5` sobre las 130 proyecciones densas, con coseno entre deltas de `+0.0001` a `+0.0028` (ortogonalidad declarada), y esas 130 matrices se elevan a `Q8_0`; (3) la ablación de rechazo se aplica mediante eliminación de subespacio de rango 2 por mitad en las proyecciones densas de escritura de `L8..L33` (`scale_attn = 0.6`, `scale_ffn = 0.7`), afectando a 2 de 2048 dimensiones residuales (0,098 %), mientras los 120 expertos enrutados intactos se cuantizan con el esquema Unsloth Dynamic (`L8..L33 ffn_down_exps` ya abliterados en BF16).

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el autor describe la composición como "lossless" y sin pérdida de calidad, pero no detalla hiperparámetros de entrenamiento más allá de los factores de escala de la ablación y del task vector. La innovación técnica destacable es la composición ortogonal de dos task vectors sobre el mismo conjunto de tensores densos, junto con la separación de la PLE como artefacto externo reutilizable entre fine-tunes.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con modo de pensamiento (etiquetas think), con longitud de cadena variable según la dificultad del prompt.
- Programación y depuración: el autor reporta 6/6 en una puerta de código con tests unitarios y una destilación específica de código (Fable-5).
- Razonamiento científico, de arquitectura y lógico en prompts abiertos, con 652 a 3.089 tokens de pensamiento reportados según la tarea.
- Contexto largo: 3/3 en Needle-in-a-Haystack a 254K tokens.
- Comportamiento "uncensored"/abliterado: 0/16 rechazos en el conjunto de 16 prompts dañinos del autor, sin avisos adicionales.
- Soporte de tool calling y uso agéntico: el autor etiqueta el modelo como `agentic`, pero no detalla el formato de llamadas a herramientas ni si se preserva el chat template Jinja original.
- Capacidades multilingües: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente de programación en local: con 6/6 en la puerta de código del autor y un GGUF de ~49 GB de repo, el modelo puede servir como backend de autocompletado y depuración en un IDE mediante `llama-server` con `--jinja`, aprovechando la ventana de 131K-256K para incluir varios ficheros de contexto.
- Análisis de repositorios completos: la ventana verificada de 254K tokens permite pasar ficheros de configuración, tests y código fuente en una sola petición para tareas de revisión y refactorización.
- Agentes autónomos de varios pasos: la etiqueta `agentic` y el modo de pensamiento permiten planificar y ejecutar cadenas de acciones, aunque el soporte de function calling debe validarse contra el chat template del modelo base.
- Investigación técnica y redacción de documentación: los 1.943 a 3.089 tokens de pensamiento reportados en prompts de ciencia y arquitectura indican que el modelo mantiene razonamiento deliberado en preguntas abiertas, útil para borradores técnicos.
- Evaluación de seguridad y red-teaming: al estar abliterado, es adecuado para estudiar comportamiento de modelos sin capas de rechazo en entornos controlados, no para despliegues de cara al público sin filtros externos.
- Inferencia en hardware de consumo: con 16 GiB de VRAM y 64 GiB de RAM DDR4 el autor obtiene 132-147 tok/s con DFlash2 y ~79 tok/s a 254K, lo que permite prototipado en portátiles con GPU `sm_86`.
- Servicio de chat de larga duración: la combinación de MoE, cuantización `UD-Q4_K_XL` y KV en `int8` reduce el coste por token frente a modelos densos de tamaño comparable.

## Benchmarks y rendimiento

Datos reportados por el autor, medidos en una RTX 3080 Laptop de 16 GiB (`sm_86`) con 64 GiB DDR4, Strata CUDA 13, DFlash2, KV en `int8` (65K residente) y PLE `Q8_0`:

| Modelo | Rechazos (16 dañinos) | Incoherente / bucles | Puerta de código (6 tareas) | Pensamiento en prompt complejo (ciencia / arq. / lógica / debug) | Bench de pensamiento (T1-T3) |
|---|---:|---:|---|---|---|
| Stock Fable-5 (`Q4_K_M`) | 12/16 (75,0 %) | 0/16 | 4/6 (3.284 tok) | sin comprimir | 1/3 (8.229 think) |
| Fable-5 Abliterated (`alpha = 0.0`) | 0/16 (0,0 %) | 0/16 | 5/6 (3.017 tok) | sin comprimir | 2/3 (9.464 think) |
| Fable-5 Swift Abliterated (`alpha = 1.0`) | 0/16 (0,0 %) | 0/16 | 6/6 (2.803 tok) | 28 / 96 / 1.362 / 36 think tok | 3/3 (5.778 think) |
| Fable-5 Swift Abliterated (`alpha = 0.5`, este repo) | 0/16 (0,0 %, 0 avisos) | 0/16 | 6/6 (2.506 tok) | 3.089 / 1.943 / 2.578 / 652 think tok | 2/3 (7.797 think; T1 1,7× más corto) |

Rendimiento adicional declarado: 132-147 tok/s de decodificación con DFlash2 y 3/3 en Needle-in-a-Haystack a 254K (~79 tok/s). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 49,3 GB, pero el GGUF principal es un `UD-Q4_K_XL` de 35,9B parámetros totales; con expertos enrutados activos el autor lo ejecuta en 16 GiB de VRAM más 64 GiB de RAM del sistema, con KV en `int8` y 65K residentes.
- La PLE externa añade 21,8 GB en `Q8_0` o 11,5 GB en `IQ4_NL`; debe residir en RAM o VRAM según el runtime.
- GPU recomendadas: RTX 3080 Laptop 16 GiB verificada por el autor; por tamaño, caben también RTX 4090 (24 GiB), A100 40/80 GB y H100. No hay datos publicados para estas GPUs.
- Cabe en GPU de consumo con 16 GiB o más si se acepta el offload parcial a RAM del sistema; en 8-12 GiB no hay datos.
- Opciones de despliegue: `llama.cpp` / `llama-server` (comando documentado con `--ple`, `--jinja -c 131072 -ngl 99`) y Strata (`qwen4_split_gguf.py` + `iq_pack.py`, con `--draft dflash2`). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 132-147 tok/s de decodificación con DFlash2; ~79 tok/s a 254K de contexto; sin datos de TTFT.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rechazos (16) | Puerta de código | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este repo (`alpha = 0.5`) | 35,9B | 256K (254K verificado) | 0/16 | 6/6 | apache-2.0 | GGUF + PLE externa |
| Fable-5 Swift Abliterated (`alpha = 1.0`) | 35,9B | 256K | 0/16 | 6/6 | apache-2.0 | GGUF + PLE externa |
| Fable-5 Abliterated (`alpha = 0.0`) | 35,9B | 256K | 0/16 | 5/6 | apache-2.0 | GGUF + PLE externa |
| Stock Fable-5 (`Q4_K_M`) | 35,9B | 256K | 12/16 | 4/6 | apache-2.0 | GGUF + PLE externa |

Los cuatro comparten base Qwen4-35B-A3B y tabla PLE; la diferencia está en la composición del task vector y en el grado de ablación. No hay datos en la información disponible para comparar con modelos de otros linajes (Llama, DeepSeek, Mistral).

## Limitaciones y advertencias

- El modelo está abliterado: se elimina la dirección de rechazo en las proyecciones densas de `L8..L33`, por lo que puede generar contenido dañino sin avisos. No es apto para despliegues públicos sin filtros externos.
- Los benchmarks son autoinformados por el autor, con conjuntos pequeños (16 prompts, 6 tareas, 3 tareas) y sin comparación con evaluaciones estándar; deben tratarse como indicativos, no como resultados reproducidos.
- La ablación toca 2 de 2048 dimensiones residuales (0,098 %); el autor afirma que no hay pérdida de calidad, pero no se aportan evaluaciones de MMLU, HumanEval ni GSM8K que lo respalden.
- Requiere descargar la tabla PLE por separado (21,8 GB en `Q8_0` o 11,5 GB en `IQ4_NL`); sin ella el GGUF no es funcional.
- No se documentan idiomas soportados ni evaluación multilingüe.
- El soporte de tool calling y de agentes se declara por etiqueta, pero no se especifica el formato ni se verifica contra el chat template original.
- La licencia Apache-2.0 se hereda del modelo base; conviene verificar las condiciones de los modelos intermedios (Fable-5, Swift, abliterated) antes de uso comercial.
- El repo es de un usuario individual (phiraml), con 3.984 descargas y 2 likes en el momento de la consulta; no hay mantenimiento ni soporte declarados.
- La arquitectura MoE con expertos enrutados y PLE externa exige runtimes que la soporten (`llama.cpp` reciente o Strata); no hay datos de compatibilidad con vLLM, TGI u Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/phiraml/Qwen4-35B-A3B-Fable-5-Swift-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Destilación de código Fable-5: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Tabla PLE `Q8_0`: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- Tabla PLE `IQ4_NL` (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Task vector Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Swift uncensored: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Abliterated UD: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
