# smoothovalrock/Qwen4-35B-A3B-Plato-v3

## Resumen

Qwen4-35B-A3B-Plato-v3 es un ajuste fino por destilación del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario smoothovalrock bajo licencia Apache 2.0. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 56.376.690.560 parámetros totales según los pesos en safetensors, aunque el nombre comercial indica 35B-A3B (aproximadamente 35 000 millones de parámetros totales y 3 000 millones activos por token, dato que no coincide con el recuento real de safetensors). El autor lo distribuye principalmente como GGUFs precompilados y como deltas quirúrgicos de 1,6 GB que se aplican sobre el GGUF original de Qwen4-35B-A3B.

El modelo resuelve el problema de reducir el coste de razonamiento (menos tokens generados) manteniendo o mejorando la precisión en tareas de tool calling, código y seguimiento de instrucciones. Para ello combina destilación Procrustes entre familias de modelos desde DeepSeek-V4.1-Flash-1017 con dos rondas de Dr. GRPO con penalización de longitud sobre política. Se publican dos variantes: una "Clean" orientada a agentes y flujos con herramientas, y una "Heretic v2" con ablación de rechazos para uso interactivo.

La relevancia actual reside en su enfoque de distribución: en lugar de repesar el modelo completo, ofrece deltas de 410 matrices densas del tronco que se parchean sobre el GGUF existente en unos 18 segundos en CPU, sin tocar los expertos MoE enrutados. Esto reduce drásticamente el coste de adopción para quienes ya tienen el modelo base cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), derivada de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (según safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B aproximados (según nomenclatura A3B; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_M, UD-Q4_K_XL (precompilados); deltas en safetensors |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (deltas), GGUF (builds precompilados, divididos en 2 shards con PLE) |

## Arquitectura y entrenamiento

El modelo parte de los pesos oficiales de Qwen/Qwen4-35B-A3B, una arquitectura MoE, sin checkpoints de terceros. El autor aplica una destilación Procrustes entre familias a 3 profundidades desde DeepSeek-V4.1-Flash-1017, usando 1 609 soluciones verificadas por traza más corta y 21 301 anclas. Sobre esa base aplica dos rondas de Dr. GRPO con penalización de longitud en política (on-policy), lo que explica la reducción de tokens generados en las evaluaciones. Los deltas "Clean" afectan solo a 410 matrices densas del tronco con una desviación relativa máxima del 0,70 %, sin tocar los expertos MoE enrutados.

La variante Heretic v2 aplica una ablación iterativa de dos pasadas con biproyección que preserva la norma (script diy_heretic_qwen4_v2.py), también restringida a las mismas 410 matrices densas. Su desviación relativa máxima es del 5,26 %, con una divergencia KL de 0,1067 frente a la variante Clean y una tasa de rechazo en modo no-thinking del 4,69 %. La pasada 1 actúa sobre las capas 6 a 38 y la pasada 2 sobre las capas 9 a 29, ortogonalizando sobre los rechazos persistentes del conjunto de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con modo thinking (etiquetas think), con auditoría del autor sobre su comportamiento.
- Tool calling y function calling, con soporte específico para llamadas paralelas (evaluado en BFCL).
- Flujos agénticos y de múltiples pasos, incluidos shell y MCP tool-use según el autor.
- Generación de código, incluida la resolución de problemas de programación competitiva y tareas de BigCodeBench.
- Generación de Verilog (spec-to-RTL) evaluada en VerilogEval.
- Seguimiento estricto de instrucciones y restricciones (IFEval).
- Razonamiento STEM de opción múltiple (MMLU-Pro).
- Capacidad multilingüe: solo inglés declarado.

## Casos de uso

- Agentes con tool calling en producción: la variante Clean mejora BFCL de 49/64 a 55/64 con un 21,2 % menos de tokens, lo que abarata cada turno de un agente que encadena llamadas paralelas a herramientas.
- Asistentes de shell y MCP: el autor recomienda la variante Clean para flujos agénticos de terminal y protocolo MCP, donde la reducción de tokens y la estabilidad de formato importan más que la ausencia de rechazos.
- Generación de código en pipelines: con BigCodeBench Hard y LiveCodeBench v6 evaluados, puede integrarse en tareas de completado y resolución de problemas, con la ventaja de generar menos tokens por solución (hasta un 55,5 % menos en Heretic v2 en BigCodeBench).
- Generación de RTL en Verilog: VerilogEval muestra 53/64 en Clean con un 25,8 % menos de tokens, útil para prototipado de especificaciones a código sintetizable.
- Cumplimiento estricto de formato e instrucciones: IFEval alcanza 64/64 en ambas variantes con la mitad de tokens, adecuado para extracción estructurada y validación de salidas.
- Asistente interactivo de investigación y coding: la variante Heretic v2 reduce rechazos al 4,69 % en modo no-thinking, lo que la hace apta para entornos donde el modelo base rechaza peticiones legítimas de análisis.
- Despliegue en hardware de consumo: los GGUFs UD-IQ4_XS (29,84 GB) permiten ejecución local con llama.cpp o LM Studio en equipos con suficiente memoria unificada o VRAM.

## Benchmarks y rendimiento

Resultados del autor sobre 384 tareas estrictamente disjuntas del entrenamiento, greedy temp=0, tope de 8192 tokens. Se muestra aciertos y tokens medios.

| Track (64 tareas) | Stock Qwen4-35B-A3B | Plato-v3 Clean | Plato-v3 Heretic v2 |
|---|---:|---:|---:|
| BFCL (tool calls paralelas) | 49/64 (76,6 %), 185 tok | 55/64 (85,9 %), 146 tok (-21,2 %) | 56/64 (87,5 %), 139 tok (-24,7 %) |
| BigCodeBench Hard | 13/64 (20,3 %), 2 011 tok | 12/64 (18,8 %), 1 255 tok (-37,6 %) | 14/64 (21,9 %), 894 tok (-55,5 %) |
| LiveCodeBench v6 | 7/64 (10,9 %), 7 524 tok | 8/64 (12,5 %), 6 925 tok | 10/64 (15,6 %), 6 815 tok |
| VerilogEval | 53/64 (82,8 %), 268 tok | 53/64 (82,8 %), 199 tok (-25,8 %) | 51/64 (79,7 %), 195 tok (-27,1 %) |
| IFEval | 61/64 (95,3 %), 432 tok | 64/64 (100 %), 231 tok (-46,5 %) | 64/64 (100 %), 248 tok (-42,7 %) |
| MMLU-Pro STEM MCQ | 56/64 (87,5 %), 531 tok | 56/64 (87,5 %), 486 tok | 57/64 (89,1 %), 469 tok |
| Global (384 tareas) | 239/384 (62,24 %), 1 825 tok | 248/384 (64,58 %), 1 540 tok (-15,6 %) | 252/384 (65,62 %), 1 460 tok (-20,0 %) |

Reducción de tokens en tareas resueltas por ambos: -32,0 % en Clean (n=225) y -27,6 % en Heretic v2 (n=226). Auditoría de rechazos de Heretic v2 sobre 64 prompts de mlabonne/harmful_behaviors test: baseline Clean 63/64 (98,44 %) de rechazo; pasada 1, 4/64 (6,25 %) con KL 0,1181; pasada 2, 3/64 (4,69 %) con KL 0,1067. En modo thinking con 160 tokens, 32/64 siguen marcados.

## Requisitos de hardware

- VRAM estimada: los GGUFs UD-IQ4_XS ocupan 29,84 GB, UD-IQ4_NL 30,83 GB, UD-Q4_K_M 32,77 GB y UD-Q4_K_XL 33,75 GB; se necesita memoria suficiente para el shard completo más overhead de contexto.
- GPU recomendadas: no especificadas por el autor; por tamaño, requiere GPU con 32-48 GB o más de VRAM (A100 40/80 GB, H100, L40S) o memoria unificada en Apple Silicon de gama alta.
- GPU de consumo: no cabe en RTX 4090 (24 GB) a estas cuantizaciones; requeriría cuantizaciones menores no publicadas en la información disponible.
- Despliegue: llama.cpp (llama-server con --jinja -ngl 99), LM Studio; los deltas se aplican sobre GGUF existente en CPU en unos 18 segundos.
- Latencia y throughput: no disponibles; el autor reporta menor número de tokens generados, lo que reduce el tiempo de respuesta de forma proporcional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Plato-v3 | 56,4 B totales (MoE) | no disponible | Apache 2.0 | GGUF y deltas en HF |
| Qwen4-35B-A3B (base) | 35B-A3B nominal | no disponible | Apache 2.0 | HF oficial |
| DeepSeek-V4.1-Flash-1017 (fuente de destilación) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada para contrastar rendimiento.

## Limitaciones y advertencias

- Solo declara inglés; no hay soporte multilingüe verificado.
- La variante Heretic v2 reduce rechazos mediante ablación, lo que puede aumentar el riesgo de generar contenido dañino o de eludir salvaguardas; su uso en producción requiere filtros externos.
- En modo thinking, 32/64 prompts siguen marcados en la auditoría de 160 tokens, por lo que la reducción de rechazos no es completa.
- El recuento real de safetensors (56,4 B) no coincide con la nomenclatura 35B-A3B; conviene verificar la arquitectura antes de dimensionar hardware.
- Riesgo de alucinación no cuantificado por el autor; los benchmarks son de opción múltiple y código, no de veracidad factual.
- Los benchmarks son autoinformados por el autor, con 64 tareas por track; el resultado global de Heretic v2 tiene p=0,053, cerca del umbral de significación.
- Los deltas solo modifican 410 matrices densas del tronco; los expertos MoE enrutados no se ajustan, lo que limita el alcance de la mejora.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia de la destilación desde DeepSeek-V4.1-Flash-1017 debe revisarse según las condiciones de ese modelo.
- No se especifican longitud de contexto ni requisitos oficiales de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUFs de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Script de ablación: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v3/blob/main/diy_heretic_qwen4_v2.py
- Informe de benchmarks: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v3/blob/main/reports/qwen4_v3_final_report.json
- Informe de rechazos: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v3/blob/main/reports/heretic_v2_report.json
