# Whoapp/Sahan-150M

## Resumen

Sahan-150M es un modelo publicado en Hugging Face por el usuario Whoapp bajo licencia Apache 2.0. Por el identificador y el nombre puede deducirse que se trata de un modelo de lenguaje de pequeno tamano, en torno a 150 millones de parametros, aunque la model card no aporta confirmacion explicita de esa cifra ni de su arquitectura. El repositorio no incluye pipeline declarado, idiomas soportados ni documentacion tecnica sobre entrenamiento, datos o capacidad de contexto.

El modelo es relevante unicamente como artefacto experimental de un autor individual: registra cero descargas y cero "me gusta" en el momento de la consulta, y la model card se limita a la declaracion de licencia. No hay evidencia publicada de evaluaciones, de soporte multilingue ni de integracion con frameworks de inferencia habituales, por lo que cualquier evaluacion seria requiere inspeccionar los archivos de pesos del repositorio.

Dado que la ficha se elabora con la informacion disponible, la mayoria de parametros tecnicos figuran como "no disponible". Se recomienda tratar este modelo como no validado para uso en produccion hasta que el autor publique detalles de arquitectura, datos de entrenamiento y resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre sugiere ~150M, sin confirmar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo. No se especifica si se trata de un transformer decoder-only, un modelo hibrido, un SSM ni si emplea mecanismos de atencion lineal o decodificacion especulativa. Tampoco se indica el numero de capas, dimensiones de embedding, cabezas de atencion ni el vocabulario utilizado.

No hay informacion sobre el corpus de entrenamiento: ni numero de tokens, ni composicion del dataset, ni procesos de ajuste como RLHF, DPO o SFT. Tampoco se documenta si el modelo fue entrenado desde cero o derivado de otro checkpoint. Cualquier afirmacion sobre estas cuestiones seria especulativa y no debe asumirse.

## Capacidades

- Generacion de texto: no confirmada explicitamente; no hay ejemplos ni tareas documentadas.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas esta vacio).
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Prototipado de pipelines de inferencia: puede servir como checkpoint de prueba para validar scripts de carga, tokenizacion y despliegue antes de sustituirlo por un modelo documentado. Su tamano reducido (segun el nombre) facilitaria pruebas rapidas en CPU o GPU consumer.
- Experimentos academicos de ajuste fino: un modelo de ~150M con licencia Apache 2.0 permite estudiar tecnicas de SFT, LoRA o cuantizacion en entornos con recursos limitados, siempre que se verifique primero su funcionamiento.
- Pruebas de integracion con llama.cpp u Ollama: si los pesos estan en un formato convertible a GGUF, podria emplearse para ensayar flujos de cuantizacion y despliegue local, aunque el formato no esta confirmado.
- Evaluacion comparativa de checkpoints pequenos: util como punto de partida en estudios sobre degeneracion, repeticion o calidad de generacion en modelos de baja escala, una vez establecida una linea base.
- Generacion de texto en entornos aislados: su licencia permisiva permite incrustarlo en prototipos internos sin restricciones comerciales, aunque la ausencia de documentacion desaconseja cualquier uso con usuarios finales.
- Docencia y formacion: puede ilustrar el ciclo completo de publicacion de un modelo en Hugging Face, incluyendo la importancia de una model card completa y de resultados reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada solo en el nombre (~150M), en precision FP16 rondaria los 0,3 GB de pesos, y en cuantizacion de 4 bits (si existiera) aproximadamente 75-100 MB, mas el overhead de activaciones y cache KV, que depende del contexto y no esta documentado.
- GPU recomendadas: no disponible. Por tamano nominal, cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU seria suficiente, pero no hay datos de rendimiento reales.
- Cabe en GPU consumer: previsiblemente si, segun el tamano sugerido por el nombre; sin confirmacion del autor.
- Opciones de despliegue: no disponible. No se indica compatibilidad con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Documentacion |
|---|---|---|---|---|---|
| Whoapp/Sahan-150M | no disponible (~150M segun nombre) | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Minima (solo licencia) |
| SmolLM2-135M (HuggingFaceTB) | 135M | 8K (segun model card publica) | Apache 2.0 | Hugging Face, ampliamente usado | Completa |
| Qwen2.5-0.5B | 494M | 32K (segun model card publica) | Apache 2.0 | Hugging Face, ampliamente usado | Completa |

La comparativa se ofrece como referencia de categoria por escala; los datos de Sahan-150M no permiten una comparacion de rendimiento porque no existen benchmarks publicados. SmolLM2-135M y Qwen2.5-0.5B cuentan con model cards detalladas, evaluaciones y soporte en frameworks de inferencia, mientras que Sahan-150M carece de todos esos elementos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentacion sobre datos de entrenamiento ni evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado; sin benchmarks ni ejemplos no puede estimarse.
- Limitaciones de contexto o idioma: no disponible; el campo de idiomas esta vacio en la ficha de Hugging Face.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no se identifican restricciones adicionales en la model card.
- Ausencia de documentacion tecnica: no hay arquitectura, datos de entrenamiento ni resultados, lo que impide verificar el comportamiento del modelo.
- Cero descargas y cero interacciones: no existe evidencia de que el checkpoint haya sido probado por terceros.
- No validado para produccion: cualquier despliegue requeriria primero inspeccionar los archivos del repositorio, verificar que los pesos son cargables y realizar evaluaciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/Whoapp/Sahan-150M
- No se han encontrado otros enlaces (papers, repositorios, demos o blogs) en la informacion proporcionada.
