# reaperdoesntknow/Qwen3.5-2B-Opus-Distil

## Resumen

Qwen3.5-2B-Opus-Distil es un ajuste fino (fine-tune) del modelo base unsloth/Qwen3.5-2B, desarrollado por reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC (Research Division). Se presenta como parte de la línea "Opus-Distil" del portafolio de pesos abiertos del autor y está orientado a generación de texto y razonamiento. El modelo cuenta con 2.274.069.824 parámetros reales según los pesos en safetensors y se distribuye bajo licencia Apache-2.0.

El modelo se entrenó con Unsloth y Hugging Face TRL sobre el checkpoint Qwen3.5-2B de Unsloth, lo que lo sitúa en la familia arquitectónica Qwen3.5 con soporte declarado para entrada imagen-texto (etiqueta image-text-to-text) además de generación de texto. El repositorio ocupa 4,7 GB y la librería de referencia es transformers.

Se trata de un checkpoint experimental de investigación que, según la propia model card, no ha sido evaluado con benchmarks ("Not yet benchmarked"), por lo que debe validarse antes de confiar en sus salidas. Su relevancia actual radica en ser un ejemplo de destilación/ajuste sobre un modelo pequeño (2B) con licencia permisiva, útil para experimentación local y despliegues con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), ajuste fino del base unsloth/Qwen3.5-2B; soporte declarado image-text-to-text |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint unsloth/Qwen3.5-2B, de la familia Qwen3.5, con arquitectura transformer y 2.274.069.824 parámetros totales. La model card declara la etiqueta image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, aunque no se detalla la composición exacta de la arquitectura ni la configuración de atención.

El entrenamiento se realizó con Unsloth y Hugging Face TRL, herramientas habituales para ajuste eficiente en memoria. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. La model card lo describe explícitamente como un "experimental research checkpoint" sin benchmarks publicados.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento de propósito general, derivado del modelo base Qwen3.5.
- Entrada imagen-texto declarada mediante la etiqueta image-text-to-text (capacidad multimodal heredada del base, sin detalles de implementación).
- Soporte multilingüe limitado: el modelo declara únicamente inglés (en).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Experimentación e investigación local: al ser un checkpoint de 2B parámetros con licencia Apache-2.0, es adecuado para probar técnicas de ajuste fino y destilación en hardware modesto antes de escalar a modelos mayores.
- Prototipado de asistentes conversacionales: su naturaleza conversational permite construir demos de chat multi-turno en inglés con requisitos de cómputo reducidos.
- Evaluación de pipelines de destilación: sirve para comparar la calidad de un modelo pequeño ajustado frente a su base, en el contexto de investigación sobre convergencia de capacidades.
- Generación de texto en entornos con restricciones de memoria: con 2,27B parámetros, puede desplegarse en GPUs de consumo para tareas de generación no críticas.
- Base para fine-tunes posteriores: al ser Apache-2.0 y de tamaño pequeño, es un punto de partida razonable para ajustes específicos de dominio en inglés.
- Pruebas de integración con transformers: la model card incluye un snippet de carga con AutoModelForCausalLM y AutoTokenizer, útil para validar pipelines de inferencia estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica explícitamente: "Experimental research checkpoint. Not yet benchmarked — validate outputs before relying on them."

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,27B parámetros, en FP16 se requieren aproximadamente 4,5 GB solo para pesos; en cuantización de 8 bits rondaría 2,3 GB y en 4 bits aproximadamente 1,2 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090 son suficientes; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs modernas con 8 GB o más.
- Opciones de despliegue: transformers (soporte confirmado por la model card); vLLM, llama.cpp, Ollama o TGI no están confirmados para este checkpoint al no publicarse pesos GGUF ni configuraciones específicas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Opus-Distil | 2,27B | no disponible | Apache-2.0 | Hugging Face | Checkpoint experimental sin benchmarks |
| unsloth/Qwen3.5-2B (base) | ~2B | no disponible | no disponible | Hugging Face | Modelo base del que deriva el ajuste |
| Modelos Qwen de ~2B de generaciones previas | ~2B | no disponible | Apache-2.0 (típicamente) | Hugging Face | Alternativa de tamaño similar; datos concretos no disponibles |

La comparación cuantitativa con alternativas no es posible con la información proporcionada, ya que no se han publicado métricas de rendimiento para este checkpoint.

## Limitaciones y advertencias

- Checkpoint experimental sin benchmarks: la model card advierte explícitamente que no ha sido evaluado y que deben validarse las salidas antes de confiar en ellas.
- Riesgo de alucinación: al ser un modelo pequeño (2B) ajustado sin evaluación publicada, la propensión a generar información incorrecta es un riesgo relevante en producción.
- Idiomas: solo se declara inglés; no hay evidencia de soporte para castellano u otros idiomas.
- Sesgos: no disponible información sobre sesgos evaluados; al derivar de un modelo base, puede heredar sesgos de sus datos de entrenamiento.
- Licencia: Apache-2.0 permite uso comercial, pero la ausencia de benchmarks y garantías hace recomendable una validación exhaustiva antes de desplegarlo en entornos productivos.
- Capacidades multimodales: la etiqueta image-text-to-text sugiere soporte de imagen, pero no se documenta su funcionamiento ni calidad; debe tratarse como no verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-Opus-Distil
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
