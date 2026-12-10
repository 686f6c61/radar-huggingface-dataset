# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.2000.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.2000.5297 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio indica que se trata de un experimento de entrenamiento con refuerzo o memoria episódica (la etiqueta "SRmemo" sugiere "symbolic replay memory") aplicado sobre el entorno WebShop, un benchmark de agentes que navegan una tienda online simulada para completar compras. El checkpoint corresponde al paso 2.000 de una programación total de 5.297 pasos, dentro de la rama `repro/srreal` del repositorio GitHub `patrickamadeus/imagined-experience`.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: 3.606.752.256 parámetros totales según los pesos en safetensors, con una ventana de contexto de 128.000 tokens (heredada del modelo base). No se trata de un modelo nuevo entrenado desde cero, sino de una variante especializada para tareas de agente en entornos de compra simulados. La relevancia actual es limitada: es un artefacto de investigación con cero descargas y cero "me gusta", sin model card sustantiva más allá de metadatos de entrenamiento.

La ficha siguiente describe las características conocidas del modelo base y del checkpoint, indicando explícitamente cuando un dato no está disponible en la información proporcionada. No se han publicado resultados de benchmarks ni detalles sobre la composición del dataset de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no confirmada en el checkpoint) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 2.000 de 5.297 |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención agrupada por consultas (GQA), normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con un corpus multilingüe y posteriormente alineado mediante instrucciones y preferencias humanas (SFT + RLHF/DPO), según la documentación pública de Llama 3.2. El checkpoint aquí descrito no modifica esa arquitectura; solo ajusta los pesos.

El ajuste fino se realizó sobre el entorno WebShop, según se deduce del nombre del repositorio y de la referencia al proyecto `imagined-experience`. El autor indica que los pesos corresponden al paso 2.000 de una programación de 5.297 pasos, con brazo "SRmemo" y rama de reproducción `repro/srreal`. El estado del optimizador no se publica; solo los pesos. La carpeta `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, pero esa información no se ha incluido en la model card. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o aprendizaje por refuerzo con recompensas del entorno. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento general, heredados del Llama-3.2-3B-Instruct base.
- Generación de código y resolución de problemas matemáticos básicos, según las capacidades del modelo base.
- Soporte de tool calling y function calling, presumiblemente heredado del modelo base Instruct (no verificado en este checkpoint).
- Capacidad para actuar como agente en entornos multi-paso, orientada específicamente al entorno WebShop (navegación de catálogo, selección de productos, finalización de compra).
- Memoria episódica o de repetición simbólica ("SRmemo"), según la nomenclatura del experimento; no se detalla su implementación.
- Capacidades multilingües del modelo base (8 idiomas oficiales en Llama 3.2), aunque no se confirma que se conserven tras el ajuste fino.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Investigación en agentes de compra simulada: el checkpoint puede evaluarse en el benchmark WebShop para medir la tasa de éxito en tareas de búsqueda y selección de productos, comparando el efecto del ajuste con memoria episódica frente al modelo base.
- Reproducción de experimentos de aprendizaje por refuerzo: dado que el autor publica la configuración en `resume/`, el checkpoint sirve para reproducir la curva de entrenamiento en el paso 2.000 y validar la metodología `imagined-experience`.
- Estudio de olvido catastrófico: al ser un ajuste fino sobre un modelo Instruct, permite analizar cuánto se degradan las capacidades generales (razonamiento, código) tras 2.000 pasos de especialización en un entorno concreto.
- Generación de trayectorias sintéticas para entrenamiento de agentes: el modelo puede producir secuencias de acciones (buscar, filtrar, comprar) que sirvan como datos de imitación para otros agentes.
- Evaluación de robustez en entornos con recompensa escasa: WebShop requiere múltiples pasos y el checkpoint permite medir la degradación del rendimiento cuando el contexto crece.
- Docencia y experimentación con Llama 3.2: al ser un modelo de 3B parámetros, cabe en GPUs de consumo y permite a estudiantes reproducir pipelines de ajuste fino con PEFT/LoRA o entrenamiento completo.
- No se recomienda su uso en producción para atención al cliente real, generación de código crítica ni tareas generales sin una evaluación previa, dado que es un artefacto de investigación sin benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: ~4 GB de pesos, ~6-8 GB en total.
- VRAM estimada en cuantización de 4 bits (si se generara GGUF/AWQ, no publicada): ~2,5 GB de pesos, ~4-6 GB en total.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB) para entrenamiento o contextos largos. Para inferencia en 4 bits, una RTX 3060 de 12 GB o una RTX 4060 Ti de 16 GB serían suficientes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior con cuantización, y en RTX 4090 sin cuantización para contextos moderados.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), Transformers con `device_map="auto"`.
- Latencia y throughput estimados: no disponibles. Para un modelo de 3B en una RTX 4090, se puede esperar un throughput del orden de decenas a cientos de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo (este) | 3,6B | 128k (heredado) | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base, con benchmarks publicados por Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en agentes |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Alternativa con licencia MIT y contexto largo |

La comparación con el modelo base es la más relevante: este checkpoint es una especialización del Llama-3.2-3B-Instruct y no se dispone de métricas que indiquen mejora o degradación frente a él. Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct son alternativas de tamaño similar con licencias más permisivas (Apache 2.0 y MIT), lo que puede ser decisivo para uso comercial.

## Limitaciones y advertencias

- Es un checkpoint de investigación en el paso 2.000 de 5.297; no es un modelo final ni ha sido validado con benchmarks.
- No se documentan sesgos conocidos, pero al derivar de Llama 3.2 hereda los sesgos del corpus de entrenamiento de Meta.
- Riesgo de alucinación: alto en tareas generales, ya que el ajuste fino en WebShop puede degradar las capacidades Instruct originales (olvido catastrófico).
- Limitaciones de contexto e idioma: no se confirma que la ventana de 128k se conserve tras el ajuste; los idiomas soportados no están documentados.
- Restricciones de licencia: la licencia llama3.2 permite uso comercial con condiciones (atribución, límite de 700 millones de usuarios mensuales, políticas de uso aceptable). Es necesario revisar los términos de Meta antes de cualquier despliegue.
- El estado del optimizador no se publica, lo que impide reanudar el entrenamiento exactamente desde el paso 2.000.
- No hay demos, spaces ni ejemplos de uso publicados; la reproducibilidad depende de la carpeta `resume/`, no inspeccionada.
- No apto para producción sin una evaluación exhaustiva en la tarea objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.2000.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto (referenciado en la model card): https://github.com/patrickamadeus/imagined-experience
- Benchmark WebShop (referencia del entorno): no disponible en la información proporcionada.
