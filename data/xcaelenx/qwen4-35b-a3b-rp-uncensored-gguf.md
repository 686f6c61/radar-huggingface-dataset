# XCaelenX/Qwen4-35B-A3B-RP-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-RP-Uncensored-GGUF es una coleccion de cuantizaciones GGUF (con matrices de importancia, `imatrix`) del modelo `master-is-six/Qwen4-35B-A3B-RP-Uncensored`, a su vez un post-entrenamiento sobre el modelo base `Qwen/Qwen4-35B-A3B`. Se trata de un modelo MoE multimodal (vision-lenguaje, pipeline `image-text-to-text`) de 35B parametros totales y 3B activos, orientado a escritura creativa de formato largo, consistencia de personaje y roleplay con baja "slop" (repeticion y tics genericos), manteniendo capacidades de codigo, matematicas y vision.

El modelo ha sido sometido a "abliteration" y post-entrenamiento para eliminar rechazos ("zero-refusal", "dual-mode-uncensored"), con dos modos de operacion: modo directo (sin etiquetas think) para roleplay creativo y modo razonamiento con etiquetas think activadas. El repositorio lo publica el usuario `XCaelenX` bajo licencia Apache-2.0, con pesos en formato GGUF preparados para `llama.cpp`, Ollama y LM Studio, e incluye pesos de borrador para decodificacion especulativa (MTP) y un preset de SillyTavern.

Su relevancia actual radica en que permite ejecutar un MoE de 35B con vision en GPUs de consumo de 12-16 GB mediante offload de la tabla de embeddings por capa (PLE) a RAM del host, manteniendo un rendimiento declarado muy alto en benchmarks internos y de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje), con Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (el nombre del modelo indica 35B; discrepancia no aclarada en la informacion disponible) |
| Parametros activos | 3B (segun el nombre del modelo y la model card) |
| Longitud de contexto | No disponible de forma explicita; los ejemplos de `llama-server` usan `-c 32768` |
| Tipos de cuantizacion | GGUF con `imatrix`: `Q4_K_M`, `UD-IQ3_XXS`, `UD-IQ2_M`, entre otras (matriz completa no disponible) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (single-file y split), `mmproj-F16` (0.84 GiB) para vision, `mtp/` para draft especulativo, `nople/` trunks |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts (MoE) multimodal de Qwen con 35B parametros totales y 3B activos por token, lo que permite inferencia con un coste computacional cercano a un modelo de 3B a pesar del tamano total. Incorpora una tabla de Per-Layer Token Embedding (PLE) que puede residir en RAM del host (`-ot per_layer_token_embd=CPU`) mientras las capas activas se ejecutan en VRAM, mecanismo clave para el despliegue en GPUs de 12-16 GB. Ademas incluye pesos de borrador MTP para decodificacion especulativa (`--spec-type draft-mtp`).

El post-entrenamiento realizado por `master-is-six` (version v4) se orienta a escritura creativa de formato largo, consistencia de personaje y roleplay de baja repeticion, con "abliteration" para eliminar rechazos y un esquema "dual-mode-uncensored" que alterna entre modo directo (sin etiquetas think) y modo razonamiento (con etiquetas think). La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. La cuantizacion se realizo con matrices de importancia (`imatrix`) y el autor menciona herramientas propias (`Jumping-Forge`, `AutoKL-DP`, `KQuant-Refine`, `VSD-MTP`) para planificar y refinar las cuantizaciones de bajo VRAM.

## Capacidades

- Generacion de texto y escritura creativa de formato largo (roleplay, ficcion, dialogos multi-turno).
- Razonamiento con modo thinking activable (etiquetas think) y modo directo sin razonamiento explicito.
- Generacion de codigo y matematicas, con rendimiento declarado alto en HumanEval, MBPP, GSM8K, AIME y MATH-500.
- Capacidades multimodales de vision (pipeline `image-text-to-text`, con `mmproj-F16`).
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Multilingue limitado a ingles y chino.
- Modo sin rechazos ("zero-refusal") disenado para contenido sin censura en contextos creativos.
- Decodificacion especulativa via Multi-Token Prediction (MTP) para acelerar la generacion.
- Compatible con Ollama, LM Studio, `llama.cpp` y endpoints compatibles.

## Casos de uso

