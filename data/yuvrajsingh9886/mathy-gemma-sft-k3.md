# YuvrajSingh9886/mathy-gemma-sft-k3

## Resumen

Mathy SFT (train-k=3) es un ajuste fino completo (full fine-tuning) del modelo SmolLM2-360M-Instruct de HuggingFaceTB, publicado por el usuario YuvrajSingh9886. El modelo está orientado a tareas matemáticas, según indican las etiquetas de la model card (mathy, gsm8k, sft), y se ha entrenado mediante supervisión (SFT) sobre el conjunto de datos GSM8K, con evaluación en el split de test usando tres semillas y k=3.

Con 268.098.176 parámetros (aproximadamente 268 millones), se trata de un modelo pequeño de la familia SmolLM2, diseñado para ejecutarse en hardware muy limitado. La arquitectura subyacente es `gemma3_text` según los metadatos del Hub, aunque el modelo base declarado es SmolLM2-360M-Instruct. El repositorio ocupa 1,1 GB y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su relevancia radica en ser un ejemplo de ajuste fino especializado en razonamiento matemático sobre un modelo compacto, útil para experimentación en entornos con recursos reducidos y para estudiar el efecto del SFT en modelos de menos de 500 millones de parámetros. No obstante, la información pública disponible es muy escasa: no se publican resultados numéricos de benchmarks ni detalles del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (según metadatos del Hub); modelo base SmolLM2-360M-Instruct |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, un transformer decoder-only de aproximadamente 360 millones de parámetros (268 millones según los metadatos de pesos del Hub). Sobre esa base se ha realizado un ajuste fino completo (full fine-tuning), es decir, se actualizan todos los parámetros del modelo, no solo adaptadores. La model card indica que se trata del entrenador `final/` sin checkpoints intermedios.

El entrenamiento se realizó mediante SFT (supervised fine-tuning) con el conjunto de datos GSM8K, según las etiquetas y la referencia a los artefactos del dataset en `YuvrajSingh9886/Mathy/sft/full-k3/`. La evaluación se llevó a cabo sobre el split de test de GSM8K con tres semillas y k=3. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento matemático orientado a problemas de aritmética elemental (GSM8K).
- Resolución de problemas matemáticos de varios pasos, presumiblemente mediante cadenas de razonamiento, dado el formato de GSM8K.
- Ajuste fino supervisado sobre instrucciones, heredado de SmolLM2-360M-Instruct.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación académica con modelos pequeños: el modelo permite estudiar el efecto del SFT completo sobre un transformer de 268 millones de parámetros en tareas matemáticas, con bajo coste computacional y reproducible en una única GPU.
- Evaluación de técnicas de ajuste fino: sirve como referencia para comparar estrategias de entrenamiento (full FT frente a LoRA, distintas semillas, k=3) en modelos compactos.
- Prototipado de asistentes matemáticos en entornos educativos: puede integrarse en aplicaciones de práctica de aritmética elemental donde el coste de inferencia deba ser mínimo y la latencia muy baja.
- Inferencia en dispositivos con recursos limitados: al tratarse de un modelo de ~268 millones de parámetros, es viable su despliegue en CPU o en GPUs de gama baja para tareas de generación de texto acotadas.
- Generación de datos sintéticos matemáticos: puede utilizarse para producir problemas y soluciones de aritmética elemental en pipelines de aumento de datos, siempre que se valide la calidad de las salidas.
- Investigación sobre alucinación en modelos pequeños: permite analizar la fiabilidad de cadenas de razonamiento matemático en modelos de menos de 500 millones de parámetros y comparar con modelos de mayor tamaño.
- Base para nuevos ajustes finos: al estar bajo licencia Apache 2.0, puede reutilizarse como punto de partida para especializaciones adicionales en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación en GSM8K test con tres semillas y k=3, pero no incluye las cifras obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 0,54 GB solo para pesos (268 M × 2 bytes), más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 0,27 GB; en 4 bits, aproximadamente 0,14 GB. Estas cifras son estimaciones basadas en el número de parámetros, no datos publicados.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, así como en A100 y H100, aunque estas últimas están sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: al ser un modelo de arquitectura transformer estándar en safetensors, es compatible previsiblemente con transformers, vLLM, TGI y llama.cpp (previa conversión a GGUF). No se ha verificado la compatibilidad con Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mathy SFT (train-k=3) | 268 M | no disponible | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct (base) | ~360 M | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~500 M | no disponible | Apache 2.0 | Hugging Face |
| Gemma 2 2B | ~2 B | no disponible | Gemma Terms | Hugging Face |

La comparativa se limita a parámetros y licencia, ya que no hay datos de rendimiento publicados para el modelo analizado. Frente a su base SmolLM2-360M-Instruct, Mathy SFT está especializado en matemáticas mediante SFT completo. Frente a Qwen2.5-0.5B-Instruct, el modelo es más pequeño pero su rendimiento no está documentado. Frente a Gemma 2 2B, la diferencia de tamaño es de casi un orden de magnitud y la licencia es más permisiva en el caso de Mathy SFT.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta ningún análisis de sesgos.
- Riesgo de alucinación: alto en modelos de este tamaño, especialmente en razonamiento matemático de varios pasos; no hay evaluación publicada que lo cuantifique.
- Limitaciones de contexto o idioma: la longitud de contexto no está declarada y los idiomas soportados no están especificados; probablemente herede las limitaciones del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, conviene revisar las condiciones del modelo base SmolLM2-360M-Instruct.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub, no hay pipeline declarado y la documentación es mínima; no se recomienda su uso en producción sin una evaluación propia exhaustiva.
- La arquitectura declarada en los metadatos (`gemma3_text`) no coincide con la del modelo base indicado (SmolLM2-360M-Instruct), lo que puede generar problemas de carga con algunas herramientas; conviene verificar la configuración antes de desplegarlo.
- No se han publicado cifras de evaluación, por lo que no es posible verificar la mejora real frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset de artefactos de entrenamiento (referenciado en la model card): https://huggingface.co/datasets/YuvrajSingh9886/Mathy/sft/full-k3/
