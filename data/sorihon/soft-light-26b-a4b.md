# Sorihon/Soft-Light-26B-A4B

## Resumen

Soft-Light-26B-A4B es un modelo de lenguaje de tipo mixto (image-text-to-text) publicado por el usuario Sorihon en Hugging Face, obtenido mediante la fusión de cuatro modelos derivados de la familia Gemma 4 de 26B con arquitectura MoE de 4B parámetros activos. El modelo resultante conserva el pipeline `image-text-to-text`, lo que indica capacidad de entrada de imagen y texto, y se distribuye en formato `safetensors` con pesos en `bfloat16`.

La relevancia de esta ficha es limitada pero informativa: se trata de un merge experimental sin descargas ni valoraciones en el momento de la consulta, con licencia e idiomas no declarados. Su interés técnico radica en el método de fusión empleado (Karcher Mean, referencia arXiv:2603.04972) aplicado sobre cuatro variantes afinadas de Gemma 4 26B-A4B, lo que permite estudiar cómo se combinan capacidades de modelos derivados de una misma base.

Al no existir model card detallada ni benchmarks publicados, esta ficha documenta únicamente los datos verificables del repositorio y advierte de la ausencia de validación empírica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivada de Gemma 4 (tag `gemma4`), con capacidad image-text-to-text |
| Parametros totales | 26.544.133.710 (~26,5B) |
| Parametros activos | ~4B (según nomenclatura A4B del ID; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se declaran GGUF ni otras) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 53,1 GB |
| Metodo de fusion | Karcher Mean (mergekit) |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado desde cero: es un merge de cuatro modelos preentrenados y afinados derivados de Gemma 4 26B-A4B, combinados con la herramienta mergekit mediante el método Karcher Mean (referencia arXiv:2603.04972). Los cuatro modelos fusionados son Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B, 26B-Suite/Gemory-26B-A4B-SOMPOA, TheDrummer/Orion-26B-A4B-v1.1 y ReadyArt/Wicked-Stuff-26B-A4B-v3.0-Final. La configuración YAML declara `dtype: bfloat16` y no especifica pesos por modelo ni capas excluidas.

La arquitectura subyacente es la de Gemma 4 en su variante 26B-A4B, un transformer con mezcla de expertos (MoE) de aproximadamente 26,5B parámetros totales y del orden de 4B activos por token, según la nomenclatura del identificador. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset, ni sobre si los modelos base emplearon RLHF, DPO u otras técnicas de alineamiento. Tampoco se documentan innovaciones técnicas específicas del merge más allá del propio método Karcher Mean.

## Capacidades

- Generación de texto y conversación multi-turno (heredada de los modelos base Gemma 4).
- Procesamiento de imagen y texto combinados (`image-text-to-text`), según el pipeline declarado.
- Razonamiento y generación de código: esperable por la familia Gemma 4, aunque no verificado en este merge concreto.
- Capacidades multilingües: no disponibles; los modelos base Gemma suelen ser multilingües, pero no se declara en esta ficha.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Prototipado de asistentes multimodales: el pipeline `image-text-to-text` permite construir demos que reciben una imagen y una pregunta en texto, aunque sin benchmarks que avalen la calidad de la respuesta.
- Investigación sobre técnicas de fusión de modelos: el modelo sirve como caso de estudio del método Karcher Mean aplicado a cuatro variantes de una misma base, útil para comparar estabilidad y coherencia del merge.
- Evaluación comparativa de merges: puede emplearse como punto de partida en experimentos que midan degradación o mejora respecto a los cuatro modelos originales.
- Generación de texto en entornos de investigación con GPU de gran memoria: al requerir ~53 GB en bfloat16, encaja en nodos con A100 80 GB o H100 para pruebas de inferencia aisladas.
- Base para cuantización posterior: al estar en safetensors y bfloat16, es candidato a convertirse a GGUF o AWQ para despliegue en consumer GPU, aunque el autor no lo documenta.
- Estudio de licencias y trazabilidad: útil para analizar cómo se heredan restricciones de licencia en cadenas de merges (aquí no declaradas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 53 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 64-80 GB.
- GPU recomendadas para bfloat16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (2x RTX 4090 24 GB con tensor parallelism).
- Consumer GPU: no cabe en una única RTX 4090 (24 GB) en bfloat16; sería necesario cuantizar a 8 bits (~27 GB, aún ajustado) o 4 bits (~14 GB, cabe en RTX 4090 y RTX 3090).
- Opciones de despliegue: `transformers` (librería declarada); vLLM, llama.cpp, Ollama y TGI no están documentados por el autor y dependerían de conversión previa a GGUF o de soporte de Gemma 4 MoE en dichos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sorihon/Soft-Light-26B-A4B | ~26,5B totales / ~4B activos | no disponible | no disponible | Hugging Face (0 descargas) |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B | ~26,5B / ~4B activos | no disponible | no disponible | Hugging Face |
| 26B-Suite/Gemory-26B-A4B-SOMPOA | ~26,5B / ~4B activos | no disponible | no disponible | Hugging Face |
| TheDrummer/Orion-26B-A4B-v1.1 | ~26,5B / ~4B activos | no disponible | no disponible | Hugging Face |
| ReadyArt/Wicked-Stuff-26B-A4B-v3.0-Final | ~26,5B / ~4B activos | no disponible | no disponible | Hugging Face |

Los cuatro modelos base comparten tamaño y arquitectura con el merge, por lo que la comparación relevante es frente a ellos; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia empírica de que el merge preserve o mejore las capacidades de los modelos base.
- Licencia no declarada: no se puede asumir uso comercial; es imprescindible verificar las licencias de los cuatro modelos fusionados (Gemma 4 tiene términos propios) antes de cualquier despliegue.
- Idiomas no declarados: no se garantiza soporte multilingüe verificado en este merge.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin evaluación específica no puede acotarse.
- Contexto no documentado: se desconoce la ventana máxima efectiva tras el merge.
- Repositorio sin tracción (0 descargas, 0 likes): no hay comunidad que haya validado el modelo.
- Merge de cuatro variantes afinadas puede producir inestabilidad o degradación de capacidades si los fine-tunes divergen demasiado.
- El tamaño de 53,1 GB en bfloat16 limita el despliegue a hardware de gama alta o requiere cuantización no documentada.
- No se especifican sesgos conocidos; deben heredarse de los modelos base Gemma 4.

## Enlaces

- Hugging Face: https://huggingface.co/Sorihon/Soft-Light-26B-A4B
- Modelo base 1: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Modelo base 2: https://huggingface.co/26B-Suite/Gemory-26B-A4B-SOMPOA
- Modelo base 3: https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
- Modelo base 4: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-v3.0-Final
- mergekit: https://github.com/cg123/mergekit
- Paper Karcher Mean: https://arxiv.org/abs/2603.04972
