# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.1500.5234

## Resumen

`alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.1500.5234` es un checkpoint de ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un artefacto de investigación: los pesos corresponden al paso 1.500 de un entrenamiento planificado de 5.234 pasos, dentro de una ejecución identificada como `srralfabreal` con brazo `IWM` y rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo ALFWorld (entornos domésticos simulados para agentes) con alguna variante de "imagined experience" (experiencia imaginada), aunque la model card no lo detalla.

El modelo conserva la arquitectura y el tamaño del base: un transformer decoder-only de 3.606.752.256 parámetros (aproximadamente 3,2B en el backbone más el head de embeddings), con la ventana de contexto nativa de Llama 3.2 3B Instruct (128.000 tokens según la especificación de Meta, aunque la model card no lo confirma). El repositorio ocupa 7,2 GB en formato safetensors.

La relevancia de esta ficha es limitada: es un checkpoint intermedio de un experimento de investigación, con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado, sin idiomas declarados y sin resultados de benchmarks publicados. No debe confundirse con un modelo listo para producción; es material reproducible de un estudio sobre aprendizaje por refuerzo o imitación en agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tuning del base `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el base Llama 3.2 3B Instruct declara 128.000 tokens según Meta |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en fp16/bf16 es convertible a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | no disponible (el base soporta oficialmente 8 idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Paso de entrenamiento | 1.500 de 5.234 |
| Repositorio | 7,2 GB |
| Run / brazo | `srralfabreal` / `IWM`, rama `repro/srreal` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), RoPE y normalización RMSNorm, tal como publica Meta. El checkpoint no modifica la arquitectura; solo ajusta los pesos mediante fine-tuning supervisado o por refuerzo (la model card no especifica el algoritmo exacto, aunque el nombre "IWM" y "imagined experience" apuntan a un método de aprendizaje con experiencias imaginadas, posiblemente model-based RL o world models).

El entrenamiento se realizó con batch size 16 (`bs16` en el nombre), sobre una programación de 5.234 pasos, de los cuales este checkpoint corresponde al paso 1.500. El autor indica que los pesos son "weights only": el estado del optimizador se queda en la máquina de entrenamiento, y el directorio `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. El nombre "alfworld" sugiere que el dataset de entrenamiento está basado en trayectorias del entorno ALFWorld (tareas de manipulación doméstica en texto), pero esto no se confirma en la model card.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del base Llama 3.2 3B Instruct.
- Capacidad potencial para tareas de agente en entornos textuales (ALFWorld), dado el nombre del checkpoint, aunque no hay evaluación publicada que lo confirme.
- Soporte de tool calling / function calling: no confirmado en este checkpoint; el base Llama 3.2 3B Instruct lo soporta oficialmente, pero el fine-tuning puede haber degradado esta capacidad.
- Razonamiento multi-paso y planificación: no evaluado en este checkpoint.
- Capacidades multilingües: no declaradas; se heredan del base solo si el fine-tuning no las ha erosionado.
- Modo "thinking" o etiquetas think: no disponible.
- Visión y audio: no soportados (el base es solo texto).

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint en el repositorio `imagined-experience` para reproducir el paso 1.500 del run `srralfabreal` y comparar con checkpoints posteriores.
- Estudio de dinámica de fine-tuning: analizar cómo evolucionan los pesos y las capacidades entre el paso 1.500 y el 5.234 en tareas de agente.
- Evaluación de métodos de "experiencia imaginada": usar el modelo como baseline en entornos ALFWorld para medir la contribución del método IWM.
- Fine-tuning adicional controlado: partir de este checkpoint para experimentos de RL en entornos textuales, sabiendo que es un estado intermedio y no un modelo final.
- Análisis de degradación de capacidades: comparar el rendimiento en MMLU/HumanEval frente al base para medir el olvido catastrófico inducido por el ajuste.
- Docencia y divulgación: ejemplo práctico de checkpoint intermedio con metadatos de reproducibilidad (hashes, commit, configuración) para enseñar buenas prácticas de trazabilidad en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contextos moderados.
- VRAM en cuantización de 8 bits: ~3,6 GB de pesos; en 4 bits: ~1,8-2 GB de pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16; en RTX 4060 Ti 16 GB, RTX 4070 12 GB o incluso 8 GB con cuantización a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, transformers + accelerate. Al ser safetensors, requiere conversión a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (paso 1.500) | 3,6B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32k | Apache 2.0 | Hugging Face | Alternativa de mayor tamaño y licencia permisiva |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

La comparación directa con el base es la más informativa: este checkpoint debería evaluarse frente a `Llama-3.2-3B-Instruct` para determinar si el fine-tuning mejora las tareas de agente a costa de degradar capacidades generales.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.500 de 5.234), no un modelo final; su rendimiento puede ser inferior al del base en tareas generales.
- No hay benchmarks publicados, por lo que no se puede afirmar ninguna capacidad con rigor.
- Riesgo de olvido catastrófico: el fine-tuning en ALFWorld puede degradar el razonamiento general, el multilingüismo y el tool calling del base.
- Riesgo de alucinación: inherente a los modelos de 3B, y potencialmente agravado por el ajuste en un dominio concreto.
- Idiomas no declarados: no se garantiza el soporte multilingüe tras el fine-tuning.
- Licencia Llama 3.2 Community License: permite uso comercial con restricciones (límite de 700 millones de usuarios mensuales, obligación de atribución "Built with Llama", etc.); revisar los términos antes de producción.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validación externa.
- El estado del optimizador no está incluido; reanudar el entrenamiento exactamente requiere el directorio `resume/` y la máquina original.
- No usar en producción sin una evaluación propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.1500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código citado en la model card: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (entorno de referencia): https://alfworld.github.io/
