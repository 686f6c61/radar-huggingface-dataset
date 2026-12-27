# psychometrics-ai/seedling-124m-mamba-seed2012-training

## Resumen

seedling-124m-mamba-seed2012-training es un punto de control intermedio de la suite Seedling, desarrollada por el usuario psychometrics-ai, alojado en Hugging Face bajo licencia MIT. Por su nomenclatura y su identificador, se trata de un modelo de unos 124 millones de parametros basado en la arquitectura Mamba (modelo de espacio de estados, SSM) y generado dentro de una ejecucion con semilla 2012, lo que sugiere un experimento replicable y trazable orientado a estudios comparativos o de reproducibilidad.

El modelo esta publicado en fase de entrenamiento activo: la propia model card indica que se completara cuando finalice el proceso, por lo que no existe documentacion tecnica adicional, resultados de evaluacion ni detalles sobre datos de entrenamiento o hiperparametros. La informacion disponible se limita a los metadatos de Hugging Face, al tamano del repositorio (1,6 GB) y a la etiqueta de generacion de texto en ingles.

Su relevancia ahora es principalmente experimental: puede servir como referencia para quienes investigan la familia Mamba en escala pequena, la variabilidad entre semillas de entrenamiento o la comparacion con transformers de tamano equivalente. No obstante, al no haber finalizado el entrenamiento ni publicarse resultados, no es un candidato recomendable para despliegues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (SSM), segun nomenclatura del identificador; no disponible detalle oficial |
| Parametros totales | 124 millones (segun nomenclatura "124m"); no confirmado en la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Pesos de libreria transformers (el repo contiene 1,6 GB); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El identificador del modelo apunta a una arquitectura Mamba, un modelo de espacio de estados recurrente con parametrizacion selectiva que sustituye la atencion cuadratica de los transformers por un mecanismo de estado lineal en la longitud de secuencia. Al tratarse de un checkpoint en proceso de entrenamiento, no hay informacion publicada sobre numero de tokens entrenados, composicion del corpus, estrategias de optimizacion (RLHF, DPO, SFT) ni detalles de inicializacion, aunque la etiqueta "seed2012" sugiere que forma parte de una bateria de ejecuciones con distintas semillas.

La especificidad de esta publicacion (versionado por semilla y estado "training") es coherente con un flujo de trabajo de investigacion en reproducibilidad o analisis de variabilidad entre semillas. No se han publicado innovaciones tecnicas adicionales, como decodificacion especulativa, atencion lineal hibrida u optimizaciones de kernel.

## Capacidades

- Generacion de texto en ingles, conforme a la tarea declarada (`text-generation`).
- No se documentan capacidades de razonamiento, codigo, matematicas ni vision.
- Capacidad de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Multilingue: no; solo se declara ingles.
- Modo "thinking" u otras capacidades especiales: no disponibles.

## Casos de uso

Dado que el modelo esta en entrenamiento y carece de evaluacion publicada, los casos de uso solo pueden formularse como escenarios experimentales razonables, no como aplicaciones listas para produccion:

- Reproducibilidad de experimentos: servir como una de las semillas de la suite Seedling para medir la varianza entre inicializaciones con la misma receta de entrenamiento. Su licencia MIT y su publicacion abierta facilitan repetir la comparativa.
- Estudio de modelos SSM en escala pequena: uso en trabajos academicos que comparan Mamba frente a transformers de ~100-200M de parametros en tareas de modelado de lenguaje de libros abiertos.
- Prototipado de generacion de texto en ingles en entornos de laboratorio: permitiria probar pipelines de `transformers` con un modelo de menor coste computacional que los modelos de miles de millones.
- Referencia base para fine-tuning: al ser un checkpoint pequeno y de pesos abiertos bajo MIT, podria usarse como punto de partida para ajuste en un dominio concreto una vez finalice el entrenamiento.
- Banco de pruebas de inferencia y cuantizacion: experimentar con tecnicas de cuantizacion o despliegue en CPU/GPU consumer, si bien el soporte de Mamba en ecosistemas como llama.cpp no esta confirmado en la informacion disponible.
- Educacion en arquitecturas SSM: material docente para mostrar el funcionamiento de un modelo Mamba pequeno con pesos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 124 millones de parametros, alrededor de 0,25 GB en FP16 y del orden de 0,1-0,15 GB en cuantizaciones de 4 a 8 bits (estimacion por tamano, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM, incluidas RTX 3050 o RTX 4060. No requiere A100 ni H100.
- Cabe en GPU consumer sin dificultad, incluso en iGPU con memoria unificada si existe soporte del backend.
- Opciones de despliegue: la libreria declarada es `transformers`; otros motores (vLLM, llama.cpp, Ollama, TGI) no tienen soporte confirmado para esta arquitectura y version concreta en la informacion disponible.
- Latencia y throughput: no disponibles. Al ser Mamba, se espera coste lineal con la longitud de secuencia en teoria, pero no hay mediciones publicadas. El estado "training" desaconseja medir rendimiento serio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-124m-mamba-seed2012-training | 124M (segun nomenclatura) | no disponible | no disponible | MIT | Hugging Face, en entrenamiento |
| Alternativas de ~125M tipo GPT/Neo (referencia, datos no disponibles en esta ficha) | ~124-125M | no disponible | no disponible | MIT/Apache | Hugging Face |
| Otros modelos Mamba pequenos de la comunidad | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos comparativos publicados en la informacion proporcionada; la comparativa queda pendiente hasta que el autor complete la model card.

## Limitaciones y advertencias

- Modelo en entrenamiento: la propia model card advierte de que el entrenamiento sigue activo. Los pesos actuales pueden no ser coherentes ni funcionales, y el comportamiento puede cambiar entre revisiones.
- Sin documentacion tecnica: no hay datos sobre datos de entrenamiento, hiperparametros, longitud de contexto ni evaluaciones, lo que impide valorar sesgos, calidad o seguridad.
- Riesgo de alucinacion: no cuantificado; al no existir evaluaciones, no puede acotarse.
- Idiomas: solo se declara ingles; el uso en castellano no esta soportado oficialmente.
- Licencia MIT: permite uso comercial y modificaciones, pero no hay garantia de idoneidad; la licencia cubre los pesos, no los datos subyacentes, que no se documentan.
- Para produccion: no recomendado en su estado actual. Solo adecuado para investigacion experimental y reproducibilidad.
- Compatibilidad de ecosistema: el soporte de arquitecturas Mamba en motores de inferencia de terceros no esta confirmado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2012-training
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
