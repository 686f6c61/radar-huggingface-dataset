# shadowpa0327/NemoChonk-Nano-95B-A7B-W3-QAD

## Resumen

NemoChonk-Nano-95B-A7B-W3-QAD es un contenedor de pesos cuantizados a 3 bits (W3) del modelo Mistral 5 Nano Preview (mistralai/NemoChonk-Nano-95B-A7B-Preview), un transformer de arquitectura mixture-of-experts (MoE) con 95.200 millones de parámetros totales y 6.700 millones activos. El autor, shadowpa0327, parte de una versión previamente cuantizada con GPTQ y aplica destilación consciente de cuantización (QAD) para acercar la distribución de salida del modelo cuantizado a la del modelo original sin cuantizar.

El resultado es un conjunto de 249 matrices (747 tensores) almacenadas en formato W3 propietario de sharar, que cubre los expertos enrutados, las proyecciones del mezclador GDP, las proyecciones de atención sparse-MQA y la cabeza LM. El repositorio es un contenedor de pesos, no un checkpoint ejecutable: requiere un motor de inferencia con kernel W3 y el checkpoint base en la revisión 9cd610c para completar los tensores restantes.

La relevancia reside en que demuestra que la cuantización a 3 bits combinada con QAD puede mantener la fidelidad al modelo original con una divergencia KL de 0,0341 frente al modelo stock, mejorando un 41,6 % respecto al punto de partida PTQ, mientras conserva prácticamente intacto el rendimiento en benchmarks de razonamiento, código y matemáticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con mezclador GDP, atención sparse-MQA y cabeza LM |
| Parámetros totales | 95,2 mil millones |
| Parámetros activos | 6,7 mil millones |
| Longitud de contexto | No disponible |
| Tipos de cuantización | W3 (3,25 + 32/K bits por peso): codebooks E4M3 de 8 niveles, una escala E4M3 por cada 32 pesos y un multiplicador FP32 por fila |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (12 archivos w3-00000 a w3-00011, índice w3.safetensors.index.json) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95,2B parámetros totales y 6,7B activos. La cuantización W3 se aplica a 249 matrices que cubren los expertos enrutados, las proyecciones del mezclador GDP, las proyecciones de atención sparse-MQA y la cabeza LM, almacenadas como 747 tensores. El formato W3 emplea codebooks E4M3 de ocho niveles, una escala E4M3 por cada 32 pesos y un multiplicador FP32 por fila, lo que resulta en 3,25 + 32/K bits por peso.

El entrenamiento QAD parte del contenedor GPTQ (commit 29639f9) y ajusta los pesos W3 del tronco y todas las escalas W3 contra el modelo stock, que actúa como profesor en vivo, mediante una pérdida KL de vocabulario completo sobre las respuestas muestreadas por el propio modelo base. La revisión main contiene el estado tras 1.624 pasos de optimizador y 275 millones de tokens objetivo. Las ramas qad-* albergan checkpoints anteriores de la misma ejecución. La configuración entrenada usa los pesos W3 del tronco solo para decodificación: las matrices W3 del tronco (GDP, sparse-MQA, cabeza LM) actúan sobre tokens generados, mientras que los tokens de prompt (prefill) usan los pesos de la release. Los expertos enrutados son W3 para todos los tokens.

## Capacidades

- Generación de texto y razonamiento de alto esfuerzo (high effort) en benchmarks como GPQA Diamond y MMLU-Pro.
- Generación de código, evaluada en LiveCodeBench v6 con 175 problemas.
- Razonamiento matemático, evaluado en HMMT (febrero 2025, febrero 2026 y noviembre 2025).
- Seguimiento de instrucciones, evaluado en IFBench con prompt-level loose.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (thinking): no disponible explícitamente, aunque los benchmarks se evalúan en modo high effort.

## Casos de uso

- Despliegue de inferencia de bajo coste en producción: al reducir los pesos del tronco a 3 bits, el modelo puede servirse con menor huella de memoria que la versión stock, manteniendo una fidelidad KL de 0,0341 y una concordancia top-1 del 93,43 % con el modelo original, lo que lo hace adecuado para entornos con restricciones de VRAM.
- Razonamiento científico y técnico: con un 89,4 en GPQA Diamond en modo high effort, el modelo es apto para preguntas de nivel posgrado en física, química y biología, útil en asistentes de investigación o tutores técnicos.
- Generación y revisión de código: con un 85,3 en LiveCodeBench v6, puede integrarse en pipelines de CI/CD para autocompletado, revisión de parches o generación de tests, siempre que el motor de inferencia soporte kernels W3.
- Resolución de problemas matemáticos competitivos: los resultados en HMMT (99,6 / 92,8 / 98,3) lo hacen adecuado para sistemas de tutoría matemática avanzada o generación de soluciones paso a paso.
- Seguimiento de instrucciones complejas: con un 79,9 en IFBench, puede emplearse en agentes que deban cumplir restricciones de formato o contenido en prompts largos y detallados.
- Evaluación comparativa de técnicas de cuantización: el repositorio incluye manifest.json con codebooks, rel_err por matriz y argumentos de entrenamiento, lo que lo convierte en una referencia práctica para investigadores que estudien QAD frente a PTQ en modelos MoE.
- Investigación sobre fidelidad de distribución: las evaluaciones KL de vocabulario completo permiten medir la degradación de la distribución de salida frente al modelo stock, útil para calibrar técnicas de destilación consciente de cuantización.

