# PososAgapo/memfp-ckpt-eurollm-9b

## Resumen

`PososAgapo/memfp-ckpt-eurollm-9b` es un repositorio de checkpoints de investigación publicados por el usuario PososAgapo. No se trata de un modelo final utilizable, sino de una colección de pesos intermedios obtenidos tras ejecutar entrenamientos cortos de continuación de preentrenamiento (continued pretraining) sobre el modelo base `utter-project/EuroLLM-9B`. Cada carpeta del repositorio corresponde a una ejecución o paso concreto, con unos pocos cientos de pasos de entrenamiento por run.

El interés del artefacto es doble. Por un lado, sirve como material reproducible para estudiar cómo evoluciona un modelo europeo de 9B parámetros durante un ajuste ligero, sin necesidad de reentrenar desde cero. Por otro, documenta una práctica habitual en investigación: publicar checkpoints intermedios con fines de análisis y trazabilidad, etiquetados explícitamente como `research-checkpoint`.

El modelo subyacente, EuroLLM-9B, es un transformer decoder-only desarrollado por el consorcio utter-project con el objetivo de cubrir las lenguas oficiales de la Unión Europea. Este repositorio hereda esa arquitectura y su licencia Apache 2.0, pero no añade una model card funcional ni garantías de uso en producción: el propio autor advierte de que los pesos «no están pensados como modelos usables».

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de utter-project/EuroLLM-9B) |
| Parametros totales | 9B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base EuroLLM-9B soporta contexto largo, pero el repositorio no lo declara) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponibles en este repositorio; el base EuroLLM-9B está orientado a lenguas oficiales de la UE |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un subdirectorio por run/paso) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `utter-project/EuroLLM-9B`: un transformer decoder-only de aproximadamente 9.000 millones de parámetros, entrenado originalmente por el consorcio utter-project sobre un corpus multilingüe centrado en las lenguas oficiales de la Unión Europea. Este repositorio no modifica la arquitectura; únicamente publica pesos resultantes de continuar el preentrenamiento durante unas pocas centenas de pasos por ejecución.

No se especifican en la información disponible el número exacto de tokens utilizados, la composición del dataset de continuación, ni si se aplicaron técnicas de alineación como RLHF o DPO. El autor indica que se trata de «short continued-pretraining test runs», lo que sugiere experimentos de validación de infraestructura o de dinámica de entrenamiento más que un ajuste orientado a una tarea concreta. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de las que ya incorpora el modelo base.

## Capacidades

- Generación de texto en el estado de preentrenamiento correspondiente al checkpoint cargado; las capacidades finales dependen del paso concreto y no están evaluadas.
- Herencia potencial de las capacidades multilingües del base EuroLLM-9B, aunque no se verifica en este repositorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- Uso previsto: análisis de checkpoints intermedios, reproducibilidad de experimentos y estudio de la dinámica de continued pretraining.

## Casos de uso

- Análisis de dinámica de entrenamiento: cargar distintos subdirectorios del repositorio y comparar la evolución de la perplejidad o de las representaciones internas a lo largo de los pasos, para estudiar cómo se adapta un modelo europeo de 9B a un corpus nuevo.
- Reproducibilidad de experimentos: usar los checkpoints como referencia para validar que una infraestructura de entrenamiento reproduce los mismos pesos o una pérdida similar bajo las mismas condiciones.
- Investigación sobre olvido catastrófico: evaluar si el continued pretraining corto degrada capacidades multilingües previas del base EuroLLM-9B comparando checkpoints tempranos y tardíos.
- Docencia y formación: emplear estos pesos como ejemplo práctico de cómo se publican checkpoints intermedios y cómo se cargan con `AutoModelForCausalLM.from_pretrained` indicando el subfolder correspondiente.
- Auditoría de licencias y trazabilidad: estudiar un caso real de derivación de un modelo Apache 2.0 con checkpoints intermedios, útil para definir políticas internas de publicación de artefactos.
- Base para experimentos propios: partir de un checkpoint intermedio como inicialización para un ajuste posterior, siempre que el equipo asuma que no es un modelo validado para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 18 GB para los 9B parámetros, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 9-10 GB; en 4 bits, en torno a 5-6 GB (estimaciones para el tamaño del base, no verificadas para estos checkpoints).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado; RTX 3090/4080 (16-24 GB) viables con cuantización.
- Cabe en GPU consumer: sí, en tarjetas con 24 GB en FP16 y en tarjetas de 8-16 GB con cuantización de 4-8 bits.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` indicando el subfolder del checkpoint; vLLM, TGI o llama.cpp requieren convertir los pesos o apuntar al subdirectorio concreto.
- Latencia y throughput: no disponibles; dependen del checkpoint y del hardware, y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PososAgapo/memfp-ckpt-eurollm-9b | 9B | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Checkpoints de investigación, no modelo final |
| utter-project/EuroLLM-9B | 9B | contexto largo (según model card del base) | Apache 2.0 | Hugging Face | Modelo base oficial, utilizable |
| Mistral-7B-v0.1 | 7B | 8k tokens | Apache 2.0 | Hugging Face | Alternativa europea de tamaño similar, ampliamente evaluada |
| Llama-3.1-8B | 8B | 128k tokens | Llama 3.1 Community License | Hugging Face | Mayor contexto, licencia con restricciones de uso |

## Limitaciones y advertencias

- No es un modelo utilizable en producción: el propio autor lo etiqueta como `research-checkpoint` y advierte de que los pesos «no están pensados como modelos usables».
- Solo se publican pesos; no hay tokenizador propio, configuración de generación ni model card funcional más allá del README mínimo.
- No se han publicado evaluaciones de sesgo, alucinación ni calidad multilingüe para estos checkpoints.
- El rendimiento depende del paso concreto: checkpoints tempranos pueden generar texto incoherente.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar los términos del base EuroLLM-9B antes de cualquier uso comercial.
- El repositorio ocupa 36,6 GB, lo que implica un coste de almacenamiento y descarga considerable para tratarse de artefactos de investigación.
- No hay garantías de soporte, mantenimiento ni actualizaciones por parte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-eurollm-9b
- Modelo base EuroLLM-9B: https://huggingface.co/utter-project/EuroLLM-9B
