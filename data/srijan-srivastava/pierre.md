# Srijan-Srivastava/Pierre

## Resumen

Pierre es un modelo de generacion de texto de escala muy reducida desarrollado por Srijan-Srivastava, publicado en Hugging Face bajo licencia MIT. Se presenta como una version pre-alpha de un modelo futuro y, segun la model card, cuenta con aproximadamente 2,3 millones de parametros totales, de los cuales unos 2 millones son no-embedding y unos 262.000 corresponden a los embeddings del llamado mecanismo de recollection. Su relevancia no reside en el rendimiento absoluto, sino en que sirve como banco de pruebas de una arquitectura experimental que combina una atencion multitextura con un mecanismo de memoria aprendida.

El modelo se entrena desde cero sobre una mezcla de 1.000 millones de tokens compuesta por 500 millones de tokens de finePDFs, 300 millones de DCLM-baseline y 200 millones de FineWeb-Edu, siguiendo la guia de mezcla de datasets publicada por codelion. El autor reporta una perdida de validacion final de aproximadamente 2,3, frente a los aproximadamente 2,9 de GPT-2-70M de codelion, lo que sugiere una mejora en eficiencia de entrenamiento por parametro en esta escala tan pequena.

No se han publicado benchmarks estandar ni integraciones con la libreria Transformers, y el repositorio aparece practicamente vacio (0,0 GB), por lo que la informacion disponible es limitada y proviene casi exclusivamente de la model card. El modelo esta pensado para investigacion sobre arquitecturas alternativas de atencion y memoria, no para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MultiTextureAttention (CDA), mecanismo de recollection y FFN SwiGLU |
| Parametros totales | ~2,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 0,0 GB) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card sigue el flujo input, embedding, MultiTextureAttention (CDA), mecanismo de recollection, FFN SwiGLU, unembedding con pesos atados (tied) y salida. El componente diferenciador es el mecanismo de recollection, que el autor describe como una forma de atencion en la que las matrices de claves se aprenden por retropropagacion y las matrices de valores son una tabla de embeddings, tambien aprendida, que almacena conocimiento. Es decir, se separa el calculo de relevancia (claves) del almacenamiento de informacion (valores como tabla de memoria), una idea cercana a las memorias externas o a los esquemas de recuperacion diferenciable.

El entrenamiento utiliza 1.000 millones de tokens en total: 500 millones de finePDFs, 300 millones de DCLM-baseline y 200 millones de FineWeb-Edu, una mezcla elegida a partir de un articulo del propio autor sobre mezcla optima de datasets. No se menciona uso de RLHF, DPO ni tecnicas de alineacion; el objetivo declarado es reducir la perdida de validacion, que alcanza aproximadamente 2,3 frente a los aproximadamente 2,9 de GPT-2-70M de codelion. No hay informacion sobre la longitud de contexto, la tokenizacion, el numero de capas ni las dimensiones ocultas.

## Capacidades

- Generacion de texto autoregresiva en ingles, a nivel de modelo de investigacion de escala minima.
- Razonamiento y conocimiento factual muy limitados por el tamano (2,3 M de parametros).
- Generacion de codigo: no disponible de forma fiable a esta escala.
- Matematicas: no disponible de forma fiable a esta escala.
- Tool calling / function calling: no soportado segun la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no soportado segun la informacion disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: mecanismo de recollection como memoria aprendida; sin vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre arquitecturas de atencion: el modelo permite reproducir y experimentar con MultiTextureAttention y el mecanismo de recollection en un entorno de entrenamiento de bajo coste, comparando curvas de perdida frente a baselines como GPT-2-70M.
- Estudio de mezclas de datos: al estar entrenado con una mezcla documentada de finePDFs, DCLM-baseline y FineWeb-Edu, sirve para validar empiricamente recetas de mezcla de datasets a escala de 1.000 millones de tokens.
- Docencia y divulgacion: su tamano de 2,3 M de parametros facilita explicar el flujo completo de un transformer, desde el embedding hasta el unembedding atado, en clases o tutoriales.
- Pruebas de concepto de memorias diferenciables: el mecanismo de recollection puede evaluarse como alternativa a memorias externas en tareas de recuperacion de conocimiento simple.
- Benchmarking de eficiencia por parametro: permite medir la perdida de validacion por parametro y compararla con modelos pequenos de referencia en experimentos controlados.
- Prototipado de pipelines de evaluacion: util para probar herramientas de evaluacion de modelos de lenguaje en miniatura antes de escalar a modelos mayores, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion:

| Metrica | Pierre | GPT-2-70M (codelion) |
|---|---|---|
| Perdida de validacion final | ~2,3 | ~2,9 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de ~2,3 M de parametros (los pesos en fp32 ocuparian del orden de 9 MB, sin contar tokenizador ni overhead).
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 3060, RTX 4090) e incluso CPU es suficiente.
- Cabe en cualquier GPU consumer y en la mayoria de dispositivos con unos pocos cientos de MB de memoria libre.
- Opciones de despliegue: al no haber integracion con Transformers ni pesos publicados en el repositorio, no se puede confirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI; seria necesario disponer de los pesos y del codigo del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pierre | ~2,3 M | no disponible | MIT | Repositorio vacio (0,0 GB) |
| GPT-2-70M (codelion) | ~70 M | no disponible | no disponible | Referenciado como baseline |
| Modelos tipo GPT-2 small | ~124 M | 1.024 tokens | MIT | Ampliamente disponible |

No se dispone de datos de benchmarks que permitan una comparacion de rendimiento con alternativas; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Version pre-alpha: el autor advierte explicitamente de que no hay benchmarks ni integracion con Transformers.
- Repositorio de 0,0 GB: no se confirma la publicacion de pesos utilizables, lo que limita su uso practico.
- Escala minima: con ~2,3 M de parametros, la calidad de generacion, el conocimiento factual y la coherencia en contextos largos seran muy limitados.
- Riesgo elevado de alucinacion y de texto incoherente en usos fuera del entrenamiento.
- Solo ingles declarado; sin soporte multilingue.
- Sin informacion sobre sesgos; cabe esperar sesgos presentes en FineWeb-Edu, DCLM-baseline y finePDFs.
- Licencia MIT permite uso comercial, pero la falta de pesos y de documentacion tecnica desaconseja cualquier uso en produccion.
- Longitud de contexto, tokenizador y detalles de entrenamiento no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Srijan-Srivastava/Pierre
- Articulo sobre mezcla optima de datasets: https://huggingface.co/blog/codelion/optimal-dataset-mixing
- Dataset fineweb-edu-1B: https://huggingface.co/datasets/codelion/fineweb-edu-1B
- Dataset dclm-baseline-1B: https://huggingface.co/datasets/codelion/dclm-baseline-1B
- Dataset finepdfs-1B: https://huggingface.co/datasets/codelion/finepdfs-1B