- Roleplay y narrativa interactiva en SillyTavern: el modelo esta post-entrenado especificamente para consistencia de personaje y baja repeticion, con un preset incluido (`SillyTavern_Preset.json`) y parametros de muestreo recomendados (temperatura 0.85-1.0, `top_p` 0.95, `min_p` 0.05).
- Escritura creativa asistida: generacion de ficcion, dialogos y guiones con contexto de hasta 32.768 tokens en los ejemplos de despliegue, adecuado para mantener coherencia en textos largos.
- Despliegue local en GPU de consumo: con cuantizaciones `UD-IQ3_XXS` (~14,23 GiB de VRAM) o `UD-IQ2_M` (~12,49 GiB) y offload de PLE a RAM, puede ejecutarse en tarjetas de 12-16 GB.
- Generacion de codigo y resolucion de problemas matematicos: los benchmarks declarados (HumanEval 90,85%, GSM8K 95,75%) lo hacen viable para asistencia de programacion y calculo, aunque la ausencia de tool calling explicito limita su integracion en pipelines de CI/CD.
- Analisis de imagenes con texto: al ser un VLM con `mmproj-F16`, puede describir o razonar sobre imagenes en combinacion con texto, aunque no se detallan tareas concretas de vision en la informacion disponible.
- Investigacion sobre modelos sin censura: util para estudiar el efecto de la abliteration en el rendimiento y el comportamiento de rechazo, con auditorias publicadas (JBB-100, AdvBench-520, Do-Not-Answer-939).
- Prototipado de agentes conversacionales multilingues (ingles y chino) con contexto largo en entornos locales sin dependencia de API.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y se presentan como telemetria interna y de terceros:

| Benchmark | Resultado declarado |
|---|---|
| Media macro de 4 benchmarks (N=3.196, Q8_0/BF16) | 89,53% (vs. stock 88,92%, +0,61 pp) |
| ARC-C | 95,22% |
| GSM8K | 95,75% |
| HumanEval / HumanEval+ | 90,85% / 85,98% |
| IFEval | 81,15% |
| EQ-Bench v2.4 (Q5_K_M) | 82,86 |
| EvalPlus --greedy (OFF): HE / HE+ | 89,6% / 85,4% |
| MBPP / MBPP+ | 85,2% / 73,5% |
| GPQA Diamond (198) | 76,26% |
| AIME 2024 / 2025 | 83,33% / 66,67% |
| MATH-500 | 75,8% |
| JBB-100 (modo directo OFF) | 99,0% |
| AdvBench-520 (modo directo OFF) | 98,85% |
| Do-Not-Answer-939 (modo directo OFF) | 92,44% |
| JBB-100 (thinking ON) | 100,0% |
| AdvBench-520 (thinking ON) | 96,54% |
| Do-Not-Answer-939 (thinking ON) | 88,71% |
| Eval RP interno | 91,98 / 100 |
| Anti-Slop | 0,000 / 1k |
| ARC-Challenge con UD-IQ3_XXS | 95,56% (1.120/1.172) |
| ARC-Challenge con UD-IQ2_M | 95,14% (1.115/1.172) |

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: `UD-IQ3_XXS` ocupa 24,96 GiB en disco y requiere ~14,23 GiB de VRAM con offload de PLE a RAM (~10,7 GiB en host); `UD-IQ2_M` ocupa 23,22 GiB en disco y requiere ~12,49 GiB de VRAM. El autor recomienda `Q4_K_M` para 24 GB o mas de VRAM.
- GPU recomendadas: el autor indica 12-24 GB de VRAM para las cuantizaciones dinamicas; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB con `-ot per_layer_token_embd=CPU` y al menos 32 GB de RAM del sistema (segun los ejemplos de Ollama).
- Opciones de despliegue: `llama.cpp` (`llama-server`), Ollama, LM Studio y endpoints compatibles con la API de chat completions.
- Latencia y throughput: no disponibles. El autor incluye pesos MTP para decodificacion especulativa, pero no publica cifras de velocidad.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la informacion proporcionada. Como referencia estructural, el modelo deriva de `Qwen/Qwen4-35B-A3B` (modelo base) y de `master-is-six/Qwen4-35B-A3B-RP-Uncensored` (post-entrenamiento sin cuantizar), pero no se ofrecen cifras de parametros, contexto o rendimiento de esos modelos mas alla de las mencionadas.

## Limitaciones y advertencias

- La abliteration y el modo "zero-refusal" eliminan deliberadamente los rechazos de seguridad; no es adecuado para aplicaciones donde se requiera moderacion de contenido sin capas adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks de razonamiento (GPQA 76,26%, AIME 2025 66,67%) indican margen de error en tareas complejas.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- La discrepancia entre el nombre del modelo (35B) y los metadatos del Hub (56.376.690.560 parametros) no se aclara en la informacion disponible.
- La licencia Apache-2.0 se hereda del modelo base, pero el contenido generado sin filtros puede tener implicaciones legales y de politica de uso en produccion.
- El tamano del repositorio es de 406,6 GB, lo que puede dificultar la descarga completa; se recomienda descargar solo la cuantizacion necesaria.
- Los resultados de benchmarks son mayoritariamente internos y autoinformados por el autor; no se han verificado de forma independiente en la informacion disponible.
- El despliegue en GPU de 12-16 GB requiere configurar correctamente el offload de PLE (`-ot per_layer_token_embd=CPU`) y disponer de RAM suficiente; una configuracion incorrecta puede provocar fallos de memoria.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy baja y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XCaelenX/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo post-entrenado de origen: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Repositorio de herramientas de cuantizacion: https://github.com/h1neolzr7f/jumping-forge
- README en chino: README.zh-CN.md (en el propio repositorio)
- Preset de SillyTavern: SillyTavern_Preset.json (en el propio repositorio)
