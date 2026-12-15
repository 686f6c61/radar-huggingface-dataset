# tahamajs/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor, tahamajs, ha sustituido quirúrgicamente 18 de las 24 capas de atención del decodificador por el operador `dynamic_conv_attention` de la librería NeuralOps, una convolución causal depthwise dinámica que reemplaza la autoatención softmax. Las 6 capas restantes conservan la atención GQA original de Qwen2 como anclas de recuperación contextual, configurando una topología híbrida 3:1.

El objetivo del experimento es evaluar si un operador subcuadrático puede sustituir a la atención estándar en un modelo causal compacto de 494 millones de parámetros sin colapsar el rendimiento, y si la destilación de representaciones ocultas en dos etapas permite recuperar la calidad tras la cirugía. El resultado declarado es una perplejidad de 216,40 en WikiText-2 frente a la línea base del profesor de 15,38, lo que indica que la recuperación es parcial y que el checkpoint es una prueba de concepto de investigación, no un modelo listo para producción.

Es relevante ahora porque documenta de forma reproducible una técnica de "attention surgery" sobre un modelo abierto pequeño, con telemetría completa del proceso de destilación y del colapso inicial (perplejidad de 356.266,72 inmediatamente después del transplante).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: 18/24 capas con `DynamicConvAttention` (convolución causal depthwise dinámica) y 6/24 capas con atención GQA softmax nativa de Qwen2 |
| Parámetros totales | 494 millones (heredados de Qwen2.5-0.5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero el checkpoint no lo declara) |
| Tipos de cuantización | No disponible (pesos publicados en FP16 completo, 1.035,20 MB, más un adaptador) |
| Idiomas soportados | Inglés (etiqueta `language: en` en la model card) |
| Licencia | MIT |
| Formato de pesos | FP16 completo (1.035,20 MB) más adaptador; serialización determinista de NeuralOps, no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión 896, 14 cabezas de consulta y 2 de clave-valor, cabeza de 64 dimensiones, RoPE con theta 1.000.000). La cirugía sustituye las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] por `DynamicConvAttention` envuelto en `QwenAttentionAdapter`, y preserva las capas [3, 7, 11, 15, 19, 23] con atención GQA original. El operador `DynamicConvAttention` genera por token y por cabeza un filtro de K taps mediante `w_t = softmax(MLP(x_t))` y aplica una convolución causal depthwise sobre las proyecciones V; las proyecciones Q y K se anulan (`None`). Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 mediante el adaptador y una única `o_proj` sin duplicación.

