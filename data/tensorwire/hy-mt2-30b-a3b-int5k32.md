# tensorwire/Hy-MT2-30B-A3B-int5k32

## Resumen

Hy-MT2-30B-A3B-int5k32 es una cuantización a 5 bits del modelo de traducción tencent/Hy-MT2-30B-A3B, realizada por Tensorwire y publicada en Hugging Face bajo licencia Apache-2.0. El modelo base, desarrollado por Tencent, es un modelo de traducción automática de arquitectura MoE (30B parámetros totales, 3B activos segun el nombre) con 48 capas, orientado a tareas de traducción multilingüe.

La relevancia de esta versión radica en la reducción del peso en disco: el repositorio ocupa 21,4 GB con 18432 tensores en formato int5k32 (5,5 bits por peso) y 241 tensores en FP16. Sin embargo, esta cuantización emplea un formato propio de Tensorwire que requiere su motor de inferencia específico; no es compatible con transformers, vLLM ni llama.cpp.

Es importante señalar que esta ficha describe una cuantización de terceros, no el modelo original de Tencent. Las puntuaciones de benchmarks de la model card original corresponden a los pesos originales en el software del fabricante, no a esta versión cuantizada. Tensorwire indica que Tencent no ha revisado estos cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 48 capas; detalles internos completos no disponibles |
| Parametros totales | 30B segun la denominacion del modelo base (recuento sin verificar) |
| Parametros activos | 3B segun la denominacion "A3B" (recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5,5 bits por peso: 5 bits por peso, bloque de 32 con escala y minimo de 6 bits, factor FP16 por grupo de 256); FP16 para embedding, norms y bias del router |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout propietario de Tensorwire (un archivo por capa, `L00000.safetensors` a `L00047.safetensors`, mas `skeleton.safetensors`); no es GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 48 capas. La cuantización int5k32 aplica una estructura de bloques similar a Q5_K de llama.cpp: cada fila de matriz se divide en grupos de 256 pesos, cada grupo en 8 bloques de 32 pesos, y cada peso se almacena como entero de 5 bits con un mínimo y una escala de 6 bits por bloque, más dos factores FP16 por grupo. Se cuantizaron capas lineales, expertos, el router y la cabeza de salida; el embedding, las normas y el bias del router (`mlp.expert_bias`, reducido de FP32 a FP16) permanecen en FP16.

La model card de la cuantización no detalla los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF/DPO o decodificación especulativa. Los cambios de la cuantización incluyen renombrar `mlp.router.gate.weight` a `mlp.gate.weight` y reorganizar los tensores en un archivo por capa. El origen exacto del modelo base es `tencent/Hy-MT2-30B-A3B` en la revisión `64a60e8cdeb00ac3e836a1dde56f6c44f4be3752`.

## Capacidades

- Traducción automática: pipeline declarado `translation`.
- Generación de texto dentro de tareas de traducción.
- Arquitectura MoE con 3B parámetros activos (denominación del modelo base) para inferencia más económica.
- Los detalles de tool calling, razonamiento multietapa, capacidades multilingües o modos especiales del modelo base no están disponibles en la información proporcionada.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el modelo se integraría como servicio de inferencia con el motor Tensorwire, traduciendo ficheros Markdown y cadenas de recursos antes de empaquetar una release.
- Traducción de sitios web o catálogos de producto: se procesarían por lotes los textos de los gestores de contenido, pudiendo la arquitectura MoE reducir el coste de inferencia al activar solo una fracción de parámetros por token.
- Traducción de mensajes en atención al cliente: con 3B parámetros activos, el modelo puede desplegarse en infraestructura moderada para traducir conversaciones multi-turno, aunque sin datos de longitud de contexto disponibles no se puede confirmar el tamaño de la ventana soportada.
- Localización de contenido generado por usuarios (reseñas, foros): el modelo puede encajar en entornos de moderación que requieran traducción al castellano antes de analizar el sentimiento o filtrar contenido.
- Traducción de artículos técnicos y papers: el modelo se usaría para preprocesar y traducir documentos extensos por lotes, aunque la calidad debe validarse por la propia cuantización de 5 bits.
- Base para evaluar el impacto de la cuantización int5k32: los equipos de investigación pueden comparar salidas de esta versión frente al original de Tencent para medir la degradación por pérdida de precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de la cuantización advierte explícitamente de que las puntuaciones del modelo original pertenecen a los pesos originales en el software de Tencent y no a esta versión cuantizada.

## Requisitos de hardware

- Tamaño en disco: 21,42 GB (21,4 GB según el tamaño del repo).
- VRAM estimada: aproximadamente 21,5 GB para los pesos más el overhead del motor Tensorwire (activaciones, caché KV); no se especifica en la información disponible.
- No cabe en GPUs de consumo de 16 GB; encajaría en GPUs con 24 GB o más (por ejemplo RTX 3090, RTX 4090) y en GPUs de datacenter (A100, H100) si el motor Tensorwire es compatible con ellas.
- Opciones de despliegue: exclusivamente el motor Tensorwire. llama.cpp, vLLM y transformers no pueden cargar este layout según la propia model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Compatibilidad |
|---|---|---|---|---|
| tensorwire/Hy-MT2-30B-A3B-int5k32 | 30B (3B activos), cuantizado a 5,5 bits | no disponible | Apache-2.0 | Solo motor Tensorwire |
| tencent/Hy-MT2-30B-A3B (original) | 30B (3B activos) | no disponible | Apache-2.0 | transformers, vLLM |
| Otras cuantizaciones GGUF del modelo base | 30B (3B activos) | no disponible | Apache-2.0 | llama.cpp, Ollama |

No hay datos de rendimiento comparativos disponibles en la información proporcionada.

## Limitaciones y advertencias

- Los pesos de 5 bits se aproximan pero no igualan a los originales; las respuestas pueden diferir de las del modelo base.
- Los tensores FP16 proceden de BF16 truncado, por lo que los valores muy pequeños pierden precisión.
- El bias del router se redujo de FP32 a FP16; sus valores cambian ligeramente.
- La cuantización requiere el motor Tensorwire; no es directamente usable con transformers, vLLM ni llama.cpp.
- Las puntuaciones de benchmarks de la model card original no aplican a esta versión.
- Los límites, sesgos y riesgos del modelo original siguen siendo aplicables, pero no están detallados en la información disponible.
- No hay datos sobre idiomas soportados ni longitud de contexto.
- La cuantización la realizó Tensorwire y Tencent no la ha revisado.

## Enlaces

- Hugging Face: https://huggingface.co/tensorwire/Hy-MT2-30B-A3B-int5k32
- Modelo base: https://huggingface.co/tencent/Hy-MT2-30B-A3B
