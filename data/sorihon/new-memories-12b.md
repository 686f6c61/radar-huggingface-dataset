# Sorihon/New-Memories-12B

## Resumen

New-Memories-12B es un modelo de lenguaje de 12.247.813.120 parametros (aproximadamente 12,25 mil millones) publicado por el usuario Sorihon en Hugging Face. No es un modelo entrenado desde cero, sino un merge de tres modelos preentrenados de la familia Mistral de 12B, generado mediante la herramienta mergekit con el metodo DARE TIES. Su proposito es combinar las capacidades conversacionales y de generacion de texto de sus modelos progenitores en un unico checkpoint utilizable con la libreria transformers.

El modelo toma como base Vortex5/Nether-Moon-12B y fusiona ademas DreadPoor/Irix-12B-Model_Stock y MarinaraSpaghetti/NemoMix-Unleashed-12B, todos ellos modelos de 12B derivados de Mistral. El resultado se distribuye en formato safetensors con pesos en bfloat16, con un tamano de repositorio de 49,0 GB, coherente con un checkpoint de ~12B en precision completa. El modelo esta etiquetado para text-generation y es compatible con text-generation-inference y endpoints, aunque su adopcion es muy baja (65 descargas y 0 likes en el momento de la consulta).

Es relevante como ejemplo de la practica de model merging en la comunidad open source: permite obtener variantes especializadas sin coste de entrenamiento, aunque carece de documentacion sobre datos de entrenamiento, evaluaciones o licencia explicita, lo que limita su uso en produccion sin verificacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral, segun tags del Hub) |
| Parametros totales | 12.247.813.120 (~12,25B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado desde cero, sino fusionado mediante mergekit con el metodo DARE TIES (arxiv:2311.03099), usando Vortex5/Nether-Moon-12B como modelo base. La configuracion YAML del merge asigna a Nether-Moon-12B una densidad de 0,7 y un peso de 0,6; a NemoMix-Unleashed-12B una densidad de 0,47 y un peso de 0,47; y a Irix-12B-Model_Stock una densidad de 0,5 y un peso de 0,5. El dtype de salida es bfloat16, con normalize en false y tokenizer tomado por union de los modelos fuente.

DARE TIES combina dos ideas: por un lado, TIES (Trim, Elect Sign and Merge) poda y reconcilia los deltas de pesos de cada modelo respecto a la base para reducir interferencias; por otro, DARE (Drop And Rescale) aplica un dropout aleatorio a los deltas de parametros y reescala los supervivientes, lo que permite fusionar modelos con menor degradacion. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) de los modelos progenitores. Tampoco se documenta ninguna innovacion tecnica adicional mas alla del propio merge.

## Capacidades

- Generacion de texto conversacional, segun los tags del Hub (conversational, text-generation).
- Razonamiento y generacion de codigo: no documentado de forma especifica; se hereda indirectamente de los modelos Mistral de 12B que componen el merge.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se declaran idiomas soportados.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el pipeline es exclusivamente text-generation.

## Casos de uso

- Prototipado conversacional en local: el modelo puede desplegarse con transformers o text-generation-inference para probar respuestas conversacionales en un entorno de desarrollo, aprovechando su formato safetensors estandar y su compatibilidad con endpoints.
- Experimentacion en model merging: sirve como referencia para investigadores que quieran reproducir o variar la configuracion DARE TIES (densidades y pesos) y estudiar el efecto de cada progenitor en el comportamiento final.
- Generacion de texto en pipelines de investigacion: al ser un modelo de 12B en bfloat16, puede integrarse en scripts de evaluacion o generacion por lotes donde se requiera un checkpoint Mistral-compatible.
- Base para fine-tuning ligero: su tamano de ~12,25B permite aplicar tecnicas como LoRA o QLoRA en una unica GPU de gama alta para adaptarlo a dominios concretos, partiendo de un modelo ya fusionado.
- Comparativas de calidad entre merges: puede usarse como punto de comparacion frente a sus progenitores (Nether-Moon-12B, NemoMix-Unleashed-12B, Irix-12B-Model_Stock) en tareas de generacion abierta.
- Despliegue experimental con TGI: la etiqueta text-generation-inference y endpoints_compatible indica que el checkpoint esta preparado para servirse mediante Text Generation Inference, util en entornos de prueba internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones (MMLU, HumanEval, GSM8K ni otras) ni comparaciones cuantitativas con los modelos progenitores.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24,5 GB solo para pesos (12,25B x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 32 GB de VRAM para contexto moderado.
- En cuantizacion de 8 bits: ~12,3 GB de pesos; en 4 bits: ~6,1 GB de pesos, aunque los tipos de cuantizacion no estan documentados oficialmente para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para bfloat16 sin cuantizar; en consumer, una RTX 4090 (24 GB) puede servir con cuantizacion de 8 o 4 bits, no en bfloat16 completo con contexto largo.
- Cabe en consumer GPU solo con cuantizacion; en bfloat16 completo no cabe en GPUs de 24 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag text-generation-inference), endpoints compatibles; no se documenta soporte especifico de llama.cpp, Ollama o vLLM, aunque al ser un checkpoint Mistral-compatible podrian ser viables con conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sorihon/New-Memories-12B | ~12,25B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (65 descargas) |
| Vortex5/Nether-Moon-12B (base del merge) | ~12B | No disponible | No disponible | No disponible | Hugging Face |
| MarinaraSpaghetti/NemoMix-Unleashed-12B | ~12B | No disponible | No disponible | No disponible | Hugging Face |
| DreadPoor/Irix-12B-Model_Stock | ~12B | No disponible | No disponible | No disponible | Hugging Face |

Los tres modelos progenitores comparten el mismo orden de tamano (~12B) y la misma familia Mistral, por lo que la comparativa se limita a la procedencia y al metodo de obtencion: New-Memories-12B es un merge DARE TIES de los otros tres, mientras que estos son checkpoints base o merges previos. No hay datos publicados de rendimiento ni de licencia para ninguno de ellos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar de modelos Mistral de 12B sin informacion sobre sus datos, los sesgos de los progenitores se transmiten al merge.
- Riesgo de alucinacion: no evaluado; los merges sin benchmarks publicados no ofrecen garantias de fidelidad factual.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide planificar despliegues multilingues o con ventanas largas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; es imprescindible verificar la licencia de los modelos progenitores antes de cualquier despliegue en produccion.
- Caveats para produccion: la model card es minima (solo configuracion del merge), no hay evaluaciones, el numero de descargas es muy bajo (65) y no hay likes, lo que sugiere poca validacion comunitaria. El tokenizer se toma por union de los modelos fuente, lo que puede introducir diferencias de tokenizacion respecto a los progenitores.
- El repositorio ocupa 49,0 GB, coherente con pesos bfloat16 de ~12,25B, pero no se ofrecen versiones cuantizadas oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/Sorihon/New-Memories-12B
- Modelo base: https://huggingface.co/Vortex5/Nether-Moon-12B
- Modelo fusionado: https://huggingface.co/DreadPoor/Irix-12B-Model_Stock
- Modelo fusionado: https://huggingface.co/MarinaraSpaghetti/NemoMix-Unleashed-12B
- mergekit (repositorio): https://github.com/cg123/mergekit
- Paper DARE TIES: https://arxiv.org/abs/2311.03099
