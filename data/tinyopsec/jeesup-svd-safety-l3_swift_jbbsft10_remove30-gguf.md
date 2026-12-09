# tinyopsec/Jeesup-svd-safety-l3_swift_jbbsft10_remove30-GGUF

## Resumen

Jeesup-svd-safety-l3_swift_jbbsft10_remove30-GGUF es un artefacto de investigacion publicado por el usuario tinyopsec en Hugging Face. Se trata de la version cuantizada en formato GGUF de un checkpoint derivado de Llama-3-8B-Instruct, comprimido mediante la tecnica Swift-SVD hasta conservar el 70% de los parametros densos del modelo original, con recuperacion posterior mediante LoRA. El repositorio incluye 13 ficheros de cuantizacion distintos, desde F16 hasta Q2_K, generados con llama.cpp.

El modelo no es un asistente de proposito general: la propia model card lo describe como un "research artifact" de un estudio sobre el compromiso entre compresion SVD y seguridad, y advierte explicitamente de que varias ramas del grid de experimentos estan deliberadamente degradadas en seguridad. Esta orientado a text-generation conversacional y hereda la licencia Llama 3 de Meta.

Su relevancia es acotada pero concreta: sirve como material de referencia para quien investigue compresion de modelos, cuantizacion GGUF o evaluacion de degradacion de seguridad en modelos comprimidos. Con 8.030.261.248 parametros y un repo de 16,1 GB, es un Llama-3-8B modificado, no un modelo nuevo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Llama-3-8B-Instruct, comprimido con Swift-SVD (70% de parametros densos) y recuperado con LoRA |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama-3-8B-Instruct, no confirmada) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible (la model card no los declara; el modelo base Llama 3 es multilingue) |
| Licencia | Llama 3 Community License |
| Formato de pesos | GGUF (13 ficheros); el repo base contiene los pesos originales en safetensors |
| Tamano del repo | 16,1 GB |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Llama 3, en concreto un checkpoint de Llama-3-8B-Instruct. El autor no entrena un modelo nuevo: aplica compresion por descomposicion en valores singulares (SVD) segun el metodo Swift-SVD, reteniendo el 70% de los parametros densos, y despues recupera capacidad mediante un ajuste LoRA. El nombre del checkpoint base (svd-safety-l3_swift_jbbsft10_remove30) sugiere un estudio sistematico con varias configuraciones de compresion y seguridad, aunque la model card no detalla el dataset de recuperacion, el numero de tokens de entrenamiento ni la composicion del corpus.

No se dispone de informacion sobre si hubo RLHF, DPO o ajuste de preferencias en esta derivacion concreta; el modelo base Llama-3-8B-Instruct si paso por un proceso de alineamiento de Meta, pero el efecto de la compresion SVD y del LoRA de recuperacion sobre ese alineamiento es precisamente lo que el autor advierte que puede degradarse. La innovacion tecnica destacable es la combinacion de compresion SVD con recuperacion LoRA y su exportacion a GGUF mediante llama.cpp, lo que permite desplegar el resultado en runtimes de inferencia cuantizada estandar.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Llama-3-8B-Instruct.
- Razonamiento basico y respuesta a instrucciones, sujeto a la degradacion introducida por la compresion SVD.
- Generacion de codigo y matematicas a nivel de un modelo de 8B, sin garantias especificas documentadas.
- Soporte multilingue no declarado explicitamente; depende de lo que conserve el checkpoint comprimido.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta modo thinking, vision, audio ni capacidades multimodales.
- Capacidad de ejecucion en llama.cpp, Ollama, LM Studio y koboldcpp gracias al formato GGUF.
- Advertencia explicita del autor: no es un asistente de proposito general y varias variantes del grid estan degradadas en seguridad.

## Casos de uso

