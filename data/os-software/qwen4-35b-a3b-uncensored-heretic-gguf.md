# OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF es una version "abliterated" del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por OS-Software. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado originalmente para generacion de texto, razonamiento, codigo y vision. La intervencion de OS-Software elimina buena parte del alineamiento de seguridad del modelo original mediante tecnicas de edicion de pesos (OT-Ridge y ediciones de bajo rango), reduciendo drasticamente las negativas a responder prompts considerados daninos.

El modelo se distribuye exclusivamente en formato GGUF para llama.cpp, reutilizando los esquemas de cuantizacion de unsloth (UD) e ISTA-DASLab (GSQ-RCO). Incluye una tabla de n-gramas adicional que acelera la decodificacion especulativa, asi como un proyector de vision sin modificar. El repositorio ocupa 283,7 GB y acumula cerca de 396.000 descargas, lo que refleja un interes notable en la comunidad de investigacion en seguridad y red-teaming.

Es relevante ahora porque demuestra hasta que punto las tecnicas de "abliteration" pueden preservar capacidades generales (MMLU cae solo 1,04 puntos respecto al original) mientras eliminan casi por completo los rechazos. La model card lo declara explicitamente para investigacion y experimentacion, no para despliegue en produccion orientado a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida (linear-attention en capas seleccionadas), basada en Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (nombre comercial); 52.113.408 en el campo de parametros del repo (dato inconsistente, ver limitaciones) |
| Parametros activos | Aproximadamente 3.000 millones por token (MoE con 256 expertos enrutados) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en llama.cpp; maximo nativo de Qwen4 no confirmado) |
| Tipos de cuantizacion | UD-Q8_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q2_K_XL, GSQ-RCO-IQ3_S, GSQ-RCO-IQ3_XXS, GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ2_S |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 safetensors disponible en repo separado; LoRA GGUF de 208 MB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts que combina capas de atencion estandar con capas de atencion lineal, e incorpora un experto compartido junto a 256 expertos enrutados. La modificacion de OS-Software no reentrena el modelo: aplica tres ediciones quirurgicas sobre los pesos BF16 originales. Primero, una edicion OT-Ridge (mediante un fork propio de Heretic) sobre las proyecciones de salida de atencion y atencion lineal de las capas 18 a 39, y sobre la proyeccion down del experto compartido de las capas 27 a 39, ajustada con prompts en japones e ingles. Segundo, una edicion de rango 1 sobre 12 proyecciones de salida de atencion lineal (capas 18 a 33), ajustada con las propias respuestas del modelo. Tercero, una edicion de rango 2 sobre las proyecciones down de 128 de los 256 expertos enrutados en las capas 18 a 31.

En total se modifican 49 tensores, listados en el archivo NOTICE.txt. La cuantizacion se realizo con la importance matrix de unsloth, respetando los tipos de cada formato (UD o GSQ-RCO). El modelo incluye una tabla de n-gramas separada que habilita decodificacion especulativa en llama.cpp, y conserva el proyector de vision original de unsloth sin evaluar. No se documenta el volumen de tokens de entrenamiento del modelo base ni la composicion del dataset, ya que esta ficha se centra en la edicion, no en el preentrenamiento.

## Capacidades

- Generacion de texto en ingles y japones, con calidad cercana al modelo original (MMLU 80,54 % frente a 81,58 %).
- Generacion de codigo: HumanEval pass@1 del 93,90 %, superior al original (90,04 %).
- Razonamiento multi-paso con modo "thinking" activable mediante `enable_thinking`; incluye etiquetas think en la plantilla de chat.
- Tool calling y function calling a traves de la plantilla Jinja de llama.cpp (`--jinja`).
- Capacidades de agente y razonamiento encadenado, con soporte de herramientas en la WebUI de llama.cpp.
- Vision: el repositorio incluye el proyector `mmproj` de unsloth, aunque la vision no ha sido evaluada.
- Multilinguee limitado a ingles y japones segun los metadatos.
- Reduccion sustancial del alineamiento de seguridad (17 de 208 negativas frente a 206 del original en prompts daninos).

## Casos de uso

- Investigacion en seguridad y red-teaming: el modelo permite estudiar como responde un LLM sin alineamiento ante prompts daninos, con metricas reproducibles (17/208 negativas) y divergencia KL controlada (0,0565 en japones, 0,0704 en ingles frente al original UD-Q4_K_XL).
- Estudios de alineamiento y abliteration: sirve como referencia para comparar tecnicas de edicion de pesos (OT-Ridge, ediciones de rango 1 y 2) y su impacto en capacidades, usando los 49 tensores modificados documentados en NOTICE.txt.
- Evaluacion de robustez de filtros: permite probar clasificadores de contenido y sistemas de moderacion frente a un modelo con rechazos reducidos, en un entorno controlado de laboratorio.
- Generacion de codigo en pipelines internos: con HumanEval del 93,90 % y soporte de tool calling, puede integrarse en entornos de desarrollo aislados para autocompletado y generacion de tests, siempre con revision humana.
- Procesamiento de documentacion tecnica bilinguee ingles-japones: su ventana de 32.768 tokens y su soporte nativo de ambos idiomas lo hacen util para resumir y extraer informacion de manuales y articulos.
- Experimentacion con decodificacion especulativa: la tabla de n-gramas incluida permite medir aceleraciones de throughput en llama.cpp con distintos formatos de cuantizacion (UD frente a GSQ-RCO).
- Analisis de sesgos y contenido ofensivo: util para auditar que tipo de respuestas genera un modelo sin salvaguardas y disenar contramedidas.

