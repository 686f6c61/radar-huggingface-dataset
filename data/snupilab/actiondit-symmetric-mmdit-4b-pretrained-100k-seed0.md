# snupilab/ActionDiT-Symmetric-MMDiT-4B-Pretrained-100k-seed0

## Resumen

ActionDiT-Symmetric-MMDiT-4B-Pretrained-100k-seed0 es un modelo de política para robótica (pipeline `robotics`) desarrollado por el laboratorio snupilab, publicado bajo el marco de trabajo que el autor etiqueta como `actiondit` y `rep4act`. Se trata de un modelo de difusión de acciones (Diffusion Transformer aplicado a acciones, "ActionDiT") con una variante simétrica de un backbone multimodal tipo MMDiT, preentrenado sobre un conjunto de 100.000 trayectorias o episodios y con la semilla 0 como referencia reproducible. El checkpoint contiene 5.781.184.033 parámetros en formato safetensors, lo que lo sitúa en la categoría de modelos de aproximadamente 4B-6B parámetros, con un repositorio de 19,4 GB.

El modelo no es un LLM conversacional ni un modelo generativo de texto: es un componente de investigación orientado a la generación de secuencias de acciones para control robótico, presumiblemente a partir de observaciones visuales y posiblemente instrucciones lingüísticas, dado el componente multimodal MMDiT. Su relevancia actual radica en la tendencia creciente hacia políticas robóticas basadas en transformers de difusión con backbones multimodales compartidos, que permiten condicionar la acción en observaciones visuales y contexto textual de forma unificada.

La información pública disponible es muy limitada: el acceso está restringido (gated) en Hugging Face, no se especifican licencia ni idiomas, y no se han publicado resultados de benchmarks en la información proporcionada. Esta ficha se construye a partir de los metadatos del repositorio y de la nomenclatura del modelo, indicando explícitamente los campos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ActionDiT (Diffusion Transformer para acciones) con backbone multimodal simétrico tipo MMDiT, según nomenclatura del autor; detalles internos no disponibles |
| Parametros totales | 5.781.184.033 (≈5,78B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (acceso restringido/gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La nomenclatura del repositorio indica una arquitectura ActionDiT, es decir, un transformer de difusión que genera secuencias de acciones mediante un proceso de denoising iterativo, combinado con un backbone MMDiT (Multimodal Diffusion Transformer) en variante "simétrica". En la familia MMDiT, las modalidades (típicamente imagen/texto, aquí posiblemente observación/acción) se procesan con ramas paralelas de atención que intercambian información mediante atención conjunta, lo que permite condicionar la generación de acciones en representaciones visuales y, si procede, lingüísticas. El término "Symmetric" sugiere que ambas ramas comparten configuración o pesos de forma simétrica, aunque el detalle exacto no está documentado en la información disponible.

El checkpoint se etiqueta como "Pretrained-100k-seed0", lo que apunta a un preentrenamiento sobre 100.000 episodios o muestras y a una ejecución con semilla 0, probablemente parte de una batería de experimentos reproducibles. No se dispone de información sobre el número de tokens, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas más allá de lo que sugiere el nombre. No se han publicado detalles de entrenamiento en la información disponible.

## Capacidades

- Generación de acciones para control robótico mediante difusión (ActionDiT), presumiblemente a partir de observaciones visuales.
- Condicionamiento multimodal a través del backbone MMDiT, que integra modalidades en un transformer de difusión compartido.
- Preentrenamiento a gran escala (100k) orientado a servir como base para fine-tuning en tareas de manipulación o navegación.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje conversacional).
- Soporte de agentes y razonamiento multi-step: no documentado; el modelo genera acciones, no planes simbólicos.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): el componente MMDiT sugiere entrada visual; no se documentan modos de razonamiento ni audio.

## Casos de uso

- Investigación en políticas de imitación: usar el checkpoint como inicialización para fine-tuning con datos propios de teleoperación, aprovechando el preentrenamiento sobre 100k episodios para reducir el coste de entrenamiento desde cero.
- Manipulación robótica con condicionamiento visual: integrar el modelo en un bucle de control que reciba observaciones de cámara y emita secuencias de acciones, adecuado por su naturaleza de política de difusión.
- Reproducción de experimentos: al estar etiquetado con semilla 0, sirve como referencia para replicar resultados del marco rep4act en entornos simulados.
- Benchmarking de arquitecturas ActionDiT frente a políticas basadas en transformers autorregresivos o en flow matching.
- Generación de trayectorias sintéticas en simulación para aumentar datasets de entrenamiento de otros controladores.
- Estudio de backbones MMDiT aplicados a robótica: el modelo permite analizar cómo el intercambio de información entre modalidades afecta a la calidad de las acciones generadas.
- Base para ablaciones de simetría: la variante "Symmetric" permite comparar frente a configuraciones asimétricas del mismo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,78B parámetros en safetensors, los pesos en fp16/bf16 ocupan aproximadamente 11,6 GB; en fp32, unos 23,1 GB. La inferencia de difusión requiere además memoria para activaciones y buffers de denoising, por lo que conviene prever margen adicional.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para inferencia cómoda en precisión nativa; RTX 4090 (24 GB) puede ser suficiente en bf16 con batch pequeño.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, 4090) usando bf16 y batch reducido; en 16 GB requeriría cuantización, no documentada por el autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de robótica con pesos safetensors, el despliegue habitual sería mediante PyTorch y el código del marco rep4act/actiondit, no disponible en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa con otras políticas robóticas de difusión.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; no es posible descargarlo sin autorización.
- Licencia no especificada: no se puede asumir uso comercial permitido; debe consultarse con el autor antes de cualquier despliegue en producción.
- Idiomas no disponibles: no se documenta soporte lingüístico, lo que impide evaluar su comportamiento con instrucciones en castellano u otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento que respalde su uso fuera de investigación.
- Riesgo de sobreajuste al dataset de preentrenamiento: al ser un checkpoint preentrenado sobre 100k episodios, su transferencia a dominios robóticos distintos no está validada.
- Naturaleza de difusión: la generación iterativa de acciones implica latencia mayor que políticas autorregresivas de un solo paso, lo que puede limitar su uso en control en tiempo real.
- Documentación escasa: sin model card detallada, no se conocen sesgos, limitaciones de contexto ni caveats de producción.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, código ni tareas conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/snupilab/ActionDiT-Symmetric-MMDiT-4B-Pretrained-100k-seed0
- Repositorio del autor (snupilab): https://huggingface.co/snupilab
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
