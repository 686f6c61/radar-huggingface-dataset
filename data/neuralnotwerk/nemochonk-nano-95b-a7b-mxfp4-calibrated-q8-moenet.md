# NeuralNotwerk/NemoChonk-Nano-95B-A7B-MXFP4-Calibrated-Q8-moenet

## Resumen

NemoChonk Nano 95B-A7B es un modelo de lenguaje mixto de expertos (MoE) desarrollado por Mistral (indicado en los metadatos como modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`), del que esta publicacion es una cuantizacion calibrada en formato GGUF. Concretamente, la ficha corresponde a los archivos preparados por NeuralNotwerk para **moenet**, un runtime que reparte el modelo entre varias GPUs y varias máquinas.

La particularidad de esta variante es que los expertos conservan los pesos MXFP4 exactos de Mistral y los tensores densos grandes se han calibrado a partir de los pesos originales en lugar de redondearse directamente, mientras que `token_embd` permanece en BF16. Segun el autor, las predicciones quedan ligeramente mas cerca del modelo original que con el GGUF publico simplemente redondeado, con una ganancia pequena que se documenta en `RESULT.md`.

El modelo se publica el 29 de diciembre de 2026 y ocupa 58,8 GB en el repositorio. Es relevante porque permite ejecutar un MoE de gran tamano con pesos de precision mixta (MXFP4 para expertos, Q8_0 calibrado para el resto) sobre infraestructura multi-GPU distribuida mediante moenet, un nicho que los runtimes habituales como llama.cpp o vLLM cubren con menos facilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE) en transformers, segun el nombre 95B-A7B y la estructura de capas enroutadas de los archivos |
| Parametros totales | 95B (indicado en el nombre del modelo; no verificado de forma independiente) |
| Parametros activos | 7B (indicado en el nombre, sufijo A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en expertos, Q8_0 calibrado en capas densas, BF16 en `token_embd` |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other"; texto en `MISTRAL-LICENSE.md`) |
| Formato de pesos | GGUF, dividido en `spine.gguf`, `segment-0..3.gguf`, `mtp.gguf`, `nano-tail-mxfp4-q8.gguf` y `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mixtura de expertos con 95B parametros totales y 7B activos, segun la nomenclatura 95B-A7B y la descripcion del autor. Los archivos GGUF separan las capas enroutadas en cuatro segmentos (`segment-0` a `segment-3`), lo que permite repartirlas entre GPUs o entre maquinas; el spine contiene embeddings, capas densas y cabeza de salida, y existe una cabeza de prediccion multi-token (MTP) calibrada de 4,3 GB, probablemente para decodificacion especulativa o prediccion multi-token.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO. Lo que si detalla la model card es el proceso de cuantizacion: los expertos usan exactamente los pesos MXFP4 de Mistral, los tensores grandes se calibraron desde los pesos originales para aproximar mejor la salida original frente a un redondeo plano, y los embeddings se mantienen en BF16. El autor indica explicitamente que la ganancia de la calibracion es pequena y remite a `RESULT.md` para cifras y limites.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Mistral, aunque no documentados en la model card.
- Decodificacion especulativa o multi-token mediante la cabeza MTP incluida en `mtp.gguf`.
- Requiere el flag `--profile mxfp4-q8` en todas las ordenes de moenet alpha.12 o posterior, tanto en el nodo coordinador como en el resto.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Inferencia de un MoE de 95B con 7B activos en un clúster domestico o de laboratorio: los archivos estan segmentados para repartir las capas enroutadas entre cuatro GPUs o maquinas, de modo que un equipo con varias RTX o varias torretas puede servir un modelo que no cabria cuantizado en una sola tarjeta.
- Despliegue conversacional de baja latencia por token: al activar solo 7B parametros por token y usar MXFP4 en los expertos, el coste por token es mucho menor que un modelo denso de 95B, adecuado para chat multi-turno interactivo.
- Generacion acelerada mediante decodificacion especulativa: la cabeza MTP incluida permite proponer varios tokens por paso para reducir la latencia en servidores de generacion.
- Evaluacion de precision de cuantizacion: sirve como referencia frente al GGUF publico redondeado, ya que el repositorio permite medir cuantitativamente cuanto se acerca la calibracion a los pesos originales.
- Experimentacion en entornos de investigacion comparada: util para estudiar el impacto de MXFP4 + Q8 calibrado frente a otras combinaciones en tareas de generacion abierta.
- Integracion en pipelines con backends compatibles con endpoints: el tag `endpoints_compatible` sugiere soporte de despliegue gestionado, aunque el perfil mxfp4-q8 exige moenet alpha.12 o superior.
- Uso en entornos con memoria justa en el coordinador: el autor indica que esta variante necesita aproximadamente 1,4 GB mas de memoria en la GPU del coordinador que los archivos publicos, un dato relevante al dimensionar el sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la afirmacion del autor de que las predicciones quedan ligeramente mas cerca del modelo original que con el GGUF publico redondeado, con cifras reservadas a `RESULT.md`, que no se incluye en la informacion proporcionada.

## Requisitos de hardware

- Repositorio completo: 58,8 GB repartidos en un spine de 3,1 GB, cuatro segmentos de aproximadamente 12,7-12,8 GB, la cabeza MTP de 4,3 GB y la cola de 0,3 GB.
- El autor no publica una estimacion de VRAM de inferencia; la cardinalidad de segmentos (cuatro) sugiere un reparto natural entre cuatro GPUs o nodos, pero esto es una inferencia del diseno, no un dato oficial.
- GPU recomendadas: no disponibles.
- Ejecucion en GPU consumer: no verificada en la informacion proporcionada.
- Runtime: **moenet alpha.12 o superior** con `--profile mxfp4-q8` en todos los comandos, en ambos sitios. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Memoria extra: aproximadamente 1,4 GB adicionales en la GPU del coordinador respecto a los archivos publicos.
- Descarga: `hf download NeuralNotwerk/NemoChonk-Nano-95B-A7B-MXFP4-Calibrated-Q8-moenet --local-dir DIR` y verificacion con `sha256sum -c SHA256SUMS`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk Nano 95B-A7B MXFP4 Q8 (esta ficha) | 95B | 7B | no disponible | mistral-5-ecosystem-open-weight-license | moenet >= alpha.12 | Hugging Face, GGUF segmentado |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B | 7B | no disponible | licencia equivalente | inferencia segun modelo base | Hugging Face (modelo base) |
| GGUF publico redondeado (sin calibracion) | 95B | 7B | no disponible | licencia equivalente | runtime GGUF generico | no referenciado en la ficha |

Las alternativas comunitarias comparables (por ejemplo, otros MoE de 90-100B con ~7-10B activos de Mistral, Qwen o DeepSeek) no aparecen referenciadas en la informacion proporcionada, por lo que no se realiza comparacion con ellas.

## Limitaciones y advertencias

- Licencia "other" (`mistral-5-ecosystem-open-weight-license`): antes de cualquier uso comercial es necesario revisar `MISTRAL-LICENSE.md` en el repositorio, ya que las condiciones no son las de una licencia estandar abierta.
- Este repositorio es una cuantizacion de terceros: cualquier defecto derivado de la cuantizacion, del calibrado o del reparto en segmentos es responsabilidad del autor de la cuantizacion, no de Mistral.
- El autor reconoce que la mejora de la calibracion sobre el GGUF publico redondeado es pequena; no debe esperarse un salto de calidad.
- No hay informacion sobre sesgos, alucinacion, cobertura de idiomas ni longitud de contexto, por lo que no se pueden dar garantias en estos aspectos.
- Requiere un runtime muy especifico (moenet alpha.12+) y un perfil concreto (`--profile mxfp4-q8`); no es directamente compatible con llama.cpp, Ollama, vLLM o TGI segun la informacion disponible.
- El sistema distribuido introduce complejidad operativa: hay que gestionar varios nodos, el manifiesto, la verificacion de checksums y una sobrecarga de ~1,4 GB de memoria en el coordinador.
- El recuento de parametros procede del nombre del modelo y no se ha verificado de forma independiente, segun la propia nota de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/NemoChonk-Nano-95B-A7B-MXFP4-Calibrated-Q8-moenet
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de moenet: https://github.com/dsamford/moenet
- Guia rapida de moenet sobre GPU: https://github.com/dsamford/moenet/blob/main/docs/gpu-quickstart.md
- Licencia: https://huggingface.co/NeuralNotwerk/NemoChonk-Nano-95B-A7B-MXFP4-Calibrated-Q8-moenet/blob/main/MISTRAL-LICENSE.md
- `RESULT.md` (cifras y limites de la calibracion): no se proporciona URL directa; debe buscarse en el repositorio del modelo.
