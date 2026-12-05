# SAC-Flow/XR3-V3-Qwen3.8-27B-r32

## Resumen

XR3-V3-Qwen3.8-27B-r32 es un adaptador LoRA (PEFT) publicado por SAC-Flow sobre el modelo base SAC-Flow/Qwen3.8-27B, un transformer de 27.000 millones de parámetros de la familia Qwen3.8. El adaptador se ha entrenado con supervisión (supervised-fine-tuning) y está orientado al dominio "libero" y a la tarea "xr3", según las etiquetas del repositorio. El rango del adaptador es 32 (r32), lo que se refleja en el nombre del checkpoint.

El repositorio tiene un tamaño de 1,9 GB y se distribuye en formato safetensors bajo licencia Apache 2.0, aunque el acceso está restringido: es necesario aceptar las condiciones en Hugging Face antes de descargarlo. Se trata de un artefacto muy reciente (creado y actualizado el 20 de noviembre de 2026) y con una adopción todavía mínima (16 descargas, 0 likes), por lo que la documentación pública disponible es escasa.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador de bajo rango para un modelo de 27B que puede ajustarse con recursos moderados; por otro, advierte de que la información publicada no permite verificar capacidades, benchmarks ni composición del dataset de entrenamiento, algo crítico antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8 de 27B |
| Parámetros totales | 27B en el modelo base; el adaptador ocupa 1,9 GB en disco (no disponible el número exacto de parámetros del adaptador) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (heredada del modelo base, sin confirmar) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización del base no se especifica) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 sobre el modelo base SAC-Flow/Qwen3.8-27B, un transformer decoder-only de 27.000 millones de parámetros de la familia Qwen3.8. El entrenamiento se realizó con supervisión (supervised-fine-tuning) según las etiquetas del repositorio, y las etiquetas "xr3" y "libero" sugieren un ajuste orientado a un dominio o tarea concreta, aunque no se publica la composición del dataset, el número de tokens ni si hubo etapas de RLHF o DPO.

No se dispone de información sobre innovaciones técnicas del adaptador (por ejemplo, si usa decodificación especulativa, atención lineal o variantes de LoRA como DoRA o rsLoRA). El tamaño del repositorio (1,9 GB) es coherente con un adaptador de rango 32 sobre un modelo de 27B, pero no permite inferir la arquitectura interna del base ni sus detalles de entrenamiento.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.8-27B, sin verificar en este adaptador.
- Código y matemáticas: no disponible confirmación específica para este checkpoint.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas del adaptador no se declaran).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ajuste específico de dominio: las etiquetas "xr3" y "libero" apuntan a un fine-tuning orientado a una tarea concreta, pero no se documenta cuál.

## Casos de uso

- Ajuste de dominio sobre Qwen3.8-27B: el adaptador permite especializar el modelo base en la tarea "xr3" o el dominio "libero" sin reentrenar los 27B completos, cargando el LoRA sobre el base en PEFT.
- Experimentación académica con LoRA r32: útil para estudiar el efecto del rango 32 en tareas de ajuste supervisado sobre modelos de 27B, comparando con rangos menores.
- Prototipado rápido en entornos con recursos limitados: al ocupar 1,9 GB, el adaptador puede combinarse con el base cuantizado para pruebas en una sola GPU, aunque el base de 27B sigue siendo el cuello de botella.
- Investigación en dominios especializados: si "libero" o "xr3" corresponden a un dominio concreto (por ejemplo, robótica o un benchmark específico), el adaptador serviría como punto de partida para evaluar la transferencia del fine-tuning.
- Evaluación de seguridad y alineamiento: permite comparar el comportamiento del base frente al ajustado en la misma tarea, útil para detectar sesgos o degradación introducidos por el SFT.
- Integración en pipelines PEFT: se puede cargar con la librería `peft` y combinarse con el base para servir inferencia mediante vLLM o TGI, siempre que el base esté disponible y se acepten las condiciones de acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 1,9 GB, pero el modelo base de 27B requiere aproximadamente 54 GB en FP16, 27 GB en INT8 y 14-16 GB en cuantizaciones de 4 bits (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 80 GB o H100 para FP16; A100 40 GB o RTX 6000 Ada para INT8; RTX 4090 (24 GB) solo con cuantización de 4 bits del base.
- ¿Cabe en consumer GPU? Sí, únicamente con el base cuantizado a 4 bits en GPUs de 24 GB como la RTX 4090 o la RTX 3090; en FP16 no cabe en consumer.
- Opciones de despliegue: PEFT + Transformers, vLLM (con soporte de adaptadores LoRA), TGI y llama.cpp (si se convierte el base a GGUF y se aplica el adaptador compatible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| XR3-V3-Qwen3.8-27B-r32 | 27B (base) + LoRA r32 | no disponible | Apache 2.0 | Gated en HF | Adaptador de dominio, adopción mínima |
| Qwen3.8-27B (base) | 27B | no disponible | no disponible | no disponible | Modelo base sin ajuste |
| Adaptadores LoRA comparables de la familia Qwen | 27B (base) | no disponible | variable | variable | No se dispone de comparativas publicadas |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Documentación insuficiente: no se publican idiomas, contexto, dataset de entrenamiento ni benchmarks, lo que impide verificar su calidad.
- Riesgo de alucinación: inherente al modelo base y no evaluado en este adaptador.
- Sesgos: no documentados; el SFT sobre un dominio concreto puede introducir sesgos específicos de la tarea.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base, que no se detalla en la información disponible.
- Adopción mínima: 16 descargas y 0 likes, sin evidencia de uso en producción.
- Fecha futura: el checkpoint está fechado en noviembre de 2026, lo que dificulta contrastar su comportamiento con versiones estables.

## Enlaces

- Hugging Face: https://huggingface.co/SAC-Flow/XR3-V3-Qwen3.8-27B-r32
- Modelo base: https://huggingface.co/SAC-Flow/Qwen3.8-27B (referenciado en las etiquetas, no verificado)
- Librería PEFT: https://github.com/huggingface/peft
- Documentación de LoRA en PEFT: https://huggingface.co/docs/peft
