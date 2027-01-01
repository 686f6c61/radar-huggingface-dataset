# SLM-Records/ciborro__CiLLM-XS-v2-50M

## Resumen

CiLLM-XS-v2-50M es un modelo de lenguaje base en inglés de 49.730.598 parámetros (41.341.990 sin embeddings) desarrollado por SLM-Records y entrenado al 100 % desde cero bajo el presupuesto estricto de menos de 50 millones de parámetros para la Open SLM Leaderboard. Se trata de un transformer híbrido con innovaciones propias (convoluciones canónicas depthwise, normalización Peri-LN, FFN piramidal con SwiGLU y optimizador Muon) orientado a generación de texto y evaluación zero-shot en tareas de razonamiento básico, matemáticas elementales y sentido común.

El modelo consume 20.250 millones de tokens en tres fases (WSD con meseta estable, cooldown `1 - sqrt` y un ajuste final de baja tasa de aprendizaje con datos sintéticos), sin destilación de logits ni fusión de pesos en la rama principal. Su relevancia radica en demostrar hasta dónde puede llegar un modelo sub-50M entrenado completamente desde cero con datos curados y optimización de precisión, superando a sus predecesores CILLM-3XS y CILLM-2XS entre 2 y 8,5 puntos porcentuales en benchmarks estándar.

La arquitectura emplea 20 capas con dimensión oculta 512, ventana de contexto de 2.048 tokens, vocabulario BPE byte-level de 16.384 tokens y atención GQA con 8 cabezas de consulta y 2 de clave/valor. Los pesos están en safetensors con implementación PyTorch pura en `transformers` (`trust_remote_code=True`), sin extensiones CUDA personalizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Conv1d depthwise causal (Canon-A y Canon-C), Peri-LN, FFN piramidal SwiGLU, GQA y Layer-0 Value Residual |
| Parametros totales | 49.730.598 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (`rope_theta = 10.000`) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; FP32 evaluado) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CiLLM-XS-v2-50M (`CiLLMV2ForCausalLM`) cuenta con 20 capas, `d_model = 512` y un FFN piramidal con `d_ff = [1344]*5 + [1024]*5 + [768]*5 + [512]*5`, más ancho en las capas iniciales y más estrecho en las finales. La atención usa Grouped-Query Attention con 8 cabezas Q y 2 KV (head_dim 64), RMSNorm por cabeza en Q/K y una puerta de salida sigmoide entrenable por cabeza. Incluye convoluciones depthwise causales (kernel 4) como residual antes de la atención (Canon-A) y antes del MLP (Canon-C), normalización Peri-LN (pre y post RMSNorm en las ramas residuales), Layer-0 Value Residual y conexiones residuales de atención por bloques cada 4 capas. El vocabulario es un BPE byte-level de 16.384 tokens con embeddings de entrada y salida compartidos (8.388.608 parámetros).

El entrenamiento es 100 % desde cero en 20.250 millones de tokens, sin destilación de logits del profesor. La fase 1 (0 a 15.000 millones) usa WSD con LR plana y optimizador Muon (LR 0,02, 5 iteraciones Newton-Schulz) para matrices 2D junto a AdamW (LR 6e-4) para embeddings, normas y conv1d, con lote global de 262.144 tokens y precisión bfloat16. Los datos mezclan Nemotron-ClimbMix, FineWeb-Edu, TxT360-v2, Cosmopedia-v2, FineMath-4plus, UltraData-Math y código. La fase 2 (15.000 a 20.000 millones) aplica cooldown `1 - sqrt` hasta un suelo del 5 %, reequilibrando hacia prosa STEM/QA, matemáticas y 21 millones de tokens de aritmética exacta procedural (SynthArith). La fase 3 (0,25 millones finales) es un ajuste suave de baja LR (Muon de 0,003 a 0,00015) con repetición de datos de alta calidad educativa. La rama `soup-p3` combina por proximidad de pesos checkpoints de fase 2 al 35/65 y añade 50 millones de tokens de pulido.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto de 2.048 tokens.
- Razonamiento elemental medido zero-shot en ARC-Easy (46,84 % acc_norm), ARC-Challenge (27,99 %), HellaSwag (33,52 %) y PIQA (63,55 %).
- Aritmética exacta procedural: entrenamiento explícito en sumas, restas, multiplicaciones, divisiones con decimales y precedencia de operadores (ArithMark-3.0: 37,80 % acc_norm).
- Procesamiento de texto educativo y científico en inglés, incluyendo prosa matemática (FineMath-4plus).
- Soporte de tool calling / function calling: no disponible.
- Razonamiento multi-paso con agentes: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Modo thinking: no disponible.
- Visión y audio: no soportados.

## Casos de uso

- Clasificación y puntuación de texto en inglés: usar el modelo como backbone para evaluar dificultad o calidad educativa de fragmentos con la ventana de 2.048 tokens, por ejemplo filtrando corpus de instrucción antes de entrenar modelos mayores.
- Generación de datos sintéticos de aritmética: el entrenamiento explícito en SynthArith permite muestrear problemas de suma, resta, multiplicación y división con decimales para destilación o aumento de datos.
- Automatización de completado de texto corto en aplicaciones web de bajo coste: el modelo cabe en CPU y GPU consumer, lo que permite servir autocompletado en dominios específicos con latencia baja.
- Prototipado de investigación sobre arquitecturas SLM: sus bloques Canon-A/Canon-C, Peri-LN y FFN piramidal son reproducibles en PyTorch puro y sirven como línea base para estudiar efectos de estas técnicas en modelos sub-50M.
- Evaluación de técnicas de optimización (Muon vs AdamW): el repo documenta hiperparámetros exactos, lote global y currículo de fases, útil como referencia en estudios sobre escalado de optimizadores.
- Base para fine-tuning en tareas de inglés de dominio cerrado: con licencia Apache 2.0 y 49,73M de parámetros, se puede reentrenar en GPU consumer (por ejemplo, RTX 4090) para ajustar a dominios como atención al cliente o resúmenes técnicos breves.

