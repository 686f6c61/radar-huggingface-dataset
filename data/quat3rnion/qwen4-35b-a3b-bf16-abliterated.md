# Quat3rnion/Qwen4-35B-A3B-BF16-abliterated

## Resumen

Qwen4-35B-A3B-BF16-abliterated es una variante "abliterated" (sin dirección de rechazo) del modelo multimodal Qwen4-35B-A3B, publicado por el usuario Quat3rnion en Hugging Face. El modelo base es un Mixture of Experts (MoE) de Qwen con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según indica el sufijo A3B de su nombre. La modificación consiste en proyectar fuera del flujo residual la dirección de rechazo calculada a partir de conjuntos de prompts dañinos y benignos, con el objetivo de eliminar las respuestas de negativa del modelo.

El modelo se distribuye en precisión BF16 y está orientado a tareas image-text-to-text, lo que implica capacidades de visión junto con generación de texto. La licencia declarada es Apache 2.0, heredada del modelo base. Es relevante ahora porque representa un ejemplo temprano de modificación de seguridad sobre una arquitectura MoE híbrida con atención lineal, un patrón que está ganando presencia en la familia Qwen.

No obstante, la model card indica explícitamente que se trata de un trabajo en curso: los pesos no están subidos todavía y la ficha se actualizará cuando finalicen la ablación y sus comprobaciones. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y el propio autor advierte que el repositorio upstream no tiene autoría confirmada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 35.000 millones (según nombre del modelo) |
| Parametros activos | aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (único formato publicado); no se indican GGUF ni otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); pesos aún no subidos |
| Pipeline | image-text-to-text |
| Librería | transformers (requiere soporte qwen4_moe y trust_remote_code=True con tiktoken) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con atención lineal en determinadas capas, según se deduce de la mención a `linear_attn.out_proj` en la metodología de ablación. La arquitectura incorpora "hyper-connections" (cuatro flujos de hyper-connection que se suman para calcular la dirección de rechazo) y una capa MLP con expertos enrutados fusionados (`mlp.experts.down_proj`) más un experto compartido (`mlp.shared_expert.down_proj`). El modelo es multimodal, con entrada de imagen y texto.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. La modificación abliterated consiste en calcular la dirección de rechazo como diferencia de medias del flujo residual en las últimas posiciones del prompt, entre conjuntos de prompts dañinos y benignos revisados, y proyectarla fuera de los escritores del flujo residual en las capas seleccionadas. Las capas afectadas son `self_attn.o_proj`, `linear_attn.out_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` fusionado. Los embeddings no se modifican. La elección de capas, el valor de alpha y los resultados de evaluación se añadirán según el autor.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text: entrada conjunta de imágenes y texto.
- Capacidades de código y matemáticas presumibles por la familia Qwen, aunque no se documentan explícitamente.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles.
- Modo thinking: no documentado.
- Efecto de la abliteración: eliminación de la dirección de rechazo, lo que reduce las respuestas de negativa ante prompts que el modelo base rechazaría.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar cómo se comporta una arquitectura MoE multimodal cuando se elimina la dirección de rechazo, comparando respuestas con el modelo base en conjuntos de prompts controlados.
- Evaluación de robustez de salvaguardas: útil para probar la eficacia de filtros externos y clasificadores de contenido en un modelo que ha sido modificado para no rechazar peticiones.
- Análisis de direcciones latentes: la metodología de ablación documentada (diferencia de medias en el flujo residual, capas concretas) sirve como referencia para replicar experimentos de interpretabilidad en modelos MoE.
- Generación de texto creativo sin restricciones de negativa: en entornos controlados de investigación, para estudiar la distribución de respuestas cuando el modelo no aplica rechazos.
- Procesamiento de documentos con imágenes en pipelines de investigación: al ser image-text-to-text, puede emplearse para extraer y describir contenido de documentos escaneados en entornos de laboratorio.
- Estudio comparativo de cuantizaciones: al publicarse en BF16, sirve de referencia de precisión completa para comparar degradación en futuras versiones cuantizadas del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la elección de capas, alpha y resultados de evaluación se añadirán más adelante.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 70 GB solo para pesos (35.000 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16.
- No cabe en GPU de consumo en BF16; requeriría cuantización (no publicada) para tarjetas como RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Opciones de despliegue: transformers con soporte qwen4_moe y trust_remote_code=True; vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura.
- Latencia y throughput: no disponibles. Al ser MoE con aproximadamente 3.000 millones de parámetros activos, el coste computacional por token debería ser inferior al de un modelo denso de 35.000 millones, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BF16-abliterated | 35B | ~3B | no disponible | Apache 2.0 | pesos no subidos |
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | disponible en Hugging Face |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | variable | variable |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no están subidos: el repositorio es un trabajo en curso y no es utilizable todavía.
- La abliteración elimina la dirección de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado; no debe desplegarse en producción sin filtros externos.
- El autor advierte que el repositorio upstream no tiene autoría confirmada de forma independiente (un solo contribuyente, VoyagerXHF, bajo el espacio de nombres Qwen).
- Son pesos de investigación, no cualificados para release.
- La carga requiere una versión reciente de transformers con soporte qwen4_moe y trust_remote_code=True, lo que implica ejecutar código del repositorio.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto.
- Riesgo de alucinación no evaluado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la modificación de seguridad puede contravenir las políticas de uso del modelo base; conviene revisar los términos de Qwen antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo base referenciado: c06f0c19d9411aba77f8d5948f69ae825c7161cb
