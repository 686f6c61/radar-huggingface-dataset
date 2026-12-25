# Walkowicz/kairos-sophron-3.5-4b-mlx

## Resumen

Kairos Sophron 3.5 · 4B (MLX) es un ajuste fino de software de Ingeniería de 4.000 millones de parámetros orientado a código limpio, edición de código y verificación, publicado por el usuario Walkowicz sobre el modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16`. La versión que aquí se documenta es la conversión oficial a formato MLX para Apple Silicon (chips M1/M2/M3/M4), con pesos cuantizados en bf16, 8 bits y 5 bits.

El modelo ha sido entrenado mediante un pipeline de tres etapas denominado Zero-Distillation Pipeline: SFT de doble modo, DPO de alto contraste y RLVR con GRPO y siete verificadores de ejecución. El objetivo declarado es reducir la tasa de alucinación en tareas de edición y verificación de código, no compitiendo por conocimiento general sino por fiabilidad en flujos de desarrollo.

Su relevancia ahora es que permite ejecutar un modelo especializado en calidad de código completamente en local sobre un Mac, sin GPU dedicada, con tamaños de 3,18 GB (5 bits) y 4,54 GB (8 bits), lo que lo hace apto para entornos de desarrollo en portátiles con memoria unificada limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador, derivado de NVIDIA Nemotron-Labs Dory1.0-4B); detalles internos no disponibles |
| Parametros totales | ~4B (4.000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, 8 bits y 5 bits (MLX) |
| Idiomas soportados | Ingles (en) y portugues (pt); la model card cita PT-BR |
| Licencia | openmdw-1.1 (etiquetada como `other` en metadatos) |
| Formato de pesos | safetensors (formato nativo de Apple MLX) |

## Arquitectura y entrenamiento

El modelo partye del checkpoint NVIDIA Nemotron-Labs Dory1.0-4B en BF16, un transformer decodificador de 4.000 millones de parámetros, y se ajusta con tres fases encadenadas: un SFT de doble modo (limpieza y edición de código), un DPO de alto contraste para penalizar ediciones incorrectas frente a correctas y una fase de RL con verificadores (GRPO + RLVR) en la que siete verificadores de ejecución comprueban el resultado del código antes de conceder recompensa. No se publican detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni métodos de RLHF adicionales.

La adaptación a Apple Silicon se realiza con MLX, manteniendo paridad numérica documentada frente a la referencia BF16: coseno medio de 0,999973 y mínimo de 0,999965 para 8 bits, y coseno medio de 0,998951 y mínimo de 0,998430 para 5 bits. No se describe ninguna innovación arquitectónica adicional (attention lineal, decodificación especulativa, MoE ni SSM).

## Capacidades

- Generación de texto orientada a ingeniería de software en inglés y portugués.
- Edición de código existente y propuestas de parches con foco en código limpio.
- Verificación de código: chequeo de resultados frente a especificaciones y a la ejecución.
- Razonamiento en varios pasos limitado a tareas de revisión y depuración.
- No hay soporte declarado de tool calling ni de function calling.
- No hay soporte declarado de visión, audio ni modo de razonamiento explícito (etiquetas think no mencionadas en la información disponible).
- Ejecución local en Apple Silicon mediante MLX (bf16, 8 bits, 5 bits).

## Casos de uso

- Revisión de pull requests en local: el modelo se integraría como pre-revisor que detecta malas prácticas de código limpio en los diffs antes de que lleguen a un revisor humano, aprovechando su ajuste específico en edición y verificación.
- Asistente de refactor en un IDE sobre Mac: con 5 bits ocupa 3,18 GB de memoria unificada, por lo que puede convivir con el editor y el compilador en equipos M1/M2 con 16 GB de RAM.
- Generación de tests de regresión: la fase RLVR con siete verificadores entrena al modelo para proponer código que pasa comprobaciones de ejecución, lo que encaja con la generación de tests comprobables.
- Detección de errores de verificación en pipelines de CI: el modelo puede actuar como filtro previo a la ejecución de la batería de tests, señalando cambios sospechosos para que el pipeline los marque.
- Documentación bilingüe de código: al cubrir inglés y portugués, permite generar comentarios y docstrings en ambos idiomas en proyectos con equipos mixtos.
- Corrección de código en dispositivos sin GPU dedicada: cualquier Mac con Apple Silicon puede ejecutar el modelo en 8 bits (4,54 GB) sin conexión a servicios externos, lo que encaja con entornos con requisitos de privacidad de código.

## Benchmarks y rendimiento

Los únicos datos disponibles son los del "Clean-Code Gate" (`suite_v1`) medidos sobre el checkpoint de referencia BF16:

| Metrica | Resultado |
|---|---|
| Clean-Code Gate (suite_v1) | 26 / 40 (65,0 %) |
| Clean-Code Gate (held-out) | 16 / 20 (80,0 %) |
| Paridad MLX 8 bits vs BF16 | coseno medio 0,999973; minimo 0,999965; 4,54 GB |
| Paridad MLX 5 bits vs BF16 | coseno medio 0,998951; minimo 0,998430; 3,18 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada estimada: 3,18 GB para la cuantización de 5 bits y 4,54 GB para 8 bits; el tamaño del repositorio completo (15,7 GB) incluye las tres variantes y artefactos adicionales.
- Plataforma objetivo: chips Apple M1, M2, M3 y M4 mediante MLX; no se indica soporte para GPU NVIDIA/AMD con este repositorio (para GGUF/Ollama existe la edición `Walkowicz/kairos-sophron-3.5-4b`).
- Cabe en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada para 5 bits; se recomienda 16 GB para 8 bits con holgura.
- Despliegue: librería MLX (`mlx-lm`); no se documentan opciones vLLM, TGI ni llama.cpp en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de contexto de otros modelos en la información proporcionada para establecer una comparativa cuantitativa. Comparativa cualitativa:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kairos Sophron 3.5 · 4B (MLX) | ~4B | no disponible | openmdw-1.1 | Hugging Face, formato MLX |
| nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 (base) | ~4B | no disponible | no disponible | Hugging Face, BF16 |
| Walkowicz/kairos-sophron-3.5-4b (GGUF/Ollama) | ~4B | no disponible | openmdw-1.1 | Hugging Face, GGUF |

## Limitaciones y advertencias

- No hay datos publicados sobre sesgos del modelo ni sobre la composición del dataset de ajuste, lo que impide evaluar sesgos sistemáticos.
- El riesgo de alucinación es relevante en tareas de código generadas sin verificación de ejecución; el entrenamiento con verificadores reduce, pero no elimina, este riesgo.
- El modelo solo cubre inglés y portugués; no hay soporte declarado de castellano.
- La longitud de contexto no está documentada, por lo que no debe asumirse una ventana amplia para repositorios grandes.
- La licencia `openmdw-1.1` impone condiciones específicas (link en la model card); debe revisarse antes de su uso comercial. Los metadatos la etiquetan como `other`.
- El repositorio tiene 0 descargas y 0 "likes" en el momento de la ficha: no hay validación comunitaria de los resultados declarados.
- Los benchmarks presentados provienen únicamente del autor (Clean-Code Gate, suite propia) y no han sido verificados por terceros.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b-mlx
- Edición GGUF / Ollama: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b
- Informe de benchmarks: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b-mlx/blob/main/BENCHMARK.md
- Ficha del dataset de entrenamiento: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b-mlx/blob/main/DATASET_CARD.md
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Texto de licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Artículo referenciado en los tags: arxiv:2312.12450 (https://arxiv.org/abs/2312.12450)