El entrenamiento consiste en una destilación de conocimiento de representaciones ocultas en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con caché offline de representaciones del profesor (0 MB de VRAM del profesor en GPU). La etapa 1 (30 % del presupuesto, 96 pasos) congela embeddings, MLPs y `lm_head` y entrena solo módulos de atención y layer norms con AdamW (lr 2,0e-4, weight decay 0,01, clipping de gradiente 1,0) y pesos maestros en FP32 con AMP FP16, minimizando un objetivo combinado de MSE por capa más 0,25 veces (1 menos similitud coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 no queda descrita en la información disponible. La evaluación se realizó en el split de validación de WikiText-2 con longitud de secuencia 512, batch 8 y acumulación de gradiente 4.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Razonamiento y generación de código heredados del modelo base Qwen2.5-0.5B, aunque degradados por la pérdida de perplejidad tras la cirugía.
- Soporte de conversación multi-turno según la etiqueta `conversational` del repositorio.
- Dispatch de kernels en tres niveles (CUDA, Triton y PyTorch) para el operador `DynamicConvAttention`.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como referencia reproducible para estudiar el impacto de sustituir atención softmax por convoluciones dinámicas en modelos causales pequeños, comparando la perplejidad antes y después de la destilación.
- Experimentos de destilación de representaciones: la telemetría publicada (perplejidad previa de 356.266,72 y posterior de 216,40) permite calibrar protocolos de destilación en dos etapas sobre arquitecturas híbridas.
- Banco de pruebas de operadores NeuralOps: útil para validar el dispatch CUDA/Triton/PyTorch y el `QwenAttentionAdapter` en un entorno controlado antes de escalar a modelos mayores.
- Estudio de topologías híbridas: la proporción 3:1 entre capas convolucionales y capas GQA permite analizar qué capas requieren atención completa para mantener la recuperación de contexto global.
- Docencia y formación: ejemplo práctico de "attention surgery" con herencia de pesos y expansión de cabezas KV, adecuado para explicar técnicas de transplante de módulos en transformers.
- Evaluación de eficiencia computacional: al eliminar las proyecciones Q y K en el 75 % de las capas, el modelo reduce el coste por token y puede emplearse para medir latencia y memoria frente al Qwen2.5-0.5B original en una RTX 3090.
- No se recomienda su uso en atención al cliente, generación de código en producción ni tareas que requieran fiabilidad lingüística, dado el deterioro de perplejidad frente al modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validación de WikiText-2 (`wikitext-2-raw-v1`), secuencia 512, en una NVIDIA GeForce RTX 3090 de 24 GB:

| Métrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia con atención GQA softmax exacta |
| Perplejidad del estudiante tras la cirugía (zero-shot) | 356.266,72 | Inmediatamente después del transplante de 18/24 capas |
| Perplejidad del estudiante tras destilación | 216,40 | Tras destilación de representaciones en dos etapas |
| Delta absoluto de perplejidad | -356.050,32 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,94 % | Recuperación respecto al pico posterior a la cirugía |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,0 GB de pesos más overhead de activaciones y caché KV; el repositorio ocupa 1,6 GB en total.
- GPU recomendadas: el autor entrenó y evaluó en una NVIDIA GeForce RTX 3090 de 24 GB; cualquier GPU con 4 GB o más de VRAM debería poder ejecutar la inferencia en FP16.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 3090 o superiores; también en GPUs integradas con suficiente memoria compartida usando cuantización, aunque no se publican pesos cuantizados.
- Opciones de despliegue: la librería `neuralops` con dispatch CUDA/Triton/PyTorch; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y los pesos no están en formatos estándar como safetensors o GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2` | 494 M | No disponible | 216,40 (validación, seq. 512) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 494 M | Hasta 32.768 tokens según el modelo base | 15,38 (referencia del autor) | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente soportado |
| `Qwen/Qwen2.5-1.5B` | 1.500 M | Hasta 32.768 tokens según el modelo base | No disponible | Apache 2.0 | Hugging Face, ampliamente soportado |

La comparativa se limita al modelo base y a la variante de mayor tamaño de la misma familia, ya que no se han identificado otros checkpoints públicos con la misma cirugía de atención en la información disponible.

## Limitaciones y advertencias

- Deterioro severo de calidad: la perplejidad de 216,40 frente a 15,38 del modelo base implica una degradación de más de un orden de magnitud; el modelo no es apto para producción.
- Riesgo elevado de alucinación y de generación incoherente, consecuencia directa de la pérdida de capacidad predictiva tras la cirugía.
- Sesgos: no se han documentado sesgos específicos del checkpoint, pero hereda los del modelo base Qwen2.5-0.5B, no evaluados en la información disponible.
- Limitación de idioma: la model card declara únicamente inglés; no hay evidencia de capacidades multilingües.
- Limitación de contexto: la longitud de contexto efectiva tras la cirugía no está documentada; las capas convolucionales tienen alcance local de K taps y solo 6 capas conservan atención global.
- Restricciones de licencia: licencia MIT para el checkpoint, pero el modelo base Qwen2.5-0.5B se distribuye bajo Apache 2.0; conviene verificar la compatibilidad en usos comerciales.
- Dependencia de la librería `neuralops`: los pesos no están en formatos estándar (safetensors, GGUF) y requieren el código del autor para cargarse, lo que dificulta la integración con stacks habituales.
- Resultados no verificados: el `model-index` marca la métrica de perplejidad como `verified: false`, es decir, declarada por el autor sin validación independiente.
- El repositorio tiene 82 descargas y 0 likes, lo que sugiere una adopción muy limitada y ausencia de revisión por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/dynamic_conv_attention.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
