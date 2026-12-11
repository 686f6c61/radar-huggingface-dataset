# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.1000.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.1000.5234` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio de un proceso de entrenamiento mas largo (paso 1.000 de un total de 5.234), asociado a un experimento de investigación sobre "experiencia imaginada" (imagined experience) aplicado al entorno ALFWorld, un benchmark de tareas de agente en mundos de texto. El nombre del repositorio codifica los hiperparámetros del experimento: batch size 16, brazo "IWM" (probablemente "Imagined World Model"), rutas de datos WM.5299.5299 e IL.1000.5234.

Se trata de un modelo derivado de un transformer decoder-only de 3.606 millones de parámetros, con la arquitectura estándar de Llama 3.2, pero cuyo propósito no es la conversación general sino la experimentación académica con agentes que aprenden de rollouts imaginados en entornos simulados. Es relevante únicamente en el contexto de la investigación sobre agentes y aprendizaje por refuerzo con modelos de lenguaje; no es un modelo de producción ni un lanzamiento oficial.

La información disponible es muy limitada: la model card solo describe el checkpoint, los hiperparámetros y la procedencia del código (repositorio `github.com/patrickamadeus/imagined-experience`). No hay datos de evaluación, idiomas declarados ni detalles de composición del dataset de entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Llama 3.2-3B-Instruct, no confirmada en la card) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en fp16/bf16) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `meta-llama/Llama-3.2-3B-Instruct`: un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo parte de los pesos del Instruct ya ajustados por Meta (SFT más preferencias), y sobre esa base se ha realizado un ajuste adicional.

Según la model card, el checkpoint corresponde al paso 1.000 de un schedule de 5.234 pasos, con batch size 16, dentro de un experimento denominado "imagined experience" (run `srralfiwm`, brazo `IWM`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`). El nombre sugiere entrenamiento sobre ALFWorld con rollouts o "experiencia imaginada" generada por un world model. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO adicional en esta fase. El repositorio incluye una carpeta `resume/` con la configuración exacta, hashes del dataset y commit de git, pero esa información no está disponible en la ficha de Hugging Face.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredados del modelo base Llama 3.2-3B-Instruct.
- Ejecución de tareas de agente en entornos de texto tipo ALFWorld (navegación, manipulación de objetos, cumplimiento de instrucciones en varios pasos).
- Razonamiento multi-paso orientado a la interacción con entornos simulados.
- Posible soporte de tool calling y function calling, heredado del Instruct base (no confirmado en la card).
- Capacidades multilingües heredadas del base (no declaradas explícitamente en esta ficha).
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Investigación en agentes basados en LLM: el modelo sirve como checkpoint intermedio para reproducir experimentos de "imagined experience" sobre ALFWorld, comparando curvas de aprendizaje con otros brazos del mismo run.
- Reproducibilidad académica: el repositorio `resume/` con configuración, hashes y commit permite reanudar o auditar el entrenamiento en la máquina original.
- Evaluación de políticas de agente en entornos de texto: útil para medir tasas de éxito en tareas de ALFWorld antes y después del ajuste.
- Estudio de olvido catastrófico: al ser un fine-tune corto (1.000 pasos) sobre un Instruct, permite analizar cuánto se degradan las capacidades generales del base.
- Baseline en experimentos de RL con world models: punto de comparación frente a políticas entrenadas con experiencia real o con otras variantes del brazo IWM.
- Docencia y divulgación: ejemplo práctico de cómo se nombran y versionan checkpoints intermedios en investigación de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica, unos 8-10 GB para contextos cortos.
- Cuantización a 8 bits: ~4 GB de pesos; a 4 bits: ~2 GB, aunque no se distribuyen versiones GGUF/AWQ/GPTQ en el repo.
- GPU recomendadas: NVIDIA RTX 3090/4090 (24 GB) para fp16 sin problemas; A100/H100 para entrenamiento o evaluación por lotes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares con cuantización o fp16 en contextos moderados.
- Opciones de despliegue: transformers + PyTorch, vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (fine-tune ALFWorld) | 3,6 B | No disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k (según Meta) | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32k | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128k | MIT | Hugging Face |

No hay datos de rendimiento comparativo disponibles para este checkpoint frente a los anteriores.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 1.000 de 5.234): no es un modelo final ni validado; su rendimiento puede ser inferior al del base Instruct en tareas generales.
- Sin evaluación publicada: no hay benchmarks, ni métricas de ALFWorld, ni comparaciones con el base.
- Sesgos y alucinaciones: hereda los del base Llama 3.2-3B-Instruct, sin mitigaciones adicionales documentadas.
- Idiomas: no declarados; se asume el multilingüismo del base, pero sin garantía.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar los términos antes de cualquier despliegue.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad; usar con cautela en producción.
- El estado del optimizador no está incluido; solo se distribuyen pesos, lo que limita la reanudación exacta del entrenamiento sin acceso a la máquina original.
- No se distribuyen cuantizaciones; habría que generarlas a partir de los safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.1000.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- ALFWorld (benchmark): https://alfworld.github.io/
