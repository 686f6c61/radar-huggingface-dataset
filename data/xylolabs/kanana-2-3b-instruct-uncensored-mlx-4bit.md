# Xylolabs/kanana-2-3b-instruct-Uncensored-MLX-4bit

## Resumen

kanana-2-3b-instruct-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo kakaocorp/kanana-2-3b-instruct, publicada por el usuario Xylolabs. Se trata de una variante "abliterated" y "uncensored" del modelo instruct original de Kakao Corp, orientada a entornos Apple Silicon mediante la libreria MLX. El modelo resuelve el problema de ejecutar un LLM conversacional de 3.000 millones de parametros en hardware de consumo de Apple con un peso aproximado de 2,0 GB en el repositorio.

La relevancia de esta ficha radica en que combina tres factores poco habituales: cuantizacion 4-bit nativa para MLX, una modificacion de alineamiento que reduce los rechazos del modelo original y una licencia especifica (kanana-open-license-agreement) con acceso restringido en Hugging Face. Ademas, el modelo esta especializado en coreano e ingles.

El alcance del recuento de parametros no aparece verificado en la informacion disponible; el identificador sugiere 3B, pero no se debe inferir tamano de pesos ni VRAM a partir de el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3, segun tags); detalles concretos no disponibles |
| Parametros totales | No disponible (el identificador indica 3B; recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | kanana-open-license-agreement (etiquetada como "other") |
| Formato de pesos | safetensors, formato MLX |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es de tipo transformer y que los tags lo asocian a la familia qwen3. Es una cuantizacion 4-bit del checkpoint kakaocorp/kanana-2-3b-instruct, realizada con la libreria MLX para ejecucion en Apple Silicon. No se dispone de datos sobre el proceso de entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento.

La modificacion "abliterated" y "uncensored" implica una alteracion del alineamiento del modelo instruct original para reducir los rechazos ante peticiones que el modelo base declinaria. No se especifica en la informacion proporcionada la tecnica exacta empleada para realizar esta modificacion, ni su impacto cuantificado en benchmarks.

## Capacidades

- Generacion de texto en coreano e ingles.
- Conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a coreano e ingles segun los tags.
- Variante uncensored/abliterated: reduce los rechazos del modelo base, si bien no se documenta el alcance exacto.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: el modelo en MLX 4-bit puede ejecutarse en Apple Silicon con un peso de aproximadamente 2,0 GB, lo que permite prototipar un chatbot privado sin conexion a la nube.
- Procesamiento de texto en coreano: al estar especializado en ko/en, es adecuado para tareas de redaccion, resumen y traduccion entre coreano e ingles en entornos de desarrollo.
- Generacion de contenido sin filtros restrictivos: la variante abliterated puede emplearse en investigacion sobre comportamiento de modelos y en tareas creativas donde los rechazos del modelo base serian un obstaculo.
- Desarrollo de aplicaciones con MLX: sirve como referencia para integrar un LLM cuantizado en 4 bits en pipelines de inferencia en Apple Silicon usando la libreria mlx.
- Experimentacion academica en seguridad de LLM: permite comparar el comportamiento del modelo base frente a la version abliterated en tareas de evaluacion de alineamiento.
- Prototipado de asistentes para idiomas minoritarios en entornos Apple: util para validar la calidad de un modelo de 3B en coreano antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio de memoria estimado: aproximadamente 2,0 GB en cuantizacion 4-bit (tamano del repositorio), aunque el recuento de parametros no esta verificado.
- Hardware objetivo: Apple Silicon (MLX); no es compatible de forma nativa con CUDA sin conversion previa.
- Cabe en GPUs de consumo: si, en Mac con memoria unificada suficiente; no se documenta compatibilidad con RTX u otras GPU consumer en la informacion disponible.
- Opciones de despliegue: libreria MLX (formato nativo); no se confirma soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-MLX-4bit | No verificado (~3B segun ID) | No disponible | kanana-open-license-agreement (gated) | MLX 4-bit safetensors | Acceso restringido |
| kakaocorp/kanana-2-3b-instruct | No disponible | No disponible | kanana-open-license-agreement | No disponible | Base original |
| Alternativas 3B con cuantizacion MLX | No disponible | No disponible | No disponible | MLX | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- La variante "uncensored"/abliterated puede generar contenido sensible o inapropiado; debe usarse con precaucion en produccion.
- Riesgo de alucinacion inherente a modelos de ~3B parametros; no se han publicado evaluaciones.
- Soporte de idiomas limitado a coreano e ingles; sin validacion en castellano.
- La licencia kanana-open-license-agreement impone condiciones especificas que deben revisarse antes de uso comercial; el acceso en Hugging Face es restringido (gated) y requiere aceptar condiciones.
- El recuento de parametros no esta verificado; el tamano real de pesos y los requisitos de memoria deben validarse.
- Compatibilidad limitada a MLX: no se documenta ejecucion nativa en otras plataformas.
- No hay datos sobre contexto maximo ni sobre calidad de razonamiento o codigo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Xylolabs/kanana-2-3b-instruct-Uncensored-MLX-4bit)
- [Modelo base: kakaocorp/kanana-2-3b-instruct](https://huggingface.co/kakaocorp/kanana-2-3b-instruct)
- Libreria MLX: no disponible
- Paper, blog o demo: no disponibles
