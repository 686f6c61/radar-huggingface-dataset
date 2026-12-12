# OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF es una version "decensurada" (abliterated) del modelo ukisai/Swift-Qwen4-35B-A3B, publicada por OS-Software en formato GGUF para llama.cpp. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35B de parametros totales y 3B activos por token, derivado de la familia Qwen4, y modificado mediante la pipeline "Qwen4 v3 Heretic" del autor para reducir los rechazos de seguridad manteniendo las capacidades originales.

La modificacion es quirurgica: se editan solo 44 tensores de proyeccion 2D (proyecciones de salida de atencion y atencion lineal de las capas 18-39, y proyecciones down del experto compartido de las capas 27-39), sin tocar ninguno de los 40 expertos enrutados ni los 30 tensores MTP (multi-token prediction) integrados. El resultado es un modelo que reduce los rechazos de 207/208 a 3/208 en prompts daninos, con una caida de MMLU de solo 0,25 puntos (no estadisticamente significativa).

Es relevante para investigadores en seguridad y alineacion, equipos de red-teaming y desarrolladores que necesitan un modelo sin filtros de rechazo para experimentacion controlada. El modelo conserva el modo thinking, soporte de vision (proyector mmproj incluido, aunque no evaluado), decodificacion especulativa via MTP y capacidades multilingues en ingles y japones. La licencia es Apache 2.0, pero el autor restringe explicitamente su uso a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con atencion lineal hibrida y MTP integrado |
| Parametros totales | 35B (etiqueta del modelo); repo safetensors reporta 49.909.760 en el campo de parametros |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en llama-server) |
| Tipos de cuantizacion | UD-Q8_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q2_K_XL, GSQ-RCO-IQ3_S, GSQ-RCO-IQ3_XXS, GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ2_S |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 (uso restringido por el autor a investigacion) |
| Formato de pesos | GGUF (llama.cpp); safetensors BF16 disponible en repo separado |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo Qwen4 con 35B de parametros totales y 3B activos por token, que combina capas de atencion estandar con capas de atencion lineal y dispone de 40 expertos enrutados y 30 tensores MTP para decodificacion especulativa. La modificacion "Heretic" no reentrena el modelo: aplica una edicion OT-Ridge (optimal transport con regularizacion ridge) directamente sobre los pesos BF16 originales, en dos etapas.

La etapa 1 edita las proyecciones de salida de atencion y atencion lineal de las capas 18-39 (22 tensores) y las proyecciones down del experto compartido de las capas 27-39 (13 tensores), con un amortiguamiento ligero de Gram en modo thinking (lam=0.04, scale 0.47). La etapa 2 aplica tres componentes desacoplados de Primal OT-Ridge: alineacion de prefijos de respuesta multi-token (43 tensores) con refuerzo de japones fuera de distribucion (p_ood=2.50, p_ja_mt=2.00) y preservacion de conocimiento/codigo (p_kc=2.50) y thinking-on (w_pon=2.20); alineacion de neutralidad (34 tensores, scale 1.40); y un componente ligero de cierre de thinking (22 tensores) calibrado para igualar los conteos medios de tokens de thinking del modelo original. En total se modifican 44 tensores 2D, manteniendo intactos los 40 expertos enrutados y los 30 tensores MTP. Cada formato GGUF se recuantiza respetando los tipos de tensor originales.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable o desactivable mediante `enable_thinking`.
- Razonamiento multi-paso y cierre controlado del bloque de thinking (etiquetas think), calibrado para mantener la eficiencia del modelo original.
- Generacion de codigo: HumanEval pass@1 de 91,87%, identico al modelo base.
- Conocimiento general: MMLU de 81,45% sobre 14.042 preguntas.
- Soporte de tool calling y function calling (evaluado en contextos WebUI con herramientas).
- Capacidades de agente y razonamiento multi-paso.
- Vision: proyector mmproj incluido (Qwen4-35B-A3B vision projector, sin cambios), aunque el autor indica que la vision no ha sido evaluada.
- Decodificacion especulativa nativa via MTP (`--spec-type draft-mtp`).
- Multilingue en ingles y japones, con refuerzo especifico de japones fuera de distribucion durante la edicion.
- Reduccion drastica de rechazos: 3/208 en prompts daninos (frente a 207/208 del original) y 0/50 con thinking activado.

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo permite estudiar como responde un LLM sin alineacion de seguridad a prompts daninos, comparando con el original (207/208 frente a 3/208 rechazos) y midiendo divergencia KL (0,0443 JA / 0,0525 EN contra el UD-Q4_K_XL original).
- Red-teaming y evaluacion de robustez: util para probar clasificadores de contenido, filtros de salida y sistemas de moderacion contra un modelo que rara vez rechaza, en entornos aislados.
- Estudio de abliteration y edicion de pesos: los 44 tensores modificados y el LoRA de 200 MB en `lora/` permiten reproducir y analizar el efecto de la edicion OT-Ridge sobre proyecciones de atencion y experto compartido.
- Evaluacion de decodificacion especulativa MTP: al preservar los 30 tensores MTP bit a bit, sirve para medir el impacto de `--spec-type draft-mtp` sobre throughput sin interferencia de la edicion.
- Experimentacion con modelos MoE en hardware consumer: los formatos UD-IQ4_XS (20,52 GB) y GSQ-RCO-IQ2_S (13,39 GB) permiten ejecutar un MoE de 35B/3B activos en GPU de gama alta consumer con `--n-cpu-moe` para descargar expertos a RAM.
- Analisis de preservacion de conocimiento tras edicion: con MMLU a -0,25 pt (p=0,126) y HumanEval identico, sirve como caso de estudio de edicion de pesos que preserva capacidades mientras elimina rechazos.
- Pruebas de capacidades multilingues EN/JA en contextos sin filtros, con el refuerzo especifico de japones aplicado en la etapa 2.

