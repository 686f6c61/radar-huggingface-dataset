# RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6-LoRA

## Resumen

ScarletKc-3.0-Flash-ST-v3.6-LoRA es un adaptador LoRA de rango 16 publicado por el usuario RINMASHIRO sobre el checkpoint base ScarletKc/ScarletKc-3.0-Flash, un modelo de la familia Qwen 4 con arquitectura MoE (etiquetado como `qwen4_moe`). El adaptador está orientado a escritura creativa, roleplay y despliegue en SillyTavern, con soporte multilingüe en chino, inglés y japonés, y pipeline declarado `image-text-to-text`.

El adaptador se aplica sobre 220 matrices del modelo base, cubriendo proyecciones de atención completa (`q_proj`, `k_proj`, `v_proj`, `o_proj`), proyecciones de atención lineal Gated DeltaNet (`in_proj_qkv`, `out_proj`) y proyecciones del experto compartido del MoE (`mlp.shared_expert.gate_proj`, `up_proj`, `down_proj`). El total de parámetros entrenables es de 16,22 millones, con `r=16`, `lora_alpha=32` y `lora_dropout=0.0`, lo que da un tamaño de repositorio de 0,1 GB en formato safetensors.

Es relevante ahora como ejemplo de adaptación PEFT ligera sobre modelos MoE híbridos con atención lineal, pero el propio autor lo marca como **archivado y obsoleto**: ha sido sustituido por la release pública RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-LoRA, que apunta a un modelo de 35B totales con 3B activos. Para nuevos despliegues se recomienda la versión nueva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base Qwen 4 MoE con atención lineal Gated DeltaNet |
| Parametros totales | No disponible para el adaptador; 16,22 M parámetros entrenables (220 matrices) |
| Parametros activos | No disponible (el modelo base es MoE; la versión nueva apunta a 35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para este adaptador (existe un repo GGUF del modelo fusionado archivado: ScarletKc-3.0-Flash-ST-v3.6-GGUF) |
| Idiomas soportados | chino (zh), inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, librería `peft`) |
| Rango LoRA | r=16, lora_alpha=32, lora_dropout=0.0 |
| Modelo base | ScarletKc/ScarletKc-3.0-Flash (revisión fijada 285da6f2bc911611fe8e7c8340108943a0381420) |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre un modelo base de la familia Qwen 4 con arquitectura MoE y capas de atención lineal Gated DeltaNet combinadas con atención completa. Las matrices objetivo del adaptador son 220 en total: las cuatro proyecciones de atención completa, las dos proyecciones de la atención lineal y las tres proyecciones del experto compartido del bloque MoE. Esto indica que el ajuste afecta tanto al mecanismo de atención híbrido como al camino compartido de los expertos, sin tocar los expertos enrutados individuales.

La model card menciona DPO entre las etiquetas del repositorio, lo que sugiere que el pipeline de ajuste incluyó preferencia directa, aunque no se detallan hiperparámetros de entrenamiento, volumen de datos, composición del dataset ni número de pasos. Tampoco se especifica si el adaptador se entrenó con datos sintéticos o con conversaciones reales de roleplay. El modelo base está fijado a una revisión concreta para garantizar reproducibilidad, lo que es una buena práctica en adaptadores LoRA sobre checkpoints en evolución.

## Capacidades

- Generación de texto creativo y narrativo en chino, inglés y japonés.
- Roleplay multi-turno orientado a personajes, con integración declarada para SillyTavern.
- Escritura creativa y continuación de historias con control de estilo mediante el adaptador.
- Procesamiento de entrada imagen-texto según el pipeline declarado (`image-text-to-text`), heredado del modelo base.
- Ajuste de comportamiento mediante DPO (etiqueta declarada en el repositorio).
- No se documenta soporte explícito de tool calling, function calling ni modo agente en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think en la información disponible.

## Casos de uso

