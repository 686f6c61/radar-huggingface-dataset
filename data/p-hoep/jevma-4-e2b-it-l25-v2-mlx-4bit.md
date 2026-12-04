# p-hoep/jevma-4-E2B-it-L25-v2-MLX-4bit

## Resumen

jevma-4-E2B-it-L25-v2-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo p-hoep/jevma-4-E2B-it-L25-v2, pensada para ejecutarse de forma nativa en GPUs Metal de Apple Silicon (M1, M2, M3 y M4). Se trata de un modelo derivado de la familia Gemma 4, con un tamano efectivo de tipo E2B (aproximadamente 3.300 millones de parametros totales segun los pesos en safetensors), orientado no a la generacion libre de texto sino a la toma de decisiones probabilistica: dado un contexto y un conjunto de opciones, el modelo selecciona la mas adecuada.

El autor (p-hoep) ha podado las torres de vision y audio del modelo base y ha conservado intacta, en float32, una cabeza de decision permutacionalmente equivariante (EquivariantOptionHead) con 6 tokens latentes de pausa y un numero ilimitado de opciones. El resultado es un artefacto de 1,9 GB en el repositorio que prioriza baja latencia y razonamiento probabilistico sobre generacion abierta.

La relevancia de esta ficha radica en su caracter de modelo especializado y poco convencional: no es un asistente conversacional, sino un componente de clasificacion y decision que se integra en pipelines de automatizacion. Su licencia Apache 2.0 y su soporte nativo de MLX lo hacen atractivo para prototipado local en Mac, aunque su alcance limitado al ingles y su naturaleza experimental deben tenerse en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (gemma4_text), con EquivariantOptionHead para decision sobre opciones |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); la cabeza equivariante se conserva en float32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura gemma4_text del modelo base p-hoep/jevma-4-E2B-it-L25-v2, del que se han eliminado las torres de vision y audio para dejar unicamente la parte textual. Sobre esa base se anade una EquivariantOptionHead, una cabeza permutacionalmente equivariante que opera con 6 tokens latentes de pausa y admite un numero ilimitado de opciones de decision. Esta cabeza se mantiene en float32 para preservar la precision numerica de la seleccion, mientras que el resto de pesos se cuantiza a 4 bits en formato MLX.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card referencia el dataset SargeDev/jev-distill-corpus-v3, lo que sugiere un proceso de destilacion para la tarea de decision. Las innovaciones tecnicas destacables son la poda de modalidades no textuales, la cuantizacion MLX para Apple Silicon y la mencionada cabeza equivariante que abstrae la decision como una seleccion sobre un conjunto de opciones.

## Capacidades

- Clasificacion y toma de decisiones: dado un contexto y una lista de opciones, devuelve la opcion mas probable mediante la EquivariantOptionHead.
- Razonamiento probabilistico sobre alternativas, con soporte para un numero ilimitado de opciones.
- Baja latencia orientada a entornos de produccion y automatizacion.
- Procesamiento de texto en ingles (unico idioma declarado).
- Ejecucion nativa en Apple Silicon mediante MLX y la GPU Metal.
- No incluye capacidades de vision ni audio (torres podadas).
- No se documenta soporte de tool calling, function calling ni comportamiento agentico multi-paso.
- No se documenta modo de razonamiento explicito (thinking mode) ni generacion abierta de texto como capacidad principal.

## Casos de uso

- Triaje de alertas de infraestructura: el modelo recibe una descripcion del incidente y un conjunto de acciones posibles (failover, reinicio, silenciar) y devuelve la accion recomendada, como muestra el ejemplo de la model card.
- Enrutamiento de tickets de soporte: clasificar cada incidencia en una categoria de resolucion predefinida segun el texto del ticket, aprovechando la cabeza de decision sobre opciones.
- Seleccion de respuesta en sistemas de dialogo cerrado: elegir entre respuestas candidatas generadas por otro modelo, actuando como reranker de decisiones.
- Automatizacion de politicas operativas: decidir que regla aplicar ante un estado del sistema descrito en lenguaje natural.
- Prototipado local en Mac: validar flujos de decision en un portatil Apple Silicon sin infraestructura GPU dedicada, gracias a la cuantizacion MLX de 4 bits.
- Filtrado y clasificacion de contenido: asignar textos a una de varias etiquetas mutuamente excluyentes en pipelines de moderacion o catalogacion.
- Evaluacion comparativa de decisiones en investigacion: usar la cabeza equivariante para estudiar como varia la eleccion al reordenar las opciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 1,9 GB en 4 bits, por lo que se requiere al menos ese margen de memoria unificada, con holgura adicional para el contexto y la cabeza en float32.
- Hardware objetivo: Apple Silicon con GPU Metal (M1, M2, M3, M4); no esta pensado para GPUs NVIDIA.
- Cabe en equipos consumer Apple con memoria unificada de 8 GB o superior, aunque se recomienda 16 GB para trabajar con contextos amplios.
- Despliegue: libreria MLX y mlx-lm; el quickstart usa el wrapper jevmma_mlx con el metodo from_pretrained y decide.
- No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, dado el formato MLX especifico.
- Latencia y throughput: no disponibles; la model card enfatiza el diseno de baja latencia pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2-MLX-4bit | 3.303.875.865 | no disponible | Apache 2.0 | safetensors MLX 4-bit | Especializado en decision, solo Apple Silicon |
| p-hoep/jevma-4-E2B-it-L25-v2 (base) | no disponible | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar, con torres de vision/audio |
| Gemma 4 E2B (familia de origen) | no disponible | no disponible | no disponible | no disponible | Arquitectura de referencia; no se dispone de datos concretos |

No se dispone de informacion suficiente para comparar con alternativas de clasificacion o decision de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- Modelo altamente especializado: no esta disenado para generacion abierta de texto ni para conversacion general.
- Riesgo de alucinacion o de seleccion incorrecta cuando el contexto es ambiguo o las opciones no cubren la situacion real.
- Sesgos desconocidos: no se documenta la composicion del dataset de destilacion ni posibles sesgos heredados del modelo base.
- Dependencia de plataforma: el formato MLX limita su uso a Apple Silicon; no es portable a CUDA sin reconversion.
- Naturaleza experimental: 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria amplia.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset referenciado.
- No se documentan limites de contexto ni comportamiento en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-4bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2
- Dataset referenciado: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
