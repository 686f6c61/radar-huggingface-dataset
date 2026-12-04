# webmp3/Sakura-MiniCPM5-15B-A2.5B-Uncensored-BF16-GGUF

## Resumen

Sakura-MiniCPM5-15B-A2.5B-Uncensored-BF16-GGUF es una conversión comunitaria al formato GGUF en precisión BF16 del modelo webmp3/MiniCPM5-15B-A2.5B-Uncensored, un derivado del MiniCPM5 con 15 000 millones de parámetros totales y 2500 millones de parámetros activos por token (arquitectura MoE, según se deduce de la nomenclatura A2.5B). El autor de la conversión es el usuario webmp3, que no es el autor original del modelo base, y el repositorio se publica bajo licencia Apache 2.0.

La relevancia de esta ficha es limitada por el propio estado del repositorio: la model card indica explícitamente que el repositorio todavía se está rellenando y que no debe usarse hasta que desaparezca el aviso. Además, el modelo base pertenece a la familia MiniCPM, de la que no se dispone de documentación técnica verificable en la información proporcionada (no hay paper, blog ni especificaciones oficiales enlazadas).

Se trata, por tanto, de una conversión de formato (no una cuantización, ya que se mantiene BF16) pensada para su uso con llama.cpp y derivados. Los idiomas declarados son inglés y chino. No se dispone de datos de benchmarks, contexto, composición del entrenamiento ni detalles de arquitectura más allá de lo inferible del nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer MoE, por la nomenclatura A2.5B; no confirmado en la informacion) |
| Parametros totales | 15B (segun nomenclatura del nombre del modelo) |
| Parametros activos | 2.5B (segun nomenclatura del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (conversion sin cuantizar; el repositorio no lista otras variantes) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. El nombre del modelo (MiniCPM5-15B-A2.5B) sugiere una arquitectura de mezcla de expertos con 15 000 millones de parametros totales y aproximadamente 2500 millones de parametros activos por token, pero este dato no esta confirmado por ninguna fuente tecnica incluida en la informacion.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). El sufijo "Uncensored" en el nombre indica que el modelo base ha sido sometido a algun tipo de ajuste para reducir rechazos o filtros de contenido, pero no se documenta la metodologia empleada. La conversion a GGUF BF16 la realiza un tercero (webmp3) mediante un proceso de conversion comunitario, sin que se detallen las herramientas o revisiones exactas mas alla de los identificadores de commit incluidos en los metadatos.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y conversacion multi-turno (presumible por la familia de modelos, no verificado).
- Generacion de codigo y matematicas: no disponible en la informacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible.
- Modo thinking o etiquetas think: no disponible.
- Al ser una variante "Uncensored", se espera una menor tasa de rechazos ante peticiones sensibles, aunque no se documenta el alcance de este ajuste.

## Casos de uso

- Evaluacion local de modelos MoE de gran tamano: el formato GGUF BF16 permite cargar el modelo en llama.cpp para probar su comportamiento sin depender de infraestructura en la nube, aunque el estado incompleto del repositorio desaconseja su uso en produccion.
- Prototipado de asistentes en ingles y chino: el soporte declarado de ambos idiomas lo hace candidato para experimentos de conversacion bilingue, siempre que se valide la calidad real de las respuestas.
- Investigacion sobre ajustes "uncensored": util para estudiar como afecta la eliminacion de filtros al comportamiento del modelo en tareas abiertas, comparandolo con la version base.
- Pruebas de cuantizacion y conversion de formatos: sirve como caso de estudio para validar pipelines de conversion a GGUF BF16 y su posterior cuantizacion a Q4/Q5/Q8.
- Despliegue en entornos con recursos limitados: al tener solo 2.5B parametros activos, en teoria requiere menos computo por token que un modelo denso de 15B, lo que podria facilitar su ejecucion en GPUs de gama alta de consumo, aunque no se confirma en la informacion.
- Fine-tuning experimental sobre el modelo base: la licencia Apache 2.0 permite derivados, aunque la falta de documentacion tecnica complica la planificacion del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 30 GB solo para los pesos (15B parametros x 2 bytes), mas overhead de contexto y cache KV; no confirmado por el autor.
- GPU recomendadas: no disponible en la informacion. Por tamano, cabria esperar A100 40/80 GB, H100 o configuraciones multi-GPU consumer; no verificado.
- Cabe en GPU consumer: probablemente no en BF16 en una sola GPU de 24 GB (RTX 4090); requeriria cuantizacion adicional (Q4/Q5/Q8) o reparto entre varias GPUs, aunque el repositorio solo ofrece BF16.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) al ser formato GGUF; vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones verificables de modelos comparables de la misma categoria (MoE de ~15B totales con ~2.5B activos).

## Limitaciones y advertencias

- El repositorio esta marcado por el propio autor como incompleto: "Do not use it until this notice is gone". No debe emplearse en produccion.
- Es una conversion no oficial: el autor de la conversion no es el autor del modelo base, por lo que no hay garantias de fidelidad respecto al original.
- No se dispone de datos de arquitectura, contexto, entrenamiento ni benchmarks, lo que impide evaluar su calidad de forma rigurosa.
- El ajuste "Uncensored" implica un mayor riesgo de generar contenido inapropiado, ofensivo o danino; requiere filtros y moderacion externos en cualquier despliegue publico.
- Riesgo de alucinacion: no cuantificado en la informacion; habitual en modelos de este tamano.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- La licencia Apache 2.0 permite uso comercial, pero el estado incompleto del repositorio y la falta de documentacion desaconsejan cualquier uso en produccion.
- Solo se ofrece BF16 en GGUF, lo que limita el despliegue en hardware con poca VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-MiniCPM5-15B-A2.5B-Uncensored-BF16-GGUF
- Modelo base: https://huggingface.co/webmp3/MiniCPM5-15B-A2.5B-Uncensored
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