## Benchmarks y rendimiento

Los resultados proceden de una simulación exacta en pesos con vLLM, no de un kernel W3 nativo. La columna QAD indica el checkpoint del que proviene cada fila; la revisión main (275M tokens) solo se evaluó con las dos métricas KL.

| Benchmark | Stock | PTQ (punto de partida) | QAD |
|---|---:|---:|---:|
| KL retenido (stock ‖ variante), vocabulario completo, tronco solo en decodificación (244.272 posiciones) | referencia (profesor) | 0,0583 | 0,0341 (−41,6 %) |
| Concordancia top-1 con stock, misma evaluación | referencia | 91,01 % | 93,43 % |
| KL servido (stock ‖ variante), vLLM top-20, tronco W3 en todos los tokens (244.272 posiciones) | 0,0004 (suelo de ruido) | 0,0598 | 0,0354 |
| Concordancia top-1 servida con stock, misma | 99,51 % | 90,84 % | 93,32 % |
| GPQA Diamond (high effort) | 90,2 | 89,9 | 89,4 (qad-100M) |
| LiveCodeBench v6 (175 problemas) | 84,8 | 84,8 | 85,3 (qad-100M) |
| HMMT feb 2025 / feb 2026 / nov 2025 | 99,8 / 94,7 / 99,6 | 100,0 / 92,4 / 97,9 | 99,6 / 92,8 / 98,3 (qad-100M) |
| MMLU-Pro, subconjunto de 1.400 preguntas (high effort) | 84,6 | 84,0 | 83,6 (qad-25M) |
| IFBench, prompt-level loose (high effort) | 80,0 | 79,4 | 79,9 (qad-50M) |

Ninguna diferencia entre benchmarks es significativa: todos los intervalos de confianza al 95 % entre QAD y PTQ, y entre cualquiera de ellos y stock, contienen 0. La mejora medible de QAD es la fidelidad a la distribución del siguiente token del modelo stock.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 547,6 GB e incluye los 747 tensores W3 (12 archivos de unos 4,4 GB cada uno, el último de 1,35 GB), pero el checkpoint completo requiere además los tensores restantes del modelo base.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del modelo (95,2B parámetros totales) sugiere que no cabe en GPU de consumo convencionales, pero no se confirma en la información.
- Opciones de despliegue: se menciona vLLM para la simulación exacta en pesos; se requiere un motor de inferencia con kernel W3 nativo para ejecución real. No se detallan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-W3-QAD (este) | 95,2B / 6,7B | No disponible | GPQA 89,4; LiveCodeBench 85,3; MMLU-Pro 83,6 | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas, 0 likes) |
| NemoChonk-Nano-95B-A7B-W3-GPTQ (PTQ) | 95,2B / 6,7B | No disponible | GPQA 89,9; LiveCodeBench 84,8; MMLU-Pro 84,0 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview (stock) | 95,2B / 6,7B | No disponible | GPQA 90,2; LiveCodeBench 84,8; MMLU-Pro 84,6 | mistral-5-ecosystem-open-weight-license | Hugging Face |

Las tres variantes comparten arquitectura y tamaño; la diferencia principal es el método de cuantización (W3 con QAD frente a W3 con GPTQ frente a pesos sin cuantizar) y la fidelidad KL al modelo stock.

## Limitaciones y advertencias

- Este repositorio es un contenedor de pesos, no un checkpoint ejecutable: solo contiene los tensores W3 y requiere el checkpoint base en la revisión 9cd610c más un motor con kernel W3.
- Los números de benchmarks y KL servido provienen de una simulación exacta en pesos con vLLM, no de un kernel W3 nativo; el rendimiento real puede diferir.
- La revisión main (275M tokens) no fue evaluada en benchmarks, solo en las dos métricas KL; las filas de benchmarks provienen de checkpoints anteriores (qad-25M, qad-50M, qad-100M).
- La configuración entrenada aplica los pesos W3 del tronco solo a tokens de decodificación; los tokens de prompt usan los pesos de la release, lo que condiciona el uso en producción.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible de forma específica; se hereda del modelo base.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license puede imponer condiciones para uso comercial; debe revisarse el archivo LICENSE-Mistral5.md antes de desplegar.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/shadowpa0327/NemoChonk-Nano-95B-A7B-W3-QAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Contenedor PTQ de partida: https://huggingface.co/shadowpa0327/NemoChonk-Nano-95B-A7B-W3-GPTQ
- Dataset de destilación: https://huggingface.co/datasets/shadowpa0327/NemoChonk-Nano-QAD-SelfOutputs
- Licencia: https://huggingface.co/shadowpa0327/NemoChonk-Nano-95B-A7B-W3-QAD/blob/main/LICENSE-Mistral5.md
