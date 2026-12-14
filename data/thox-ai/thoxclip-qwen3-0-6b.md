# Thox-ai/ThoxClip-Qwen3-0.6B

## Resumen

ThoxClip-Qwen3-0.6B (publicado en el repositorio como ThoxQwen3-0.6B) es un ajuste fino por LoRA de rango 32 sobre el modelo base Qwen/Qwen3-0.6B de Alibaba Qwen, desarrollado por Thox-ai. El modelo está pensado como asistente on-device para ThoxClip, un producto de hardware de la empresa, y se distribuye con pesos abiertos bajo licencia Apache-2.0. El entrenamiento se realizó sobre un corpus propio de 205 ejemplos de conversación y uso de herramientas, posteriormente fusionado en los pesos base.

Con 596 millones de parámetros, se trata de un modelo de tamaño muy reducido, orientado a ejecución local en dispositivos con recursos limitados (edge computing). Se distribuye en formato safetensors fusionado y en una cuantización GGUF Q4_K_M de aproximadamente 397 MB, lo que permite su despliegue en hardware de consumo e incluso en entornos embebidos. La longitud de contexto no está especificada en la información disponible.

La relevancia del modelo reside en su enfoque local-first y en la transparencia de su documentación: el autor declara explícitamente que el modelo requiere un system prompt de "grounding" con hechos del dispositivo y que debe servirse con el modo de razonamiento desactivado. Además, publica su resultado en el conjunto de evaluación interno GATE49 (22/49) como línea base, sin presentarlo como un resultado sólido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parámetros totales | 596.049.920 (0,6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Safetensors (FP original) y GGUF Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Qwen3-0.6B y se ajusta mediante LoRA de rango 32 sobre un corpus autoría de THOX compuesto por 205 ejemplos de conversación y uso de herramientas (chat y tool-use). Los adaptadores LoRA se fusionaron posteriormente en los pesos base, dando lugar a un checkpoint único de 1,19 GB en safetensors. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

El modelo se publica con un requisito operativo explícito: debe servirse con el system prompt de hechos del dispositivo (grounded THOX device-facts) y con el modo de razonamiento desactivado. El autor advierte que un despliegue sin este grounding queda "fuera de contrato". No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogos multi-turno.
- Uso de herramientas (tool calling / function calling), según el corpus de entrenamiento de chat y tool-use.
- Disciplina ante afirmaciones falsas: obtiene 9/10 en la categoría known-false de la evaluación interna GATE49.
- Ejecución on-device y local-first, con soporte para Ollama y Transformers.
- Capacidad de escalado a MeshStack para preguntas fuera de los hechos entrenados (según el autor).
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni razonamiento multi-paso complejo.

## Casos de uso

- Asistente de dispositivo ThoxClip: el modelo está diseñado específicamente para responder consultas sobre el dispositivo usando el system prompt de hechos de THOX, con escalado a MeshStack para preguntas fuera de su alcance.
- Asistente conversacional local en edge: al ocupar menos de 400 MB en Q4_K_M, puede ejecutarse en dispositivos con poca memoria y sin conexión a la nube, preservando la privacidad del usuario.
- Prototipado de agentes con tool calling en entornos restringidos: sirve como base para experimentar con flujos de llamada a funciones en hardware de consumo.
- Filtrado de afirmaciones falsas en dominios acotados: su rendimiento en la categoría known-false (9/10) lo hace adecuado para tareas de verificación simple dentro de un conjunto cerrado de hechos.
- Chat de soporte técnico de alcance limitado: con el grounding adecuado, puede gestionar preguntas frecuentes sobre un producto concreto sin salirse del guion.
- Experimentación académica con fine-tuning de modelos pequeños: su licencia Apache-2.0 y su tamaño permiten usarlo como base para investigar SFT y LoRA en entornos con recursos limitados.
- Integración en pipelines de CI/CD para pruebas de modelos conversacionales: su reducido tamaño facilita ejecutar pruebas automatizadas de diálogo en cada iteración.

## Benchmarks y rendimiento

| Evaluación | Resultado | Notas |
|---|---|---|
| GATE49 (conjunto de desarrollo) | 22/49 | Línea base publicada por el autor |
| GATE49 categoría known-false | 9/10 | Eje comparativamente fuerte del modelo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en safetensors FP; alrededor de 0,4 GB en GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer y en dispositivos edge con memoria limitada.
- Opciones de despliegue: Transformers, Ollama (modelo publicado como `Thox-ai/thoxqwen3-0.6b`), llama.cpp mediante el GGUF Q4_K_M y text-generation-inference (etiqueta endpoints_compatible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThoxClip-Qwen3-0.6B | 0,6B | No disponible | Apache-2.0 | Hugging Face, Ollama |
| Qwen3-0.6B (base) | 0,6B | No disponible | Apache-2.0 | Hugging Face |
| Otros fine-tunes de Qwen3-0.6B | 0,6B | No disponible | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Requiere obligatoriamente el system prompt de grounding con hechos del dispositivo; un despliegue sin él queda fuera del contrato declarado por el autor.
- Debe servirse con el modo de razonamiento desactivado (thinking-off).
- Entrenado únicamente en inglés; no se documenta soporte multilingüe.
- Corpus de entrenamiento muy reducido (205 ejemplos), lo que limita la generalización y aumenta el riesgo de alucinación fuera del dominio entrenado.
- Resultado GATE49 de 22/49, que el propio autor califica de línea base y no de resultado sólido.
- Longitud de contexto no especificada, lo que dificulta planificar su uso en conversaciones largas.
- Aunque la licencia es Apache-2.0, el modelo está diseñado para un producto concreto y su uso fuera de ese contexto puede degradar la calidad de las respuestas.
- No se documentan sesgos específicos, pero al derivar de Qwen3-0.6B puede heredar los sesgos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxClip-Qwen3-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Ollama: `ollama pull Thox-ai/thoxqwen3-0.6b`
