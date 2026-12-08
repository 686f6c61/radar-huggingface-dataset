# wolfiesch/Qwen4-35B-A3B-omp-v3-lora

## Resumen

Qwen4-35B-A3B-omp-v3-lora es un adaptador LoRA de rango 16 desarrollado por el usuario wolfiesch sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts (MoE) de la familia Qwen4. El adaptador está especializado en codificación agéntica: enseña al modelo a operar de forma fiable dentro de oh-my-pi (OMP 19.4.5), un entorno de agente de código, mejorando la tasa de resolución de tareas de ingeniería de software reales y reduciendo drásticamente el consumo de tokens y el tiempo de ejecución.

El modelo se entrenó mediante destilación a partir de un profesor abierto con licencia MIT (DeepSeek-V4.1-Flash) sobre repositorios públicos con licencias MIT/Apache/BSD, enmascarando los bloques de razonamiento (etiquetas think) del profesor durante la pérdida de SFT. El resultado es un adaptador que preserva el razonamiento nativo del modelo base mientras aprende un uso de herramientas conciso y fiable.

Su relevancia radica en el salto medido sobre SWE-bench Verified: pasa de 299/500 (59,8%) a 372/500 (74,4%) tareas resueltas, con una reducción del 60,3% en tokens de salida y del 56,7% en tiempo de pared. El adaptador se publica bajo licencia Apache 2.0 y se distribuye tanto en formato PEFT safetensors como en GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, rango 16) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 25.067.520 (solo el adaptador LoRA; el modelo base no se incluye en el repo) |
| Parametros activos | no disponible (depende del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en bf16 (safetensors) y f16 (GGUF); el modelo base admite cuantizaciones como Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (adaptador llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre el modelo base Qwen4-35B-A3B, que emplea una arquitectura Mixture-of-Experts (etiqueta qwen4_moe). El adaptador incluye tensores fusionados de atención (attn_qkv_gate) compatibles con las conversiones GGUF actuales, y se suministra también un cabezal MTP (multi-token prediction) emparejado para decodificación especulativa en llama.cpp.

El entrenamiento consistió en destilación (SFT) usando como profesor a DeepSeek-V4.1-Flash (licencia MIT) sobre repositorios públicos con licencias MIT/Apache/BSD, con el dataset SWE-bench/SWE-smith como referencia. La innovación clave es el enmascaramiento de los bloques de razonamiento (etiquetas think) del profesor durante la pérdida de SFT: en la muestra estratificada de 100 tareas, este enmascaramiento (76/100) superó al entrenamiento sobre el razonamiento del profesor (68/100), con una diferencia pareada de -8 puntos (IC 95% [-16, -1]). No se detalla el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen4-35B-A3B.
- Codificación agéntica: resolución de tareas de ingeniería de software dentro del entorno oh-my-pi (OMP 19.4.5).
- Uso de herramientas (tool calling) fiable, con cero fugas de llamadas XML en las 500 tareas de SWE-bench Verified.
- Edición de código mediante la herramienta edit, con tasas de error medidas.
- Búsqueda web integrada (web_search) como parte del flujo agéntico.
- Razonamiento multi-paso y multi-turno (media de 38,7 turnos por tarea en SWE-bench).
- Capacidades multilingües: limitadas al inglés (idioma declarado: en).
- Compatibilidad con decodificación especulativa mediante cabezal MTP emparejado.

## Casos de uso

- Resolución automática de issues en repositorios: el adaptador permite que un agente aborde tareas de SWE-bench Verified con una tasa de resolución del 74,4%, adecuado para pipelines de mantenimiento de código y triaje de bugs.
- Integración en CI/CD para parches automáticos: con una reducción del 84,4% en timeouts (de 211 a 33) y del 96% en parches vacíos (de 124 a 5), el modelo encaja en flujos donde el tiempo de ejecución es crítico.
- Agentes de código en producción con presupuesto de tokens: al recortar los tokens de salida un 60,3% (de 34.666 a 13.765 de media), reduce costes de inferencia en despliegues a gran escala.
- Asistente de edición de código en IDE o terminal: la herramienta edit y la baja tasa de fugas de llamadas XML lo hacen adecuado para entornos interactivos de edición.
- Despliegue local en estaciones de trabajo: la versión GGUF Q4_K_M con cabezal MTP permite ejecutar el agente en llama.cpp sobre Linux, Windows y macOS con un rendimiento verificado (95/96 pruebas superadas en las suites core y hard).
- Servicio de agente con vLLM: fusionando el adaptador en bf16 se obtienen kernels fusionados a plena velocidad, apto para servir el modelo con baja latencia en clústeres.
- Evaluación y benchmarking de agentes de código: útil como referencia para comparar estrategias de destilación y enmascaramiento de razonamiento en tareas SWE-bench.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre SWE-bench Verified, 500 tareas, bf16 fusionado, vLLM, OMP 19.4.5, límite de 600 s:

| Metrica | Base (bf16 fusionado) | v3t-mask (bf16 fusionado) | Delta |
|---|---|---|---|
| Resueltas | 299/500 (59,8%) | 372/500 (74,4%) | +73 tareas (+14,6 pts, IC 95% [+10,8, +18,4]) |
| Resueltas en <= 30k / <= 50k tokens | 157 / 276 | 334 / 368 | 2,13x resueltas dentro de presupuesto |
| Parche aplicado / vacío / timeout 600 s | 376 / 124 / 211 | 495 / 5 / 33 | -96,0% vacíos, -84,4% timeouts |
| Fugas de llamadas XML | 8 tareas | 0 tareas | limpio |
| Turnos medios / tiempo de pared medio | 36,4 / 436,7 s | 38,7 / 189,0 s | -56,7% (2,31x más rápido) |
| Tokens de salida medios | 34.666 (17,33M total) | 13.765 (6,88M total) | -60,3% (2,52x menos) |
| Tasa de error de edit (llamadas web_search) | 24,1% (470) | 17,9% (278) | -6,2 pts (-40,9% búsquedas) |
| Por dificultad: <15m, 15m-1h, 1-4h, >4h | 144/194, 146/261, 8/42, 1/3 | 160/194, 193/261, 19/42, 0/3 | Gana o empata en 12/12 repos |

Comprobación de cuantización local (Q4_K_M con MTP y bf16 con vLLM):

| Suite | Base | v3t-mask |
|---|---|---|
| llama.cpp Q4_K_M + MTP: core / hard superadas | 58/60 / 36/36 | 59/60 / 36/36 (95/96 total) |
| llama.cpp Q4_K_M: tokens de salida (core / hard vs base) | 1,00x | 0,54x / 0,69x (-36,4% combinado, -33,1% tiempo) |
| llama.cpp Q4_K_M: tasa de error de edit (core / hard) | 10,2% / 15,0% | 21,1% / 37,0% (reintentos con etiquetas placeholder rechazados; 0 tareas perdidas) |
| vLLM bf16: core / hard superadas (tasa de error de edit) | 59/60 (12,1%) / 36/36 (24,6%) | 59/60 (8,5%) / 35/36 (30,2%) (18,8% vs 18,3% combinado) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base Qwen4-35B-A3B y de su cuantización. El adaptador LoRA en sí ocupa unos 0,1 GB.
- GPU recomendadas: no disponible en la información proporcionada; el autor menciona despliegue con vLLM (bf16 fusionado) y llama.cpp con -ngl 99.
- Cabe en GPU de consumo: el autor reporta ejecución en Mac local con Q4_K_M y MTP; no se especifican modelos de GPU de consumo concretos.
- Opciones de despliegue: llama.cpp (>= b12973, con soporte qwen4_moe y draft-mtp), vLLM (recomendado fusionar el adaptador en bf16 con tools/merge_lora.py), transformers/peft, oMLX.
- Latencia y throughput: en SWE-bench, tiempo de pared medio de 189,0 s frente a 436,7 s del base (2,31x más rápido); en local Q4_K_M, reducción del 33,1% en tiempo de pared. No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | no disponible | no disponible | 299/500 (59,8%) | no disponible | Hugging Face |
| Qwen4-35B-A3B-omp-v3-lora | 25,07M (adaptador) | no disponible | 372/500 (74,4%) | apache-2.0 | Hugging Face |
| DeepSeek-V4.1-Flash (profesor) | no disponible | no disponible | no disponible | MIT (según model card) | no disponible |

No se dispone de datos de benchmarks de otros adaptadores o modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados (verified: false).
- El adaptador solo declara soporte de inglés; el rendimiento en otros idiomas no está evaluado.
- En cuantización Q4_K_M la tasa de error de la herramienta edit aumenta (21,1% en core y 37,0% en hard) frente al base, aunque no se pierden tareas; conviene usar bf16 para máxima fiabilidad.
- Servir con --enable-lora en vLLM deja la proyección del indexador QSA sin fusionar (~21% más lento); se recomienda fusionar el adaptador.
- Requiere llama.cpp >= b12973 para el soporte de qwen4_moe y draft-mtp.
- Riesgo de alucinación inherente al modelo base; no se documentan sesgos específicos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe respetarse.
- El adaptador está especializado en codificación agéntica con oh-my-pi; su comportamiento fuera de ese entorno no está caracterizado.
- No se especifican la longitud de contexto ni los parámetros activos del modelo base en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cabezal MTP emparejado: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF
- Código de entrenamiento y evaluación: https://github.com/wolfiesch/omp-lora
- Script de fusión: https://github.com/wolfiesch/omp-lora/blob/main/tools/merge_lora.py
- oh-my-pi: https://github.com/can1357/oh-my-pi
- Dataset SWE-bench Verified: https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified
