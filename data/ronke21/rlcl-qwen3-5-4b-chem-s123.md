# ronke21/rlcl-Qwen3.5-4B-chem-s123

## Resumen

rlcl-Qwen3.5-4B-chem-s123 es un ajuste fino (fine-tuning) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario ronke21 en Hugging Face. El nombre del repositorio sugiere una intervención orientada a mitigar el olvido catastrófico ("forgetting") mediante una técnica etiquetada como "rlcl" (probablemente alguna variante de regularización o continual learning), con pesos LoRA fusionados en el modelo final. El sufijo "chem" apunta a un ajuste sobre datos de dominio químico, y "s123" a una semilla o configuración concreta del experimento.

El modelo hereda la arquitectura y capacidades del Qwen3.5-4B original: un transformer multimodal con pipeline image-text-to-text, es decir, capaz de procesar imágenes y texto conjuntamente. Con 4.659.865.088 parámetros totales (unos 4,66 mil millones), se sitúa en la franja de modelos compactos aptos para despliegue en hardware de gama alta de consumo, aunque el repo ocupa 9,3 GB en safetensors.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de investigación sobre retención de conocimiento tras ajuste fino en dominio específico, más que de un modelo listo para producción. La model card no está disponible en la información proporcionada y el acceso es restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargar los pesos. No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 4.659.865.088 (≈4,66 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no constan) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de la familia Qwen3.5 con capacidad multimodal (entrada de imagen y texto, salida de texto). Sobre esa base se aplicó un ajuste fino con LoRA que posteriormente se fusionó en los pesos finales (tag "lora-merged"), de modo que el checkpoint distribuido no requiere cargar adaptadores por separado. El tag "rlcl" y la mención explícita a "forgetting" indican que el objetivo del entrenamiento era preservar las capacidades del modelo base mientras se especializaba en un dominio concreto (química, según el sufijo "chem").

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni detalles de la técnica "rlcl". Tampoco consta si se emplearon datos multimodales o solo texto durante el ajuste. Cualquier afirmación adicional sobre el proceso de entrenamiento sería especulativa y no se incluye.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3.5-4B (pipeline declarado: image-text-to-text).
- Procesamiento de imágenes junto con texto, dada la modalidad image-text-to-text del pipeline.
- Especialización declarada en dominio químico (sufijo "chem"), presumiblemente en tareas de texto científico-técnico.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (el modelo base Qwen3.5 probablemente lo soporta, pero no se confirma para este ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados en el repo).
- Modo thinking, visión avanzada, audio: no disponible.

## Casos de uso

- Experimentación en olvido catastrófico: el modelo sirve como caso de estudio para investigadores que evalúan cuánto conocimiento general retiene un ajuste fino de dominio tras fusionar LoRA; se compararía su rendimiento en benchmarks generales frente al Qwen3.5-4B original.
- Asistencia en texto químico: dado el sufijo "chem", puede emplearse para redactar o resumir contenido técnico de química, siempre validando las salidas por el riesgo de alucinación en dominios científicos.
- Extracción de información de figuras y tablas: al ser image-text-to-text, permite procesar capturas de espectros, tablas de propiedades o diagramas de reacciones y convertirlos en texto estructurado.
- Prototipado de pipelines multimodales en local: con ~4,66 B de parámetros, es viable para pruebas de concepto en una GPU de consumo con cuantización, sin depender de APIs externas.
- Base para nuevos ajustes de dominio: al estar ya especializado y con LoRA fusionado, puede servir como punto de partida para fine-tunings posteriores en subáreas de química.
- Evaluación comparativa de técnicas de regularización: útil en entornos académicos para contrastar "rlcl" frente a otras estrategias (replay de datos, EWC, LoRA con congelación selectiva) en tareas de retención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 9-10 GB solo para pesos, más overhead de activaciones y caché KV; el repo ocupa 9,3 GB en safetensors.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB; en 4 bits, en torno a 3-4 GB (estimaciones teóricas a partir del número de parámetros, no verificadas para este checkpoint).
- GPU recomendadas: A100 o H100 para inferencia en precisión completa con contexto largo; RTX 4090 (24 GB) o RTX 3090 para fp16 sin problemas; GPUs de 8-12 GB solo con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 y en GPUs de 8 GB con cuantización de 4 bits, siempre que se generen o encuentren pesos cuantizados (no constan en el repo).
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no están confirmados para esta arquitectura concreta en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlcl-Qwen3.5-4B-chem-s123 | ≈4,66 B | no disponible | image-text-to-text | no disponible | gated en HF |
| Qwen/Qwen3.5-4B (base) | ≈4 B (según nomenclatura) | no disponible | image-text-to-text | no disponible en esta ficha | público en HF |
| Alternativas de ~4 B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con el modelo base es la más relevante: este checkpoint añade un ajuste de dominio y fusión de LoRA sobre Qwen3.5-4B, por lo que se espera una degradación o mejora diferencial en tareas generales frente al original, extremo que no puede cuantificarse sin benchmarks publicados.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede limitar la reproducibilidad.
- Licencia no declarada: no se puede confirmar el uso comercial; debe verificarse en la página del repo y en la licencia del modelo base Qwen3.5-4B.
- Sin model card ni documentación: no hay información sobre dataset, hiperparámetros ni evaluación, lo que dificulta auditar el ajuste.
- Riesgo de alucinación en dominio químico: un ajuste fino sobre datos especializados sin evaluación publicada puede producir contenido plausible pero incorrecto; requiere validación experta.
- Posible olvido catastrófico residual: aunque el nombre sugiere mitigación ("forgetting"), no hay evidencia publicada de que las capacidades generales se preserven.
- Idiomas no declarados: se desconoce si el ajuste degradó el multilingüismo del modelo base.
- Sin cuantizaciones publicadas: el despliegue eficiente en VRAM reducida requerirá generarlas localmente.
- Cero descargas y cero likes: modelo sin validación por la comunidad en el momento de la consulta; tratarlo como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen3.5-4B-chem-s123
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
