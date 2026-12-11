# ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw

## Resumen

Qwen4-35B-A3B-EXL3-6.05bpw es una cuantización de alta fidelidad del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario ProCreations bajo licencia Apache 2.0. Se trata de un artefacto de pesos cuantizados en formato EXL3 (ExLlamaV3) a 6.05 bits por peso, pensado para servir el modelo base en GPUs de consumo y profesionales con una degradación mínima respecto a BF16. El modelo base es un transformer MoE híbrido con 30 capas Gated DeltaNet y 10 capas Qwen Sparse Attention, 256 expertos enrutados con top-8, hyper-connections de 4 flujos y una tabla n-gram PLE de 128 dimensiones.

La relevancia de esta ficha reside en que el checkpoint permite ejecutar un modelo de aproximadamente 35.000 millones de parámetros totales (14.694.293.120 parámetros reales reportados en safetensors) con unos 29,4 GB de pesos en VRAM, manteniendo divergencias KL muy bajas frente a BF16 y frente a la cuantización oficial FP8. El autor reporta además una mejora en la aceptación del módulo MTP (multi-token prediction) tras actualizar los pesos de borrador a la revisión de Qwen del 2026-12-07, alcanzando un 80,4 % de aceptación con `num_draft_tokens=3` en la variante de 4,5 bpw.

Esta ficha se centra en la cuantización EXL3 y en sus datos de evaluación, no en el modelo base, del que no se dispone de model card completa en la información proporcionada. Todos los datos de rendimiento proceden de la model card del autor y deben interpretarse como tales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, 256 expertos enrutados top-8, hyper-connections de 4 flujos, tabla n-gram PLE de 128 dimensiones |
| Parametros totales | 14.694.293.120 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | No disponible con precisión; el sufijo A3B sugiere ~3B activos por token |
| Longitud de contexto | No disponible en la información proporcionada; la evaluación incluye pruebas de contexto largo a 8K |
| Tipos de cuantizacion | EXL3 a 6.05 bpw (pesos); tabla n-gram PLE pre-cuantizada a 8 bits; `head_bits = 8` para `lm_head`; protección de alta precisión en GDN/QSA, routers, expertos compartidos y hyper-connections |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, requiere ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atención lineal (Gated DeltaNet) con capas de atención dispersa (Qwen Sparse Attention) en una proporción de 30 a 10, e incorpora un mecanismo MoE con 256 expertos enrutados y top-8, además de expertos compartidos, routers y hyper-connections de 4 flujos. Dispone de una tabla de embeddings n-gram PLE de 128 dimensiones que se mantiene fuera de la VRAM (en disco o RAM de host) y de un módulo MTP para decodificación especulativa.

La cuantización EXL3 se generó con ExLlamaV3 `dev` y una receta específica: Hessians Fisher/KL del lado de salida (260 tensores Kronecker, `-s out -r 96 -n 2`) para minimizar la divergencia KL downstream en lugar del MSE de pesos; calibración multi-dominio con 300 secuencias empaquetadas de 2048 tokens (~614K tokens), compuestas por ~40 % de trazas de razonamiento y código autodestiladas en BF16 y ~60 % de corpus disjuntos de coding agéntico, ingeniería de software, razonamiento matemático e instrucciones. El módulo MTP se cuantizó por separado con `-mb 6 -hq 2` y se actualizó a los pesos de borrador de Qwen del 2026-12-07.

## Capacidades

- Generación de texto y razonamiento general, con evaluación específica en instrucciones generales (general_if).
- Coding agéntico y generación de código ejecutable en Python.
- Razonamiento matemático con respuestas de entero exacto.
- Contexto largo: la evaluación incluye un conjunto de 8K de longitud.
- Decodificación especulativa mediante módulo MTP, con aceptación de borradores reportada del 80,4 % a `num_draft_tokens=3` en la variante de 4,5 bpw.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia en GPU única de 48 GB o en dos GPUs de 24 GB: los 29,4 GB de pesos en VRAM permiten desplegar el modelo con contexto moderado en una RTX 6000 Ada, L40S o A6000, manteniendo la tabla n-gram PLE en RAM de host (20,8 GB).
- Coding agéntico en pipelines de CI/CD: la evaluación reporta KLD de 0,01018 en el dominio agéntico, la más baja entre las cuantizaciones comparadas, lo que lo hace adecuado para agentes que editan repositorios y ejecutan tests.
- Generación de código Python ejecutable: la suite de 48 prompts incluye 12 tareas de Python ejecutable; el checkpoint mantiene una paridad de longitud de tokens de 1,051× respecto a BF16, lo que reduce el riesgo de respuestas truncadas.
- Razonamiento matemático con verificación exacta: KLD de 0,00892 en matemáticas y soporte para respuestas de entero exacto, útil en pipelines de evaluación automática y tutores de matemáticas.
- Procesamiento de documentos largos: la ventana de contexto largo (evaluada a 8K) y la baja KLD en long context (0,00719) permiten resumir y consultar documentación técnica extensa.
- Asistente de instrucciones generales en producción: KLD de 0,04103 en general_if, el punto más débil relativo del checkpoint, por lo que conviene validar prompts de instrucciones antes de desplegarlo en atención al cliente.
- Investigación en cuantización: el checkpoint sirve como referencia reproducible para comparar EXL3 6.05 bpw frente a FP8 oficial y NVFP4 en tareas de coding, matemáticas y contexto largo.

