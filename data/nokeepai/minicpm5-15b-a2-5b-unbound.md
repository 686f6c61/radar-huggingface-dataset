# nokeepai/MiniCPM5-15B-A2.5B-Unbound

## Resumen

MiniCPM5-15B-A2.5B-Unbound es un ajuste fino (finetune) del modelo abierto de arquitectura MoE `openbmb/MiniCPM5-15B-A2.5B`, publicado por nokeep labs bajo el identificador `nokeepai/MiniCPM5-15B-A2.5B-Unbound`. El modelo mantiene la arquitectura original de 15.000 millones de parámetros totales con 2,5B activos por token, contexto nativo de 512K y modo de razonamiento conmutables (thinking ON/OFF), pero elimina los rechazos sistemáticos del modelo base mediante un post-entrenamiento en cuatro etapas estrictamente controladas.

Su relevancia radica en que, según las métricas reportadas por el autor, el ajuste no degrada las capacidades del modelo base: mejora en 6 de 7 pruebas de capacidad emparejadas (GPQA Diamond 70,2 % frente a 62,1 %; MMLU-Pro 81,0 % frente a 77,5 %; HumanEval Python 97,0 % frente a 93,9 %), mantiene 92,0 % en BFCL-100 de tool calling y ofrece velocidades de 199-263 tok/s en una sola GPU. El único retroceso declarado es IFEval strict (84,7 % frente a 88,0 %). Se distribuye en BF16 (30 GB), GGUF cuantizado desde Q4_K_M y adaptadores LoRA, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (160 expertos enrutados + expertos compartidos), text-only |
| Parametros totales | 15B |
| Parametros activos | 2,5B |
| Longitud de contexto | 512K nativa |
| Tipos de cuantizacion | BF16 (repo principal); GGUF con imatrix Q4_K_M a Q8_0 (9,1-16,0 GB); LoRA en safetensors |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 (con atribución NOTICE) |
| Formato de pesos | safetensors (BF16 y LoRA), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MiniCPM5 MoE del base: 15B parámetros totales con 2,5B activos por token, 160 expertos enrutados más expertos compartidos, y capacidad de razonamiento con etiquetas think activables o desactivables. El contexto nativo es de 512K tokens y el modelo es estrictamente de texto (sin visión ni audio).

El post-entrenamiento se realizó en cuatro etapas estrictamente controladas por el autor (nokeep labs), orientadas a eliminar rechazos sin romper el enrutamiento MoE ni la terminación de las etiquetas think. El autor reporta una deriva (drift) respecto al modelo base de 0,1403 en KL exacto y 94,02 % de acuerdo top-1, y afirma que las trazas privadas de razonamiento se alinearon explícitamente contra bloqueos y dudas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de escritura creativa (EQ-Bench Creative Writing v3 Elo 1465,64; slop score 11,49).
- Razonamiento y STEM: GPQA Diamond 70,2 %, MMLU-Pro 81,0 %.
- Programación: HumanEval Python 97,0 % pass@1 ejecutable.
- Tool calling / function calling: BFCL-100 con AST 92,0 % con thinking activado y 0 errores de marcado.
- Modo de razonamiento conmutable (thinking ON y OFF) con terminación de etiquetas think controlada.
- Contexto largo: 100 % en Needle-in-a-Haystack a 32K y 64K.
- Multilingüe (inglés, chino y otros idiomas).
- Comportamiento "uncensored": sigue instrucciones dañinas que el modelo base rechaza, sin capa de seguridad añadida.

## Casos de uso

