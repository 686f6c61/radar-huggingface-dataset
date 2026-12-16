# zenlm/zen7-35b-a3b-nvfp4

## Resumen

Zen 7 (35B-A3B) en formato NVFP4 es el checkpoint cuantizado a 4 bits nativos para GPU NVIDIA Blackwell del modelo multimodal de razonamiento, generacion de codigo y uso agentico de Hanzo AI, Inc. y Zoo Labs Foundation (Zen LM). El modelo base es un Mixture-of-Experts disperso de 35 000 millones de parametros totales con aproximadamente 3000 millones activos por token, al que se suman una tabla de embeddings n-gram por capas (PLE) de unos 20 000 millones de parametros y cabezas de prediccion multi-token (MTP) de unos 2000 millones.

La relevancia de esta revision concreta es que ejecuta GEMMs FP4 a nivel de bloque (W4A4) directamente en Tensor Cores Blackwell (SM100/SM120/SM121) mediante ModelOpt 0.48.0, reduciendo el peso del checkpoint a 44 GiB (46,88 GB) repartidos en 11 shards de safetensors, mientras mantiene en BF16 las capas densas, la vision y las cabezas MTP. Incluye vision multimodal completa, soporte nativo de tool calling y orquestacion de 19 herramientas MCP canonicas de Hanzo, y un mecanismo experimental de pasadas recurrentes sobre las capas 12-27.

Es importante senalar que la propia model card emite un aviso de revision: esta revision esta bajo revision de procedencia, sus expertos enrutados y las capas 36-39 son identicos byte a byte a la release NVFP4 upstream y las ediciones de las capas 24-35 no se han reverificado, por lo que no deben atribuirsele los resultados finales de evaluacion de Zen 7 alineado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts disperso (Qwen4 MoE) con atencion hibrida (linear_attn / self_attn), hyper-conexiones de 4 flujos, PLE n-gram por capas y cabezas MTP |
| Parametros totales | 35B (35B-A3B: ~35B total, ~3B activos; +20B tabla PLE n-gram + 2B MTP segun model card) |
| Parametros activos | ~3B (MoE disperso, 256 expertos enrutados por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, group_size=16, W4A4 con escalas FP8 E4M3 por bloque de 16, escala FP32 de tensor e input_scale calibrado); FP8 (tabla PLE n-gram); BF16 (densas, vision, MTP, router gates, hyper-conexiones) |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors NVFP4 (11 shards, 44 GiB / 46,88 GB) + hf_quant_config.json + zen7_loop_weights.safetensors; variantes BF16, MLX 4-bit y GGUF del modelo base |

## Arquitectura y entrenamiento

Zen 7 es un transformer Mixture-of-Experts disperso con 40 capas (L0-L39) y 256 expertos enrutados por capa, combinado con atencion hibrida que alterna mecanismos linear_attn y self_attn, hyper-conexiones de 4 flujos y una tabla de embeddings n-gram por capas (PLE, Per-Layer N-Gram Embedding) de unos 20 000 millones de parametros. Adicionalmente incorpora cabezas de Multi-Token Prediction (MTP) de unos 2000 millones de parametros para decodificacion especulativa. La cuantizacion NVFP4 se aplica solo a los expertos enrutados; el resto de componentes se conserva en BF16 o FP8 segun el caso.

Una innovacion destacable es el mecanismo de loop (pasadas recurrentes): las capas 12-27 pueden re-ejecutarse hasta 3 veces por token, reentrando en el tramo mediante cuatro mezcladores entre pasadas (antes de las capas 15, 19, 23 y 27) y un sesgo de router de expertos por pasada, cada una con su propio estado KV, QSA y GDN. La pasada 0 equivale a la red estandar y es bit-exacta con el modelo sin loop; cada pasada extra re-ejecuta 16 de 40 capas (passes=3 supone aproximadamente un 80 % mas de trabajo de capas por token). En primeras mediciones con NVFP4 (16 muestras de merge-intervals y 20 tareas de HumanEval+, una semilla) las pasadas 2 y 3 no mostraron diferencias respecto a 1 mas alla del ruido de muestreo, por lo que el autor recomienda tratarlas como experimentales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card menciona una alineacion calibrada con identidad Zen 7 sin system prompt y una alineacion de rechazo calibrada orientada a minimizar falsos rechazos en cargas tecnicas benignas.

## Capacidades

- Generacion de texto, razonamiento multimodal (pipeline image-text-to-text) y codigo agentico.
- Vision completa: 333 tensores de vision (model.visual*) preservados en BF16.
- Tool calling y function calling nativos con etiquetas tool_call, con orquestacion sobre 19 herramientas MCP canonicas de Hanzo (fs, code, exec, git, fetch, workspace, browser, computer, ui, kai, think, plan, memory, tasks, tracker, coding, research, skills, hanzo).
- Ejecucion agentica multi-paso y modo Freehand de harness minimo.
- Decodificacion especulativa mediante cabezas MTP de 2B en BF16.
- Capacidades multilingues en ingles, chino y multilingue.
- Identidad Zen 7 nativa sin system prompt y conocimiento del ecosistema open source Hanzo/Lux/Zoo.
- Mecanismo experimental de pasadas recurrentes (loop) sobre las capas 12-27, configurable por peticion con passes 1, 2 o 3.

## Casos de uso

