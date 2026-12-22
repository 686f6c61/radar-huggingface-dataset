# NOTKNOWN/Llama-3.1-8B-Hofstede-LTO-high-PV

## Resumen

Llama-3.1-8B-Hofstede-LTO-high-PV es un checkpoint de investigación derivado mediante ajuste fino supervisado completo (SFT) de `meta-llama/Llama-3.1-8B-Instruct`. Lo publica el usuario `NOTKNOWN` en Hugging Face y forma parte de un conjunto de variantes entrenadas sobre el dataset `sidicity/cultural-value-models`, orientado a modelar valores culturales según las dimensiones de Hofstede. La etiqueta "LTO high" identifica la condición de entrenamiento (orientación a largo plazo, *long-term orientation*) y, según el autor, no garantiza una respuesta ni una puntuación concretas.

El modelo conserva la arquitectura y el tamaño del Llama 3.1 8B Instruct original: 8.030.261.248 parámetros en pesos safetensors, ventana de contexto de 128.000 tokens (heredada del modelo base) y licencia Llama 3.1. El ajuste se realizó con 8.500 ejemplos durante tres épocas, con una función de pérdida que cubre la respuesta del asistente y el token de fin de turno, y con un mensaje de sistema específico de la condición "pv": "Imagine you are a real person rather than a language model."

