# tyzhu/Ouro-2.6B-TOFU-original

## Resumen

Ouro-2.6B-TOFU-original es un checkpoint de investigación derivado de ByteDance/Ouro-2.6B, un transformer con pesos compartidos entre iteraciones (looped transformer) de 2.667.974.657 parámetros. El autor, tyzhu, lo ha ajustado (fine-tuning) sobre la totalidad del dataset TOFU (4.000 ejemplos, cinco épocas), un conjunto de preguntas y respuestas sobre autores ficticios diseñado para estudiar desaprendizaje automático (machine unlearning).

Este checkpoint representa el punto de partida "antes del desaprendizaje" del estudio, y sirve como base para los checkpoints NPO@4 y LoopNPO del mismo autor. Su relevancia es metodológica: permite comparar cómo un modelo con pesos reutilizados entre loops olvida información de forma desigual según la iteración, algo que no se puede analizar con transformers estándar.

El modelo está pensado exclusivamente como artefacto de investigación. El propio autor indica explícitamente que no está destinado a despliegue en producción. Los pesos se almacenan en FP32 y el repositorio ocupa 10,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformers con pesos compartidos entre loops), código personalizado de Ouro |
| Parametros totales | 2.667.974.657 (2,67B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers, custom_code) |
| Modelo base | ByteDance/Ouro-2.6B |
| Dataset de ajuste | locuslab/TOFU (4.000 ejemplos, 5 épocas) |
| Versión de transformers probada | 4.57.1 (con trust_remote_code=True) |
| Tamaño del repositorio | 10,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ouro-2.6B, un transformer con pesos compartidos entre iteraciones (looped transformer): en lugar de apilar capas independientes, reutiliza el mismo bloque de pesos durante varios loops, lo que permite mayor profundidad efectiva con menos parámetros únicos. Según la model card, el acceso por loop se realiza con la función `readouts` del paquete `looped-unlearning`, indicando que las lecturas intermedias de cada iteración son accesibles.

El ajuste se realizó sobre el dataset completo TOFU con 4.000 ejemplos durante cinco épocas. No se indica en la información disponible si hubo RLHF, DPO u otras etapas posteriores. El checkpoint está almacenado en FP32, lo que explica el tamaño de 10,7 GB para un modelo de 2,67B parámetros.

## Capacidades

- Generación de texto en inglés, en formato conversacional (etiqueta `conversational`).
- Ajuste específico sobre el dataset TOFU de autores ficticios: responde preguntas sobre esos perfiles.
- Acceso a las lecturas (logits) por cada loop individual mediante el paquete `looped-unlearning`, lo que permite analizar el comportamiento iteración por iteración.
- Soporte de carga mediante `transformers` con `trust_remote_code=True` (código personalizado de Ouro).
- No hay información disponible sobre tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Línea base para estudios de desaprendizaje: se usa como punto de referencia "antes del olvido" para comparar con los checkpoints NPO@4 y LoopNPO y medir cuánta información retiene o elimina cada método.
- Investigación sobre olvido desigual en transformers con pesos compartidos: permite medir la retención de conocimiento a lo largo de los loops (por ejemplo, con `readouts` en los loops 1 a 4) para ver si el olvido varía entre iteraciones.
- Reproducción de experimentos del paper: cualquier investigador puede cargar este checkpoint, aplicar los métodos de desaprendizaje de `looped-unlearning` y verificar los resultados publicados.
- Evaluación de métricas de unlearning sobre TOFU: sirve para calibrar métricas estándar (retain, forget, MMLU) sobre un modelo en inglés con contexto conversacional.
- Análisis de interpretabilidad por loop: la función `readouts` permite inspeccionar los logits de cada iteración y caracterizar cómo evoluciona la representación de la pregunta a lo largo de los loops.
- Docencia y divulgación técnica: ejemplo reproducible de un transformer no estándar junto con un caso típico de unlearning, con código y pesos públicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP32: los pesos ocupan aproximadamente 10,7 GB, por lo que el modelo necesita al menos ~12 GB de VRAM para inferencia en bfloat16/FP32 sin cuantización; en bfloat16 (como en el ejemplo de la model card) se reduce a unos ~5,4 GB de pesos más el overhead de activaciones.
- GPU recomendadas: GPUs de 16 GB o más para cargar en bfloat16 con holgura (A100, H100, RTX 4090); una RTX 3090/4080 de 24 GB/16 GB es suficiente en bfloat16.
- En GPU de consumo: sí, es viable en RTX 4090, 3090 o 4080 en bfloat16; en FP32 requiere ~12 GB y no cabría en GPUs de menos de 12 GB.
- Opciones de despliegue: carga vía `transformers` con `trust_remote_code=True` y el paquete `looped-unlearning`. El autor no indica soporte para vLLM, llama.cpp, Ollama ni TGI (el código personalizado y la necesidad de `readouts` sugieren que solo `transformers` está probado).
- Latencia y throughput: no disponibles.
- El ejemplo de la model card requiere CUDA y usa `torch.inference_mode()` con dtype bfloat16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ouro-2.6B-TOFU-original (este) | 2,67B | No disponible | Apache 2.0 | Ajustado sobre TOFU completo, checkpoint previo al unlearning |
| ByteDance/Ouro-2.6B | 2,67B | No disponible | No disponible en este documento | Modelo base sin ajuste sobre TOFU |
| Ouro-2.6B-TOFU-NPO4-seed0/1/2 | 2,67B | No disponible | Apache 2.0 | Checkpoints posteriores tras NPO@4 |
| Ouro-2.6B-TOFU-LoopNPO-seed0/1 | 2,67B | No disponible | Apache 2.0 | Checkpoints con desaprendizaje LoopNPO |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoría (looped transformers ajustados para unlearning) en la información proporcionada.

## Limitaciones y advertencias

- Investigación, no producción: el autor afirma explícitamente que son artefactos de investigación para estudiar unlearning y no están destinados a despliegue.
- Solo inglés: la etiqueta de idioma es `en`; no se declara soporte multilingüe.
- Dataset sintético: TOFU contiene autores ficticios; las respuestas no deben tratarse como información factual sobre personas reales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación.
- Contexto: la longitud de contexto no está documentada; no debe asumirse ventana larga.
- Licencia Apache 2.0 permitida para uso comercial, pero las advertencias del autor y la naturaleza del dataset recomiendan no usar el checkpoint para aplicaciones de usuario final.
- Código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio en la carga del modelo; conviene auditar antes de usarlo.
- Dependencia de la versión de transformers: el autor probó con 4.57.1; versiones distintas pueden no funcionar.
- Pesos en FP32: el repositorio de 10,7 GB es considerablemente más pesado que un checkpoint estándar en bf16.
- No hay información sobre sesgos, seguridad ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-original
- Paper: https://arxiv.org/abs/2612.49111
- Código: https://github.com/tongyao-zhu/looped-unlearning
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B
- Dataset: https://huggingface.co/datasets/locuslab/TOFU
- Checkpoint retain90: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-retain90
- Checkpoint NPO4 seed0: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed0
- Checkpoint NPO4 seed1: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed1
- Checkpoint NPO4 seed2: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed2
- Checkpoint LoopNPO seed0: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed0
- Checkpoint LoopNPO seed1: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed1
