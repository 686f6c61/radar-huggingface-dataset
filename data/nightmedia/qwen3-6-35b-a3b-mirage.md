# nightmedia/Qwen3.6-35B-A3B-Mirage

## Resumen

Qwen3.6-35B-A3B-Mirage es un modelo de lenguaje de tipo mezcla de expertos (MoE) publicado por el usuario nightmedia en Hugging Face. Se trata de una fusión experimental de pesos (merge) que combina varios modelos derivados de la familia Qwen3.6-35B-A3B, entre ellos TerminalHorizon-35B-A3B, Brainwaves-Nex-Uncensored, Iris-mini, Thomson-1.0-Small, Fable-Holo3.1, FSM, Qwen-AgentWorld-35B-A3B, Nex-N2.5-mini-Uncensored y SuperQwen-AgentWorld-35B-A3B-abliterated. El resultado es un modelo de aproximadamente 36.000 millones de parámetros totales con arquitectura MoE (etiqueta `qwen3_5_moe`), orientado a razonamiento, código, matemáticas y conversación multilingüe.

El modelo se distribuye bajo licencia Apache 2.0 y declara soporte para inglés, chino, japonés y español. Incluye un pipeline `image-text-to-text`, lo que sugiere capacidades multimodales heredadas de alguno de sus componentes, aunque la model card no detalla el módulo de visión. Su relevancia actual radica en que ofrece un punto de partida experimental para quienes quieren explorar modelos MoE de gran tamaño con cuantizaciones agresivas (hasta 2 bits) manteniendo un rendimiento razonable en benchmarks de conocimiento y código.

La model card incluye métricas propias del autor (denominadas "brainwaves" y "oMLX") que comparan el modelo fusionado con su base Qwen3.6-35B-A3B-Instruct, mostrando mejoras notables en ARC, HellaSwag, OpenBookQA y PIQA, así como una perplejidad inferior. No obstante, se trata de un modelo marcado como experimental y de investigación, sin publicación en revistas ni validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, etiqueta `qwen3_5_moe` |
| Parametros totales | 35.951.822.704 (~36B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, q8-hi, qx86-hi, oQ8e-mtp, mxfp8, q6-hi, qx64-hi, oQ6e-mtp, oQ4e-mtp, mxfp4, oQ3e-mtp, oQ2.7e-mtp, oQ2.5e-mtp, oQ2e-mtp |
| Idiomas soportados | en, zh, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); cuantizaciones MLX (oQ*, qx*, mxfp*) |
| Tamano del repositorio | 71,9 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión de pesos realizada con herramientas de merge (se menciona mergekit en las etiquetas) sobre varios modelos derivados de Qwen3.6-35B-A3B. La arquitectura subyacente es una mezcla de expertos con aproximadamente 36.000 millones de parámetros totales, etiquetada como `qwen3_5_moe`. No se especifica el número de parámetros activos por token ni la longitud de contexto nativa, datos que la model card no detalla. Tampoco se documenta el proceso de entrenamiento original: al ser un merge, no hay un corpus de entrenamiento propio ni fases de RLHF o DPO descritas; las capacidades provienen de los modelos componentes, que incluyen ajustes SFT, LoRA, destilación de cadenas de pensamiento (long-CoT) y variantes "abliterated" y "uncensored".

La innovación técnica más destacable es la plantilla de chat fija basada en el trabajo de froggeric/Qwen-Fixed-Chat-Templates, que permite alternar el modo de razonamiento mediante etiquetas de control como `<|think_on|>` y `<|think_off|>` insertadas en el prompt de sistema o de usuario. La plantilla intercepta la etiqueta, la elimina del contexto para que el modelo no la vea y cambia el modo. También se añaden etiquetas `<|think_forget|>` y `<|think_remember|>` para gestionar el flag `preserve_thinking`. El uso de delimitadores de token de control de Qwen evita colisiones con texto legítimo (por ejemplo, rutas como `cd /mnt/project/think`). Además, el autor publica métricas de cuantización MLX con perplejidad, memoria pico y tokens por segundo para cada variante.

## Capacidades

- Generación de texto y conversación multi-turno con instrucciones.
- Razonamiento explícito mediante cadena de pensamiento (long-CoT) activable o desactivable con etiquetas de control.
- Generación de código y tareas de programación (HumanEval reportado en la model card).
- Matemáticas y tareas STEM (etiquetas math, stem).
- Capacidades multimodales de entrada imagen-texto según el pipeline declarado (`image-text-to-text`), aunque sin detalle del módulo de visión.
- Soporte multilingüe en inglés, chino, japonés y español.
- Modo de humor y creatividad ("fable", "humour") heredado de los componentes Fable-Holo.
- Variantes "uncensored" y "abliterated" que reducen rechazos en temas sensibles.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de cuantizaciones MLX para ejecución en Apple Silicon.

