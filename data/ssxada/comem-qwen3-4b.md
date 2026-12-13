# ssxada/CoMem-Qwen3-4B

## Resumen

CoMem-Qwen3-4B es un conjunto de checkpoints de adaptadores de compresion de contexto construidos sobre Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario ssxada en Hugging Face. No se trata de un modelo completo, sino de los pesos de los adaptadores CoMem (encoder y decoder) mas las capas de embedding de salida y entrada necesarias para un tokenizador expandido. El repositorio no incluye los pesos base de Qwen3-4B, que deben obtenerse por separado y sujetos a sus propios terminos.

El modelo implementa el metodo descrito en el paper "Beyond Compressing Everything: Contrastive Memory Learning for Selective Context Compression" (arXiv:2611.16384). La propuesta es una compresion selectiva de contexto mediante aprendizaje contrastivo de memoria, con una tasa de compresion de 32, orientada a reducir la longitud efectiva de contextos largos antes de pasarlos al modelo generador.

Es relevante para investigadores y desarrolladores que trabajen en eficiencia de contexto, ya que permite experimentar con compresion de contexto sobre un modelo base pequeno (4B) sin necesidad de reentrenar el modelo completo. Su adopcion practica es limitada: requiere el codigo de OpenRLHF y la implementacion en el repositorio CoMem, y la licencia es no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores CoMem (encoder y decoder) sobre Qwen3-4B-Instruct-2507; transformer con tokenizador expandido |
| Parametros totales | no disponible (los checkpoints solo contienen adaptadores y capas de embedding; el base es Qwen3-4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | comem-mixed-source-terms (licencia propia, enlace en el repositorio CoMem) |
| Formato de pesos | .pth (adapters.pth, decoder_first_last_layers.pth), config.json y ficheros de tokenizer |

## Arquitectura y entrenamiento

CoMem se compone de un adaptador encoder y un adaptador decoder que operan sobre el modelo base Qwen3-4B-Instruct-2507 con un tokenizador expandido. La compresion se realiza a una tasa de 32, es decir, el contexto se reduce aproximadamente a una treintaidosava parte de su longitud original antes de la generacion. El entrenamiento se divide en dos etapas: en `stage1` se entrenan conjuntamente encoder y decoder; en `stage2` se congela el encoder y se entrena solo el decoder. Ambos checkpoints estan disponibles en `stage1/cr32` y `stage2/cr32`.

El metodo se basa en aprendizaje contrastivo de memoria para compresion selectiva de contexto, segun el paper asociado. El codigo de inferencia se distribuye en OpenRLHF (`openrlhf.models.modeling_comem.CoMem`) y en el repositorio CoMem del autor, que incluye porciones derivadas del codigo de investigacion de Apple (ml-clara). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada a contexto comprimido mediante los adaptadores CoMem.
- Compresion selectiva de contexto a tasa 32, pensada para escenarios de contexto largo.
- Aprendizaje contrastivo de memoria para retener informacion relevante durante la compresion.
- Compatibilidad con el tokenizador expandido incluido en los checkpoints.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en compresion de contexto: permite reproducir y evaluar el metodo CoMem sobre un modelo base de 4B, comparando las etapas stage1 y stage2 con tasa de compresion 32.
- Procesamiento de documentos largos con recursos limitados: al reducir el contexto a una treintaidosava parte, se disminuye el coste de atencion en tareas de resumen o QA sobre documentos extensos.
- Experimentos de memoria selectiva: el aprendizaje contrastivo permite estudiar que informacion se retiene y cual se descarta al comprimir, util para analisis de fidelidad.
- Integracion en pipelines de OpenRLHF: el modelo se carga mediante `CoMem.from_pretrained` con `pure_inference=True`, lo que facilita su uso en entornos de investigacion ya basados en esa libreria.
- Evaluacion de robustez ante compresion agresiva: sirve para medir la degradacion de calidad en tareas de generacion cuando el contexto se reduce en factor 32.
- Base para fine-tuning de adaptadores: al no incluir los pesos base, es adecuado para equipos que ya disponen de Qwen3-4B-Instruct-2507 y quieren anadir compresion de contexto sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; el repo ocupa 4,9 GB e incluye solo adaptadores y capas de embedding, por lo que el consumo real depende de los pesos base Qwen3-4B-Instruct-2507 que se carguen aparte.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, al tratarse de un base de 4B, pero no se confirma en la documentacion.
- Opciones de despliegue: carga mediante `openrlhf.models.modeling_comem.CoMem` con `pure_inference=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoMem-Qwen3-4B | Adaptadores sobre base 4B | no disponible | Compresion de contexto contrastiva (tasa 32) | comem-mixed-source-terms | Hugging Face, requiere base y codigo CoMem |
| Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | Modelo base de generacion | terminos propios de Qwen | Hugging Face |
| Alternativas de compresion de contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con otras tecnicas de compresion de contexto.

## Limitaciones y advertencias

- Los checkpoints no incluyen los pesos del modelo base Qwen3-4B-Instruct-2507; es imprescindible obtenerlos por separado y aceptar sus terminos.
- La licencia `comem-mixed-source-terms` es no estandar y remite a un LICENSE en GitHub; debe revisarse antes de cualquier uso comercial.
- El codigo incluye porciones derivadas de Apple ml-clara, con avisos de copyright de terceros que deben conservarse.
- La compresion a tasa 32 puede provocar perdida de informacion y degradar la fidelidad en tareas que dependan de detalles finos del contexto.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluacion multilingue.
- El modelo esta pensado para investigacion; no se documenta su uso en produccion ni su integracion con servidores de inferencia habituales.
- El numero de descargas es 0 y la actividad es minima, por lo que no hay validacion comunitaria del funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ssxada/CoMem-Qwen3-4B
- Paper: https://arxiv.org/abs/2611.16384
- Repositorio CoMem: https://github.com/scar-on/CoMem
- Licencia CoMem: https://github.com/scar-on/CoMem/blob/master/LICENSE
- Acknowledgements: https://github.com/scar-on/CoMem/blob/master/ACKNOWLEDGEMENTS
- Codigo de Apple ml-clara: https://github.com/apple/ml-clara
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
