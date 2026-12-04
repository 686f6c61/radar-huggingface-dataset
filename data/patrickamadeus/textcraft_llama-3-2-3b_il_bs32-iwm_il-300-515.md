# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.300.515

## Resumen

`textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.300.515` es un checkpoint de ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de una instantánea intermedia del entrenamiento: concretamente, los pesos correspondientes al paso 300 de una planificación de 515 pasos, con un tamaño de lote (batch size) de 32 y la variante identificada como "arm IL" dentro de la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`.

El nombre del repositorio sugiere un experimento de investigación en torno a "imagined experience" o "imagined world model" (iwm), probablemente orientado a estudiar cómo el ajuste fino sobre experiencias sintéticas o imaginadas afecta al comportamiento del modelo base. No obstante, la model card no proporciona ninguna descripción de la tarea, el dataset ni los objetivos del entrenamiento, por lo que estas interpretaciones son hipótesis basadas únicamente en la nomenclatura.

Por su relevancia práctica: al ser un checkpoint intermedio de un experimento de investigación, no está pensado como modelo de producción. Su interés es principalmente académico o reproducible, ya que el autor indica que el estado del optimizador y la configuración exacta de entrenamiento permanecen en la máquina de entrenamiento y no se publican aquí, lo que limita la reproducibilidad completa. Aun así, los pesos son utilizables y heredan la arquitectura, el contexto y las capacidades del Llama 3.2 3B Instruct original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; admite cuantizacion posterior a GGUF/AWQ/GPTQ mediante herramientas externas) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base soporta 8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención agrupada por consultas (GQA) y aproximadamente 3.600 millones de parámetros. El checkpoint publicado es el resultado de un ajuste fino supervisado (o de un esquema de entrenamiento por pasos) sobre ese modelo base, identificado con el brazo "IL" (posiblemente "imitation learning" o "iterative learning", aunque no se confirma) y el sufijo "iwm" (posiblemente "imagined world model"). El entrenamiento se ejecutó con un tamaño de lote de 32 y una planificación total de 515 pasos, de los cuales se publican los pesos del paso 300.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO o qué innovación técnica concreta se aplicó. El autor indica que la configuración exacta, los hashes del dataset y el commit de git se encuentran en la carpeta `resume/` del repositorio, pero no se detallan en la model card. Tampoco se especifica si se congelaron capas, si se aplicó LoRA o un ajuste completo. La ausencia de estos datos impide evaluar la calidad o el propósito del ajuste más allá de lo que sugiere el nombre.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados del modelo base.
- Razonamiento y respuesta a instrucciones (el modelo base es Instruct).
- Generación de código y resolución de problemas matemáticos básicos, según las capacidades del Llama 3.2 3B Instruct.
- Soporte de tool calling / function calling heredado del modelo base (aunque no se verifica en este checkpoint).
- Capacidades multilingües limitadas a los idiomas del modelo base.
- No se documentan capacidades especiales adicionales (thinking mode, visión, audio) en la información proporcionada.
- El ajuste fino podría haber alterado o especializado alguna de estas capacidades, pero no se especifica cuál.

## Casos de uso

- Investigación reproducible en ajuste fino: utilizar el checkpoint para comparar el efecto del paso 300 frente a otros pasos o brazos del mismo experimento, siempre que se disponga de la configuración en `resume/`.
- Estudio de dinámicas de entrenamiento: analizar cómo evolucionan los pesos y las respuestas a lo largo de la planificación de 515 pasos, comparando checkpoints intermedios.
- Evaluación de técnicas de "imagined experience": si el experimento se orienta a entrenar con datos sintéticos, este checkpoint sirve para medir la degradación o mejora frente al modelo base en tareas controladas.
- Generación de texto asistida en entornos de investigación: usar el modelo para tareas de escritura o resumen donde no se requiera garantía de producción.
- Prototipado de agentes conversacionales: aprovechar la herencia del Llama 3.2 3B Instruct para probar flujos multi-turno en laboratorio, con la cautela de que el ajuste puede haber modificado el comportamiento.
- Docencia y experimentación con modelos pequeños: al caber en GPUs de consumo, sirve para demostrar procesos de fine-tuning y evaluación en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB (3.600 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,6-4 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): alrededor de 2-2,5 GB.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB) para FP16 sin problemas; RTX 3060 (12 GB) o RTX 4060 Ti (16 GB) para cuantizaciones de 8 o 4 bits.
- Cabe en GPUs de consumo: sí, en la mayoría de tarjetas con 8 GB o más usando cuantización; en FP16 requiere al menos 8-10 GB.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI, transformers con accelerate. Al ser safetensors, se puede convertir a GGUF con herramientas estándar.
- Latencia y throughput estimados: no disponibles; dependen del hardware y la cuantización. En una RTX 4090 con FP16 se puede esperar un throughput del orden de decenas de tokens por segundo, pero no se ha medido en este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.300.515 | 3,6 B | no disponible (base: 128k) | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k | llama3.2 | Hugging Face (ampliamente usado) |
| Qwen2.5-3B-Instruct | 3,1 B | 32k | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128k | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo para este checkpoint concreto, por lo que la comparación se limita a parámetros, contexto y licencia. El modelo base Llama 3.2 3B Instruct es la referencia directa; Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct son alternativas de tamaño similar con licencias más permisivas (Apache 2.0 y MIT respectivamente).

## Limitaciones y advertencias

- Checkpoint intermedio (paso 300 de 515): no representa el modelo final del experimento y puede tener un rendimiento inferior al modelo base o al checkpoint final.
- Falta de documentación: no se describe la tarea de ajuste, el dataset ni los objetivos, lo que impide evaluar su idoneidad para usos concretos.
- Reproducibilidad limitada: el estado del optimizador y la configuración completa no están en el repositorio, solo en `resume/` según el autor, pero no se verifican.
- Riesgo de alucinación: heredado del modelo base, potencialmente alterado por el ajuste fino sin evaluación conocida.
- Sesgos: no documentados; se heredan los del Llama 3.2 3B Instruct, que pueden incluir sesgos de género, raza o idioma.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial y requiere aceptar los términos de Meta; no es una licencia de código abierto permisiva.
- Idiomas: no se confirma qué idiomas mantiene el ajuste; el modelo base soporta 8 idiomas, pero el fine-tuning podría haber degradado alguno.
- Uso en producción: no recomendado sin una evaluación exhaustiva previa, dado que es un artefacto de investigación sin benchmarks ni validación publicada.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.300.515
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento (según model card): https://github.com/patrickamadeus/imagined-experience
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