- Investigacion sobre compresion SVD: el modelo sirve para medir cuanto rendimiento y cuanta seguridad se pierde al retener el 70% de parametros densos frente al Llama-3-8B-Instruct original, comparando las distintas cuantizaciones del repo.
- Evaluacion de cuantizacion GGUF: los 13 ficheros permiten estudiar la relacion entre bits por peso (de F16 a Q2_K) y calidad de generacion en un mismo checkpoint, con llama.cpp como runtime de referencia.
- Pruebas de seguridad y red teaming: al ser un artefacto con ramas deliberadamente degradadas, es util para construir conjuntos de evaluacion de robustez frente a jailbreaks y para calibrar clasificadores de seguridad.
- Despliegue local en hardware modesto: la variante Q4_K_M (recomendada por el autor) cabe en GPUs de consumo y permite experimentar con un Llama-3-8B comprimido en estaciones de trabajo sin aceleradores de datacenter.
- Reproducibilidad de pipelines de compresion: sirve como caso de estudio para validar herramientas de compresion y de conversion a GGUF en entornos de investigacion.
- Docencia y formacion: util para ilustrar en cursos de ML el impacto de la compresion y la cuantizacion sobre un modelo alineado, sin necesidad de infraestructura grande.
- No recomendado como backend de atencion al cliente, agentes en produccion ni generacion de codigo en CI/CD, dado el aviso explicito del autor sobre la degradacion de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en F16, 8-9 GB en Q8_0, 6-7 GB en Q6_K, 5-6 GB en Q5_K_M, 4,5-5,5 GB en Q4_K_M y 3-4 GB en Q2_K, considerando pesos mas cache KV para contextos moderados.
- GPU recomendadas: A100 o H100 para F16 y Q8_0 con contextos largos; RTX 4090, RTX 3090 o L40S para Q5_K_M y Q4_K_M; RTX 4070 Ti, RTX 4080 o similares con 12-16 GB para Q4_K_M y Q5_K_S.
- Cabe en GPU de consumo: si, en Q4_K_M y cuantizaciones inferiores en tarjetas con 8 GB o mas; Q2_K y Q3_K_S pueden ejecutarse en 6 GB con contextos cortos.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF; el tag endpoints_compatible indica compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran de la cuantizacion, del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jeesup-svd-safety-l3_swift_jbbsft10_remove30-GGUF | 8,03 B (70% denso) | no disponible | GGUF (13 cuantizaciones) | Llama 3 | Artefacto de investigacion con seguridad degradada en varias ramas |
| Llama-3-8B-Instruct (Meta) | 8,03 B | 8.192 tokens | safetensors, GGUF comunitario | Llama 3 | Modelo original alineado, referencia de calidad y seguridad |
| Llama-3.1-8B-Instruct (Meta) | 8,03 B | 128.000 tokens | safetensors, GGUF comunitario | Llama 3.1 | Version posterior con contexto mucho mayor |
| Mistral-7B-Instruct-v0.3 | 7,25 B | 32.000 tokens | safetensors, GGUF | Apache 2.0 | Alternativa de tamano similar con licencia permisiva |

La comparacion directa de rendimiento con estos modelos no puede establecerse porque no hay benchmarks publicados para el checkpoint comprimido. La diferencia clave frente a ellos es que este repositorio es un artefacto de estudio, no un modelo destinado a produccion.

## Limitaciones y advertencias

- La model card advierte de que varias ramas del grid estan deliberadamente degradadas en seguridad; no debe usarse como asistente de proposito general sin evaluacion previa.
- La compresion SVD al 70% de parametros densos puede degradar razonamiento, coherencia y adherencia a instrucciones frente al Llama-3-8B-Instruct original.
- Riesgo de alucinacion inherente a los modelos de 8B, potencialmente agravado por la compresion y por las cuantizaciones de baja precision (Q2_K, Q3_K_S).
- Idiomas soportados no declarados; el comportamiento multilingue tras la compresion no esta verificado.
- Longitud de contexto no confirmada en la model card; no asumir la ventana completa de Llama 3 sin pruebas.
- Licencia Llama 3 Community License: impone restricciones de uso comercial, obligaciones de atribucion y clausulas de uso aceptable que deben revisarse antes de cualquier despliegue.
- El aviso de responsabilidad del autor indica que es un artefacto de investigacion; no hay garantias de soporte ni mantenimiento.
- Las cuantizaciones de 2 y 3 bits pueden introducir artefactos notables en tareas de codigo y matematicas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tinyopsec/Jeesup-svd-safety-l3_swift_jbbsft10_remove30-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_swift_jbbsft10_remove30
- Llama 3 Community License: https://llama.meta.com/llama3/license/
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado papers, blogs o demos adicionales en la informacion proporcionada.
