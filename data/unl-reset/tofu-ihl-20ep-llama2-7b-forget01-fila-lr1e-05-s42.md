# unl-reset/tofu-ihl-20ep-llama2-7b-forget01-fila-lr1e-05-s42

## Resumen

El modelo `tofu-ihl-20ep-llama2-7b-forget01-fila-lr1e-05-s42` es un derivado de Llama 2 de 7 mil millones de parametros publicado por el usuario `unl-reset` en Hugging Face. Segun la model card, se trata de un modelo "unlearned on TOFU", es decir, un checkpoint al que se le ha aplicado un proceso de desaprendizaje (machine unlearning) sobre el conjunto de datos TOFU (Task of Fictional Unlearning), un benchmark academico disenado para evaluar la capacidad de un modelo de olvidar informacion concreta sin degradar su rendimiento general.

El identificador del repositorio sugiere una configuracion experimental concreta: 20 epocas de entrenamiento, la variante "forget01" del dataset TOFU, un metodo etiquetado como "fila" y una tasa de aprendizaje de 1e-05 con semilla 42. Se trata, por tanto, de un artefacto de investigacion orientado a reproducibilidad de experimentos de unlearning, no de un modelo pensado para uso en produccion.

La relevancia de este tipo de checkpoints es alta en el contexto regulatorio actual (derecho al olvido, RGPD, retirada de datos de entrenamiento), ya que permiten estudiar hasta que punto un LLM puede eliminar conocimiento especifico de su memoria parametrica. El modelo conserva la arquitectura y el tamano del Llama 2 original (6.738.415.616 parametros en formato safetensors), por lo que hereda sus capacidades y limitaciones base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2: 4096 tokens, segun especificacion del modelo base) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion GGUF/AWQ no publicada en el repo) |
| Idiomas soportados | no disponible (Llama 2 esta entrenado principalmente en ingles, con soporte limitado de otros idiomas) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, rotary positional embeddings (RoPE) y atencion multi-cabeza con grouped-query attention en las variantes superiores de la familia (no confirmado para este checkpoint concreto). El modelo parte de los pesos oficiales de Llama 2 y se somete a un proceso de unlearning sobre TOFU, un dataset de 200 autores ficticios con 20 preguntas y respuestas por autor, disenado para medir la fidelidad, robustez y generalidad del olvido.

El nombre del checkpoint indica 20 epocas de ajuste con una tasa de aprendizaje de 1e-05 y semilla 42 sobre la particion "forget01" de TOFU, empleando un metodo identificado como "fila". No se detalla en la model card la composicion exacta del dataset de entrenamiento, el tipo de objetivo de optimizacion (gradient ascent, preference optimization, etc.) ni si se aplico regularizacion sobre el conjunto de retencion. Tampoco se especifica el numero de tokens vistos ni si hubo fases de RLHF o DPO adicionales. Toda esta informacion se considera no disponible a partir de los datos proporcionados.

## Capacidades

