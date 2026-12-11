# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.2500.5234

## Resumen

`patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.2500.5234` es un ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus. El nombre del repositorio y la model card indican que se trata de un checkpoint intermedio de un experimento de entrenamiento en el entorno ALFWorld, un benchmark de agentes que resuelven tareas de manipulación de objetos en un hogar simulado mediante instrucciones en lenguaje natural. El sufijo "IWM" y la referencia al repositorio `imagined-experience` sugieren trabajo sobre modelos del mundo (world models) o aprendizaje por experiencia imaginada.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: 3.606.752.256 parámetros en formato safetensors, lo que corresponde a un transformer decoder-only denso de aproximadamente 3.600 millones de parámetros. No se trata de un modelo nuevo ni de una arquitectura distinta, sino de pesos ajustados sobre la base de Meta, por lo que hereda sus capacidades generales de generación de texto, razonamiento y soporte multilingüe, aunque el ajuste está orientado a tareas de agente.

La relevancia de esta ficha es limitada desde el punto de vista de producción: el repositorio tiene 0 descargas y 0 likes, no incluye resultados de benchmarks, y la model card es extremadamente escueta. Se publica únicamente como material de investigación reproducible, con los pesos en el paso 2.500 de un schedule de 5.234 pasos. Cualquier evaluación de su calidad debe hacerse empíricamente, ya que no hay métricas publicadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2), fine-tuning de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero el ajuste no lo declara) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se incluyen GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles (heredados del modelo base, no declarados) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct: un transformer decoder-only denso con atención por grupos (GQA), activación SwiGLU y normalización RMSNorm. El checkpoint publicado no modifica la arquitectura, solo los pesos. El repositorio ocupa 7,2 GB, coherente con pesos en precisión de 16 bits para 3.600 millones de parámetros.

El entrenamiento es un fine-tuning sobre el entorno ALFWorld, según se desprende del nombre del repositorio y de la model card. El autor indica que los pesos corresponden al paso 2.500 de un schedule de 5.234 pasos, con batch size 16 (sufijo `bs16`), en la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`, con identificador de ejecución `NR_RUN=srralfiwm` y brazo `IWM`. La model card menciona que el estado del optimizador se queda en la máquina de entrenamiento y que el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La etiqueta "IWM" y el nombre "imagined-experience" apuntan a un método de aprendizaje con experiencia imaginada o modelado del mundo, pero no hay detalle técnico publicado en la información disponible.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama-3.2-3B-Instruct.
- Ajuste específico para tareas de agente en el entorno ALFWorld (manipulación de objetos en un hogar simulado mediante instrucciones en lenguaje natural).
- Soporte de conversación multi-turno, al partir de un modelo Instruct.
- Capacidades de código y matemáticas propias del modelo base, no verificadas tras el ajuste.
- Soporte multilingüe heredado del modelo base, no declarado explícitamente en el repositorio.
- No se documenta soporte de tool calling, function calling ni modo thinking específico en la información disponible.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación en agentes de entorno simulado: el modelo se usaría como política para generar acciones en ALFWorld, evaluando la tasa de éxito en tareas de manipulación de objetos. Es adecuado porque el ajuste está entrenado específicamente sobre ese entorno.
- Reproducción de experimentos: sirve para replicar el entrenamiento descrito en el repositorio `imagined-experience` a partir del paso 2.500, comparando con el checkpoint final del schedule de 5.234 pasos.
- Estudio de aprendizaje con experiencia imaginada: el checkpoint permite analizar cómo evoluciona la política de agente a mitad del entrenamiento frente a modelos entrenados con experiencia real.
- Baseline para comparativas de agentes: al ser un ajuste de Llama-3.2-3B, puede usarse como referencia de un modelo pequeño en tareas de planificación de acciones.
- Fine-tuning posterior: los pesos safetensors pueden servir como punto de partida para otros ajustes sobre tareas de agente, dado su tamaño reducido.
- Docencia y experimentación con modelos de 3B: cabe en hardware modesto y permite ilustrar el ciclo completo de ajuste de un modelo Instruct para tareas de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB; en 4 bits, en torno a 2,5-3 GB (cuantizaciones no publicadas por el autor, habría que generarlas).
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para fp16; RTX 4060 Ti de 16 GB o superiores para cuantizaciones.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB usando cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, previa conversión a GGUF; el repositorio solo incluye safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWMreal) | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face |

La comparación relevante es con el modelo base: este checkpoint es un ajuste del Llama-3.2-3B-Instruct, por lo que su rendimiento general no debería superar al base salvo en la tarea específica de ALFWorld, y no hay datos que lo confirmen. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la ausencia de benchmarks publicados en este repositorio.

## Limitaciones y advertencias

- No hay resultados de benchmarks ni evaluación publicada: se desconoce su calidad real incluso en ALFWorld.
- Es un checkpoint intermedio (paso 2.500 de 5.234), no el modelo final del entrenamiento.
- El ajuste sobre ALFWorld puede degradar capacidades generales del modelo base (olvido catastrófico), algo no evaluado.
- Riesgo de alucinación inherente a los modelos de 3B, especialmente en razonamiento multi-paso.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; debe revisarse la Llama 3.2 Community License antes de cualquier despliegue.
- No se declaran idiomas soportados ni se han validado capacidades multilingües tras el ajuste.
- El repositorio no incluye cuantizaciones ni pipeline declarado, lo que complica el despliegue directo.
- El estado del optimizador no está incluido, por lo que no se puede reanudar el entrenamiento exactamente desde este checkpoint sin la configuración de `resume/`.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.2500.5234
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
