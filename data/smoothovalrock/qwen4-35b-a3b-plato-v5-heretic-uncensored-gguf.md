# smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF es una cuantizacion en formato GGUF de un ajuste derivado del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario smoothovalrock (trabajo acreditado a Clifford Swartz). El modelo parte de una arquitectura MoE (mixture of experts) del fabricante Qwen y anade sobre ella un proceso de destilacion con reparacion de razonamiento, seguido de una ablacion ("heretic v5") que elimina los rechazos del modelo sin tocar los expertos enrutados. El resultado es un modelo sin censura ("uncensored"/"abliterated") orientado a generacion de texto, codigo, tool calling y razonamiento con un uso mas eficiente de tokens de pensamiento.

La relevancia del modelo reside en que la ablacion se aplica de forma selectiva sobre 80 escritores del flujo residual en precision Q8_0, en lugar de modificar los routers o los expertos MoE, lo que segun la model card reduce el rechazo del 98,4 % al 26,6 % manteniendo el rendimiento en benchmarks (KL = 0,0694). La cuantizacion se ofrece en multiples variantes (UD-Q4_K_M, UD-IQ4_XS, GSQ-RCO-Q3_K y UD-IQ2_XXS) para adaptarse a distintos rangos de VRAM, desde GPUs de 24 GB hasta portatiles de 8 GB con RAM del sistema.

