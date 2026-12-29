# youtonghy/Ling-3.0-tiny-abliterated

## Resumen

Ling-3.0-tiny-abliterated es una version modificada del modelo base inclusionAI/Ling-3.0-tiny, publicada por el usuario youtonghy. Consiste en los pesos en BF16 del modelo original procesados mediante abliteration en el espacio de pesos, una tecnica que ortogonaliza las activaciones frente a la direccion de rechazo para eliminar los comportamientos de negativa del modelo. El resultado es una variante "uncensored" orientada a generacion de texto conversacional.

El modelo hereda la arquitectura bailing_hybrid con mezcla de expertos (MoE) del modelo base, etiquetada como "moe" y "bailing_hybrid", con codigo personalizado que requiere trust_remote_code en transformers. La ablacion se aplico con escala 1.0 y preservacion de norma, tomando la direccion de rechazo de la capa 14 (indexada desde 0) y abliterando las capas 3 a 21 de un total de 24.

Es relevante para desarrolladores que necesitan un modelo conversacional sin filtros de rechazo integrados para investigacion sobre alineacion, evaluacion de seguridad o aplicaciones donde las negativas del modelo base resultan limitantes. No es un modelo nuevo entrenado desde cero, sino un post-procesado del base, por lo que sus capacidades subyacentes son las del original salvo por el efecto de la ablacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (MoE, segun tags del modelo) |
| Parametros totales | no disponible (el recuento del repo es de 15.8 GB y no esta verificado para inferir tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF disponible en repo separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de inclusionAI/Ling-3.0-tiny, un transformer con mezcla de expertos de arquitectura bailing_hybrid. Sobre el modelo base se aplico abliteration mediante ortogonalizacion de pesos con preservacion de norma (norm_preserving=True), usando una escala de 1.0. La direccion de rechazo se extrajo de la capa 14 (0-indexed) y se abliteraron las capas 3 a 21, de un total de 24 capas (0-23).

No se proporciona informacion sobre la composicion del dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo fases de RLHF o DPO. La transformacion no implica reentrenamiento: los pesos originales se modifican geometricamente para atenuar la direccion de rechazo, manteniendo la norma de los pesos.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat propia accesible via apply_chat_template.
- Modo de pensamiento configurable mediante el parametro enable_thinking en la plantilla de chat (se muestra desactivado en el ejemplo de uso).
- Arquitectura MoE con multiples expertos (segun los tags moe y bailing_hybrid).
- Comportamiento sin censura ("uncensored") por efecto de la abliteration, con menor tendencia a rechazar peticiones.
- El resto de capacidades del modelo base (codigo, matematicas, tool calling, multilingue) no estan documentadas en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite comparar el comportamiento del modelo base frente a la variante abliterada para medir el efecto de la eliminacion de la direccion de rechazo en la calidad y seguridad de las respuestas.
- Evaluacion de red teaming: usar la variante sin negativas como sujeto de pruebas para calibrar clasificadores de contenido y sistemas de moderacion en pipelines propios.
- Generacion de texto conversacional sin restricciones en entornos controlados: para prototipos donde el equipo necesita respuestas completas sobre temas que el modelo base rechaza por defecto.
- Banco de pruebas de inferencia MoE: al mantener la arquitectura y el tamano del base en BF16, sirve para medir el rendimiento de la arquitectura bailing_hybrid con pesos modificados sin cambiar la estructura.
- Desarrollo de wrappers de moderacion externa: integrando el modelo en una arquitectura donde la politica de contenido se impone aguas arriba o abajo del modelo en lugar de depender de los filtros aprendidos.
- Experimentos de cuantizacion sobre pesos abliterados: comparar los GGUF publicados por el mismo autor frente al BF16 para medir el impacto de la cuantizacion en pesos que han sufrido ortogonalizacion.
- Inferencia en local con transformers: el ejemplo de la model card muestra una integracion directa con AutoModelForCausalLM y bfloat16, adecuada para entornos con GPU que soporten BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 15.8 GB en BF16; no se ha verificado el recuento de parametros, por lo que la VRAM estimada no puede calcularse con fiabilidad a partir de ese dato.
- En BF16, la inferencia completa requiere al menos VRAM equivalente al tamano de los pesos mas los estados de KV y overhead de activaciones; con 15.8 GB de repo es previsible que una carga BF16 no entre en GPU consumer de 16 GB y requiera GPU de 24 GB o superiores, aunque esta cifra es una estimacion no verificada.
- Cuantizaciones GGUF disponibles en un repo separado del mismo autor (youtonghy/Ling-3.0-tiny-abliterated-GGUF), lo que habilita despliegue con llama.cpp y herramientas derivadas (Ollama, LM Studio) para reducir requisitos de memoria.
- Despliegue con transformers y trust_remote_code=True segun el ejemplo de la model card.
- No se documentan latencias ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| youtonghy/Ling-3.0-tiny-abliterated | bailing_hybrid MoE (abliterated) | no disponible | MIT | Hugging Face, GGUF separado |
| inclusionAI/Ling-3.0-tiny | bailing_hybrid MoE | no disponible | no disponible en esta ficha | Hugging Face (modelo base) |
| Variantes abliterated de otros modelos | no disponible | no disponible | MIT segun licencia base | Hugging Face |

La comparativa se limita al correspondiente modelo base, que es la referencia directa al ser un post-procesado suyo; no se dispone de datos suficientes para comparar con alternativas de terceros.

## Limitaciones y advertencias

- La abliteration elimina o atenua los mecanismos de rechazo del modelo base, por lo que el modelo puede generar contenido sensible o inseguro; debe emplearse con moderacion externa en produccion.
- Riesgo de degradacion de capacidades: la ortogonalizacion de capas 3 a 21 puede afectar a la calidad del razonamiento y a la coherencia en tareas no relacionadas con los rechazos, aunque no hay benchmarks publicados que lo cuantifiquen.
- El recuento de parametros del repo no esta verificado; no deben extrapolarse tamano ni requisitos de VRAM a partir de los 15.8 GB del repo.
- Requiere trust_remote_code=True y codigo personalizado (bailing_hybrid), lo que implica ejecutar codigo del repositorio en la carga del modelo.
- Los idiomas soportados no estan documentados.
- No hay datos de contexto maximo ni de capacidad multilingue o de tool calling.
- El modelo es una modificacion de terceros (youtonghy) sobre el trabajo de inclusionAI; la licencia MIT consta en el repo, pero conviene verificar las restricciones del modelo base para uso comercial.

## Enlaces

- Repositorio principal: https://huggingface.co/youtonghy/Ling-3.0-tiny-abliterated
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- GGUF cuantizaciones: https://huggingface.co/youtonghy/Ling-3.0-tiny-abliterated-GGUF