- Generacion de texto autoregresiva en ingles (idioma principal de Llama 2).
- Razonamiento basico y respuesta a preguntas de conocimiento general, heredado del modelo base.
- Generacion de codigo y matematicas a nivel de Llama 2 7B, aunque potencialmente degradado por el proceso de unlearning.
- Capacidad de mantener conversaciones multi-turno con el formato de chat de Llama 2 (etiquetas `[INST]` y `<<SYS>>`), si el checkpoint conserva el tokenizador y la plantilla original.
- Soporte de tool calling: no disponible de forma nativa (Llama 2 7B base no incluye function calling entrenado).
- Soporte de agentes y razonamiento multi-paso: limitado, sin entrenamiento especifico.
- Capacidades multilingues: no disponibles de forma declarada; Llama 2 tiene cobertura limitada fuera del ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar metodos de olvido sobre TOFU, permitiendo medir la degradacion de fidelidad frente al modelo original.
- Auditoria de privacidad y cumplimiento: util para estudiar si un modelo puede eliminar informacion personal o copyrighted de sus pesos y como afecta esto a las respuestas ante prompts adversariales.
- Evaluacion de robustez del olvido: permite lanzar ataques de extraccion (jailbreaks, prompting indirecto) para comprobar si el conocimiento "olvidado" reaparece.
- Baseline en papers de unlearning: punto de comparacion para nuevos algoritmos que se evaluen sobre la particion forget01 de TOFU.
- Reproduccion de experimentos academicos: dada la semilla y los hiperparametros incluidos en el nombre, facilita la replicacion exacta de resultados.
- Analisis de degradacion de capacidades: permite cuantificar la perdida de rendimiento en tareas generales (MMLU, GSM8K) tras el proceso de olvido, comparandolo con Llama 2 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de TOFU (truth ratio, ROUGE, probabilidad de retencion) ni de evaluaciones generales como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13-14 GB solo para pesos, mas overhead de KV cache; se recomienda al menos 16 GB.
- VRAM estimada en cuantizacion 8 bits: en torno a 7-8 GB.
- VRAM estimada en cuantizacion 4 bits (si se genera GGUF/AWQ): en torno a 4-5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion a gran escala; RTX 4090 (24 GB) para FP16 sin problema; RTX 3090 (24 GB) tambien suficiente.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB, justo en FP16) y en GPUs de 8 GB con cuantizacion 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), transformers con `accelerate`.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 7B, en A100 se espera un throughput del orden de miles de tokens por segundo en batch, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tofu-ihl-20ep-llama2-7b-forget01-fila-lr1e-05-s42 | 6.738 M | no disponible (Llama 2: 4096) | Unlearning TOFU | llama2 | Hugging Face (0 descargas) |
| meta-llama/Llama-2-7b-hf | 6.738 M | 4096 | Modelo base generalista | llama2 | Hugging Face (ampliamente usado) |
| locuslab/tofu_llama2_7b (modelo original de TOFU) | 6.738 M | 4096 | Fine-tuning sobre TOFU | llama2 | Hugging Face |
| Otros checkpoints de unlearning TOFU (p. ej. variantes NPO, GradDiff) | ~6.738 M | 4096 | Unlearning TOFU | llama2 | Hugging Face |

La comparacion directa con otros metodos de unlearning sobre TOFU requeriria las metricas publicadas en el paper original (Maini et al., 2024), no disponibles aqui. El checkpoint se posiciona como una variante experimental mas dentro de la familia de derivados de Llama 2 7B ajustados sobre TOFU.

## Limitaciones y advertencias

- Modelo de investigacion: sin pipeline declarado, sin descargas ni likes, y con una model card minima; no debe usarse en produccion sin evaluacion previa.
- Riesgo de alucinacion: heredado de Llama 2 7B y potencialmente agravado por el proceso de unlearning, que puede distorsionar la distribucion de respuestas.
- El olvido puede ser superficial: estudios sobre TOFU muestran que el conocimiento "olvidado" a menudo reaparece ante reformulaciones o ataques de extraccion.
- Idiomas: no se declara soporte multilingue; el uso en castellano puede producir respuestas de baja calidad.
- Licencia Llama 2: restringe el uso comercial a menos de 700 millones de usuarios mensuales y exige cumplir la politica de uso aceptable; requiere ademas mantener el aviso de licencia.
- Sesgos: no se documentan evaluaciones de sesgo; Llama 2 presenta sesgos conocidos de genero, raza y religion.
- Sin garantias de que el modelo haya eliminado realmente la informacion objetivo: la ausencia de metricas en la model card impide verificar la eficacia del unlearning.
- Fecha de creacion inusual (2026-12-06): conviene verificar la integridad y procedencia del checkpoint antes de utilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-20ep-llama2-7b-forget01-fila-lr1e-05-s42
- Modelo base Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Paper TOFU (Maini et al., 2024): https://arxiv.org/abs/2401.06121
- Repositorio oficial TOFU: https://github.com/locuslab/tofu
- Licencia Llama 2: https://ai.meta.com/llama/license/
