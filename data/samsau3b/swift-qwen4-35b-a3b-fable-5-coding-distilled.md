# samsau3b/Swift-Qwen4-35B-A3B-Fable-5-Coding-Distilled

## Resumen

Swift-Qwen4-35B-A3B-Fable-5-Coding-Distilled es un ajuste fino (finetune) del modelo base ukisai/Swift-Qwen4-35B-A3B, publicado por el usuario samsau3b en Hugging Face. Segun la model card, se trata de un modelo de arquitectura MoE (mixture of experts) de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, orientado a tareas de generacion de codigo. El entrenamiento se realizo con Unsloth, una libreria de optimizacion que, segun el autor, acelera el ajuste fino 2x respecto a un entrenamiento convencional.

El modelo se distribuye bajo licencia Apache 2.0, esta etiquetado como solo en ingles y se ha subido en formato safetensors compatible con transformers y text-generation-inference. El repositorio ocupa 1,0 GB, lo que sugiere que los pesos publicados podrian estar cuantizados o que el repositorio no contiene el conjunto completo de pesos en precision completa; no se especifica en la informacion disponible. Su relevancia radica en ser un ejemplo de ajuste fino comunitario de bajo coste sobre un modelo MoE grande, con enfasis en codigo y destilacion de un modelo denominado "Fable-5".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4 (etiqueta `qwen4_moe`) |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, 1,0 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a tener una capacidad total mucho mayor. La etiqueta `qwen4_moe` y el campo `base_model` confirman que se deriva de ukisai/Swift-Qwen4-35B-A3B mediante un ajuste fino adicional.

El entrenamiento se realizo con Unsloth, segun la model card, con una aceleracion declarada de 2x frente a un entrenamiento estandar. El nombre del modelo indica un proceso de destilacion ("Coding-Distilled") a partir de un modelo denominado "Fable-5", pero no se proporcionan detalles sobre el dataset, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles.
- Especializacion en generacion de codigo, segun el nombre del modelo ("Coding-Distilled").
- Soporte de razonamiento multi-paso no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidades especiales (vision, audio, modo de razonamiento): no disponibles.
- Compatible con text-generation-inference y transformers, segun las etiquetas del repositorio.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede integrarse mediante transformers o TGI para autocompletar y generar funciones en ingles, aprovechando su especializacion en codigo y su bajo coste de inferencia al activar solo 3B parametros por token.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede producir casos de prueba en ingles; su ajuste fino sobre codigo lo hace adecuado para tareas de completado estructurado.
- Explicacion de codigo y documentacion tecnica: puede generar comentarios y documentacion en ingles para bases de codigo existentes, aunque la ausencia de datos de benchmarks impide garantizar la calidad.
- Prototipado rapido de scripts: util para generar scripts de automatizacion o utilidades en Python y otros lenguajes en entornos de desarrollo interno.
- Traduccion de pseudocodigo a codigo: el modelo puede convertir descripciones en ingles a implementaciones concretas, aprovechando su entrenamiento orientado a codigo.
- Despliegue en entornos con recursos limitados: al ser MoE con 3B parametros activos, puede servir en GPU de gama media para tareas de generacion de codigo de baja latencia, siempre que se valide su calidad en el caso concreto.
- Fine-tuning posterior: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para ajustes adicionales con Unsloth o TRL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa, un modelo MoE de 35B totales en precision completa (FP16) requeriria del orden de 70 GB de VRAM, pero el repositorio ocupa solo 1,0 GB, por lo que la cuantizacion o el contenido real de los pesos no esta documentado.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; depende del formato de pesos efectivo, que no se detalla.
- Opciones de despliegue: transformers y text-generation-inference (segun las etiquetas del repositorio); compatibilidad con vLLM, llama.cpp u Ollama no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Fable-5-Coding-Distilled | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face (samsau3b) |
| ukisai/Swift-Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos (MoE) | no disponible | no disponible | Hugging Face (ukisai) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste fino comunitario sin model card detallada, no hay evaluacion de sesgos.
- Riesgo de alucinacion: no evaluado; no se han publicado benchmarks que permitan estimarlo.
- Limitaciones de contexto: la longitud de contexto no esta disponible, lo que impide planificar usos con ventanas largas.
- Idioma: solo ingles segun la etiqueta `language: en`; el rendimiento en castellano no esta garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base ukisai/Swift-Qwen4-35B-A3B no tiene licencia documentada en la informacion disponible, lo que conviene verificar antes de un uso comercial.
- Caveat de produccion: el repositorio ocupa 1,0 GB para un modelo de 35B parametros, lo que sugiere pesos cuantizados o incompletos; es necesario verificar el contenido real del repositorio antes de desplegarlo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- No hay informacion sobre el dataset de entrenamiento ni sobre el proceso de destilacion, lo que dificulta auditar su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/samsau3b/Swift-Qwen4-35B-A3B-Fable-5-Coding-Distilled
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
