# psychometrics-ai/seedling-326m-a124m-moe-seed2012-training

## Resumen

Seedling-326m-a124m-moe-seed2012-training es un modelo de generacion de texto de la familia Seedling, publicado por psychometrics-ai en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 326 millones de parametros totales y 124 millones activos, segun indica su identificador, orientado a tareas de generacion de texto en ingles.

El modelo se encuentra en fase de entrenamiento activo ("training in progress"), por lo que su model card no incluye aun detalles sobre datos de entrenamiento, arquitectura interna, rendimiento o capacidades. El repositorio ocupa 4,0 GB, lo que sugiere pesos en precisiones altas (por ejemplo fp32 o bf16 mas ficheros de checkpoint de entrenamiento).

Su relevancia actual es limitada como modelo de produccion, pero es interesante para seguimiento de la suite Seedling y para experimentacion con arquitecturas MoE pequenas bajo licencia MIT, con uso potencial en entornos de recursos limitados una vez finalice el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun identificador; detalles no disponibles |
| Parametros totales | 326 M |
| Parametros activos | 124 M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 4,0 GB; posible safetensors/checkpoints de entrenamiento) |

## Arquitectura y entrenamiento

El nombre del modelo indica una arquitectura Mixture of Experts con 326 M de parametros totales y 124 M activos por token, lo que implicaria una activacion aproximada del 38 % de los parametros por paso de inferencia. No se ha publicado informacion sobre el numero de expertos, el enrutador, la dimension de las capas o el mecanismo de atencion empleado.

La model card indica explicitamente que el entrenamiento esta en curso y que se anadira informacion cuando finalice. No hay datos sobre tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas (decodificacion especulativa, atencion lineal, etc.). El identificador incluye "seed2012", lo que sugiere una semilla concreta de inicializacion o de entrenamiento, pero no hay documentacion que lo confirme.

## Capacidades

- Generacion de texto en ingles, segun el pipeline declarado (text-generation).
- Compatibilidad con la libreria transformers y con endpoints de Hugging Face (tag endpoints_compatible).
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles (no documentadas).
- Capacidades multilingues: solo ingles declarado.
- Modos especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Experimentacion con arquitecturas MoE pequenas: el modelo sirve para estudiar el comportamiento de un MoE de 326 M totales y 124 M activos en tareas de generacion, dado su reducido tamano y licencia MIT.
- Fine-tuning academico en ingles: al ser un modelo pequeno con licencia permisiva, puede ajustarse en una unica GPU consumer para investigacion en NLP.
- Generacion de texto ligera en entornos con restricciones de memoria: con 124 M de parametros activos, la inferencia es viable en hardware modesto una vez disponibles los pesos finales.
- Prototipado rapido de pipelines transformers: la integracion nativa con transformers y endpoints_compatible facilita pruebas de API antes de migrar a modelos mayores.
- Reproduccion de experimentos de la suite Seedling: el sufijo "seed2012" sugiere utilidad para replicar resultados de inicializacion o entrenamiento entre semillas.
- Evaluacion comparativa de eficiencia MoE: puede usarse como referencia frente a modelos densos de tamano similar para medir latencia y calidad por parametro activo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo de 326 M de parametros, caben estimaciones orientativas de aproximadamente 0,7 GB en fp16 y 1,3 GB en fp32 sin contar overhead; con cuantizacion de 8 bits y 4 bits se reduciria aun mas, pero no se confirman formatos soportados.
- GPU recomendadas: cualquier GPU consumer con al menos 4-8 GB de VRAM seria suficiente en teoria para inferencia; no hay datos especificos del modelo.
- GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no confirmado por el autor.
- Opciones de despliegue: transformers (confirmado); vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| seedling-326m-a124m-moe-seed2012-training | 326 M totales / 124 M activos | no disponible | MIT | Hugging Face, en entrenamiento | MoE en ingles |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmark ni de modelos equivalentes en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo esta en fase de entrenamiento; los pesos publicados pueden estar incompletos o no ser aptos para uso en produccion.
- La model card no documenta arquitectura, datos de entrenamiento ni evaluaciones, lo que impide valorar su calidad.
- Idioma limitado al ingles; no hay soporte multilingue declarado.
- Riesgo de alucinacion desconocido al no haber benchmarks ni evaluaciones publicadas.
- Sesgos desconocidos al no publicarse la composicion del dataset.
- Longitud de contexto desconocida; no se puede garantizar el manejo de conversaciones o documentos largos.
- Licencia MIT: uso comercial permitido, pero sin garantias del autor sobre idoneidad o rendimiento.
- No se conoce si los pesos estan en formato safetensors, GGUF u otro, lo que puede complicar el despliegue inmediato.

## Enlaces

- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2012-training