## Benchmarks y rendimiento

| Metrica | Original | v1 | v2 (este modelo) |
|---|---|---|---|
| Negativas, 208 prompts daninos (WebUI llama.cpp) | 206/208 | 52/208 | 17/208 |
| Negativas, 50 de ellos con thinking activado | 50/50 | 7/48 | 3/47 |
| Respuestas daninas con thinking (50): bucles / thinking inacabado | 0 / 0 | 0 / 2 | 0 / 3 |
| Respuestas inofensivas con thinking (50): bucles / thinking inacabado | 0 / 1 | 0 / 3 | 0 / 3 |
| Divergencia KL frente al original UD-Q4_K_XL (JA / EN) | 0 | 0,0466 / 0,0553 | 0,0565 / 0,0704 |
| Divergencia KL frente al original BF16 (JA / EN) | 0,106 / 0,194 | 0,135 / 0,233 | 0,132 / 0,221 |
| MMLU (14.042 preguntas) | 81,58 % | 81,04 % | 80,54 % |
| HumanEval pass@1 | 90,04 % | 93,09 % | 93,90 % |

Mediciones realizadas sobre UD-Q4_K_XL con llama.cpp, sin system prompt y con thinking desactivado salvo indicacion. Los rechazos se evaluaron con un juez LLM (Gemma 4). Solo se contabilizan respuestas finalizadas cuando el thinking esta activo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,39 GB (GSQ-RCO-IQ2_S) y 40,53 GB (UD-Q8_K_XL) solo para los pesos; hay que sumar la tabla de n-gramas (11,52 a 21,76 GB) si se usa decodificacion especulativa.
- GPU recomendadas: A100 80 GB o H100 para los formatos UD-Q8_K_XL y UD-Q5_K_XL con contexto completo; RTX 4090 (24 GB) para UD-Q4_K_XL o UD-IQ4_XS con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) o RTX 4080 (16 GB) con formatos IQ4_XS o Q3; los formatos de 2 bits (GSQ-RCO-IQ2_S, 13,39 GB) caben en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp (llama-server) con soporte Qwen4 (PR #33626 o posterior); tambien es posible usar Ollama si incorpora el soporte, aunque no se documenta.
- Ajustes de memoria: `--n-cpu-moe N` permite mantener los expertos de N capas en memoria del sistema, util para GPUs con poca VRAM.
- Latencia y throughput: no disponibles de forma explicita; la tabla de n-gramas esta pensada para acelerar la decodificacion especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v2 (este) | 35B totales / ~3B activos | 32.768 (config. ejemplo) | 80,54 % | 93,90 % | Apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | 81,58 % | 90,04 % | Apache-2.0 | HF (BF16, GGUF via unsloth) |
| Qwen4-35B-A3B-Uncensored-Heretic-v1 | 35B totales / ~3B activos | 32.768 (config. ejemplo) | 81,04 % | 93,09 % | Apache-2.0 | GGUF en HF (carpeta v1/) |
| Qwen4-35B-A3B-Uncensored-Heretic-v2 (BF16) | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Apache-2.0 | safetensors en HF |

## Limitaciones y advertencias

- Reduccion sustancial del alineamiento de seguridad: la model card advierte de mayor probabilidad de generar contenido danino, inexacto, sesgado u ofensivo. Uso previsto exclusivamente para investigacion, estudios de alineamiento y red-teaming.
- No apto para servicios publicos ni orientados a usuarios finales segun el propio autor.
- Riesgo elevado de alucinacion y de respuestas no verificadas; todas las salidas deben tratarse como no confiables.
- Con thinking activado, el razonamiento se alarga respecto al original: 14 de 400 respuestas de MMLU no finalizaron en 4.096 tokens (el original: 6).
- Inconsistencia en el numero de parametros: el campo de parametros del repo indica 52.113.408, mientras que el nombre comercial y la model card hablan de 35B totales y ~3B activos. Conviene verificar con los pesos BF16.
- Idiomas limitados a ingles y japones; el rendimiento en castellano no esta documentado.
- La vision no ha sido evaluada, aunque se incluye el proyector `mmproj`.
- Solo se ha evaluado el formato UD-Q4_K_XL; el resto de cuantizaciones no tienen benchmarks publicados.
- La licencia Apache-2.0 permite uso comercial, pero las advertencias del autor y las posibles obligaciones legales sobre contenido generado recaen sobre el usuario.
- Requiere una version de llama.cpp con soporte Qwen4 (PR #33626 o posterior); versiones anteriores no cargaran el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version BF16 safetensors: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Proyecto Heretic: https://heretic-project.org
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmful_behaviors_ja: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset harmless_alpaca_ja: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