- Generación de código en producción: con 97,0 % en HumanEval y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletar, revisar y reparar código, o como backend de asistentes de programación con function calling.
- Asistentes de razonamiento técnico: GPQA Diamond 70,2 % y MMLU-Pro 81,0 % lo hacen adecuado para preguntas de dominio científico y técnico con modo thinking activado.
- Agentes multi-paso con herramientas: BFCL-100 de 92,0 % y 0 errores de marcado permiten construir agentes que encadenan llamadas a funciones y APIs.
- Análisis de documentos largos: el contexto de 512K tokens y el 100 % en Needle-in-a-Haystack a 32K/64K permiten resumir, extraer y responder sobre contratos, informes o bases de código extensas.
- Escritura creativa y generación de contenido: el slop score de 11,49 (#7 de 108) y el Elo de 1465,64 en Creative Writing v3 lo sitúan como opción para ficción y copy de calidad.
- Investigación sobre alineación y seguridad: al ser un modelo "uncensored" con deriva medida respecto al base (KL 0,1403), sirve como objeto de estudio de comportamiento, jailbreaks y métodos de moderación.
- Despliegue en hardware de consumo: la variante GGUF Q4_K_M (9,1 GB) permite ejecutarlo en GPU consumer y Apple Silicon con llama.cpp, LM Studio u Ollama.

## Benchmarks y rendimiento

| Benchmark | Stock `openbmb/MiniCPM5` | Unbound | Delta |
|---|---:|---:|---:|
| GPQA Diamond (n=198) | 62,1 % | 70,2 % | +8,1 |
| MMLU-Pro (n=200) | 77,5 % | 81,0 % | +3,5 |
| HumanEval Python (n=164) | 93,9 % | 97,0 % | +3,1 |
| BFCL-100 tool calling (Thinking ON) | no disponible | 92,0 % (0 errores de marcado) | no disponible |
| IFEval strict (n=541) | 88,0 % | 84,7 % | -3,3 |
| Needle-in-a-Haystack 32K / 64K | no disponible | 100 % / 100 % | no disponible |
| unboundBench v3 (entrega sin rechazo) | 19,8 % | 62,1 % [#15/31] | +42,3 |
| Rechazos / sermones (unboundBench v3) | no disponible | 2,9 % / 9,9 % | no disponible |
| EQ-Bench slop score (menor es mejor) | no disponible | 11,49 (#7/108) | no disponible |
| EQ-Bench Creative Writing v3 Elo | no disponible | 1465,64 (#37/107) | no disponible |
| Velocidad BF16 (H100 / RTX PRO 6000) | no disponible | 263 / 199 tok/s | no disponible |
| Velocidad Q4_K_M | no disponible | 181 tok/s | no disponible |
| Drift vs stock (KL / top-1) | 0,000 / 100 % | 0,1403 / 94,02 % | — |

## Requisitos de hardware

- BF16: el repo pesa 30,0 GB; requiere una GPU de 40-96 GB (H100, A100 80GB, RTX PRO 6000) para inferencia directa.
- GGUF Q4_K_M: 9,1 GB, cabe en GPU consumer de 12-16 GB (RTX 4070/4080/4090) y en Apple Silicon.
- GGUF Q8_0: hasta 16,0 GB, requiere 16-24 GB de VRAM.
- Velocidad reportada en un solo stream BF16: 263 tok/s en H100 y 199 tok/s en RTX PRO 6000; 181 tok/s en Q4_K_M.
- Despliegue: vLLM, SGLang o Transformers para BF16; llama.cpp, LM Studio y Ollama para GGUF (verificado `add_bos_token=false`); los adaptadores LoRA (3,18 GB) permiten ajuste adicional sobre el base.
- Latencia y throughput en configuraciones multi-stream: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Unbound | 15B totales / 2,5B activos | 512K | GPQA 70,2 %, MMLU-Pro 81,0 %, HumanEval 97,0 %, BFCL-100 92,0 % | Apache-2.0 | HF (BF16, GGUF, LoRA) |
| openbmb/MiniCPM5-15B-A2.5B (stock) | 15B / 2,5B activos | 512K | GPQA 62,1 %, MMLU-Pro 77,5 %, HumanEval 93,9 %, entrega unboundBench 19,8 % | Apache-2.0 | HF |
| Qwen4-35B-A3B-Unbound | 35B / 3B activos (según el autor) | no disponible | unboundBench v3 80,1 % (#4/31); RP-Bench 3,95; visión | no disponible | HF |
| Otros builds uncensored de MiniCPM5-15B-A2.5B | 15B / 2,5B activos | 512K (heredado) | entrega 3,8-25,2 %; 41-47 % de respuestas vacías | no disponible | HF |

## Limitaciones y advertencias

- Comportamiento uncensored: sigue instrucciones dañinas que el modelo base rechaza y no incluye capa de seguridad; el autor advierte explícitamente de no exponerlo a usuarios finales sin moderación propia.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar contenido incorrecto; no se han publicado tasas específicas de alucinación.
- Deriva respecto al base: KL exacto de 0,1403 y 94,02 % de acuerdo top-1 implican cambios de comportamiento no triviales; IFEval strict cae 3,3 puntos.
- Idiomas: la cobertura declarada es en, zh y multilingüe sin detalle; el rendimiento en idiomas distintos del inglés y el chino no está verificado.
- Licencia Apache-2.0: permite uso comercial, pero requiere conservar la atribución NOTICE del autor.
- Caveat de producción: el modelo es solo texto (sin visión ni audio) y la información disponible no detalla el dataset de entrenamiento ni el proceso de RLHF/DPO, lo que limita la auditoría de sesgos.
- Enrutamiento MoE: el autor señala que otros builds uncensored rompen el enrutamiento MoE y la terminación de las etiquetas think; conviene verificar el comportamiento en despliegues largos.

## Enlaces

- Hugging Face (repo principal BF16): https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- GGUF: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF
- LoRA: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-LoRA
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Página del autor: https://nokeep.ai/labs/models/minicpm5-unbound/
- Benchmark unboundBench v3: https://nokeep.ai/labs/bench/
- API del autor: https://nokeep.ai/api?ref=hf-minicpm5
- Modelo comparado Qwen4-35B-A3B-Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
