# richardyoung/Qwen3.5-4B-SOM-heretic

## Resumen

Qwen3.5-4B-SOM-heretic es un fine-tune del modelo multimodal Qwen/Qwen3.5-4B publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "abliterated" o "decensored": el ajuste elimina total o parcialmente los mecanismos de rechazo y alineación de seguridad del modelo original, de modo que el modelo responde a peticiones que el base rechazaría. La técnica aplicada se etiqueta como "SOM" (probablemente alguna variante de steering o modificación de direcciones de activación) junto con la etiqueta "heretic", habitual en la comunidad de modelos sin censura.

El modelo conserva la arquitectura del Qwen3.5-4B original, un transformer multimodal de tipo image-text-to-text con aproximadamente 4.539 millones de parámetros (4,54 B) almacenados en safetensors, y un repositorio de 9,1 GB. Al derivar de Qwen3.5, hereda la capacidad de procesar imágenes y texto, aunque la información disponible no detalla la longitud de contexto ni la composición del entrenamiento.

Es relevante para investigadores interesados en estudiar los mecanismos de alineación y rechazo en modelos multimodales, así como para experimentos de red-teaming. No obstante, su acceso está restringido (gated) y su uso en producción conlleva riesgos importantes derivados de la ausencia de salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 4.539.265.536 (aprox. 4,54 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en la informacion) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (etiqueta del repo); acceso restringido en Hugging Face |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 que acepta entradas de imagen y texto y genera texto. Sobre esa base se ha aplicado un proceso de "abliteration" o "decensoring" etiquetado como SOM-heretic, orientado a suprimir las respuestas de rechazo aprendidas durante el alineamiento del modelo original.

La información disponible no especifica el número de tokens de ajuste, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO en el fine-tune. Tampoco se detalla la innovación técnica concreta detrás de la etiqueta "SOM". Los tags incluyen `arxiv:2611.17846`, que apunta a un paper de referencia, pero su contenido no se ha proporcionado.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (pipeline image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y razonamiento sobre contenido gráfico.
- Respuestas sin rechazo ante peticiones que el modelo original bloquearía (comportamiento "uncensored").
- Razonamiento y generación de código, en la medida en que lo soporte el modelo base.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Modo thinking (etiquetas think): no confirmado en la información disponible.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar qué direcciones de activación codifican el comportamiento de negativa en un transformer multimodal de 4,5 B, comparando respuestas con el base sin modificar.
- Red-teaming y evaluación de seguridad: útil para generar casos adversarios y probar clasificadores de contenido o filtros de moderación en pipelines propios.
- Análisis de imágenes en entornos controlados: al mantener la entrada image-text-to-text, puede emplearse para describir o extraer información de imágenes en experimentos de laboratorio donde no se requieran salvaguardas.
- Generación de datos sintéticos para investigación: producción de diálogos y descripciones de imágenes en dominios donde el modelo base rechazaría generar contenido, siempre dentro de un marco ético y legal.
- Estudio comparativo de fine-tunes comunitarios: sirve como referencia para medir el impacto de técnicas de abliteration sobre calidad, coherencia y tasas de alucinación frente al Qwen3.5-4B original.
- Experimentación académica con modelos multimodales pequeños: sus 4,54 B permiten ejecutarlo en hardware de gama alta de consumo para prototipos de investigación, aunque con las cautelas de licencia y acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 9-10 GB solo para pesos, más overhead de activaciones y caché KV (el repo ocupa 9,1 GB).
- Cuantización a 8 bits: en torno a 5-6 GB de VRAM; a 4 bits: aproximadamente 3-4 GB, si se generan cuantizaciones propias (no publicadas en el repo).
- GPU recomendadas: A100 40 GB, H100, L40S para despliegue en fp16 con contexto amplio; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para fp16 con margen.
- GPU de consumo: cabe en RTX 4090/3090 en fp16; en RTX 4080 (16 GB) o 4070 Ti (12 GB) requiere cuantización a 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI o llama.cpp requerirían conversión o soporte específico de la arquitectura Qwen3.5, no confirmado en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| Qwen3.5-4B-SOM-heretic | 4,54 B | no disponible | imagen-texto | apache-2.0 | restringido (gated) |
| Qwen/Qwen3.5-4B (base) | 4,54 B | no disponible | imagen-texto | no disponible en la informacion | publico (segun repo base) |
| Otros fine-tunes "abliterated" de la familia Qwen | variable | variable | texto o multimodal | variable | variable |

No se dispone de datos de rendimiento comparado para establecer diferencias cuantitativas con el modelo base ni con otras alternativas.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": carece de las salvaguardas de seguridad del base, por lo que puede generar contenido dañino, ilegal o inexacto sin filtro.
- Riesgo elevado de alucinación y de respuestas incoherentes tras la modificación de activaciones; no se han publicado evaluaciones de calidad.
- Sesgos desconocidos: al no documentarse el dataset de ajuste ni los idiomas, no es posible caracterizar sesgos lingüísticos o culturales.
- Longitud de contexto no especificada: no se puede garantizar el comportamiento en conversaciones largas o documentos extensos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la distribución.
- Licencia: aunque la etiqueta indica apache-2.0, conviene verificar las condiciones del modelo base Qwen3.5-4B y del acceso gated antes de cualquier uso comercial.
- No apto para producción orientada a usuarios finales sin moderación externa y revisión legal.
- Procedencia comunitaria: autor individual, sin revisión por pares ni documentación técnica detallada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen3.5-4B-SOM-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper referenciado en los tags: arxiv:2611.17846 (https://arxiv.org/abs/2611.17846)
