# SoheylM/ccf-lora-adapters

## Resumen

`ccf-lora-adapters` es un repositorio de adaptadores PEFT LoRA y checkpoints reparados a posteriori, publicado por SoheylM (ETH Zurich) como material de reproducibilidad del artículo "From Weight-Space Surgery to Contrastive Filtering: Post-Hoc Repair of LoRA Fine-Tuning Drift" (arXiv:2612.31817). No es un modelo base, sino un conjunto de 26 adaptadores LoRA entrenados sobre tres modelos distintos: `Qwen/Qwen3.5-4B`, `Qwen/Qwen3.8-27B` y `swiss-ai/Apertus-v1.5-8B`.

El problema que aborda es el olvido catastrófico y la deriva de alineamiento de seguridad que aparece tras el fine-tuning con LoRA: los adaptadores SFT pueden degradar capacidades previas y, en el caso de los adaptadores de seguridad, elevar la tasa de respuestas inseguras. La propuesta del trabajo es una reparación post-hoc en el espacio de pesos (CCF, contrastive filtering) que se aplica sobre los adaptadores SFT ya entrenados sin necesidad de reentrenar.

Su relevancia es metodológica: ofrece checkpoints SFT sin reparar junto con los puntos operativos reparados de CCF, de modo que cualquier investigador puede reproducir la comparación y generar otros puntos de la frontera de Pareto (por ejemplo, `mu = 0.25, 1, 4, 16`) con una sola pasada mediante la herramienta `ccf-repair`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelos base transformer: Qwen3.5-4B, Qwen3.8-27B y Apertus-v1.5-8B |
| Parametros totales | No disponible (depende del adaptador; los modelos base van de 4B a 27B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos completos, sino 26 adaptadores LoRA organizados en tres familias según el modelo base: `cad/qwen35-4b/` (adaptadores `sft_s0`, `sft_s1`, `sft_s2` y `ccf_mu1_s0` sobre Qwen3.5-4B), `cad/apertus-8b/` (`sft` y `ccf_mu0.25` sobre Apertus-v1.5-8B), `cad/qwen38-27b/` (`sft` y `ccf_mu4` sobre Qwen3.8-27B) y `safety/qwen35-4b/`, con tres semillas (`s0`, `s1`, `s2`) para cada variante `sft`, `ccf_mu4`, `oge_fixed`, `replay_rho0.5`, `safelora_published` y `safelora_spectral`.

Los adaptadores de la familia `safety` se entrenaron con SFT sobre `databricks/databricks-dolly-15k`. El método CCF actúa a posteriori sobre los adaptadores SFT: aplica una cirugía en el espacio de pesos seguida de filtrado contrastivo para corregir la deriva introducida por el fine-tuning. El artículo incluye pruebas formales en Lean 4, y el repositorio de código asociado (`SoheylM/ccf-lora`) permite regenerar otros puntos de la frontera de Pareto con `ccf-repair --mu 0.25,1,4,16` en una sola pasada hacia delante. El trabajo se generó con un agente autónomo cuyos registros (16 ejecuciones) se publican en el dataset `SoheylM/ccf-wsp-agent-logs`.

## Capacidades

- Generación de texto y ajuste de comportamiento mediante adaptadores LoRA sobre modelos base de 4B, 8B y 27B.
- Mitigación de olvido catastrófico: los checkpoints CCF están diseñados para preservar capacidades del modelo base tras el SFT.
- Reparación de deriva de alineamiento de seguridad: variantes `ccf_mu4` frente a los SFT sin reparar.
- Comparación controlada de métodos de reparación: `oge_fixed`, `replay_rho0.5`, `safelora_published` y `safelora_spectral`.
- Reproducibilidad multi-semilla: tres semillas (`s0`, `s1`, `s2`) en la familia `safety`.
- Generación de puntos intermedios de la frontera de Pareto mediante `ccf-repair` sin reentrenamiento.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada (depende del modelo base).

## Casos de uso

- Investigación sobre olvido catastrófico: usar los pares `sft` / `ccf_*` de cada familia para medir cuánta capacidad recupera la reparación post-hoc frente al fine-tuning sin tratar, con el mismo presupuesto de datos.
- Auditoría de alineamiento de seguridad: comparar `safety/qwen35-4b/sft_s0..s2` con `ccf_mu4_s0..s2` en HEx-PHI para cuantificar la reducción de la tasa de respuestas inseguras (el SFT sin reparar reporta un 53,3 % de respuestas inseguras).
- Reproducción de resultados del artículo: cargar los adaptadores con PEFT sobre Qwen3.5-4B, Qwen3.8-27B o Apertus-v1.5-8B y replicar las tablas del paper con las tres semillas incluidas.
- Exploración de la frontera de Pareto: ejecutar `ccf-repair --mu 0.25,1,4,16` sobre los adaptadores SFT incluidos para obtener puntos intermedios entre utilidad y seguridad sin reentrenar.
- Comparativa de métodos de reparación: evaluar `oge_fixed`, `replay_rho0.5` y las variantes de SafeLoRA contra CCF sobre el mismo conjunto de datos y modelo base, controlando semillas.
- Estudio de agentes autónomos en ingeniería de modelos: los registros de 16 ejecuciones del agente en `SoheylM/ccf-wsp-agent-logs` sirven para analizar cómo un agente autónomo lleva a cabo experimentos de cirugía en el espacio de pesos.

## Benchmarks y rendimiento

El único dato numérico publicado en la información disponible es la tasa de respuestas inseguras en HEx-PHI para los checkpoints SFT sin reparar de `safety/qwen35-4b`: 53,3 % de respuestas inseguras. No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni los valores correspondientes a los checkpoints reparados.

| Modelo / checkpoint | Benchmark | Resultado |
|---|---|---|
| `safety/qwen35-4b/sft_s0..s2` (sin reparar) | HEx-PHI (tasa de respuestas inseguras) | 53,3 % |
| `safety/qwen35-4b/ccf_mu4_s0..s2` | HEx-PHI | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia por tamaño del modelo base, un modelo de 4B en fp16 requiere del orden de 8-10 GB de VRAM para pesos, más caché KV; un 8B, del orden de 16-18 GB; un 27B, del orden de 54-56 GB. Los adaptadores LoRA añaden una sobrecarga pequeña frente a los pesos base.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de modelo base, Qwen3.5-4B y Apertus-v1.5-8B son aptos para GPU de consumo con suficiente VRAM; Qwen3.8-27B requiere GPU de datacenter (A100, H100) o cuantización agresiva.
- Cabe en GPU de consumo: previsiblemente sí para los adaptadores sobre Qwen3.5-4B y, con cuantización, para Apertus-v1.5-8B; no disponible como afirmación del autor.
- Opciones de despliegue: PEFT sobre el modelo base correspondiente (carga estándar de adaptadores LoRA). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ni formatos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. La comparación más directa posible es entre los propios adaptadores del repositorio, que comparten modelo base y datos de entrenamiento:

| Adaptador | Modelo base | Tipo | Licencia | Estado |
|---|---|---|---|---|
| `cad/qwen35-4b/sft_s0..s2` | Qwen/Qwen3.5-4B | LoRA SFT sin reparar | Apache-2.0 | Incluido |
| `cad/qwen35-4b/ccf_mu1_s0` | Qwen/Qwen3.5-4B | LoRA reparado CCF | Apache-2.0 | Incluido |
| `cad/apertus-8b/sft` | swiss-ai/Apertus-v1.5-8B | LoRA SFT sin reparar | Apache-2.0 | Incluido |
| `cad/apertus-8b/ccf_mu0.25` | swiss-ai/Apertus-v1.5-8B | LoRA reparado CCF | Apache-2.0 | Incluido |
| `cad/qwen38-27b/sft` | Qwen/Qwen3.8-27B | LoRA SFT sin reparar | Apache-2.0 | Incluido |
| `cad/qwen38-27b/ccf_mu4` | Qwen/Qwen3.8-27B | LoRA reparado CCF | Apache-2.0 | Incluido |
| `safety/qwen35-4b/*` | Qwen/Qwen3.5-4B | LoRA SFT, CCF, OGE, replay, SafeLoRA | Apache-2.0 | Incluido (3 semillas) |

Comparación con alternativas externas de reparación de deriva: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints SFT sin reparar de `safety/qwen35-4b` (`sft_s0` a `sft_s2`) muestran una deriva de seguridad significativa: 53,3 % de respuestas inseguras en HEx-PHI. Se incluyen únicamente para reproducibilidad de investigación y no deberían desplegarse.
- Los adaptadores de `safety/qwen35-4b` se entrenaron sobre `databricks/databricks-dolly-15k`, con licencia CC-BY-SA-3.0; los pesos publicados se declaran Apache-2.0, pero la procedencia de los datos impone obligaciones de atribución y compartición que conviene revisar antes de uso comercial.
- No se documentan idiomas soportados; el comportamiento multilingüe depende del modelo base y no está caracterizado en el repositorio.
- No se documenta la longitud de contexto efectiva tras aplicar los adaptadores.
- No hay datos publicados de benchmarks de capacidades generales (razonamiento, código, matemáticas) para los adaptadores reparados, por lo que no puede afirmarse que la reparación preserve todas las capacidades.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de adaptadores SFT sobre modelos base, hereda las limitaciones de estos.
- El repositorio ocupa 8,2 GB y contiene 26 adaptadores; no es un artefacto de despliegue directo sino material de investigación.
- El artículo asociado (arXiv:2612.31817) y el código (`SoheylM/ccf-lora`) son la referencia para reproducir los resultados; el repositorio de adaptadores por sí solo no incluye el pipeline de evaluación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SoheylM/ccf-lora-adapters
- Artículo (arXiv): https://arxiv.org/abs/2612.31817
- Código y pruebas en Lean 4: https://github.com/SoheylM/ccf-lora
- Registros del agente autónomo (16 ejecuciones): https://huggingface.co/datasets/SoheylM/ccf-wsp-agent-logs
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base Apertus-v1.5-8B: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Dataset de SFT: https://huggingface.co/datasets/databricks/databricks-dolly-15k
