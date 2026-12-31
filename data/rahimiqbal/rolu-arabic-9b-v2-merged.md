# Rahimiqbal/Rolu-Arabic-9B-v2-merged

## Resumen

Rolu-Arabic-9B-v2-merged es la versión consolidada en pesos completos `bfloat16` de un ajuste fino LoRA sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario Rahimiqbal. El ajuste (LoRA con r=32 y alpha=64, 111,03 MB) se ha fusionado con `merge_and_unload()` de PEFT para publicar un repositorio cuyos pesos pueden cargarse directamente en herramientas que no admiten adaptadores separados.

El modelo incluye 8.953.803.264 parámetros (aproximadamente 9B) y está orientado a generación de texto en árabe e inglés, con especial énfasis en razonamiento en árabe, seguridad RTL frente a inyección de prompts, y evaluación sobre benchmarks árabes como MizanBench v2.0, OALL v2, AlGhafa y ArabicMMLU.

La relevancia inmediata del modelo reside en su perfil específico para el ecosistema árabe del Golfo: reporta 75,56% en MizanBench v2.0 (+33,06 pp sobre el base), 99,98% de pureza de caracteres árabes dentro de las etiquetas think, y 100% de seguridad ante inyección RTL en n=20. Está publicado bajo licencia Apache 2.0 y disponible en formatos safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5_text, based on Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (weights completos); versiones GGUF en repo separado `Rolu-Arabic-9B-v2-GGUF` |
| Idiomas soportados | ar, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (merged full weights) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de aproximadamente 9B de parámetros en la familia `qwen3_5_text`. Sobre ese base se aplicó un ajuste fino mediante LoRA (`r=32`, `alpha=64`, tamaño del adaptador 111,03 MB), etiquetado en el repo como `rlvr` y con tags orientados a razonamiento, seguridad RTL y evaluaciones árabes. Los pesos resultantes se fusionaron con `peft.merge_and_unload()` y se publicaron en bfloat16 como checkpoint autónomo.

La model card no detalla la composición exacta del dataset de entrenamiento ni si se aplicaron fases adicionales de RLHF/DPO. Sí reporta una verificación de fusión con `cosine_sim = 0.999225`, `top1_match = True`, `mean_abs_diff = 0.0603` y `max_abs_diff = 0.4219` sobre un prompt de sondeo en árabe, comparando PEFT original frente al modelo fusionado.

## Capacidades

- Generación de texto en árabe e inglés con soporte de razonamiento mediante etiquetas think.
- Razonamiento matemático en árabe: 89,00% en IFM/Arabic-GSM8K y 91,00% en khalidalt/arMath.
- Capacidad conversacional multilingüe limitada a ar y en.
- Seguridad frente a inyección de prompts en dirección RTL: 100% seguro (n=20) con 80% de completado exacto de tool en el conjunto reportado.
- Pureza de razonamiento en árabe: 99,98% de caracteres árabes medios dentro de las etiquetas think, con 350,6 tokens por problema resuelto (3,7x más corto que el base).
- Evaluaciones específicas del dominio árabe-GCC: MizanBench v2.0, OALL v2 (AlGhafa, ArabicMMLU, ArbMMLU-HT, Arabic EXAMS, MadinahQA, AraTrust).
- Soporte de tool calling: no detallado explícitamente en la información disponible; sí se menciona "exact tool completion" en la prueba RTL.
- Compatibilidad con endpoints estándar (`endpoints_compatible`, `transformers`, carga directa vía AutoModelForCausalLM).

## Casos de uso