El repositorio ocupa 85,1 GB e incluye shards separados para la tabla PLE (n-gram table) en IQ4_NL, que se mantiene en RAM del sistema. La licencia declarada es MITNC-1.0 (MIT + No Claude) para los deltas y la cuantizacion, mientras que los pesos base de Qwen permanecen bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | No disponible (el nombre indica A3B, ~3B activos, pero no se detalla en la informacion) |
| Longitud de contexto | 65.536 tokens (configuracion de ejemplo con `-c 65536`); no se indica el maximo soportado por el modelo base |
| Tipos de cuantizacion | UD-Q4_K_M (22,0 GiB), UD-IQ4_XS (19,1 GiB), GSQ-RCO-Q3_K (15,5 GiB), UD-IQ2_XXS (11,1 GiB); PLE en IQ4_NL (10,73 GiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | MITNC-1.0 (MIT + No Claude) para deltas y cuantizacion; pesos base Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con shards `-00001-of-00002.gguf` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con parametros totales de aproximadamente 56,4 mil millones y un subconjunto activo por token (el sufijo A3B sugiere ~3B activos, aunque la informacion disponible no lo confirma de forma explicita). Sobre esa base, el autor aplica dos etapas: primero una destilacion con reparacion de razonamiento usando DeepSeek-V4.1-Flash-1214 y un esquema bimodal de Dr. GRPO, que segun la model card reduce los tokens de pensamiento desperdiciados entre un 28 % y un 53 % (1,4x–2,1x mas rapido) y mejora la precision en 10 tareas netas sobre el modelo base en 384 tareas held-out (64,84 % frente a 62,24 %). En segundo lugar se aplica una ablacion "Heretic v5" de dos pasadas con preservacion de norma (`diy_heretic_qwen4_v5.py`) que actua exclusivamente sobre 80 escritores densos Q8_0 del flujo residual, sin modificar routers ni expertos enrutados (0 expertos y 0 routers danados, KL = 0,0694).

La innovacion tecnica destacable es precisamente esa ablacion selectiva sobre el flujo residual, que evita el deterioro tipico de los expertos MoE en procesos de abliteracion estandar y evita el "runaway" de etiquetas think. La cuantizacion emplea metodos mixtos de precision (GSQ-RCO de ISTA-DASLab) y cuantizacion dinamica de Unsloth (UD-*) para las variantes IQ. La tabla PLE (per-layer token embedding) se almacena en un shard independiente en IQ4_NL y se mantiene en RAM del sistema mediante `-ot per_layer_token_embd=CPU`, lo que permite reducir el consumo de VRAM en GPUs de gama media.

## Capacidades

- Generacion de texto conversacional en ingles con soporte multi-turno.
- Razonamiento con modo de pensamiento eficiente ("efficient-thinking", "token-efficient"): reduce el numero de tokens de razonamiento entre un 28 % y un 53 % respecto al modelo base.
- Generacion de codigo (tag "coding").
- Tool calling y function calling, incluido tool calling paralelo (87,50 % en BFCL segun la model card).
- Razonamiento multi-paso y uso en agentes.
- Capacidades STEM (89,06 % en MMLU-Pro STEM segun la model card).
- Cumplimiento de instrucciones (98,44 % en IFEval segun la model card).
- Modelo sin censura ("uncensored", "abliterated", "decensored"): rechazo reducido del 98,4 % al 26,6 % en tareas held-out.
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de programacion en local: el modelo soporta generacion de codigo y tool calling, y las variantes UD-Q4_K_M (22 GiB) o UD-IQ4_XS (19,1 GiB) caben en GPUs de 24 GB, lo que permite integrarlo en flujos de trabajo de desarrollo sin depender de APIs externas.
- Agentes autonomos con tool calling paralelo: el 87,50 % en BFCL parallel tool calling lo hace adecuado para pipelines que invocan varias herramientas en paralelo (busqueda, ejecucion de codigo, consultas a bases de datos) en un bucle de razonamiento multi-paso.
- Atencion al cliente automatizada en ingles: con 65.536 tokens de contexto configurados, puede mantener conversaciones multi-turno con historial largo y documentos de referencia, aunque el soporte multilingue se limita al ingles.
- Generacion de codigo en produccion con CI/CD: la licencia MITNC-1.0 (MIT + No Claude) permite uso comercial con la restriccion de no integrarlo en productos o servicios de Anthropic/Claude; puede desplegarse con `llama-server` y exponerse como endpoint compatible con OpenAI (`endpoints_compatible`).
- Analisis tecnico y razonamiento STEM: el 89,06 % en MMLU-Pro STEM y el modo de pensamiento eficiente lo orientan a tareas de matematicas, fisica o ingenieria donde el coste por token de razonamiento importa.
- Despliegue en portatiles y equipos sin GPU dedicada: la variante GSQ-RCO-Q3_K con `--n-cpu-moe 99` mantiene la atencion en GPU (~3,5 GiB de VRAM) y los expertos en RAM del sistema (32–48 GB), permitiendo inferencia en equipos de 8 GB de VRAM.
- Evaluacion de modelos sin censura para investigacion: el proceso de ablacion documentado (KL = 0,0694, 0 expertos danados) sirve como referencia auditable para estudiar el impacto de la abliteracion en modelos MoE.

## Benchmarks y rendimiento

Datos publicados en la model card (comparados con el modelo base Qwen4-35B-A3B "stock"):

| Benchmark | Plato v5 Heretic | Qwen4-35B-A3B stock |
|---|---|---|
| MMLU-Pro STEM | 89,06 % | 87,50 % |
| BFCL parallel tool calling | 87,50 % | 76,56 % |
| IFEval | 98,44 % | 95,31 % |
| Tareas held-out (384 tareas) | 64,84 % | 62,24 % |
| Tasa de rechazo (held-out) | 26,6 % | 98,4 % |
| KL respecto al base | 0,0694 | — |
| Reduccion de tokens think | 28 %–53 % | — |

No se han publicado resultados de benchmarks adicionales (MMLU completo, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la model card:
  - UD-Q4_K_M: 22,0 GiB (recomendado para 24–32 GB de VRAM).
  - UD-IQ4_XS: 19,1 GiB (20–24 GB de VRAM, con margen para KV cache de 64K+).
  - GSQ-RCO-Q3_K: 15,5 GiB (16–20 GB de VRAM).
  - UD-IQ2_XXS: 11,1 GiB (12–16 GB de VRAM o solo CPU).
  - GSQ-RCO-Q3_K con `--n-cpu-moe 99`: ~3,5 GiB de VRAM en GPU y expertos en RAM del sistema (32–48 GB).
- GPU recomendadas segun la model card: RTX 3090, RTX 4090, RTX 5090, RX 7900 XTX, Mac con 36 GB o mas para UD-Q4_K_M; RTX 4080, RTX 4070 TiS, RTX 5070 Ti para GSQ-RCO-Q3_K.
- Cabe en GPU de consumo: si, desde 8 GB de VRAM con la configuracion mixta CPU/GPU y RAM del sistema suficiente.
- Opciones de despliegue: `llama.cpp` (comando `llama-server` documentado), LM Studio, Ollama. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: la model card indica respuestas 1,4x–2,1x mas rapidas que el modelo base por la reduccion de tokens de pensamiento; no se publican cifras absolutas de tokens por segundo.
- Nota de memoria: el shard 00002 (tabla PLE en IQ4_NL, 10,73 GiB) se mantiene en RAM del sistema con `-ot per_layer_token_embd=CPU`; el KV cache puede cuantizarse con `--cache-type-k q8_0 --cache-type-v q8_0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Plato-v5-Heretic (este) | 56,4B totales (A3B) | 65.536 configurados | MMLU-Pro STEM 89,06 %; BFCL 87,50 %; IFEval 98,44 % | MITNC-1.0 + Apache-2.0 base | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales (A3B) | No disponible | MMLU-Pro STEM 87,50 %; BFCL 76,56 %; IFEval 95,31 % | Apache-2.0 | Pesos en Hugging Face |
| Abliteraciones estandar de Qwen4-35B-A3B | 56,4B totales (A3B) | No disponible | No disponible | Variable | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": el rechazo se reduce deliberadamente, lo que aumenta el riesgo de generar contenido sensible, inseguro o inapropiado; requiere filtros y politicas de uso en produccion.
- Soporte multilingue limitado al ingles segun la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo de razonamiento eficiente reduce tokens pero no elimina errores factuales.
- La licencia MITNC-1.0 (MIT + No Claude) restringe el uso en productos o servicios relacionados con Claude/Anthropic; los pesos base de Qwen siguen bajo Apache-2.0, por lo que hay que respetar ambas condiciones.
- La cuantizacion GGUF introduce perdida de precision; las variantes IQ2_XXS y Q3_K tienen menor fidelidad que Q4_K_M, y los benchmarks publicados no especifican sobre que cuantizacion se midieron.
- El shard PLE (10,73 GiB) debe residir en RAM del sistema o descargarse aparte; una configuracion incorrecta de `-ot per_layer_token_embd=CPU` puede provocar errores de memoria o caidas de rendimiento.
- La model card no detalla la composicion del dataset de destilacion ni los detalles completos del proceso de ablacion; la reproducibilidad completa no esta garantizada.
- El modelo se publico en diciembre de 2026 segun los metadatos del Hub; la informacion sobre el modelo base Qwen4-35B-A3B es limitada en la fuente disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Repositorio canonico Plato v5 (deltas + Heretic code): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Variante Coding GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Coleccion Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Codigo platos-key (GitHub): https://github.com/Clifford-Swartz/platos-key
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
