# Siah32423/idk325-ckpt

## Resumen

NanoReasoner-300M es un modelo de lenguaje de 352.321.602 parámetros entrenado desde pesos aleatorios por el usuario Siah32423, orientado a razonamiento matemático y generación de código Python. El experimento parte de una premisa poco habitual: comprobar si un agente de programación basado en LLM puede diseñar, entrenar y evaluar otro LLM desde cero con un presupuesto reducido, usando GPUs Modal (B200 y H100) y Google Colab. El resultado es un modelo pequeño que cabe en una GTX 1050 Ti de 4 GB y que prioriza la eficiencia extrema sobre el rendimiento bruto.

La arquitectura es un transformer decoder-only de 24 capas con d_model=1024, GQA 4:1, MLP ReLU², QK-Norm por cabeza, skips tipo U-Net, mezclas residuales x0 y atención híbrida: ventana deslizante de 256 tokens en 18 capas y atención completa de 2048 tokens cada cuatro capas mediante FlexAttention. El tokenizador es un SuperBPE personalizado de 49.152 entradas con separación de dígitos individuales y tokens de control think fijos.

La relevancia actual no está en sus cifras absolutas, que son modestas (6,97 % de precisión estricta en GSM8K greedy), sino en la trazabilidad completa del pipeline: checkpoints por etapa, ablaciones documentadas y una hoja de ruta v2 con arquitectura compatible con Qwen3, entrenamiento en FP8/MXFP8 y destilación verificada. Es material útil para quien estudia recetas de preentrenamiento a pequeña escala, no para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA 4:1, MLP ReLU², QK-Norm por cabeza, skips U-Net, mezclas residuales x0 y atención híbrida (ventana deslizante 256 tokens en 18 capas + atención completa 2048 tokens cada 4 capas con FlexAttention) |
| Parametros totales | 352.321.602 (264,24 M en 24 bloques transformer, 50,33 M en tok_emb atada de 49.152 x 1024, 37,75 M en 3 tablas value_embeds compartidas, 66 escalares aprendidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (ventana deslizante de 256 en la mayoría de capas) |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en float32 como .pt; no se documentan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch .pt (checkpoints por etapa: pretrain_final.pt, midtrain_final.pt, sft_v4_1_final.pt, grpo_v4_1_final.pt, sft_v4_4_final.pt) |

## Arquitectura y entrenamiento

El modelo sigue un diseño decoder-only de 24 capas con d_model=1024, 16 cabezas de consulta y 4 cabezas KV (GQA 4:1), MLP ReLU² de dimensión 4096 y QK-Norm por cabeza. Incorpora conexiones residuales tipo U-Net, mezclas residuales x0 y atención híbrida: 18 capas usan ventana deslizante de 256 tokens y cada cuarta capa aplica atención completa de 2048 tokens con FlexAttention. El tokenizador es un SuperBPE propio de 49.152 entradas con separación de dígitos individuales (0-9) y tokens de control think fijos. El optimizador es MuonWithAdamW, con ortogonalización Polar Express Newton-Schulz de 5 pasos y escalado RMS Moonlight sobre pesos 2D, más AdamW fusionado para embeddings y escalares.

El entrenamiento se divide en tres etapas: preentrenamiento de 65.000 pasos (8,52 B tokens) sobre FineWeb-Edu, Cosmopedia v2, FineMath 4+ y CodeParrot Clean; una fase de cooldown o midtrain de 8.000 pasos (1,07 B tokens) centrada en matemáticas, Python y aritmética, hasta 9,59 B tokens totales; y SFT de 1.600 pasos desde midtrain_final.pt hasta sft_v4_4_final.pt (val_loss=0.4751). Existe además una ablación con 150 pasos de GRPO sobre sft_v4_1_final.pt que aportó +0,84 % en GSM8K greedy. La inferencia local usa decodificación con KV cache y CUDA Graphs en float32.

## Capacidades

- Generación de texto en inglés con modo de razonamiento explícito mediante etiquetas think, con cierre correcto del bloque en el 99,01 % de los casos en el checkpoint SFT recomendado.
- Razonamiento matemático de nivel escolar (GSM8K) y aritmética básica, reforzado en la fase de cooldown.
- Generación de código Python, evaluado con MBPP Pass@4 (16,67 % en el checkpoint SFT final).
- Razonamiento multi-paso dentro del bloque think, con hasta 512 tokens nuevos por respuesta.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes, visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al inglés según la model card.
- Ejecución local en hardware muy modesto (GTX 1050 Ti de 4 GB) gracias a su tamaño y a la decodificación con KV cache.

## Casos de uso

- Investigación sobre recetas de preentrenamiento a pequeña escala: el repositorio incluye checkpoints por etapa (pretrain, midtrain, SFT, GRPO) y notas de ablación, lo que permite reproducir el efecto de cada fase sobre GSM8K y MBPP sin entrenar desde cero.
- Docencia y divulgación de LLMs: el modelo cabe en 4 GB de VRAM y corre a 33,4-49,2 tok/s en float32 en una GTX 1050 Ti, lo que facilita demostraciones en aula sobre tokenización, atención híbrida y modo de razonamiento.
- Baseline para experimentos de RLHF/GRPO: la comparación entre sft_v4_1_final.pt y grpo_v4_1_final.pt sirve como referencia cuantificada del impacto de 150 pasos de GRPO en un modelo de 352 M de parámetros.
- Prototipado de asistentes de matemáticas escolares en inglés: con 6,97 % de precisión estricta en GSM8K no es apto para producción, pero sí para validar pipelines de evaluación y formato de respuesta con etiquetas think antes de escalar a modelos mayores.
- Generación de código Python en entornos educativos o de prueba: el soporte de MBPP con Pass@4 del 16,67 % permite experimentar con prompts y decodificación especulativa sin coste de GPU.
- Estudio de tokenizadores personalizados: el SuperBPE de 49.152 entradas con separación de dígitos es un caso concreto para analizar cómo afecta la tokenización numérica al razonamiento aritmético en modelos pequeños.
- Referencia para destilación y decodificación especulativa: la hoja de ruta v2 documenta pruebas de destilación desde thinkingmachines/Inkling-2-Mini con vLLM y DSpark a 2.244 tok/s de salida, útil para quien diseñe pipelines similares.

## Benchmarks y rendimiento

GSM8K completo (1.319 problemas, greedy, temp=0.0, max_new_tokens=512):

| Checkpoint | Precision estricta | Precision flex | Cierre del bloque think | Limite de 512 alcanzado |
|---|---|---|---|---|
| sft_v4_1_final.pt | 26/1319 (1,97 %) | 33/1319 (2,50 %) | 80,44 % | 259 |
| grpo_v4_1_final.pt | 37/1319 (2,81 %) | 38/1319 (2,88 %) | 94,92 % | 71 |
| sft_v4_4_final.pt | 92/1319 (6,97 %) | 93/1319 (7,05 %) | 99,01 % | 11 |

Held-out de 24 GSM8K + 12 MBPP (k=4, temp=0.65):

| Checkpoint | Pass@1 global | Pass@4 global | Math Pass@4 | Code Pass@4 | Cierre del bloque think |
|---|---|---|---|---|---|
| sft_v4_1_final.pt | 2,08 % | 8,33 % | 8,33 % | 8,33 % | 96,53 % |
| grpo_v4_1_final.pt | 4,2 % | 13,9 % | 16,7 % | 8,3 % | 98,6 % |
| sft_v4_4_final.pt | 7,64 % | 22,22 % | 25,00 % | 16,67 % | 100,0 % |

lm-eval zero-shot (124.839 pares por checkpoint):

| Benchmark | pretrain_final.pt | midtrain_final.pt | sft_v4_1_final.pt | grpo_v4_1_final.pt |
|---|---|---|---|---|
| arc_easy | 42,17 | 45,24 | 40,03 | 39,69 |
| arc_challenge | 24,49 | 25,34 | 25,26 | 25,17 |
| piqa | 59,30 | 58,27 | 59,74 | 59,90 |
| hellaswag | 31,13 | 30,64 | 30,72 | 30,66 |
| winogrande | 49,49 | 49,72 | 48,54 | 49,72 |
| openbookqa | 26,20 | 29,00 | 27,20 | 26,80 |
| mmlu_continuation | 24,91 | 25,20 | 24,63 | 24,48 |

Inferencia local: 33,4-49,2 tok/s en float32 sobre GTX 1050 Ti de 4 GB con decodificación CUDA Graph y KV cache.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,4 GB en float32 para los 352 M de parámetros, más overhead de KV cache y activaciones; la model card confirma ejecución en 4 GB.
- GPU recomendadas: GTX 1050 Ti de 4 GB como mínimo documentado; cualquier GPU consumer con 6 GB o más (RTX 2060, RTX 3060, RTX 4060) ofrece margen holgado.
- Cabe en GPU consumer: sí, la referencia es una GTX 1050 Ti.
- Opciones de despliegue: el repositorio proporciona chat.py con PyTorch y CUDA Graphs; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La hoja de ruta v2 menciona vLLM para destilación, no para servir este modelo.
- Latencia y throughput: 33,4-49,2 tok/s en float32 en GTX 1050 Ti. No se publican cifras para otras GPU ni en cuantización reducida.
- Almacenamiento: el repositorio ocupa 121,9 GB, principalmente por los múltiples checkpoints .pt en float32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoReasoner-300M (sft_v4_4) | 352 M | 2048 | 6,97 % estricta (greedy) | Apache 2.0 | Hugging Face, .pt |
| Qwen2.5-0.5B | 494 M | 32.768 | No disponible en esta ficha | Apache 2.0 | Hugging Face, safetensors/GGUF |
| SmolLM2-360M | 362 M | 8192 | No disponible en esta ficha | Apache 2.0 | Hugging Face, safetensors/GGUF |
| TinyLlama-1.1B | 1,1 B | 2048 | No disponible en esta ficha | Apache 2.0 | Hugging Face, safetensors/GGUF |

La comparación cuantitativa con alternativas no puede completarse porque la información proporcionada no incluye resultados de benchmarks de Qwen2.5-0.5B, SmolLM2-360M ni TinyLlama-1.1B. Las cifras de parámetros y contexto de esos modelos son referencia general y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Rendimiento absoluto bajo: 6,97 % de precisión estricta en GSM8K greedy y 16,67 % de Pass@4 en MBPP. No es apto para uso en producción sin supervisión humana.
- Contexto efectivo limitado: 18 de 24 capas usan ventana deslizante de 256 tokens, lo que restringe el razonamiento sobre entradas largas pese a la atención completa cada cuatro capas.
- Solo inglés: la model card declara únicamente el idioma en; no hay evaluación multilingüe.
- Riesgo de alucinación alto por tamaño y por volumen de entrenamiento (9,59 B tokens), muy por debajo de modelos comparables.
- Sesgos: no se documenta ninguna evaluación de sesgos, toxicidad ni seguridad.
- Sin soporte documentado de tool calling, agentes, visión ni audio.
- Licencia Apache 2.0 permite uso comercial, pero el estado del modelo hace desaconsejable cualquier despliegue comercial sin validación exhaustiva.
- Formato de pesos .pt en float32: no hay versiones cuantizadas oficiales, lo que encarece el almacenamiento (121,9 GB de repositorio) y complica el despliegue en stacks estándar.
- El checkpoint recomendado es sft_v4_4_final.pt; usar pretrain_final.pt o midtrain_final.pt directamente degrada sustancialmente el formato de respuesta y la precisión.
- El proyecto se declara en fase v1 con una v2 planificada que cambiará arquitectura, tokenizador y datos; la API y los checkpoints pueden quedar obsoletos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Siah32423/idk325-ckpt
- Notas de benchmarks y post-mortem: NANO_REASONER_V1_BENCHMARKS.md (referenciado en la model card, dentro del repositorio)
- Plan de la versión v2: NANO_REASONER_V2_600M_PLAN.md (referenciado en la model card, dentro del repositorio)
- Script de destilación de prueba: distill_test_inkling2_modal.py (referenciado en la model card, dentro del repositorio)
- Script de chat local: chat.py (referenciado en la model card, dentro del repositorio)