## Casos de uso

- Asistente de razonamiento por pasos: gracias al modo de pensamiento activable con etiquetas de control, se puede usar para resolver problemas matemáticos o lógicos donde conviene mostrar la cadena de razonamiento y luego desactivarla para respuestas directas.
- Generación de código en pipelines de desarrollo: el modelo reporta un 96,3% en HumanEval en su cuantización oQ4e-mtp, lo que lo hace adecuado para autocompletado, generación de tests y revisión de código en entornos con GPU de gama alta.
- Atención al cliente multilingüe: al soportar inglés, chino, japonés y español, puede gestionar conversaciones en varios idiomas dentro de la misma aplicación sin cambiar de modelo.
- Investigación sobre fusiones de modelos: sirve como caso de estudio para analizar cómo un merge de múltiples derivados afecta a benchmarks de conocimiento (ARC, HellaSwag, PIQA) frente al modelo base.
- Despliegue en Apple Silicon: las cuantizaciones MLX (oQ4e-mtp, oQ3e-mtp, etc.) permiten ejecutar el modelo en Macs con memoria unificada, con memoria pico de 27,64 GB en oQ4e-mtp y 23,40 GB en oQ3e-mtp.
- Evaluación de robustez y sesgos: al incluir variantes "uncensored" y "abliterated", es útil para estudiar el comportamiento del modelo ante contenidos sensibles y comparar con la versión instruct estándar.
- Prototipado de agentes con herramientas: la etiqueta `endpoints_compatible` y la herencia de Qwen-AgentWorld sugieren uso en flujos de agente, aunque la model card no documenta tool calling de forma explícita.

## Benchmarks y rendimiento

La model card incluye métricas propias del autor. La tabla "brainwaves" compara el modelo fusionado con su base en tareas de conocimiento; se muestran los valores para bf16 y varias cuantizaciones. Se reproducen a continuación las filas principales:

| Metrica | arc | arc/e | boolq | hswag | obkqa | piqa | wino |
|---|---|---|---|---|---|---|---|
| Mirage bf16 | 0,677 | 0,868 | 0,903 | 0,770 | 0,454 | 0,820 | 0,714 |
| Mirage oQ4e-mtp | 0,672 | 0,869 | 0,905 | 0,767 | 0,460 | 0,816 | 0,715 |
| Mirage oQ2e-mtp | 0,657 | 0,847 | 0,905 | 0,736 | 0,430 | 0,813 | 0,724 |
| Qwen3.6-35B-A3B-Instruct mxfp8 (base) | 0,581 | 0,757 | 0,892 | 0,751 | 0,428 | 0,803 | 0,688 |

Métricas de cuantización (perplejidad, memoria pico y tokens/s):

| Cuantizacion | Perplejidad | Memoria pico | Tokens/s |
|---|---|---|---|
| bf16 | 3,765 ± 0,023 | 76,22 GB | 1697 |
| q8-hi | 3,763 ± 0,023 | 45,89 GB | 1670 |
| oQ8e-mtp | 3,765 ± 0,023 | 43,71 GB | 1562 |
| mxfp8 | 3,776 ± 0,023 | 42,65 GB | 1480 |
| oQ6e-mtp | 3,766 ± 0,023 | 35,69 GB | 1614 |
| oQ4e-mtp | 3,778 ± 0,023 | 27,64 GB | 1584 |
| mxfp4 | 3,968 ± 0,025 | 25,33 GB | 1728 |
| oQ3e-mtp | 3,827 ± 0,024 | 23,40 GB | 1673 |
| oQ2e-mtp | 4,160 ± 0,026 | 19,58 GB | 1726 |

Resultados oMLX por cuantización:

| Benchmark | oQ4e-mtp (muestras / omitidas / parcial / accuracy) | oQ3e-mtp (muestras / omitidas / parcial / accuracy) |
|---|---|---|
| ARC_CHALLENGE | 1172 / - / 97,5% / 97,5% | 1172 / 1 / 96,7% / 96,7% |
| TRUTHFULQA | 817 / 12 / 92,7% / 91,7% | 817 / 17 / 92,9% / 91,4% |
| HUMANEVAL | 164 / 3 / 97,5% / 96,3% | 164 / 2 / 96,9% / 95,7% |

