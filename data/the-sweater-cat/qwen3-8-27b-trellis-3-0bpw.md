# the-sweater-cat/Qwen3.8-27B-trellis-3.0bpw

## Resumen

Qwen3.8-27B-trellis-3.0bpw es una publicacion de pesos derivada del modelo base Qwen/Qwen3.8-27B, distribuida por el usuario the-sweater-cat bajo licencia Apache 2.0. Se trata de una cuantizacion en formato trellis a 3.0 bits por peso (bpw), orientada a reducir el peso en disco y los requisitos de memoria del modelo original de aproximadamente 27.781 millones de parametros. El repositorio ocupa 71,0 GB y se distribuye en safetensors, con la libreria trellis como dependencia de carga.

El modelo base pertenece a la familia Qwen3.5 (tag `qwen3_5`), aunque la informacion disponible no detalla la arquitectura interna, el contexto nativo ni la composicion del dataset de entrenamiento. La relevancia de esta publicacion es practica: ofrece una variante comprimida de un modelo de ~27,8B parametros, lo que permite explorar su despliegue en entornos con menos VRAM que los necesarios para los pesos completos en bf16, que rondarian los 55 GB.

La ficha se limita a lo verificable en la informacion proporcionada. Cualquier dato sobre rendimiento, capacidades especificas o benchmarks no esta disponible y se indica como tal, sin extrapolaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (familia Qwen3.5, tag `qwen3_5`); detalles no disponibles |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | trellis a 3.0 bits por peso (3.0bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria de carga | trellis |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repositorio | 71,0 GB |
| Descargas / likes | 126 / 0 |
| Fecha de creacion | 2026-11-09 |
| Ultima actualizacion | 2026-11-15 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.8-27B mas alla de su pertenencia a la familia Qwen3.5 y de que se trata de un transformer con 27.781 millones de parametros. No se detalla si emplea atencion lineal, mezcla de expertos, decodificacion especulativa ni ninguna otra innovacion.

Respecto al entrenamiento, no hay datos publicados en la informacion disponible sobre el numero de tokens, la composicion del corpus, ni si se aplicaron fases de RLHF, DPO o similares. La publicacion objeto de esta ficha no entrena el modelo: unicamente aplica una cuantizacion trellis a 3.0bpw sobre los pesos del modelo base, por lo que las caracteristicas de entrenamiento son las del original, que no se documentan aqui.

## Capacidades

- Generacion de texto: capacidad esperable por tratarse de un modelo de lenguaje de ~27,8B, aunque no se confirma en la informacion disponible.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluacion de cuantizaciones trellis: el repositorio permite comparar la calidad de salida de un modelo de ~27,8B a 3.0bpw frente a los pesos originales en bf16, util para decidir si la compresion es aceptable en un pipeline concreto.
- Despliegue en entornos con VRAM limitada: al reducir el peso por parametro, la variante puede cargarse en GPUs donde los pesos completos no cabrian, siempre que la libreria trellis este soportada en el stack de inferencia.
- Investigacion sobre compresion de modelos: sirve como punto de partida para estudiar el impacto de la cuantizacion trellis en tareas de generacion de texto y razonamiento.
- Prototipado interno: util para pruebas de concepto donde prima reducir el coste de almacenamiento (71,0 GB de repo) frente a la fidelidad maxima del modelo.
- Reproducibilidad de experimentos: al estar publicado con licencia Apache 2.0, puede integrarse en flujos de investigacion que requieran redistribuir pesos derivados.
- Formacion y divulgacion: permite demostrar en entornos docentes como se aplica una cuantizacion de bajo bitrate a un modelo de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 27,78B parametros a 3.0bpw, los pesos ocuparian aproximadamente 10,4 GB; a ello hay que sumar overhead de activaciones, cache KV y buffers de la libreria trellis, por lo que conviene reservar margen adicional.
- GPU recomendadas: no disponibles de forma oficial; por tamano, una GPU consumer de 24 GB (RTX 3090/4090) o superior seria el minimo razonable para los pesos, sujeto a que trellis este soportado.
- Cabe en GPU consumer: probablemente si en tarjetas de 24 GB o mas, condicionado al soporte de la libreria.
- Opciones de despliegue: la libreria indicada es trellis; no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-trellis-3.0bpw | ~27,8B | no disponible | trellis 3.0bpw | Apache 2.0 | Hugging Face (126 descargas) |
| Qwen/Qwen3.8-27B (base) | ~27,8B | no disponible | bf16/fp16 | Apache 2.0 (segun modelo base) | Hugging Face |
| Otras cuantizaciones del mismo base | ~27,8B | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantizacion a 3.0bpw puede degradar la calidad respecto al modelo base en tareas sensibles, como razonamiento complejo o generacion de codigo; no hay evaluacion publicada que lo cuantifique.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documenta mitigacion especifica.
- Sesgos: no disponibles.
- Idiomas soportados: no informados, lo que impide garantizar cobertura multilingue.
- Dependencia de la libreria trellis: el uso requiere un stack compatible, lo que puede limitar la portabilidad a frameworks habituales.
- Licencia Apache 2.0: permite uso comercial y redistribucion, pero conviene verificar las condiciones del modelo base Qwen3.8-27B.
- Repositorio con muy baja adopcion (0 likes, 126 descargas) y sin pipeline declarado; no hay garantias de mantenimiento.
- No se confirma soporte de tool calling ni de agentes, por lo que no deberia asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/the-sweater-cat/Qwen3.8-27B-trellis-3.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
