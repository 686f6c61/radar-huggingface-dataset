# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.500.5308` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un checkpoint intermedio: concretamente, los pesos corresponden al paso 500 de un entrenamiento planificado para 5.308 pasos, dentro de una ejecución identificada como `srralfq38_s2` (rama `SRreal`, rama git `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`). No es, por tanto, un modelo final ni una release estable, sino una instantánea de investigación.

El nombre del repositorio incluye la referencia "alfworld", lo que sugiere que el ajuste fino se ha realizado sobre el entorno ALFWorld (un benchmark de tareas de agente en mundos textuales tipo TextWorld). Sin embargo, la model card no documenta el dataset, el objetivo de entrenamiento ni los hiperparámetros más allá de la mención al paso y al schedule. El repositorio incluye únicamente los pesos (no el estado del optimizador), y una carpeta `resume/` con la configuración exacta de entrenamiento, hashes del dataset y commit de git.

Por su tamaño (3.606.752.256 parámetros reales según safetensors) y su base, se trata de un modelo pequeño orientado a experimentación con agentes y razonamiento multi-paso en entornos simulados. Su relevancia actual es limitada: cero descargas, cero likes y ausencia de benchmarks publicados. Es un artefacto de reproducibilidad de un experimento de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 131.072 tokens, pero no se confirma que el fine-tune lo preserve) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El fine-tune no modifica la arquitectura, solo los pesos. El checkpoint corresponde al paso 500 de un schedule de 5.308 pasos, con batch size 16 (indicado en el nombre: `bs16`) y un identificador de ejecución `SRq38_bs16-s2_ILSR.500.5308`.

No se documenta en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO o algún tipo de aprendizaje por refuerzo. El nombre "alfworld" y la rama `repro/srreal` del repositorio `imagined-experience` apuntan a un experimento de investigación sobre agentes en entornos textuales, probablemente con algún método de "experiencia imaginada" (imagined experience) o self-reward. La carpeta `resume/` contiene la configuración exacta, hashes de dataset y commit de git, lo que permite reproducir el entrenamiento, pero esa información no se detalla en la model card. No se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones conversacionales (el modelo base es Instruct).
- Potencial soporte de tool calling y function calling, si el fine-tune no lo ha degradado (no confirmado).
- Razonamiento multi-paso orientado a tareas de agente, presumiblemente entrenado sobre ALFWorld (no verificado).
- Capacidades multilingües: no disponibles; el modelo base soporta varios idiomas, pero no se confirma que el fine-tune los preserve.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Investigación en agentes textuales: el checkpoint puede usarse para reproducir o comparar experimentos sobre ALFWorld y entornos similares, ya que el repositorio incluye la configuración de entrenamiento en `resume/`.
- Evaluación de checkpoints intermedios: al ser el paso 500 de 5.308, permite estudiar la evolución del aprendizaje a lo largo del entrenamiento y comparar con checkpoints posteriores.
- Reproducibilidad de experimentos: la carpeta `resume/` con hashes de dataset y commit de git facilita la réplica exacta del entrenamiento en otras máquinas.
- Fine-tuning adicional sobre tareas de agente: al ser un modelo de 3B, se puede ajustar de nuevo en una sola GPU consumer para tareas específicas de planificación o navegación textual.
- Prototipado de pipelines de agentes con tool calling: si el fine-tune preserva las capacidades del base, puede integrarse en frameworks como LangChain o similares para pruebas de concepto.
- Docencia y experimentación con modelos pequeños: su tamaño (3,6B parámetros, 7,2 GB en safetensors) permite desplegarlo en entornos educativos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (típicamente 9-12 GB en total según longitud de contexto).
- VRAM estimada en cuantización 8 bits: ~4 GB para pesos; en 4 bits: ~2 GB para pesos (aunque no se publican versiones cuantizadas oficiales).
- GPU recomendadas: A100, H100, L40S para producción; RTX 4090, RTX 3090, RTX 4080 para inferencia en fp16.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares, siempre que se use fp16 o cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), transformers con `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.500.5308` | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,2B | 131.072 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, con benchmarks publicados |
| `Qwen/Qwen2.5-3B-Instruct` | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |
| `google/gemma-2-2b-it` | 2,6B | 8.192 tokens | Gemma | Hugging Face | Alternativa pequeña de Google |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 5.308): no representa el modelo final y su rendimiento puede ser inferior al de un entrenamiento completo.
- No se han publicado benchmarks ni evaluaciones, por lo que se desconoce su calidad real en tareas de agente o generación.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- La model card no documenta sesgos, datos de entrenamiento ni composición del dataset, lo que impide evaluar riesgos de sesgo.
- Riesgo de alucinación inherente a los modelos de 3B, especialmente en tareas de razonamiento multi-paso.
- Limitaciones de contexto e idioma no documentadas; no se confirma que el fine-tune preserve la ventana de 131.072 tokens del base.
- Licencia `llama3.2`: restricciones de uso comercial según los términos de la licencia de Llama 3.2, que exigen cumplimiento de la política de uso aceptable y, en algunos casos, atribución.
- No apto para producción sin una evaluación exhaustiva previa: es un artefacto de investigación, no una release estable.
- La carpeta `resume/` contiene configuración y hashes, pero no se garantiza que el entrenamiento sea reproducible sin acceso al entorno original.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- ALFWorld (benchmark): https://github.com/alfworld/alfworld
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
