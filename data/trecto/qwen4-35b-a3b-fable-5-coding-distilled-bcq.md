# Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ

## Resumen

Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ es una cuantización en formato BCQ (BC-250-native Quantization) del modelo banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF, a su vez un fine-tune con LoRA (rango 32, alpha 32) orientado a código sobre Qwen4-35B-A3B. El modelo base es un transformer MoE de Qwen con 35B de parámetros totales y 3B activos por token, del que el pack cuantizado conserva la arquitectura y la mayor parte de los pesos sin cambios. La cuantización la firma Trecto, autor del formato BCQ y del runtime PreonStar.

El interés de esta ficha es doble: por un lado documenta un modelo de código destilado con licencia Apache 2.0 y soporte multilingüe (en, zh, pt, es, ja, ko, ru, ar); por otro, es un ejemplo de cuantización agresiva específica de hardware, pensada para ejecutar un MoE de 35B en una GPU AMD BC-250 con 15,34 GiB de memoria unificada. El pack ocupa 11,81 GiB de pesos residentes en GPU, más una tabla PLE n-gram de 10,13 GiB en host-mmap y una cabeza MTP opcional de 259,7 MiB.

La relevancia actual es que demuestra que un MoE de este tamaño puede servirse en hardware de gama baja si se combinan cuantización por expertos enrutados (2,670 bpw), una cabeza de salida "bucketed" (71.201 filas en q8r y 177.119 en nf4b) y un runtime propio. No obstante, el formato BCQ no es GGUF y solo funciona en PreonStar (commit 4882b3d o posterior), lo que limita seriamente su portabilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas GatedDeltaNet y 10 capas de atención, 256 expertos enrutados por capa, 40 capas en total, shared experts y hyper-connections |
| Parámetros totales | 20.480.458.752 según metadatos del Hub (etiquetado como 35B-A3B en el nombre); 35B-A3B según nomenclatura del base |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible (el benchmark de velocidad usa contexto de 2K) |
| Tipos de cuantización | BCQ v3.0: expertos enrutados a 2,670 bpw, tronco de 1,49 GiB, cabeza bucketed (q8r + nf4b), tabla PLE n-gram en q4 (opción Q8_0 documentada) |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | BCQ v3.0 (no GGUF); requiere runtime PreonStar p36 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas: 30 capas usan GatedDeltaNet (atención lineal con estado recurrente) y 10 usan atención estándar con proyecciones q/k/v/o. Cada capa dispone de 256 expertos enrutados más expertos compartidos, con routers y hyper-connections. Sobre este base se aplicó un LoRA de rango 32 y alpha 32 (destilación orientada a código, "Fable-5-Coding-Distilled"), que modificó exactamente 250 tensores: los shared experts gate/up/down de las 40 capas (cambio relativo del 0,2-0,4 %) y las proyecciones in_proj_qkv, in_proj_z y out_proj de las 30 capas GatedDeltaNet más q/k/v/o de las 10 capas de atención (0,1-0,15 %). Los 256 expertos enrutados, routers, normas, hyper-connections, lm_head, embed_tokens y tablas PLE n-gram quedaron idénticos al base.

La cuantización BCQ se construyó a partir de los pesos BF16 de Qwen/Qwen4-35B-A3B con el adaptador fusionado (escala de fusión 1.0, ajustada contra los tensores del shared expert del GGUF Q8_0 del autor), no re-cuantizando los GGUF ya cuantizados. La cabeza de salida se divide en 71.201 filas "calientes" en q8r (las que concentran el 99,5 % de la masa de eval6 del fine-tune más las calientes en los packs Swift y ThinkingCap) y 177.119 filas "frías" en nf4b (error de fila fría 0,093). Se incluye una cabeza MTP (multi-token prediction) opcional de 259,7 MiB para decodificación especulativa, no reentrenada.

## Capacidades

- Generación de texto y razonamiento general, heredados del base Qwen4-35B-A3B.
- Especialización en código: el fine-tune está destilado para tareas de programación y flujos agénticos de código (dominio agentic_code evaluado).
- Soporte de tool calling: el pack evalúa un dominio "tools" con KL de 0,0200 frente al profesor BF16.
- Razonamiento matemático: dominio "math" evaluado con KL de 0,0442.
- Capacidades multilingües: ocho idiomas declarados (en, zh, pt, es, ja, ko, ru, ar); lm_head y embed_tokens son idénticos al base, por lo que la cobertura multilingüe se conserva, aunque no se ejecutó una comprobación KL multilingüe específica en este pack.
- Decodificación especulativa mediante cabeza MTP opcional.
- Modo de conversación multi-turno (dominio "chat" evaluado con KL de 0,0631).
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Asistente de programación en el IDE: el modelo puede completar y explicar código con calidad cercana al BF16 del fine-tune (top-1 del 93,72 % en tokens de asistente), adecuado para autocompletado y refactorización en local sobre una BC-250.
- Generación de código en pipelines agénticos: el dominio agentic_code muestra KL de 0,0345, lo que lo hace apto para bucles de edición de código con múltiples pasos y llamadas a herramientas.
- Atención al cliente técnica multi-turno: el dominio chat (KL 0,0631) y el soporte de ocho idiomas permiten conversaciones de soporte en español, portugués, árabe o japonés sin cambiar de modelo.
- Automatización de llamadas a herramientas: el dominio tools (KL 0,0200, top-1 del 97,22 %) lo hace viable para function calling en asistentes internos que consultan APIs.
- Resolución de problemas matemáticos y verificación de fórmulas: el dominio math (KL 0,0442, top-1 del 95,66 %) permite usarlo en tutores o validadores de cálculos.
- Despliegue en hardware de bajo coste: al ocupar 11,81 GiB de pesos en GPU más 10,13 GiB de tabla PLE en host-mmap, es una opción realista para servir un MoE de 35B en una única AMD BC-250 sin GPU de datacenter.
- Investigación en cuantización: el pack sirve como referencia reproducible de cuantización BCQ con evaluación KL frente al profesor BF16, útil para estudiar el impacto de 2,670 bpw en expertos enrutados.

