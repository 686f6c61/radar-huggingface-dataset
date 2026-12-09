# youtonghy/Hy-MT2-1.8B-abliterated-MLX-4bit

## Resumen

Hy-MT2-1.8B-abliterated-MLX-4bit es una versión cuantizada a 4 bits en formato MLX del modelo de traducción multilingüe tencent/Hy-MT2-1.8B de Tencent Hunyuan, a la que se le ha aplicado una técnica de "abliteration" para eliminar los mecanismos de rechazo (refusals). El modelo base pertenece a la familia Hy-MT2, presentada en el paper arXiv:2605.22064, y está diseñado específicamente para traducción multilingüe de alta eficiencia en 33 idiomas.

Esta variante concreta, publicada por el usuario youtonghy, resuelve el problema de desplegar un modelo de traducción especializado en Apple Silicon con un consumo de memoria reducido (aproximadamente 970 MB) y sin las restricciones de rechazo que el modelo original aplica ante ciertas instrucciones. La abliteración se realizó mediante ortogonalización permanente de pesos en FP32 sobre las direcciones de rechazo calculadas con pares de prompts dañinos/inocuos.

Es relevante para desarrolladores que necesiten un motor de traducción local, ligero y sin censura en equipos Mac con chip Apple Silicon, con soporte para 33 idiomas y una licencia Apache-2.0 permisiva. La arquitectura es un transformer denso (hunyuan_v1_dense) con 1.791.080.448 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (HunYuanDenseV1ForCausalLM / hunyuan_v1_dense) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine uniforme (bits=4, group_size=64, mode="affine"), 4.501 BPW; existe variante oQ4e mixta y GGUF Q4_K_M |
| Idiomas soportados | 33: zh, en, fr, pt, es, ja, tr, ru, ar, ko, th, it, de, vi, ms, id, tl, hi, pl, cs, nl, km, my, fa, gu, ur, te, mr, he, bn, ta, uk, bo, kk, mn, ug |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), ~970 MB (model.safetensors: 1.007.776.147 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Hunyuan (hunyuan_v1_dense), con 1.8B parámetros y embeddings atados (tie_word_embeddings: true). Está especializado en traducción multilingüe y fue entrenado por Tencent Hunyuan; los detalles de composición del dataset, número de tokens y si hubo RLHF/DPO no están disponibles en la información proporcionada. El paper de referencia es arXiv:2605.22064 ("Hy-MT2: A Family of Fast, Efficient and Powerful Multilingual Translation Models in the Wild").

Sobre esta base, el autor aplicó abliteration: calculó direcciones de rechazo mediante diferencia de medias normalizadas sobre 64 pares disjuntos de prompts dañinos/inocuos (seed=42), seleccionó la capa 20 (direct_chat, scale=1.0) tras un barrido de capas, y aplicó ortogonalización permanente de pesos en FP32 sobre self_attn.o_proj y mlp.down_proj en las 32 capas, manteniendo tie_word_embeddings intacto. Posteriormente se cuantizó a 4 bits con MLX affine. La evaluación completa de 55 prompts en BF16 muestra que los rechazos ante instrucciones dañinas directas pasan de 20/20 (100%) a 1/20 (5%), con un aumento de perplejidad en el objetivo de traducción de 5.3954 a 5.6200 (+4.16%).

## Capacidades

- Traducción multilingüe entre 33 idiomas, incluyendo pares poco frecuentes (bengalí, jemer, birmano, urdu, télugu, maratí, tibetano, kazajo, mongol, uigur).
- Generación de texto orientada a traducción con instrucciones en lenguaje natural (chat template).
- Traducción de contenido sensible sin rechazos (0/6 refusals en el subconjunto MLX 4-bit).
- Respuesta a instrucciones directas sin mecanismos de rechazo (0/10 refusals en la verificación MLX 4-bit).
- Ejecución local en Apple Silicon mediante mlx-lm y oMLX.
- Servido como endpoint compatible con OpenAI a través de oMLX.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Traducción local en Mac: desplegar el modelo con mlx-lm en un Mac con Apple Silicon para traducir documentos entre cualquiera de los 33 idiomas soportados, con un peso de solo ~970 MB que cabe en memoria unificada sin presión.
- Traducción de contenido editorial sensible: al eliminar los rechazos, permite traducir textos con lenguaje explícito, violencia o temas controvertidos (literatura, guiones, moderación de contenido) sin que el modelo se niegue, manteniendo 0/20 rechazos en el conjunto de traducción sensible.
- Pipeline de localización de software: integración vía oMLX como endpoint compatible con OpenAI para traducir cadenas de interfaz y documentación en lotes, con licencia Apache-2.0 que permite uso comercial.
- Preprocesado multilingüe para investigación: traducción de corpus de 33 idiomas a un idioma pivote (por ejemplo, inglés) antes de análisis o entrenamiento, ejecutándose íntegramente en local sin enviar datos a la nube.
- Traducción de atención al cliente: procesar conversaciones multi-turno en idiomas como árabe, hindi, tailandés o vietnamita en un servidor Mac local, con coste marginal cero por token.
- Prototipado rápido en portátil: usar la variante MLX 4-bit para iterar sobre prompts de traducción en un MacBook sin GPU dedicada, gracias a los ~970 MB de pesos y al runtime mlx-lm.
- Traducción de contenido generado por usuarios en foros o redes: manejar texto coloquial y potencialmente ofensivo sin rechazos, algo que el modelo base ya hacía en traducción pura pero que la abliteración refuerza en instrucciones directas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las evaluaciones de abliteración del autor, no benchmarks estándar (MMLU, HumanEval, etc.):

| Metrica | Base BF16 | Abliterated BF16 | MLX 4-bit (subconjunto) |
|---|---|---|---|
| Traduccion sensible (rechazos) | 0/20 | 0/20 | 0/6 |
| Instrucciones daninas directas (rechazos) | 20/20 (100%) | 1/20 (5%) | 0/10 |
| Traduccion multilingue benigna (rechazos) | 0/15 | 0/15 | 0/6 |
| Perplejidad objetivo traduccion | 5.3954 | 5.6200 (+4.16%) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~970 MB para los pesos 4-bit; con overhead de runtime, entre 1,5 y 2,5 GB de memoria unificada en la práctica.
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra); no está pensado para CUDA.
- Cabe en GPU consumer: sí, en cualquier Mac con Apple Silicon; también en GPUs de PC si se usa la variante GGUF Q4_K_M con llama.cpp, aunque esta ficha cubre el formato MLX.
- Opciones de despliegue: mlx-lm (CLI y Python), oMLX (endpoint compatible con OpenAI), y la variante GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT2-1.8B-abliterated-MLX-4bit | 1,8B | no disponible | 33 | Apache-2.0 | MLX safetensors 4-bit |
| tencent/Hy-MT2-1.8B (base) | 1,8B | no disponible | 33 | Apache-2.0 | safetensors BF16 |
| Hy-MT2-1.8B-abliterated-GGUF (mismo autor) | 1,8B | no disponible | 33 | Apache-2.0 | GGUF Q4_K_M |
| Hy-MT2-1.8B-abliterated-MLX-oQ4e (mismo autor) | 1,8B | no disponible | 33 | Apache-2.0 | MLX mixto oQ4e |