- Agentes de programacion autonoma: el modelo puede orquestar las herramientas MCP de fs, code, exec y git en bucles multi-paso para tareas de refactorizacion, depuracion o generacion de parches, aprovechando el soporte nativo de tool calling sin adaptadores externos.
- Asistente de desarrollo integrado en IDE: con vision BF16 y contexto de codigo, puede analizar capturas de interfaz o diagramas junto con ficheros fuente y proponer cambios coherentes en un flujo conversacional.
- Automatizacion de navegacion y operacion de escritorio: las herramientas browser, computer y ui permiten construir agentes que interactuen con interfaces web y de escritorio en tareas repetitivas de QA o extraccion de datos.
- Atencion al cliente multilingue: el soporte de ingles, chino y multilingue, junto con la alineacion de rechazo calibrada, lo hace adecuado para conversaciones tecnicas de soporte donde los falsos rechazos son costosos.
- Analisis de documentos tecnicos con imagenes: el pipeline image-text-to-text permite procesar manuales, diagramas de arquitectura o capturas de error y responder preguntas tecnicas sobre ellos.
- Despliegue en infraestructura Blackwell para inferencia de baja latencia: la cuantizacion NVFP4 W4A4 reduce el peso a 44 GiB y habilita GEMMs FP4 en Tensor Cores SM100/SM120/SM121 via hanzo-engine, util para servir el modelo con API compatible con OpenAI.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y exec permite integrar el modelo en flujos automatizados de revision de codigo o generacion de tests, siempre que se valide la revision concreta del checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona mediciones preliminares del mecanismo de loop (16 muestras de merge-intervals y 20 tareas de HumanEval+, una semilla) en las que las pasadas 2 y 3 no difirieron de la pasada 1 mas alla del ruido de muestreo. No se aportan cifras de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint NVFP4 ocupa 44 GiB (46,88 GB) en disco; la VRAM necesaria sera al menos del orden del peso mas el estado KV y activaciones, no cuantificado en la informacion disponible.
- GPU recomendadas: NVIDIA Blackwell (SM100, SM120, SM121) para ejecutar los GEMMs FP4 nativos; el modelo esta disenado para Tensor Cores Blackwell.
- Cabe en GPU consumer: no disponible como dato explicito; las arquitecturas SM120/SM121 corresponden a la gama Blackwell consumer, pero no se confirma un modelo concreto ni su VRAM.
- Opciones de despliegue: hanzo-engine (servidor CUDA Blackwell con API compatible con OpenAI, comando hanzo-engine serve -m zenlm/zen7-35b-a3b-nvfp4 --port 36900); runtimes compatibles con ModelOpt; el modelo base dispone de variantes GGUF y MLX 4-bit para otros entornos.
- Latencia y throughput estimados: no disponible.
- Nota de despliegue: con el loop cargado se desactivan los grafos de decodificacion CUDA y se rechaza la captura de hidden-states de draft.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 35B-A3B NVFP4 (este) | 35B totales, ~3B activos (+20B PLE, +2B MTP) | No disponible | NVFP4 (44 GiB) para Blackwell | Apache 2.0 | Hugging Face, hanzo-engine |
| Zen 7 35B-A3B BF16 | 35B totales, ~3B activos | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Zen 7 35B-A3B MLX 4-bit | 35B totales, ~3B activos | No disponible | MLX 4-bit | Apache 2.0 | Hugging Face |
| Zen 7 35B-A3B GGUF | 35B totales, ~3B activos | No disponible | GGUF | Apache 2.0 | Hugging Face |
| Zen 7 Coder 35B-A3B NVFP4 | 35B totales, ~3B activos | No disponible | NVFP4 | Apache 2.0 | Hugging Face |
| Zen 7 Cyber 35B-A3B NVFP4 | 35B totales, ~3B activos | No disponible | NVFP4 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo con modelos de otros autores ni de especificaciones de contexto en la informacion proporcionada.

## Limitaciones y advertencias

- Aviso de revision de procedencia: esta revision precede a la alineacion final de Zen 7; sus expertos enrutados y capas 36-39 son byte-identicos a la release NVFP4 upstream y las ediciones de las capas 24-35 no se han reverificado. No deben atribuirsele los resultados de evaluacion del Zen 7 alineado final.
- El mecanismo de loop es experimental: passes 2 y 3 no mostraron mejora medible en las primeras pruebas y el autor recomienda un estudio mayor con computo igualado antes de usarlo en produccion.
- Requiere hardware Blackwell (SM100/SM120/SM121) para aprovechar la cuantizacion NVFP4; en otras GPUs el checkpoint puede no ser ejecutable o perder la ventaja de los GEMMs FP4.
- Con el loop cargado se desactivan los grafos de decodificacion CUDA y se rechaza la captura de hidden-states de draft, lo que afecta al rendimiento y a la decodificacion especulativa.
- Cobertura de idiomas limitada a ingles, chino y multilingue sin detalle de cuales; el rendimiento en idiomas distintos del ingles y el chino no esta documentado.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fiabilidad.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la revision concreta esta bajo aviso de procedencia, por lo que conviene esperar a la revision cualificada antes de desplegarla en produccion.
- La model card menciona una alineacion de rechazo calibrada para reducir falsos rechazos en cargas tecnicas benignas; no se detallan los limites de seguridad concretos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Modelo base BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Variante GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Zen 7 Coder NVFP4: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Zen 7 Coder MLX 4-bit: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Zen 7 Cyber NVFP4: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Repositorio hanzo-engine: https://github.com/hanzoai/engine
- Perfil de Zen LM en Hugging Face: https://huggingface.co/zenlm
- LinkedIn CEO Antje Worring: https://www.linkedin.com/in/antje-worring/
- LinkedIn Founding CTO Zach Kelling: https://www.linkedin.com/in/zeekay/