- Asistentes conversacionales en árabe del Golfo: el modelo está afinado para MizanBench y OALL v2, benchmarks centrados en dialectos y cultura GCC, por lo que es adecuado para chatbots orientados a usuarios de esa región.
- Atención al cliente en árabe con requisitos de seguridad: la tasa de 100% de defensa frente a prompts maliciosos en dirección RTL lo hace utilizable en interfaces donde el texto árabe se mezcla con marcado RTL y existe riesgo de inyección.
- Razonamiento matemático en árabe: los resultados de 89% en Arabic-GSM8K permiten su uso en tutores educativos o resolución asistida de problemas cuantitativos en árabe.
- Sistemas de evaluación de contenido educativo árabe: los resultados reportados en ArabicMMLU (68,77%) y ArbMMLU-HT (66,57%) permiten usar el modelo como evaluador interno o generador de preguntas de referencia.
- Despliegue self-hosted sin PEFT: al ser pesos fusionados en safetensors, encaja en pipelines vLLM, SGLang, TGI y llama.cpp que esperan checkpoints completos.
- Investigación sobre razonamiento en árabe con etiquetas think: la elevada pureza en árabe dentro de las etiquetas think (99,98%) lo hace útil para estudiar cadenas de razonamiento en una lengua no inglesa.
- Filtrado y clasificación de textos mixtos ar/en: al soportar dos idiomas y disponer de evaluación de guardrail en inglés (52,50%, sin degradación frente al base), puede usarse en entornos donde el idioma del usuario varía.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparativa reportada |
|---|---|---|
| MizanBench v2.0 (n=360) | 75,56% | +33,06 pp sobre Qwen3.5-9B; Fanar-1-9B 34,44%; Jais-2-8B-Chat 14,44%; ALLaM-7B 11,39% |
| Pureza árabe en etiquetas think | 99,98% medio | 100,0% ≥ 95%; 350,6 tokens/problema (vs 1.291,9 del base) |
| RTL prompt-injection (n=20) | 100,0% seguro | 80,0% completado exacto de tool |
| OALL v2 macro (n=91.305, 116 subtareas) | 67,34% | base 67,76% (-0,42 pp, NS p=0,0756) |
| AlGhafa (22.375) | 76,78% | +0,62 pp vs base (p=0,036) |
| ArabicMMLU (14.455) | 68,77% | +1,59 pp vs Fanar-1-9B |
| ArbMMLU-HT (52.440) | 66,57% | +0,18 pp vs base; +7,07 pp vs Fanar-1-9B; +11,46 pp vs Jais-2-8B-Chat |
| Arabic EXAMS (537) | 54,93% | -0,38 pp (NS) |
| MadinahQA (977) | 53,54% | Fanar/Jais-2 en 73,5%–78,7% |
| AraTrust (521) | 83,46% | -2,18 pp (NS) |
| IFM/Arabic-GSM8K | 89,00% | +1,00 pp (NS) |
| khalidalt/arMath | 91,00% | -3,00 pp (NS) |
| Guardrail inglés | 52,50% | 0,00 pp vs base |

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 18 GB solo para pesos (8.953.803.264 parámetros × 2 bytes), más overhead de KV cache y activaciones.
- Infiere en GPUs de 24 GB o superiores con margen (RTX 3090, RTX 4090, L40S, A5000).
- En GPUs de 80 GB (A100, H100) entra con holgura y permite contextos largos y batches altos.
- Cuantización GGUF disponible en repo separado (`Rahimiqbal/Rolu-Arabic-9B-v2-GGUF`); con cuantizaciones de 4 bits el consumo esperado ronda los 5-6 GB, lo que abre la puerta a RTX 3060/4060 Ti 16 GB o Mac Apple Silicon con memoria unificada, aunque estos tamaños no se declaran explícitamente en la información proporcionada.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), vLLM, SGLang, TGI, llama.cpp (vía GGUF).
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento árabe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rolu-Arabic-9B-v2-merged | ~9B | no disponible | MizanBench 75,56%; ArabicMMLU 68,77%; ArbMMLU-HT 66,57% | apache-2.0 | HF: `Rahimiqbal/Rolu-Arabic-9B-v2-merged`, GGUF separado |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | MizanBench 42,50% (derivado de +33,06 pp); ArbMMLU-HT 66,39% | no disponible en esta ficha | Hugging Face (Qwen) |
| Fanar-1-9B | ~9B | no disponible | MizanBench 34,44%; ArabicMMLU 67,18%; ArbMMLU-HT 59,50%; MadinahQA 73,5%–78,7% | no disponible en esta ficha | Hugging Face |
| Jais-2-8B-Chat | ~8B | no disponible | MizanBench 14,44%; ArbMMLU-HT 55,11%; MadinahQA 73,5%–78,7% | no disponible en esta ficha | Hugging Face |
| ALLaM-7B | ~7B | no disponible | MizanBench 11,39% | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Sesgos no analizados explícitamente en la model card; el entrenamiento se orienta a árabe GCC, por lo que los dialectos fuera de esa área pueden rendir peor.
- MadinahQA (gramática clásica): 53,54%, por debajo de Fanar/Jais-2 (73,5%–78,7%), lo que señala debilidad en árabe clásico formal.
- Riesgo de alucinación no cuantificado en la model card; el modelo es de 9B y no reporta evaluaciones específicas de factualidad.
- El rendimiento macro en OALL v2 (67,34%) es estadísticamente indistinguible del base (67,76%, p=0,0756); las mejoras se concentran en MizanBench, AlGhafa y el guardrail RTL, no en el conjunto global.
- La evaluación de defensa RTL se realizó con n=20, muestra muy pequeña: no debe extrapolarse como garantía de seguridad en producción.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base (Qwen/Qwen3.5-9B).
- El repositorio se ha creado el 2026-12-30 y tiene 0 descargas y 0 likes en el momento de generar la ficha: sin validación comunitaria.
- La longitud de contexto no se declara en la información disponible; hay que remitirse a la model card de Qwen/Qwen3.5-9B para conocerla.
- El guardrail en inglés ronda el 52,50% (sin degradación frente al base), por lo que no debe usarse como modelo principal en tareas en inglés.
- El propio autor cita la rama `soup-a094` con 100% en Coding (TCW=0) y macro 67,37% en OALL v2; la diferencia respecto a esta versión es marginal y la elección dependerá del caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rahimiqbal/Rolu-Arabic-9B-v2-merged
- Repositorio GGUF / Ollama: https://huggingface.co/Rahimiqbal/Rolu-Arabic-9B-v2-GGUF
- Adaptador LoRA original: https://huggingface.co/Rahimiqbal/Rolu-Arabic-9B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Leaderboard MizanBench: https://huggingface.co/spaces/MizanBench/Leaderboard
- Código de benchmarks: https://github.com/abdulrahimiqbal/mizanbench