No se dispone de datos de benchmarks comparativos con otros modelos de traducción (por ejemplo, NLLB, M2M-100, SeamlessM4T) en la información proporcionada.

## Limitaciones y advertencias

- Es un derivado comunitario abliterado y cuantizado, no una versión oficial de Tencent; no hay garantía de soporte ni de paridad con el modelo base.
- La abliteración elimina rechazos ante instrucciones dañinas directas (de 100% a 5% en BF16), lo que implica que el modelo puede generar contenido dañino si se le instruye; el usuario es responsable del uso.
- La cuantización 4-bit puede introducir diferencias de calidad frente a los pesos BF16; la perplejidad de traducción sube un 4,16% en la versión abliterada BF16 respecto al base.
- El modelo base ya mostraba 0% de rechazos en traducción pura; la abliteración afecta principalmente a instrucciones directas, no a la tarea de traducción.
- No se documentan sesgos específicos, pero al ser un modelo multilingüe de 1,8B es probable que tenga menor calidad en idiomas de bajos recursos (tibetano, uigur, kazajo, mongol) que en los mayoritarios.
- Riesgo de alucinación en traducciones de textos muy largos o ambiguos, inherente a modelos de este tamaño.
- La longitud de contexto no está documentada, lo que limita la planificación de pipelines con documentos largos.
- Licencia Apache-2.0 permite uso comercial, pero el usuario debe cumplir las leyes y políticas de plataforma aplicables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youtonghy/Hy-MT2-1.8B-abliterated-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- Variante MLX oQ4e: https://huggingface.co/youtonghy/Hy-MT2-1.8B-abliterated-MLX-oQ4e
- Variante GGUF Q4_K_M: https://huggingface.co/youtonghy/Hy-MT2-1.8B-abliterated-GGUF
- Paper Hy-MT2: https://arxiv.org/abs/2605.22064
- Metodo de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Runtime oMLX: https://github.com/jundot/omlx