## Benchmarks y rendimiento

| Modelo / revision | Parametros | Fusionado | HellaSwag (acc_norm) | ARC-Easy (acc_norm / acc) | ARC-Challenge (acc_norm) | PIQA (acc_norm) | ArithMark-3.0 (acc_norm) |
|---|---:|---:|---:|---:|---:|---:|---:|
| CiLLM-XS-v2-50M (`main`) | 49,73M | No (Rule-03) | 33,52 % (3366/10042) | 46,84 % (1113/2376) / 52,74 % | 27,99 % (328/1172) | 63,55 % (1168/1838) | 37,80 % (378/1000) |
| CiLLM-XS-v2-50M (`soup-p3`) | 49,73M | Sí (Soup+P3) | 33,62 % (3376/10042) | 47,18 % (1121/2376) / 52,90 % | 27,56 % (323/1172) | 65,02 % (1195/1838) | 37,60 % (376/1000) |
| ciborro/CILLM-2XS (v1.5 previo) | 49,81M | No | 31,52 % (3165/10042) | 41,54 % (987/2376) | 24,91 % (292/1172) | 59,90 % (1101/1838) | no disponible |
| ciborro/CILLM-3XS (v1 previo) | 29,78M | No | 29,39 % (2951/10042) | 38,34 % (911/2376) | 24,15 % (283/1172) | 59,19 % (1088/1838) | 32,80 % (328/1000) |

Evaluado zero-shot en `torch.float32` con `EleutherAI/lm-evaluation-harness` y `bencharithmark-3.py`. Ganancias de la rama `main` frente a los predecesores: entre +5,30 y +8,50 pp en ARC-Easy, entre +3,08 y +3,84 pp en ARC-Challenge, entre +3,65 y +4,35 pp en PIQA, entre +2,00 y +4,13 pp en HellaSwag y +5,00 pp en ArithMark-3.0.

## Requisitos de hardware

- VRAM estimada: con 49,73M de parámetros en FP32, ~200 MB de pesos (el repositorio ocupa 0,2 GB); en float16/bf16, ~100 MB; en cuantización de 8 bits, ~50 MB.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 4090, RTX 3090, RTX 3080, RTX 4060) ejecuta el modelo holgadamente; también funciona en CPU sola.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~300 MB de memoria libre, incluso iGPU modernas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (PyTorch puro, compatible con `transformers >= 4.45` y 5.x, sin CUDA personalizada). El repo no documenta scripts de conversión a GGUF ni integración con vLLM, Ollama o TGI; esas opciones no están confirmadas.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | HellaSwag acc_norm | PIQA acc_norm | Disponibilidad |
|---|---:|---:|---|---:|---:|---|
| CiLLM-XS-v2-50M (`main`) | 49,73M | 2.048 | Apache 2.0 | 33,52 % | 63,55 % | Hugging Face (SlM-Records) |
| ciborro/CILLM-2XS (v1.5) | 49,81M | no disponible | no disponible | 31,52 % | 59,90 % | Hugging Face |
| ciborro/CILLM-3XS (v1) | 29,78M | no disponible | no disponible | 29,39 % | 59,19 % | Hugging Face |

No se han incluido comparativas con modelos externos porque la información proporcionada solo documenta los predecesores del mismo autor. La ventaja observable es consistente en todos los benchmarks: +2,00 a +4,13 pp en HellaSwag y +3,65 a +4,35 pp en PIQA frente a CILLM-2XS y CILLM-3XS.

## Limitaciones y advertencias

- Solo entrenado en inglés: no soporta otros idiomas ni código multilingüe.
- Contexto corto (2.048 tokens) comparado con modelos de 4K, 8K o superiores; inadecuado para documentos largos o conversaciones extensas.
- Entrenado como modelo base sin RLHF/DPO: puede generar texto incoherente, repetitivo o factualmente incorrecto, y no está alineado para instrucciones ni seguridad.
- Riesgo de alucinación en tareas factuales: su tamaño (<50M) limita seriamente el conocimiento del mundo, patente en HellaSwag (33,52 %) y ARC-Challenge (27,99 %).
- Advertencia de licencia: Apache 2.0 permite uso comercial, pero debe verificarse si el uso de datasets (Nemotron-ClimbMix, fineweb-edu, finemath, cosmopedia-v2) impone restricciones adicionales de facto sobre datos derivados.
- Requiere `trust_remote_code=True`: la implementación de la arquitectura es código personalizado del autor, no nativa de `transformers`. Auditar el código antes de desplegar en producción.
- La rama `soup-p3` aplica fusión de checkpoints y pulido sintético; para cumplir con la Open SLM Leaderboard RULE 03 (sin mezcla de pesos) debe usarse la rama `main`.
- Diferencia entre ramas pequeña (<1,5 pp en la mayoría de benchmarks); no asumir que `soup-p3` es superaltamente superior a `main`.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SLM-Records/ciborro__CiLLM-XS-v2-50M
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset Arithmark-3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Predecesor CILLM-3XS: https://huggingface.co/ciborro/CILLM-3XS
- Predecesor CILLM-2XS: https://huggingface.co/ciborro/CILLM-2XS
- Dataset Nemotron-ClimbMix: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset Cosmopedia-v2: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-v2
