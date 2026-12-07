# SC117/Qwen4-35B-A3B-abliterated-Basalt

## Resumen

SC117/Qwen4-35B-A3B-abliterated-Basalt es un modelo publicado en Hugging Face por el usuario SC117. Por su denominacion, se trata de un modelo derivado de la familia Qwen4, con una configuracion de 35B parametros totales y 3B parametros activos, lo que sugiere una arquitectura de mezcla de expertos (MoE). El sufijo "abliterated" indica que ha sido sometido a un proceso de abliteracion, una tecnica de edicion de pesos que elimina o atenua la direccion de rechazo en el espacio de activaciones, con el objetivo de reducir las negativas del modelo ante ciertas peticiones. El sufijo "Basalt" parece ser un identificador de la variante o del proceso de fusion/entrenamiento aplicado.

La relevancia de esta ficha es limitada por la escasez de informacion publica: la model card no esta disponible en los datos proporcionados, el repositorio no registra descargas y solo cuenta con un like, y no se han publicado especificaciones, licencia ni idiomas soportados. Cualquier dato tecnico que no aparezca explicitamente en la informacion disponible se marca como "no disponible" en esta ficha.

A pesar de la falta de metadatos, la ficha se completa con las consideraciones habituales para modelos MoE de este tamano, advirtiendo que las cifras de arquitectura, contexto y entrenamiento no pueden confirmarse y deben verificarse en el repositorio antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), inferida de la denominacion "35B-A3B"; no confirmada |
| Parametros totales | 35B (segun denominacion) |
| Parametros activos | 3B (segun denominacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en los datos disponibles. La denominacion "35B-A3B" es coherente con un transformer de tipo mezcla de expertos con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, un patron habitual en modelos disenados para inference eficiente. El sufijo "abliterated" sugiere que se ha aplicado una tecnica de abliteracion sobre los pesos, que consiste en identificar la direccion de activacion asociada al rechazo y proyectarla fuera de las matrices de pesos, alterando el comportamiento del modelo ante peticiones que normalmente rechazaria.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. El termino "Basalt" no tiene documentacion asociada en la informacion proporcionada y podria referirse a una fusion de modelos, un fine-tuning o una variante de cuantizacion, pero no puede confirmarse.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no confirmada por documentacion.
- Razonamiento y matematicas: no disponible; no hay evaluaciones publicadas.
- Generacion de codigo: no disponible; no hay evaluaciones publicadas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se han declarado idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Efecto de la abliteracion: se espera una reduccion de las negativas ante peticiones sensibles, pero no hay documentacion que cuantifique el efecto ni sus posibles efectos secundarios sobre la calidad.

## Casos de uso

- Evaluacion comparativa de abliteracion: el modelo puede utilizarse en entornos de investigacion para medir como la abliteracion afecta a la tasa de rechazo, la coherencia y la calidad en tareas estandar, comparandolo con el modelo base Qwen4-35B-A3B.
- Experimentacion con MoE de 35B en hardware limitado: si la configuracion 35B-A3B se confirma, permitiria probar tecnicas de inferencia eficiente activando solo 3B parametros por token, util para laboratorios con recursos moderados.
- Generacion de texto creativo sin restricciones: el proceso de abliteracion puede resultar atractivo para proyectos de escritura que requieren menor filtrado, aunque con las advertencias de seguridad correspondientes.
- Investigacion sobre seguridad y alineacion: serviria como caso de estudio para analizar como la eliminacion de la direccion de rechazo afecta a la robustez y a los sesgos del modelo.
- Prototipado de pipelines de inferencia: util para validar integraciones con vLLM, llama.cpp u otros motores antes de comprometerse con un modelo documentado y con licencia clara.
- Fine-tuning posterior: al ser un modelo derivado, podria servir como base para ajustes especificos, siempre que la licencia lo permita, algo que no puede confirmarse con la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma confirmada. Como referencia orientativa para un MoE de 35B totales y 3B activos, en cuantizacion de 4 bits los pesos ocuparian aproximadamente 17-20 GB, y en 8 bits alrededor de 35 GB, aunque estas cifras no estan verificadas para este modelo concreto.
- GPU recomendadas: no disponible. Para un modelo de este tamano serian razonables GPU con 24 GB o mas (RTX 4090, L40S, A100 40/80 GB, H100) si la cuantizacion lo permite, pero no hay confirmacion.
- Cabe en consumer GPU: probablemente en GPUs de 24 GB con cuantizacion agresiva, si la arquitectura MoE se confirma; no verificado.
- Opciones de despliegue: no disponible. Se desconoce si existen pesos en formato GGUF, safetensors u otros, por lo que no puede confirmarse la compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SC117/Qwen4-35B-A3B-abliterated-Basalt | 35B (segun denominacion) | 3B (segun denominacion) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (modelo base hipotetico) | 35B | 3B | no disponible | no disponible | no confirmado en la informacion |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos de la misma categoria. La existencia del modelo base Qwen4-35B-A3B no puede confirmarse con los datos proporcionados.

## Limitaciones y advertencias

- Falta de documentacion: no hay model card, licencia, idiomas ni especificaciones publicadas, lo que impide evaluar su idoneidad para produccion.
- Licencia desconocida: no puede confirmarse si el uso comercial esta permitido; debe verificarse en el repositorio antes de cualquier despliegue.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones publicadas no puede estimarse su fiabilidad.
- Efectos de la abliteracion: la eliminacion de la direccion de rechazo puede degradar la coherencia, aumentar respuestas inseguras o reducir la calidad en tareas que requieren matices, y no hay documentacion que lo cuantifique.
- Sesgos conocidos: no disponibles; no se ha publicado ninguna evaluacion de sesgos.
- Limitaciones de contexto e idioma: no disponibles; se desconoce la ventana de contexto y los idiomas soportados.
- Repositorio sin traccion: 0 descargas y 1 like en el momento de la consulta, lo que reduce la probabilidad de que haya sido validado por la comunidad.
- Verificacion recomendada: antes de usar el modelo, conviene inspeccionar los archivos del repositorio, comprobar la configuracion real (parametros, contexto, tokenizer) y validar el comportamiento con pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
