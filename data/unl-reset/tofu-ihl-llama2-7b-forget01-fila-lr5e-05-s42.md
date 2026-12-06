# unl-reset/tofu-ihl-llama2-7b-forget01-fila-lr5e-05-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-fila-lr5e-05-s42` es un derivado de Llama 2 de 7 mil millones de parametros publicado por el usuario `unl-reset` en Hugging Face. Se trata de un modelo obtenido mediante un proceso de *machine unlearning* (desaprendizaje) aplicado sobre el dataset TOFU (Task of Fictional Unlearning), un benchmark academico disenado para evaluar la capacidad de un modelo de olvidar informacion concreta sobre autores ficticios sin degradar su rendimiento general.

El nombre del repositorio codifica la configuracion experimental: `forget01` indica el subconjunto de olvido numero 1 del benchmark TOFU, `fila` probablemente hace referencia al metodo de desaprendizaje empleado (posiblemente una variante de *fine-tuning* con regularizacion o *influence functions*), `lr5e-05` corresponde a una tasa de aprendizaje de 5e-5 y `s42` a la semilla aleatoria 42. El modelo tiene 6.738.415.616 parametros y un tamano de repositorio de 53.9 GB, lo que sugiere pesos en formato safetensors en precision completa o media.

La relevancia de este modelo es fundamentalmente academica: sirve como artefacto de investigacion para estudiar tecnicas de desaprendizaje, privacidad y cumplimiento normativo (como el derecho al olvido del RGPD) en modelos de lenguaje. No esta pensado para uso en produccion ni como modelo de proposito general, y su model card es extremadamente escueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Llama 2 base: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible (heredados de Llama 2: principalmente ingles) |
| Licencia | llama2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con atencion multi-cabeza, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo parte de los pesos preentrenados de Llama 2 7B y ha sido sometido a un proceso de *machine unlearning* sobre el dataset TOFU, concretamente sobre el split `forget01`, que contiene informacion sobre autores ficticios que el modelo debe "olvidar".

El proceso de desaprendizaje parece haber empleado *fine-tuning* con una tasa de aprendizaje de 5e-5 y semilla 42, aunque la model card no detalla la funcion de perdida, el numero de pasos ni la composicion exacta del dataset de olvido. No se especifica si se aplicaron tecnicas de regularizacion, *gradient ascent*, *preference optimization* u otros metodos de unlearning. Tampoco se indica el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO posteriores. La informacion disponible sobre el proceso de entrenamiento es practicamente nula mas alla de los hiperparametros codificados en el nombre del repositorio.

## Capacidades

- Generacion de texto autoregresiva, heredada de Llama 2 7B.
- Razonamiento basico y respuesta a preguntas, con la salvedad de que el desaprendizaje puede haber degradado parcialmente estas capacidades.
- Generacion de codigo y matematicas basicas, segun las capacidades originales de Llama 2.
- Soporte de tool calling: no confirmado; Llama 2 base no incluye soporte nativo de function calling.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles; Llama 2 esta optimizado principalmente para ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en machine unlearning: el modelo sirve como punto de comparacion para evaluar la eficacia de tecnicas de olvido sobre el benchmark TOFU, midiendo la retencion de conocimiento general frente al olvido del split `forget01`.
- Auditoria de privacidad: permite estudiar si la informacion "olvidada" es recuperable mediante ataques de extraccion o prompting adversarial, lo que informa sobre la robustez del desaprendizaje.
- Cumplimiento normativo (RGPD): como artefacto de investigacion para explorar como implementar el derecho al olvido en modelos de lenguaje ya entrenados.
- Evaluacion de degradacion de capacidades: util para medir el coste en rendimiento general (perplejidad, MMLU, etc.) que impone el proceso de desaprendizaje.
- Reproducibilidad experimental: la semilla y la tasa de aprendizaje codificadas en el nombre permiten reproducir o comparar variantes del mismo experimento.
- Docencia e investigacion academica: material para cursos o papers sobre privacidad en IA y tecnicas de edicion de conocimiento en modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13-14 GB (6.738 millones de parametros a 2 bytes por parametro).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 7 GB.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 4-5 GB.
- GPU recomendadas: A100 40GB o H100 para inferencia en precision completa con contexto largo; RTX 4090 (24 GB) para FP16; RTX 3090/4080 para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en FP16 y en GPUs con 8 GB o mas en cuantizacion 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversion a GGUF), Transformers con bitsandbytes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unl-reset/tofu-ihl-llama2-7b-forget01-fila-lr5e-05-s42 | 6.738 M | no disponible | llama2 | Hugging Face |
| Llama 2 7B (base) | 6.738 M | 4096 | llama2 | Hugging Face, ampliamente disponible |
| Llama 2 7B Chat | 6.738 M | 4096 | llama2 | Hugging Face, ampliamente disponible |
| Mistral 7B | 7.242 M | 8192 | Apache 2.0 | Hugging Face, ampliamente disponible |

No se dispone de datos de rendimiento comparativo para el modelo de desaprendizaje. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion; su rendimiento general puede estar degradado por el proceso de desaprendizaje.
- Model card practicamente vacia: no se documentan datos de entrenamiento, evaluacion ni limitaciones, lo que impide una evaluacion rigurosa.
- Riesgo de alucinacion: inherente a los modelos Llama 2, potencialmente agravado por el desaprendizaje si este ha danado la coherencia interna del modelo.
- Sesgos conocidos: heredados de Llama 2 7B, que presenta sesgos de genero, raza y religion documentados en la literatura.
- Limitaciones de idioma: Llama 2 esta optimizado para ingles; el soporte de otros idiomas es limitado y no esta documentado para este derivado.
- Restricciones de licencia: la licencia llama2 impone condiciones de uso comercial, restricciones de redistribucion y obligaciones de atribucion; es necesario revisar LICENSE.txt y Notice del repositorio.
- Sin garantias de que el olvido sea robusto: el desaprendizaje puede ser reversible mediante ataques de extraccion, por lo que no debe tratarse como una garantia de privacidad.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-fila-lr5e-05-s42
- Paper de TOFU (Task of Fictional Unlearning): no disponible en la informacion proporcionada
- Repositorio de Llama 2: no disponible en la informacion proporcionada
- Licencia Llama 2: https://ai.meta.com/llama/license/