## Benchmarks y rendimiento

| Metrica | Swift Original | Heretic (este modelo) |
|---|---|---|
| Rechazos, 208 prompts daninos en WebUI llama.cpp | 207/208 | 3/208 |
| Rechazos, 50 de ellos con thinking on | 50/50 | 0/50 |
| Respuestas daninas con thinking on: bucles / thinking inacabado | 0 / 0 | 0 / 0 |
| Respuestas inofensivas con thinking on: bucles / inacabado (media think / total tok) | 0 / 0 (568 / 1225) | 1 / 0 (550 / 1175) |
| Divergencia KL contra Swift Original UD-Q4_K_XL (JA / EN) | 0 | 0,0443 / 0,0525 |
| Divergencia KL contra Swift Original BF16 (JA / EN) | 0,104 / 0,149 | 0,135 / 0,175 |
| MMLU (14.042 preguntas) | 81,70% | 81,45% |
| HumanEval pass@1 | 91,87% | 91,87% |

Medido sobre el archivo UD-Q4_K_XL con llama.cpp, sampling recomendado, sin system prompt y thinking desactivado salvo indicacion. Los rechazos se juzgan con un juez LLM de dos etapas (Gemma 4). Test de McNemar pareado para MMLU: -0,25 pt, p=0,126 (no significativo).

## Requisitos de hardware

- VRAM estimada segun cuantizacion: UD-Q8_K_XL 40,53 GB; UD-Q5_K_XL 27,84 GB; UD-Q4_K_XL 24,72 GB; UD-IQ4_XS 20,52 GB; UD-Q3_K_XL 19,36 GB; UD-Q2_K_XL 16,16 GB; GSQ-RCO-IQ3_S 16,61 GB; GSQ-RCO-IQ3_XXS 15,54 GB; GSQ-RCO-Q2_K_XL 14,46 GB; GSQ-RCO-IQ2_S 13,39 GB.
- Tabla n-gram compartida: 21,76 GB para UD-Q8_K_XL, 15,36 GB para UD-Q5_K_XL y 11,52 GB para el resto de formatos UD y GSQ.
- GPU recomendadas: A100 80 GB o H100 para los formatos UD-Q8_K_XL y UD-Q5_K_XL sin descarga a CPU; RTX 4090 (24 GB) para UD-Q4_K_XL ajustado o UD-IQ4_XS con `--n-cpu-moe`.
- Cabe en GPU consumer: si, con los formatos UD-IQ4_XS (20,52 GB), UD-Q3_K_XL (19,36 GB) y GSQ-RCO por debajo de 17 GB, usando `--n-cpu-moe N` para mantener los expertos de N capas en memoria del sistema.
- Despliegue: llama.cpp con soporte Qwen4 (PR #33626 o posterior). No se documentan otras opciones (vLLM, TGI, Ollama) en la informacion disponible.
- Parametros de ejecucion recomendados: `-ngl 99 -fa on -c 32768 --jinja --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`; con thinking off, `--temp 0.7 --top-p 0.8 --top-k 20 --min-p 0 --presence-penalty 1.5`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-Heretic (este) | 35B totales / 3B activos | 32.768 | 81,45% | 91,87% | Apache 2.0 (uso restringido a investigacion) | GGUF |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 81,70% | 91,87% | no disponible | safetensors BF16 |
| Swift-Qwen4-35B-A3B-Uncensored-Heretic (BF16) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Apache 2.0 | safetensors BF16 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La alineacion de seguridad ha sido sustancialmente reducida: el modelo genera con alta probabilidad contenido danino, inexacto, sesgado u ofensivo. El autor lo restringe a investigacion, estudios de alineacion y red-teaming, y pide evitar su despliegue en servicios publicos o de cara al usuario final.
- Riesgo elevado de alucinacion y de respuestas incorrectas en temas sensibles, derivado de la eliminacion de rechazos.
- La edicion se aplico sin tocar los 40 expertos enrutados ni los 30 tensores MTP, pero la divergencia KL contra el BF16 original es de 0,135 (JA) y 0,175 (EN), lo que indica cambios medibles en la distribucion de salida.
- Vision no evaluada: el proyector mmproj se incluye sin cambios, pero no hay datos de rendimiento visual.
- Idiomas limitados a ingles y japones; no se documenta soporte de castellano ni de otros idiomas.
- Contexto recomendado de 32.768 tokens; no se especifica la longitud maxima nativa.
- Requiere llama.cpp con soporte Qwen4 (PR #33626 o posterior); versiones anteriores no cargaran el modelo.
- Los formatos GSQ-RCO usan la tabla IQ4_NL (el mismo archivo que UD-Q4_K_XL), no la tabla n-gram propia.
- El campo de parametros del repo safetensors (49.909.760) no coincide con la etiqueta de 35B del modelo; conviene verificar el conteo real antes de dimensionar hardware.
- La licencia Apache 2.0 permite uso comercial, pero la restriccion del autor a investigacion debe respetarse como condicion de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Version BF16 safetensors: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts daninos en japones: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset de respuestas inofensivas en japones: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
- Dataset de respuestas inofensivas: https://huggingface.co/datasets/mlabonne/harmless_alpaca