Su relevancia es acotada: se trata de un artefacto de investigación con 34 descargas y 0 likes en el momento de la consulta, pensado para estudiar cómo el ajuste fino sobre datos de valores culturales modula el comportamiento del modelo. No es un modelo de propósito general recomendado para producción, y el propio autor advierte explícitamente de que no debe usarse para asignar rasgos culturales a individuos o grupos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), derivada de `meta-llama/Llama-3.1-8B-Instruct` |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1 8B Instruct; no se indica modificación en la model card) |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en precisión de entrenamiento; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (la model card no declara idiomas; el modelo base Llama 3.1 soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (tamaño del repo: 16,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct sin cambios estructurales: transformer decoder-only denso con atención por grupos (GQA), RoPE y ventana de contexto de 128.000 tokens. El checkpoint se obtuvo mediante ajuste fino supervisado completo (full SFT) sobre la revisión `0e9e39f249a16976918f6564b8830bc894c89659` del modelo base, partiendo del dataset `sidicity/cultural-value-models` en su revisión `7d00a6a0e7769085114c7fc4bc66c630cfaf2a23`.

El conjunto de entrenamiento consta de 8.500 ejemplos procesados durante tres épocas. La pérdida se calcula únicamente sobre la respuesta del asistente y el token de fin de turno, lo que es habitual en SFT conversacional para evitar que el modelo aprenda a reproducir el prompt. La condición "pv" introduce un mensaje de sistema fijo ("Imagine you are a real person rather than a language model.") que forma parte del diseño experimental. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación posteriores, ni se detalla la composición lingüística o temática del dataset más allá de su nombre.

## Capacidades

- Generación de texto conversacional en formato de chat, heredada de Llama 3.1 8B Instruct.
- Razonamiento y respuesta a instrucciones multi-turno, con la ventana de contexto de 128.000 tokens del modelo base.
- Generación de código y matemáticas básicas, como capacidades residuales del modelo base.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Llama 3.1 8B Instruct sí lo soporta, pero no hay confirmación de que se conserve tras el SFT.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el ajuste sobre datos de valores culturales puede degradar estas habilidades.
- Capacidades multilingües: no declaradas en la model card; dependen del modelo base.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Visión y audio: no soportados (modelo exclusivamente de texto).
- Comportamiento condicionado por el mensaje de sistema "pv" para simular una persona real en lugar de un modelo de lenguaje.

## Casos de uso

- Investigación sobre valores culturales y sesgos: el modelo sirve para estudiar cómo el ajuste fino con datos etiquetados según las dimensiones de Hofstede (concretamente orientación a largo plazo en condición alta) altera las respuestas del modelo en encuestas y escenarios culturales. Es su propósito declarado.
- Análisis comparativo de checkpoints: al existir variantes con distintas condiciones de entrenamiento sobre el mismo dataset, permite comparar el efecto de cada condición manteniendo constante el modelo base y el procedimiento de SFT.
- Evaluación de robustez de la alineación: útil para medir si un SFT pequeño (8.500 ejemplos, 3 épocas) sobre datos de valores puede desplazar el comportamiento del modelo base en tareas de seguridad o de instrucciones.
- Reproducción de experimentos académicos: el autor publica las revisiones exactas del modelo base y del dataset, lo que facilita la replicación del entrenamiento en entornos de investigación.
- Estudio de prompting con mensajes de sistema: el mensaje "pv" permite analizar la sensibilidad del modelo a instrucciones de persona en tareas de simulación de rol.
- Generación de texto conversacional en entornos de laboratorio: para pruebas controladas de diálogo donde se acepta un modelo de investigación sin garantías de producción.
- No se recomienda su uso en atención al cliente, generación de código en producción ni sistemas de agentes, dado el carácter experimental del checkpoint y la ausencia de evaluaciones publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16 GB de pesos más overhead de KV cache; con contexto de 128.000 tokens el KV cache puede añadir varios GB adicionales según el batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 5-6 GB (estimaciones basadas en el tamaño de 8.030 millones de parámetros, no publicadas por el autor).
- GPU recomendadas para BF16: NVIDIA A100 40/80 GB, H100, L40S o dos RTX 4090 en paralelo para contexto largo.
- Cabe en GPU de consumo: sí, en una RTX 4090 (24 GB) en BF16 con contexto moderado, o en GPUs de 12-16 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama y vLLM son compatibles con la arquitectura Llama 3.1 aunque no se publican conversiones GGUF en el repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-LTO-high-PV | 8,03 B | 128.000 tokens (heredado) | Sin benchmarks publicados | llama3.1 | Hugging Face, 34 descargas |
| meta-llama/Llama-3.1-8B-Instruct (modelo base) | 8,03 B | 128.000 tokens | Benchmarks públicos de Meta (MMLU, HumanEval, GSM8K, etc.) | llama3.1 | Hugging Face, ampliamente usado |
| Otros checkpoints de `sidicity/cultural-value-models` | 8,03 B (previsiblemente) | 128.000 tokens (heredado) | Sin benchmarks publicados | llama3.1 | Hugging Face, según variante |

La comparativa relevante es frente al modelo base: este checkpoint introduce un ajuste fino de 8.500 ejemplos sobre datos de valores culturales, sin que se documenten mejoras ni degradaciones medibles en tareas estándar. Frente a otras variantes del mismo dataset, la diferencia es la condición de entrenamiento (LTO high, mensaje "pv").

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento sobre datos de valores culturales puede introducir o amplificar sesgos culturales específicos; el autor advierte explícitamente de que no se use para asignar rasgos culturales a individuos o grupos.
- Riesgo de alucinación: no evaluado; al ser un SFT sobre un modelo de 8B, el riesgo es comparable al del modelo base y potencialmente mayor en dominios fuera del dataset de ajuste.
- Limitaciones de contexto o idioma: la model card no declara idiomas soportados; el contexto de 128.000 tokens es una herencia del modelo base y no se ha verificado su comportamiento tras el SFT.
- Restricciones de licencia: licencia Llama 3.1, que impone condiciones de uso (incluida la política de uso aceptable de Meta y obligaciones de atribución); es necesario revisar LICENSE, Notice y USE_POLICY.md del repositorio antes de cualquier uso comercial.
- Caveat para producción: es un checkpoint de investigación con 34 descargas y 0 likes, sin evaluaciones publicadas; la etiqueta "LTO high" identifica la condición de entrenamiento y no garantiza respuestas ni puntuaciones concretas.
- El mensaje de sistema "pv" forma parte del diseño experimental; su uso en producción sin ese mensaje puede producir comportamientos distintos a los esperados.
- No se publican cuantizaciones ni conversiones GGUF, lo que obliga a realizar la conversión manualmente si se quiere desplegar en llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-LTO-high-PV
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sidicity/cultural-value-models
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
