# Soulgraft/Vessel-1-12B-GGUF

## Resumen

Vessel-1-12B-GGUF es un modelo de lenguaje de 12.000 millones de parametros publicado por Soulgraft en formato GGUF, lo que indica que esta pensado para inferencia local con llama.cpp y derivados (Ollama, LM Studio, KoboldCpp). El repositorio aparece en Hugging Face con licencia Apache 2.0 y sin descargas ni likes en el momento de la consulta, lo que sugiere un lanzamiento muy reciente o de escasa difusion.

La informacion publica disponible es minima: la model card se limita a declarar la licencia Apache 2.0 y no incluye arquitectura base, datos de entrenamiento, idiomas soportados ni resultados de evaluacion. El nombre "Vessel-1-12B" sugiere un modelo de 12B parametros de primera generacion del autor, pero no hay confirmacion tecnica de la arquitectura subyacente (probablemente un transformer decoder-only, aunque no se especifica).

Por tanto, esta ficha documenta lo que se puede verificar del repositorio y marca explicitamente como "no disponible" todo aquello que el autor no ha publicado. Cualquier uso en produccion deberia ir precedido de una evaluacion propia, dado que no existen benchmarks ni documentacion tecnica que respalden el rendimiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica 12B parametros; no se confirma transformer, MoE u otra) |
| Parametros totales | 12.000 millones (inferido del nombre; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio es GGUF, pero no se listan las variantes Q4_K_M, Q5_K_M, Q8_0, etc.) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card ni en los metadatos del repositorio. El sufijo "12B" del nombre apunta a un modelo denso de aproximadamente 12.000 millones de parametros, pero no se confirma si se trata de un transformer decoder-only, un modelo MoE o una arquitectura hibrida. Tampoco se indica la longitud de contexto nativa ni el tokenizador empleado.

Respecto al entrenamiento, no hay datos sobre el numero de tokens, la composicion del corpus, el uso de RLHF, DPO u otras tecnicas de alineamiento, ni sobre posibles innovaciones como decodificacion especulativa o atencion lineal. La unica informacion verificable es el formato de distribucion (GGUF) y la licencia (Apache 2.0). El autor no referencia ningun modelo base del que pudiera derivarse, por lo que no es posible inferir la arquitectura a partir de un preentrenamiento conocido.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje de 12B parametros, aunque no hay documentacion que la confirme.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking o etiquetas think: no disponible.
- Vision o audio: no disponible.

## Casos de uso

Dada la ausencia de documentacion tecnica, los casos de uso que se enumeran a continuacion son escenarios plausibles para un modelo GGUF de 12B parametros, no aplicaciones validadas por el autor. Cualquier despliegue real deberia acompanarse de una evaluacion propia.

- Inferencia local en estaciones de trabajo: al distribuirse en GGUF, el modelo puede cargarse con llama.cpp u Ollama en equipos con GPU consumer, lo que permite experimentar sin depender de APIs externas.
- Prototipado rapido de asistentes conversacionales: un modelo de 12B en cuantizacion Q4 puede ejecutarse en una RTX 4090 y servir para validar flujos de chat multi-turno antes de invertir en infraestructura mayor.
- Generacion de texto offline en entornos air-gapped: al no requerir conexion, encaja en escenarios con requisitos de privacidad donde los datos no pueden salir de la maquina.
- Fine-tuning ligero sobre el modelo base: la licencia Apache 2.0 permite adaptaciones comerciales, aunque se desconoce si el autor publica pesos en safetensors para entrenamiento.
- Educacion e investigacion: util como banco de pruebas para comparar tecnicas de cuantizacion y medir degradacion de calidad en un modelo de 12B.
- Integracion en herramientas de escritorio: LM Studio, KoboldCpp o GPT4All pueden consumir el GGUF directamente para asistentes de escritura o resumen local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 12B parametros, aproximadamente 7-8 GB en Q4_K_M, 9-10 GB en Q5_K_M, 13 GB en Q8_0 y unos 24 GB en FP16. Son estimaciones estandar por tamano, no medidas publicadas por el autor.
- GPU recomendadas: RTX 4090 (24 GB) para FP16 o cuantizaciones altas; RTX 4080/4070 Ti Super (16 GB) para Q8_0; RTX 4060 Ti 16 GB o RTX 3060 12 GB para Q4/Q5.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 12 GB o mas usando cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, text-generation-webui. vLLM y TGI no soportan GGUF de forma nativa sin conversion previa a safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La comparativa se limita a modelos de tamano y formato comparables; no hay datos de rendimiento del modelo evaluado, por lo que la columna de benchmarks queda vacia.

| Modelo | Parametros | Contexto | Formato | Licencia | Benchmarks publicados |
|---|---|---|---|---|---|
| Soulgraft/Vessel-1-12B-GGUF | 12B (inferido) | no disponible | GGUF | Apache 2.0 | no disponible |
| Mistral Nemo 12B | 12,2B | 128K | safetensors, GGUF | Apache 2.0 | si (MMLU, HumanEval, etc.) |
| Gemma 2 9B | 9,2B | 8K | safetensors, GGUF | Gemma license | si |
| Qwen2.5 14B | 14,7B | 128K | safetensors, GGUF | Apache 2.0 (salvo 3B y 72B) | si |

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se conocen arquitectura, datos de entrenamiento ni contexto, lo que impide evaluar sesgos o calidad de forma informada.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, no hay evidencia sobre la fiabilidad factual del modelo.
- Idiomas no declarados: se desconoce si el modelo esta entrenado en castellano o si su rendimiento en espanol es aceptable.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo sin medir previamente la ventana real.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; la responsabilidad legal recae en el usuario.
- Repositorio sin traccion: cero descargas y cero likes en la fecha de consulta implican ausencia de validacion por parte de la comunidad; conviene tratarlo como experimental.
- Formato GGUF unicamente: si no se publican pesos en safetensors, el fine-tuning completo o el despliegue con vLLM/TGI requerira conversion y posibles perdidas de fidelidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulgraft/Vessel-1-12B-GGUF
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