## Benchmarks y rendimiento

Datos de la model card del autor. KLD menor es mejor; precisión mayor es mejor. Tamaños separados en pesos (VRAM) y tabla n-gram PLE (RAM/disco).

| Checkpoint | Pesos (VRAM) | N-gram PLE (RAM/disco) | Agentic KLD | Coding KLD | Math KLD | General KLD | LongCtx 8K KLD | Media 4 dominios KLD | Precisión 48 prompts | Longitud tokens vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (BF16 ref) | 72,7 GB | 41,0 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42 % (29/48) | 1,000× |
| Qwen4-35B-A3B-FP8 (oficial) | 39,7 GB | 20,5 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33 % (28/48) | 1,048× |
| RadixArk NVFP4 | 26,4 GB | 20,5 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33 % (28/48) | 1,042× |
| EXL3 3.05 bpw | 17,3 GB | 15,7 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33 % (28/48) | 1,010× |
| EXL3 4.5 bpw | 23,3 GB | 15,7 GB | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58 % (31/48) | 1,087× |
| EXL3 5.05 bpw | 25,4 GB | 20,8 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25 % (27/48) | 1,026× |
| EXL3 6.05 bpw (esta ficha) | 29,4 GB | 20,8 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33 % (28/48) | 1,051× |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores son métricas de divergencia KL y una suite propia de 48 prompts.

## Requisitos de hardware

- VRAM para pesos: 29,41 GB (27,39 GiB) en EXL3 6.05 bpw.
- RAM/disco adicional: 20,80 GB (19,37 GiB) para la tabla n-gram PLE, que no ocupa VRAM.
- Total en disco: 50,21 GB.
- GPU recomendadas: A100 80 GB, H100, L40S 48 GB, RTX 6000 Ada 48 GB, A6000 48 GB; también es viable en dos RTX 4090 de 24 GB con reparto de capas.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB por sí sola; requiere dos unidades o bajar a la variante de 3.05 bpw (17,3 GB) o 4.5 bpw (23,3 GB).
- Opciones de despliegue: ExLlamaV3 (framework nativo del formato EXL3); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Contexto en inferencia: el ejemplo de la model card usa `max_num_tokens=65536` en la caché de ExLlamaV3.
- Latencia y throughput: no disponibles; la decodificación especulativa con MTP puede reducir el coste por token, con aceptación reportada del 80,4 % a 3 tokens de borrador en la variante de 4,5 bpw.

## Comparativa con modelos similares

| Modelo | Pesos (VRAM) | Cuantización | Media 4 dominios KLD | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| EXL3 6.05 bpw (esta ficha) | 29,4 GB | EXL3 6.05 bpw | 0,01766 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (oficial) | 39,7 GB | FP8 | 0,02188 | Apache 2.0 | Hugging Face |
| RadixArk NVFP4 | 26,4 GB | NVFP4 | 0,04120 | No disponible | Hugging Face |
| EXL3 4.5 bpw | 23,3 GB | EXL3 4.5 bpw | 0,02174 | Apache 2.0 | Hugging Face |

Frente a FP8 oficial, esta cuantización ocupa un 26 % menos de VRAM en pesos y obtiene una KLD media un 19 % menor, aunque con una precisión en la suite de 48 prompts ligeramente inferior (58,33 % frente a 58,33 %, empate) y una longitud de tokens más cercana a BF16 (1,051× frente a 1,048×). Frente a NVFP4, la mejora en KLD es de aproximadamente 2,3× a favor de EXL3 6.05 bpw.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: no cuantificado en la model card; la suite de 48 prompts mide precisión, no factualidad.
- El dominio de instrucciones generales (general_if) es el punto más débil del checkpoint, con KLD de 0,04103, más del doble que en coding o matemáticas; conviene validar prompts de instrucciones antes de producción.
- La tabla n-gram PLE debe residir en disco o RAM de host (20,8 GB adicionales); no se puede omitir sin degradar el modelo.
- El formato EXL3 requiere ExLlamaV3; no hay evidencia de compatibilidad con vLLM, llama.cpp u otros motores en la información disponible.
- La actualización del módulo MTP del 2026-12-09 se verificó en la variante de 4,5 bpw, no en esta de 6.05 bpw; la aceptación del 80,4 % no está confirmada para este checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo cuantizado.
- El nombre comercial "35B-A3B" no coincide con los 14.694.293.120 parámetros reportados en safetensors; conviene verificar la arquitectura real antes de dimensionar hardware.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización EXL3 3.05 bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Cuantización EXL3 4.5 bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Cuantización EXL3 5.05 bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Cuantización NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Paper, blog, repositorio o demo de ExLlamaV3: no disponibles en la información proporcionada.