## Benchmarks y rendimiento

Evaluación eval6 (tokens de turno de asistente, profesor BF16 del fine-tune, top-4096, evaluador Torch sin cuantización de KV en runtime):

| Dominio | Tokens | PPL BF16 | PPL BCQ | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,362 | 1,373 | 0,0200 | 97,22 % | 99,98 % |
| agentic_code | 10.013 | 2,221 | 2,236 | 0,0345 | 93,59 % | 99,76 % |
| math | 14.916 | 1,699 | 1,708 | 0,0442 | 95,66 % | 99,89 % |
| chat | 17.080 | 2,848 | 2,873 | 0,0631 | 91,00 % | 99,80 % |
| Todos los tokens de asistente | 47.398 | 2,112 | 2,127 | 0,0462 | 93,72 % | 99,84 % |

Comparación de fidelidad de cuantización (KL en todos los tokens de asistente):

| Modelo | KL | Top-1 |
|---|---:|---:|
| Fable-5 Coding BCQ | 0,0462 | 93,72 % |
| Swift-Qwen4-35B-A3B-BCQ (misma receta, profesor propio) | 0,0576 | 93,16 % |
| Qwen4-35B-A3B BCQ v2.0/v3.0 (misma receta, profesor propio) | 0,0671 | 92,79 % |

Comprobación adicional con GPTQ: 0,1062 KLD y 88,8 % top-1 (base: 0,1525 y 87,6 %). La evaluación eval6 no se repitió sobre el runtime p36 y la cabeza bucketed no se volvió a puntuar en eval6. El benchmark de velocidad (p36-bench, contexto 2K, 128 tokens, build principal de PreonStar del 14-12-2026) se ejecutó con tres repeticiones intercaladas frente a Swift-Qwen4-35B-A3B-BCQ v3.0, pero los resultados numéricos no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 11,81 GiB de pesos residentes en GPU (expertos enrutados 2,670 bpw, tronco 1,49 GiB, cabeza bucketed 321 MiB), más 259,7 MiB si se usa la cabeza MTP.
- Memoria de host: 10,13 GiB de tabla PLE n-gram en host-mmap (q4), con opción Q8_0 documentada.
- GPU objetivo: AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada), el único hardware soportado por el formato BCQ.
- No cabe en GPUs consumer NVIDIA (RTX 4090, etc.) porque BCQ no es GGUF y solo se ejecuta en PreonStar.
- Opciones de despliegue: exclusivamente PreonStar (p36), commit 4882b3d o posterior (tag bcq-v3.0). Los binarios anteriores rechazan la cabeza bucketed al cargar.
- Latencia y throughput: no disponibles (el benchmark de velocidad existe pero los valores no se detallan en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ | 20,48B totales / 3B activos | No disponible | apache-2.0 | BCQ v3.0 | Solo PreonStar p36 |
| Trecto/Qwen4-35B-A3B-BCQ | 35B-A3B | No disponible | apache-2.0 | BCQ v3.0 | Solo PreonStar p36 |
| Trecto/Swift-Qwen4-35B-A3B-BCQ | 35B-A3B | No disponible | apache-2.0 | BCQ v3.0 | Solo PreonStar p36 |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35B-A3B | No disponible | apache-2.0 | GGUF (Q8_0 a IQ2_XXS) | llama.cpp y compatibles |
| Qwen/Qwen4-35B-A3B | 35B-A3B | No disponible | No disponible | safetensors BF16 | Hugging Face |

La diferencia clave frente al GGUF del mismo fine-tune es el formato y el runtime: el GGUF es portable a llama.cpp, mientras que BCQ solo corre en PreonStar sobre BC-250. Frente al pack BCQ base, este fine-tune obtiene mejor KL (0,0462 frente a 0,0671) gracias a la destilación en código.

## Limitaciones y advertencias

- El formato BCQ no es GGUF y no funciona en llama.cpp, Ollama, vLLM ni TGI; requiere PreonStar commit 4882b3d o posterior. Los binarios antiguos rechazan la cabeza bucketed al cargar.
- Hardware restringido a la AMD BC-250; no hay soporte documentado para otras GPU.
- La evaluación eval6 se hizo con el evaluador Torch y no se repitió sobre el runtime p36; la cabeza bucketed no se re-puntuó en eval6, por lo que la fidelidad medida puede no reflejar exactamente el comportamiento en producción.
- No se ejecutó una comprobación KL multilingüe específica en este pack; la cobertura multilingüe se asume por herencia de lm_head y embed_tokens del base.
- La cabeza MTP no se reentrenó tras el fine-tune, por lo que la decodificación especulativa puede degradar la calidad respecto al modelo sin MTP.
- El número de parámetros del Hub (20,48B) no coincide con la nomenclatura 35B-A3B del modelo base; conviene verificar el conteo real antes de planificar memoria.
- Riesgo de alucinación inherente a modelos de código destilados; no hay datos de sesgos publicados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune deben cumplir sus propias condiciones (no detalladas en la información disponible).

## Enlaces

- Pack BCQ: https://huggingface.co/Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ
- Modelo base GGUF: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack BCQ de referencia: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Pack Swift BCQ: https://huggingface.co/Trecto/Swift-Qwen4-35B-A3B-BCQ
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Documentación de hardware BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
- Repositorio bcq-quant: https://github.com/Trecto34/bcq-quant
