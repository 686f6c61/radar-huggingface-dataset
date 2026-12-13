# RobinsonLabs/Qwen3.6-35B-A3B-abliterated-GGUF

## Resumen

RobinsonLabs/Qwen3.6-35B-A3B-abliterated-GGUF es una publicacion de pesos en formato GGUF derivada del modelo base Qwen/Qwen3.6-35B-A3B, un transformer de tipo Mixture of Experts con 35.505.251.456 parametros totales. La variante "abliterated" implica la eliminacion o supresion de las direcciones de rechazo aprendidas durante el alineamiento, de modo que el modelo responde sin las negativas tipicas ante determinadas peticiones. El autor del repositorio es RobinsonLabs y la licencia declarada es Apache 2.0.

El dato mas relevante para cualquier evaluacion es que el modelo ha sido retirado: la model card indica explicitamente que Robinson Labs lo ha withdraw tras una revision interna, que los pesos se han eliminado del repositorio y que no se recomienda confiar en copias descargadas previamente. El repositorio conserva un tamano de 267,4 GB y cero descargas registradas, lo que sugiere que la distribucion efectiva es practicamente nula en el momento de la consulta.

Por tanto, esta ficha documenta un artefacto no disponible para uso practico. Se detallan a continuacion las especificaciones inferibles del modelo base y del formato de publicacion, marcando como "no disponible" todo aquello que la informacion proporcionada no permite verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun el modelo base Qwen3.6-35B-A3B |
| Parametros totales | 35.505.251.456 (35,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio es GGUF, pero no se detallan los niveles incluidos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria declarada: gguf) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura Mixture of Experts, segun se deduce del sufijo "A3B" y de la relacion entre el total de parametros declarado (35,5 B) y la nomenclatura del identificador. No se dispone de informacion sobre el numero de expertos, el numero de parametros activos por token, la dimension del estado oculto ni el mecanismo de enrutamiento. Tampoco se documentan en la informacion proporcionada los datos de entrenamiento del modelo base: numero de tokens, composicion del corpus, fases de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

La intervencion "abliterated" consiste, en la practica habitual de la comunidad, en la modificacion de los pesos para anular la direccion de activacion asociada al rechazo de peticiones, lo que altera el comportamiento alineado del modelo original. El autor no documenta en la model card la metodologia concreta aplicada, el conjunto de evaluacion usado para verificar la supresion ni las posibles degradaciones colaterales en capacidad de razonamiento o coherencia. La model card disponible se limita al aviso de retirada, sin seccion tecnica.

## Capacidades

- Generacion de texto: capacidad heredada del modelo base Qwen3.6-35B-A3B, no verificada en esta publicacion.
- Razonamiento y matematicas: presumiblemente conservadas del modelo base, sin datos de evaluacion en la informacion disponible.
- Generacion de codigo: no disponible como capacidad documentada para esta variante.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio no especifica valores.
- Modo thinking: no disponible; no se confirma si la variante conserva las etiquetas think del modelo base.
- Vision o audio: no disponible; no se declaran modalidades adicionales.
- Efecto de la ablacion: se espera una reduccion de las negativas ante peticiones que el modelo base rechazaria, sin documentacion tecnica que lo cuantifique.

## Casos de uso

- Ninguno recomendado en produccion: el autor ha retirado los pesos y desaconseja expresamente su uso. Cualquier despliegue basado en copias previas queda fuera de soporte y sin garantia de integridad.
- Investigacion sobre alineamiento y seguridad: una copia previa podria servir para estudiar como la ablacion de direcciones de rechazo afecta a la tasa de cumplimiento de peticiones daninas, comparando con el modelo base. Requiere aprobacion de un comite de etica y un entorno aislado.
- Analisis de robustez de filtros: evaluar si clasificadores de contenido entrenados sobre modelos alineados siguen detectando respuestas de una variante abliterated, midiendo la tasa de evasion.
- Estudio de degradacion de capacidades: comparar MMLU, GSM8K y HumanEval entre el modelo base y la variante para cuantificar el coste de la ablacion en tareas neutras.
- Reproducibilidad de artefactos retirados: documentar en un paper la practica de retirada de pesos y sus implicaciones para la trazabilidad de la investigacion abierta.
- Despliegue en local con llama.cpp u Ollama: tecnicamente posible con una copia GGUF previa, pero sin soporte del autor y con el riesgo de seguridad asociado a un modelo sin rechazo; no aconsejable en entornos con usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision, ya que no se detallan los niveles de cuantizacion del repositorio. Como referencia orientativa para 35,5 B de parametros totales en GGUF, una cuantizacion Q4_K_M requeriria del orden de 20-22 GB y Q8_0 alrededor de 37-38 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no disponible. Para el rango de memoria anterior serian necesarias GPU de 24 GB o mas (RTX 3090, RTX 4090, L40S, A100 40 GB) en funcion del nivel de cuantizacion.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 con cuantizaciones de 4 bits, sujeto a verificacion; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF. vLLM y TGI no son la via natural para este formato sin conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RobinsonLabs/Qwen3.6-35B-A3B-abliterated-GGUF | 35,5 B totales (activos no disponibles) | no disponible | Apache 2.0 | Retirado por el autor |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35,5 B totales | no disponible | Apache 2.0 | Disponible en Hugging Face |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | variable | no disponible |

La comparacion relevante es contra el modelo base: misma arquitectura y mismo numero de parametros totales, con la diferencia de la ablacion y del formato GGUF. El modelo base conserva el alineamiento original y el soporte del desarrollador, por lo que es la opcion preferible para cualquier uso real.

## Limitaciones y advertencias

- Modelo retirado: el autor ha eliminado los pesos y desaconseja su uso. No hay garantia de integridad en copias redistribuidas.
- Supresion del alineamiento: la ablacion elimina las negativas aprendidas, lo que incrementa el riesgo de generar contenido danino, ilegal o inseguro sin las salvaguardas del modelo base.
- Sin documentacion tecnica: no se detalla la metodologia de ablacion, el impacto en capacidades ni los conjuntos de evaluacion empleados.
- Riesgo de alucinacion: no evaluado en esta variante; se desconoce si la ablacion agrava la tendencia del modelo base a inventar informacion.
- Idiomas: el campo de idiomas del repositorio no especifica valores, por lo que no se puede confirmar cobertura multilingue.
- Contexto: no disponible; no se puede planificar el uso en tareas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial segun los terminos de la licencia, pero la retirada de pesos y la ausencia de soporte hacen inviable un despliegue en produccion responsable.
- Uso comercial: desaconsejado. Un modelo sin rechazo expone al operador a riesgos legales y reputacionales, y la retirada por revision interna del propio autor es una senal de alerta.
- Trazabilidad: el repositorio conserva 267,4 GB de tamano con cero descargas, lo que sugiere que el contenido efectivo puede estar vacio o inaccesible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RobinsonLabs/Qwen3.6-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