- Roleplay conversacional en SillyTavern: el adaptador está entrenado específicamente para este escenario y se integra como LoRA sobre el modelo base, permitiendo conversaciones multi-turno con personajes consistentes en chino, inglés y japonés.
- Escritura creativa asistida: generación de relatos, diálogos y descripciones con un estilo ajustado por el LoRA, útil para autores que quieren un tono concreto sin reentrenar el modelo completo.
- Prototipado rápido de asistentes de ficción: al ser un adaptador de 0,1 GB, se puede intercambiar entre distintos LoRA sobre el mismo modelo base sin duplicar pesos, lo que acelera la experimentación con varios estilos o personajes.
- Investigación en ajuste eficiente de modelos MoE: el adaptador sirve como caso de estudio de LoRA aplicado a proyecciones de atención lineal y experto compartido en una arquitectura híbrida Qwen 4.
- Evaluación de técnicas DPO en dominios creativos: el repositorio etiqueta DPO, por lo que puede usarse como referencia para comparar adaptadores entrenados con y sin preferencia directa.
- Despliegue en entornos con recursos limitados: al cargar el modelo base en bf16 y aplicar el adaptador encima, se evita almacenar un checkpoint fusionado completo, útil en máquinas con VRAM ajustada para el tamaño del base.
- Archivado y reproducibilidad: al estar fijada la revisión del modelo base, el adaptador permite reproducir exactamente un comportamiento concreto para auditoría o comparación histórica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base ScarletKc-3.0-Flash, cuyos parámetros totales no se detallan en la información disponible. El adaptador en sí ocupa 0,1 GB y se suma a la memoria del base.
- GPU recomendadas: no disponible para el modelo base concreto; para un MoE de la familia Qwen 4 se requerirían GPUs de datacenter (A100, H100) o consumer de gama alta (RTX 4090) en función de la cuantización.
- Cabe en consumer GPU: no disponible; existe un repositorio GGUF del modelo fusionado archivado (ScarletKc-3.0-Flash-ST-v3.6-GGUF) que sugiere que se han preparado cuantizaciones para inferencia local.
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card), y previsiblemente llama.cpp u Ollama a través de las cuantizaciones GGUF del modelo fusionado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash-ST-v3.6-LoRA (este) | LoRA sobre Qwen 4 MoE | 16,22 M entrenables | No disponible | Apache 2.0 | Archivado |
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-LoRA | LoRA sobre Qwen 4 MoE | No disponible (base 35B-A3B) | No disponible | No disponible | Activo, recomendado |
| ScarletKc-3.0-Flash-ST-v3.6 | Modelo fusionado BF16 | No disponible | No disponible | Apache 2.0 | Archivado |
| ScarletKc/ScarletKc-3.0-Flash | Modelo base | No disponible | No disponible | No disponible | Base |

La alternativa directa y recomendada por el autor es RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-LoRA, que sustituye a este adaptador y apunta a un modelo de 35B totales con 3B activos. No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Repositorio archivado y obsoleto: el autor indica explícitamente que ha dejado de actualizarse y recomienda migrar a RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-LoRA.
- El adaptador está fijado a una revisión concreta del modelo base; usar otra revisión puede romper la compatibilidad o degradar el comportamiento.
- Solo se declaran tres idiomas (zh, en, ja); el rendimiento en castellano no está documentado.
- No hay benchmarks publicados, por lo que no se puede verificar la calidad del ajuste frente a alternativas.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier modelo de roleplay sin evaluación publicada.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial depende también de la licencia del modelo base ScarletKc/ScarletKc-3.0-Flash, que no se detalla en la información disponible.
- El pipeline `image-text-to-text` sugiere capacidades multimodales heredadas del base, pero no se documenta qué tareas de visión funcionan tras el ajuste LoRA.
- No se documenta soporte de tool calling ni de modo agente, por lo que no es adecuado para pipelines de automatización que requieran esas capacidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6-LoRA
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Modelo fusionado archivado: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6
- Cuantizaciones GGUF archivadas: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6-GGUF
- Nueva LoRA recomendada: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-LoRA
- Nuevo repositorio principal BF16: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0
- Nuevo paquete GGUF: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF
