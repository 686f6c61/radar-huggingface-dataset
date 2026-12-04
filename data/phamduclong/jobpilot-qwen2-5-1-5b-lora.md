# phamduclong/jobpilot-qwen2.5-1.5b-lora

## Resumen

JobPilot Qwen2.5 1.5B LoRA es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct realizado por el usuario phamduclong y publicado en Hugging Face. Se trata de un adaptador LoRA entrenado sobre la versión cuantizada en 4 bits del modelo base (unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit), empleando la librería Unsloth para acelerar el entrenamiento. El modelo hereda la arquitectura transformer decoder-only de la familia Qwen2.5 y está orientado, por su nombre, a tareas de búsqueda de empleo o gestión de candidaturas, aunque la model card no documenta el dataset de entrenamiento ni los objetivos concretos.

El modelo base Qwen2.5-1.5B-Instruct es un modelo compacto de 1.540 millones de parámetros con una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 en la familia Qwen2.5), entrenado por Alibaba Cloud sobre trillions de tokens y alineado mediante RLHF. Este ajuste concreto conserva la licencia Apache 2.0 del original y se distribuye en formato safetensors.

La relevancia de esta ficha es limitada: se trata de una publicación de bajo perfil (0 descargas, 0 likes, sin pipeline declarado ni documentación técnica adicional) que sirve como ejemplo de flujo de trabajo con Unsloth y LoRA, más que como un modelo listo para producción. No hay información pública sobre el corpus de ajuste, las métricas de evaluación ni las capacidades específicas añadidas por el fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste mediante LoRA |
| Parametros totales | 1.540 millones (modelo base Qwen2.5-1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base; no verificada en el ajuste) |
| Tipos de cuantizacion | no disponible; el modelo base se entrenó sobre una versión bnb-4bit |
| Idiomas soportados | inglés (según la model card); el base soporta multilingüe, no confirmado en el ajuste |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0,1 GB |
| Libreria | transformers |
| Modelo base | unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de tipo LoRA (Low-Rank Adaptation) sobre Qwen2.5-1.5B-Instruct. La arquitectura subyacente es un transformer decoder-only con atención causal, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE), característica de la familia Qwen2.5. El ajuste se realizó con Unsloth, una librería que optimiza el entrenamiento de modelos mediante kernels personalizados y gestión eficiente de memoria, lo que según el autor permitió entrenar "2x más rápido" que con el flujo estándar de Hugging Face.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO adicional ni hiperparámetros del LoRA (rango, alpha, dropout). El modelo base Qwen2.5-1.5B-Instruct fue entrenado por Alibaba sobre 18 trillions de tokens y alineado con RLHF, pero esos datos corresponden al modelo original, no al ajuste. El repositorio pesa solo 0,1 GB, lo que sugiere que contiene únicamente los pesos del adaptador LoRA y no el modelo completo fusionado.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, presumiblemente orientado a tareas de empleo por el nombre "jobpilot", aunque no está documentado.
- Soporte de tool calling y function calling: el base Qwen2.5 lo soporta; no confirmado en el ajuste.
- Capacidades multilingües: el base soporta varios idiomas; la model card solo declara inglés.
- Modo de razonamiento extendido (etiquetas think): no disponible en el base 1.5B; no aplica.
- Visión y audio: no soportados.
- Capacidades específicas del ajuste: no documentadas.

## Casos de uso

- Prototipado de asistentes de búsqueda de empleo: el modelo puede generar cartas de presentación o respuestas a ofertas, aunque al ser un ajuste no documentado conviene validar la calidad antes de usarlo.
- Experimentación con LoRA y Unsloth: sirve como ejemplo de referencia para reproducir un pipeline de fine-tuning sobre Qwen2.5-1.5B en una GPU de consumo.
- Generación de texto ligera en inglés: adecuado para entornos con recursos limitados gracias a sus 1.540 millones de parámetros.
- Clasificación o extracción de información en currículums: posible uso si el ajuste se orientó a datos de empleo, aunque no hay evidencia publicada.
- Chat multi-turno con contexto moderado: la ventana de 32.768 tokens del base permite conversaciones largas, aunque el ajuste no la garantiza.
- Base para nuevos ajustes: al ser un LoRA pequeño (0,1 GB), puede servir como punto de partida para fine-tunings posteriores.
- Evaluación comparativa de técnicas de entrenamiento: útil en investigación para medir el impacto de Unsloth frente a otros métodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: ~3 GB para el modelo base de 1.540 millones de parámetros; en 4 bits, ~1 GB.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100, H100 (cualquier GPU con al menos 4 GB de VRAM para el base en fp16).
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama, TGI (el tag text-generation-inference sugiere compatibilidad).
- Latencia y throughput estimados: no disponibles; al ser un modelo pequeño, se espera alta velocidad en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jobpilot-qwen2.5-1.5b-lora | 1.540 M | 32.768 (base) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1.540 M | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama-3.2-1B-Instruct | 1.240 M | 128.000 | Llama 3.2 Community | Hugging Face, muy usado |
| SmolLM2-1.7B-Instruct | 1.700 M | 8.192 | Apache 2.0 | Hugging Face |

El ajuste no aporta mejoras documentadas frente al base; su interés es principalmente como ejemplo de fine-tuning con Unsloth. Para uso en producción, el Qwen2.5-1.5B-Instruct original o Llama-3.2-1B-Instruct ofrecen mayor soporte y documentación.

## Limitaciones y advertencias

- No hay documentación sobre el dataset de entrenamiento, lo que impide evaluar sesgos introducidos por el ajuste.
- Riesgo de alucinación inherente a modelos de 1.5B, especialmente en tareas de razonamiento complejo.
- La model card solo declara inglés; el multilingüismo del base no está confirmado en el ajuste.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del ajuste.
- El repositorio contiene solo el adaptador LoRA (0,1 GB), no el modelo completo; es necesario cargar el base y fusionar o aplicar el adaptador.
- Sin pipeline declarado ni métricas de evaluación: no recomendable para producción sin validación previa.
- 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de que el ajuste funcione según lo esperado.

## Enlaces

- Hugging Face: https://huggingface.co/phamduclong/jobpilot-qwen2.5-1.5b-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