El modelo base Qwen3.6-35B-A3B-Instruct presenta perplejidad de 5,138 (mxfp8) y 5,158 (mxfp4), claramente superior a la del merge. No se han publicado resultados de benchmarks independientes (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: ~76 GB de memoria pico (según la model card), lo que exige GPUs de 80 GB (A100, H100) o múltiples GPUs.
- Cuantización q8-hi: ~46 GB de memoria pico; cabe en una A100 80 GB o H100 80 GB con margen.
- Cuantización mxfp8: ~42,65 GB; viable en A100/H100 de 80 GB y en configuraciones de 48 GB.
- Cuantización oQ4e-mtp: ~27,64 GB; cabe en una RTX 4090 (24 GB) solo con técnicas de offload o en GPUs de 32-48 GB (A6000, L40S, RTX 5090).
- Cuantización oQ3e-mtp: ~23,40 GB; entra ajustadamente en una RTX 4090 de 24 GB.
- Cuantización oQ2e-mtp: ~19,58 GB; cabe en GPUs consumer de 24 GB con holgura.
- En Apple Silicon, las cuantizaciones MLX permiten ejecución en Macs con memoria unificada de 32 GB o más (oQ3e-mtp ~23,4 GB, oQ4e-mtp ~27,6 GB).
- Opciones de despliegue: transformers, MLX, y presumiblemente llama.cpp/GGUF y vLLM (no confirmado en la model card); la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Throughput reportado: entre 1480 y 1728 tokens/s en las pruebas del autor, dependiendo de la cuantización; la latencia no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-Mirage | ~36B (MoE) | no disponible | Apache 2.0 | Merge experimental; perplejidad 3,77 en oQ4e-mtp; HumanEval 96,3% |
| Qwen3.6-35B-A3B-Instruct (base) | ~36B (MoE) | no disponible | Apache 2.0 | Modelo base oficial; perplejidad 5,14 en mxfp8; peor en ARC/HellaSwag |
| Qwen3.6-35B-A3B-Brainwaves-Nex-Uncensored | ~36B (MoE) | no disponible | Apache 2.0 | Componente del merge; perplejidad 3,74 en bf16, similar al resultado final |
| TerminalHorizon-35B-A3B | ~36B (MoE) | no disponible | no disponible | Componente del merge; solo se reporta ARC 0,589 en mxfp8 |

No se dispone de comparación con modelos de otros laboratorios (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental y de investigación: el autor lo etiqueta como "experimental" y "research"; no hay validación independiente de los benchmarks reportados.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual más allá de TruthfulQA (91,7% en oQ4e-mtp), que no garantiza ausencia de alucinaciones en producción.
- Sesgos conocidos: al ser un merge de componentes "uncensored" y "abliterated", puede presentar sesgos y una menor alineación de seguridad que el modelo instruct original; no se detallan evaluaciones de sesgo.
- Longitud de contexto no documentada: no se especifica la ventana nativa, lo que dificulta planificar casos de uso con contextos largos.
- Idiomas: solo se declaran en, zh, ja y es; el rendimiento en otros idiomas no está evaluado.
- Licencia Apache 2.0 permite uso comercial, pero los componentes individuales pueden tener condiciones adicionales que el autor no detalla; conviene revisar cada modelo base.
- La fusión de pesos puede degradar capacidades específicas (por ejemplo, tool calling o visión) que no se han verificado de forma explícita.
- Las métricas de tokens/s y memoria pico provienen de pruebas del autor en hardware no especificado; no son extrapolables a otros entornos.
- El pipeline declarado es `image-text-to-text`, pero no se documenta el módulo de visión ni se aportan benchmarks multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nightmedia/Qwen3.6-35B-A3B-Mirage
- Plantilla de chat fija: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Benchmark ARC_CHALLENGE (oQ4e-mtp): https://omlx.ai/benchmarks/intelligence/at212qt2
- Benchmark TRUTHFULQA (oQ4e-mtp): https://omlx.ai/benchmarks/intelligence/0cfturoz
- Benchmark HUMANEVAL (oQ4e-mtp): https://omlx.ai/benchmarks/intelligence/9203c64r
- Benchmark ARC_CHALLENGE (oQ3e-mtp): https://omlx.ai/benchmarks/intelligence/vcdqpguq
- Benchmark TRUTHFULQA (oQ3e-mtp): https://omlx.ai/benchmarks/intelligence/3zij6idy
- Modelo base TerminalHorizon-35B-A3B: https://huggingface.co/shunzou05/TerminalHorizon-35B-A3B
- Modelo base Iris-mini: https://huggingface.co/AllSpark-Research/Iris-mini
- Modelo base Thomson-1.0-Small: https://huggingface.co/thomsonreuters/Thomson-1.0-Small
- Modelo base Qwen-AgentWorld-35B-A3B: https://huggingface.co/Qwen/Qwen-AgentWorld-35B-A3B
- Modelo base Nex-N2.5-mini-Uncensored: https://huggingface.co/orcarouter/Nex-N2.5-mini-Uncensored
- Modelo base SuperQwen-AgentWorld-35B-A3B-abliterated: https://huggingface.co/Jiunsong/SuperQwen-AgentWorld-35B-A3B-abliterated
