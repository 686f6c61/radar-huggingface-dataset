# paradise-lab/paradise-r2-v5

## Resumen

paradise-r2-v5 es un modelo de lenguaje publicado por paradise-lab en Hugging Face bajo licencia Apache 2.0 y acceso restringido (gated). Con 31.273.088.876 parámetros (aproximadamente 31,3 mil millones) y un repositorio de 62,6 GB en formato safetensors, se posiciona en la categoría de modelos densos de gran tamano, adecuados para tareas de generacion y razonamiento que requieren una capacidad considerable de parametros. La etiqueta `gemma4` sugiere que su arquitectura deriva de la familia Gemma de Google, aunque esta informacion no se ha confirmado en la documentacion disponible.

El modelo aparece registrado en Hugging Face con fecha de creacion del 29 de noviembre de 2026, lo que lo situa como un lanzamiento muy reciente y con una traccion todavia minima: 9 descargas y 0 likes en el momento de la consulta. No se dispone de pipeline declarado, idiomas soportados ni resultados de benchmarks publicados en la informacion proporcionada, lo que limita la evaluacion objetiva de su rendimiento.

Su relevancia actual es limitada pero potencialmente interesante para investigadores que quieran explorar la linea de modelos derivados de Gemma con 31B de parametros bajo una licencia permisiva. No obstante, la ausencia de documentacion tecnica, de model card detallada y de datos de evaluacion hace que cualquier adopcion en produccion deba considerarse con cautela y verificacion previa por parte del equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4` sugiere derivacion de la familia Gemma) |
| Parametros totales | 31.273.088.876 (aproximadamente 31,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la documentacion disponible. La etiqueta `gemma4` en Hugging Face apunta a una posible base en la familia Gemma de Google, lo que implicaria un transformer decoder-only con normalizacion RMSNorm, activaciones GeGLU y atencion multi-cabeza con RoPE, pero esta afirmacion no puede confirmarse con los datos proporcionados. El tamano de 31,3B parametros es coherente con un modelo denso de gran escala, no con una arquitectura de mezcla de expertos (MoE), ya que no se declaran parametros activos.

Tampoco se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF, DPO o instruccion tuning. La fecha de creacion del repositorio (29 de noviembre de 2026) y la ausencia de model card detallada impiden conocer innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto: no confirmada explicitamente, pero esperable en un modelo de 31B parametros con pesos safetensors.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion academica sobre modelos derivados de Gemma: el modelo puede servir como punto de partida para estudiar el comportamiento de variantes de 31B parametros bajo licencia Apache 2.0, comparando con los pesos originales de Gemma.
- Experimentacion con fine-tuning supervisado: al disponer de pesos en safetensors y licencia permisiva, un equipo puede aplicar SFT sobre dominios concretos (legal, medico, codigo) y evaluar la transferencia respecto a la base.
- Despliegue en entornos controlados de I+D: dado el acceso restringido, encaja en laboratorios que ya hayan aceptado las condiciones y quieran evaluar el modelo en pipelines internos con vLLM o TGI.
- Generacion de texto en castellano (previo test): no hay idiomas declarados, por lo que cualquier uso en produccion para castellano requeriria una evaluacion empirica previa con un conjunto de validacion propio.
- Base para destilacion: un modelo de 31B puede emplearse como profesor para destilar capacidades en modelos mas pequenos, siempre que se valide su calidad con benchmarks internos.
- Comparativa de arquitecturas: util en estudios que contrasten variantes de la familia Gemma con otros modelos densos de tamano similar (por ejemplo, Qwen2.5-32B o Yi-34B) en tareas de razonamiento y codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 62,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 80 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 31-35 GB, viable en una A100 40GB o H100 80GB.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 16-20 GB, potencialmente viable en una RTX 4090 (24 GB) con contextos moderados.
- GPU recomendadas: A100 80GB, H100 80GB, H200; para cuantizacion agresiva, RTX 4090 o RTX 5090.
- Cabe en GPU de consumo: solo con cuantizacion de 4 bits y contextos limitados; en FP16 no cabe en ninguna GPU consumer actual.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF, no disponible en el repo), Ollama (previa conversion). No se confirma soporte nativo de ninguno de ellos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks |
|---|---|---|---|---|---|
| paradise-r2-v5 | 31,3B | no disponible | Apache 2.0 | Gated en HF | no disponible |
| Gemma 2 27B | 27B | 8K | Gemma license | Publico en HF | publicados |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 | Publico en HF | publicados |
| Yi-1.5 34B | 34,4B | 4K-32K | Apache 2.0 | Publico en HF | publicados |

La comparativa se ofrece solo a nivel de parametros y licencia; no es posible contrastar rendimiento porque paradise-r2-v5 no publica benchmarks. Frente a Gemma 2 27B y Qwen2.5 32B, la falta de model card y de evaluacion publica es una desventaja significativa para su adopcion.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, sesgos, idiomas ni limitaciones conocidas.
- Riesgo de alucinacion no cuantificado: sin benchmarks ni evaluaciones, no es posible estimar la tasa de alucinacion en tareas factuales.
- Idiomas no declarados: no se puede asumir un rendimiento aceptable en castellano sin validacion empirica.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para equipos y para la reproducibilidad.
- Traccion minima: 9 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad; no hay issues, discusiones ni reportes de terceros.
- Licencia Apache 2.0: permisiva para uso comercial, pero el usuario debe verificar que los pesos no incorporen material con licencia incompatible (la etiqueta `gemma4` podria implicar obligaciones adicionales si deriva de Gemma, cuya licencia original no es Apache 2.0).
- Fecha de creacion futura (2026): conviene verificar la autenticidad y procedencia del repositorio antes de descargar 62,6 GB de pesos.
- Sin pipeline declarado: no se confirma que el modelo funcione out-of-the-box con `transformers` ni con que clase de modelo debe cargarse.

## Enlaces

- Hugging Face: https://huggingface.co/paradise-lab/paradise-r2-v5
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web realizada. Los resultados obtenidos (Alloparadise, la serie Paradise de Dan Fogelman, la cancion de Coldplay y The Paradise) no guardan relacion con el modelo.
