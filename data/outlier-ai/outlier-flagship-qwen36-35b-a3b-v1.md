# Outlier-Ai/outlier-flagship-qwen36-35b-a3b-v1

## Resumen

`outlier-flagship-qwen36-35b-a3b-v1` es un checkpoint de investigación publicado por Outlier-Ai sobre el modelo base `Qwen/Qwen3.6-35B-A3B`, una arquitectura de mezcla de expertos (MoE) de la familia Qwen3.5/Qwen3.6. Se distribuye en formato safetensors, con licencia Apache 2.0 y etiquetas que indican técnicas de destilación y LoRA, además de la advertencia explícita de que documenta un fallo de entrenamiento (`training-failure-documented`). El repositorio ocupa 349,4 GB y acumula 103 descargas y 0 likes en el momento de la consulta.

La propia model card lo califica como artefacto de investigación y lo marca como reemplazado: no formaba parte de la aplicación Outlier y ya no es la descarga recomendada, sino que se conserva por reproducibilidad y referencia histórica. La card remite a una línea posterior de modelos (Nano 4B, Lite 9B, Quick 26B, Core 27B) y a un modelo base distinto, por lo que este checkpoint debe tratarse como material experimental de archivo y no como una opción de producción.

Su relevancia actual es limitada para desarrolladores que evalúan modelos: el valor está en documentar un intento fallido de destilación/LoRA sobre un MoE de 35B con 3B de parámetros activos y en servir de referencia para entender qué aproximaciones no funcionaron en esa línea de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE); el tipo de modelo declarado por el autor es `qwen3_5_moe_text`, derivado de Qwen3.6-35B-A3B |
| Parametros totales | No disponible (el identificador del modelo base indica 35B, pero no hay desglose verificado en la información disponible) |
| Parametros activos | No disponible (el identificador del modelo base indica 3B activos, sin verificación adicional) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene pesos en safetensors; no se detallan cuantizaciones publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.6-35B-A3B`, un transformer de mezcla de expertos con mecanismo de enrutamiento disperso; las etiquetas del repo lo identifican como `mixture-of-experts` y `qwen3_5_moe_text`. Sobre ese modelo base se aplicó una combinación de destilación y adaptadores LoRA, según los tags `distillation` y `lora`. La model card no proporciona detalle sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de ajuste por preferencias (RLHF/DPO), y califica cualquier afirmación técnica de revisiones anteriores de la tarjeta como provisional.

El dato más explícito del entrenamiento es negativo: el tag `training-failure-documented` indica que el proceso de ajuste no convergió a un resultado útil y que el fallo se documenta de forma intencionada. No se detalla la naturaleza concreta del fallo (inestabilidad, colapso de adaptadores, degradación del modelo base, problemas de mezcla de expertos) porque la información disponible no lo especifica.

## Capacidades

- Generación de texto en inglés, tarea declarada en el pipeline de Hugging Face (`text-generation`).
- Uso conversacional (`conversational`), orientado a diálogo de varios turnos.
- Capacidad teórica de razonamiento y generación de código heredada del modelo base Qwen3.6-35B-A3B, aunque la model card no la valida para este checkpoint.
- No se documenta soporte de tool calling o function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso específico en la información disponible.
- Capacidad multilingüe limitada al inglés según los metadatos del repositorio.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de experimentos de destilación: el repositorio conserva pesos y adaptadores para reejecutar el procedimiento que produjo este checkpoint y analizar por qué el ajuste se consideró fallido; es adecuado precisamente porque documenta el fallo.
- Estudio de adaptadores LoRA sobre MoE: permite inspeccionar cómo se comporta una LoRA aplicada a un modelo base con enrutamiento disperso y qué efectos tiene sobre la activación de expertos en un entorno experimental.
- Análisis de fallos de entrenamiento: el tag `training-failure-documented` lo convierte en material de referencia para equipos que diseñan pipelines de ajuste y quieren identificar patrones de no convergencia antes de lanzar su propio entrenamiento.
- Línea base negativa en evaluaciones internas: sirve como punto de comparación para medir si una nueva aproximación supera un resultado conocido como insuficiente sobre el mismo modelo base.
- Referencia de licencia y trazabilidad: al ser Apache 2.0 y derivar de Qwen3.6-35B-A3B, se puede usar como ejemplo de cumplimiento de atribución y de gestión de repositorios heredados en un catálogo interno.
- Archivado histórico de la línea Outlier v1.8: útil para documentar la evolución del catálogo del autor, ya que la propia tarjeta lo sitúa como predecesor de los modelos Nano 4B, Lite 9B, Quick 26B y Core 27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explícitamente de que las cifras de experimentos internos no corresponden a pruebas de lanzamiento y que las afirmaciones técnicas de revisiones anteriores deben considerarse provisionales.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 349,4 GB en disco, pero no se detalla el desglose entre pesos, adaptadores y variantes de cuantización, por lo que no se puede derivar una cifra fiable de VRAM por cuantización.
- GPU recomendadas: no disponible; no hay información sobre hardware probado ni sobre configuraciones de tensor parallelism.
- Encaje en GPU de consumo: no confirmado. Un MoE nominal de 35B con 3B activos sería, en teoría, desplegable en GPU de consumo con cuantizaciones agresivas, pero la información disponible no valida esta hipótesis ni indica formatos cuantizados publicados.
- Opciones de despliegue: no se documentan en la tarjeta ni en la búsqueda web. No hay referencias a vLLM, llama.cpp, Ollama, TGI u otros servidores de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| outlier-flagship-qwen36-35b-a3b-v1 | 35B (identificador), activos no disponibles | No disponible | No disponible; marcado como fallo de entrenamiento | Apache 2.0 | Hugging Face, 103 descargas |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35B MoE, 3B activos según el identificador | No disponible | No disponible | Se conserva la del modelo base; no confirmada en esta ficha | Hugging Face |
| Outlier Core 27B (sucesor recomendado por el autor) | 27B según el identificador | No disponible | No disponible | No disponible (no verificada en esta ficha) | Hugging Face, formato MLX 4-bit |
| Outlier Nano 4B (sucesor gratuito) | 4B según el identificador | No disponible | No disponible | No disponible (no verificada en esta ficha) | Hugging Face, formato MLX 4-bit |

La comparación con modelos de la misma categoría se limita a los identificadores publicados por el propio autor; no hay datos verificados de contexto ni de rendimiento para ninguno de ellos en la información disponible.

## Limitaciones y advertencias

- Es un checkpoint de investigación con fallo de entrenamiento documentado; no se recomienda su uso en producción ni como base para ajuste posterior sin una evaluación propia.
- El autor declara el repositorio como reemplazado y remite a una línea posterior de modelos; enlaza además a un sitio externo con oferta comercial, algo que conviene revisar antes de seguir los pasos que propone la tarjeta.
- Sesgos conocidos: no disponibles. Al estar entrenado y etiquetado únicamente en inglés, es previsible un rendimiento pobre en castellano, aunque no se documenta de forma explícita.
- Riesgo de alucinación: no cuantificado, pero elevado si el ajuste no convergió a un estado estable.
- Contexto e idioma: la longitud de contexto es desconocida y el único idioma soportado es el inglés.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.6-35B-A3B tiene sus propios términos de licencia, que no se detallan en la información disponible y deberían verificarse por separado.
- Uso comercial: viable a nivel de licencia, aunque desaconsejado por calidad y por la advertencia explícita de estado experimental.
- El repositorio ocupa 349,4 GB, por lo que requiere espacio de almacenamiento considerable solo para inspección.
- La model card incluye afirmaciones de marketing sobre precios y descuentos en el sitio del autor; no son especificaciones técnicas y no deben interpretarse como prestaciones del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Outlier-Ai/outlier-flagship-qwen36-35b-a3b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Sitio del autor: https://outlier.host/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Modelo de visión citado en la tarjeta: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Red de expertos con el mismo nombre pero entidad no relacionada: https://outlier.ai/ y https://www.outlier.org/
