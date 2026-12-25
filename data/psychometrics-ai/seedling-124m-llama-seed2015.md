# psychometrics-ai/seedling-124m-llama-seed2015

## Resumen

`seedling-124m-llama-seed2015` es un modelo de generacion de texto de 124 millones de parametros publicado por el usuario `psychometrics-ai` dentro de la suite Seedling, un conjunto de modelos de escala reducida orientados a experimentos de psicometria y evaluacion de LLM. El checkpoint sigue la arquitectura Llama (decoder-only transformer) y se distribuye en formato compatible con la libreria `transformers`, con pipeline `text-generation`.

El modelo es relevante ahora por su caracter de experimento reproducible: el sufijo `seed2015` indica que se trata de una ejecucion con semilla fija dentro de una bateria de entrenamientos controlados, por lo que su interes no esta en el rendimiento bruto sino en servir como punto de comparacion entre semillas. La model card advierte explicitamente de que el entrenamiento sigue en curso y que la documentacion se completara al finalizar.

La informacion publicada es minima: licencia MIT, idioma ingles y un repositorio de 18,5 GB. No hay datos de arquitectura detallados, dataset de entrenamiento ni resultados de benchmarks en la informacion disponible, por lo que esta ficha se limita a lo confirmado y marca el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (deducida del nombre del modelo; no confirmada en la model card) |
| Parametros totales | 124 millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Compatible con `transformers`; los formatos exactos del repositorio no disponible |

## Arquitectura y entrenamiento

Por el identificador y la etiqueta `pipeline_tag: text-generation` con `library_name: transformers`, el modelo responde al patron de la familia Llama: transformer decoder-only con atencion causal completa, pensado para generacion autoregresiva. El tamano de 124 millones de parametros lo situa en la misma escala que GPT-2 (124M) o los modelos tipo BabyLM, una franja habitual en estudios academicos sobre aprendizaje con datos limitados y analisis psicometrico de comportamiento.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card indica unicamente que el entrenamiento estaba en progreso en el momento de la publicacion.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Compatible con la libreria `transformers`, por lo que soporta el pipeline estandar de `text-generation`.
- No hay informacion que confirme soporte de tool calling o function calling.
- No hay informacion que confirme capacidades de agente o razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma declarada.
- No hay informacion sobre modo de razonamiento explicito, etiquetas think, vision o audio.

## Casos de uso

- Evaluacion psicometrica de LLM: el modelo sirve como sujeto experimental en baterias de tests psicometricos donde se comparan puntuaciones entre distintos entrenamientos con semillas diferentes; su tamano de 124M permite ejecutar muchos checkpoints con poco presupuesto de computo.
- Reproducibilidad de experimentos de entrenamiento: al tratarse de una ejecucion con semilla fija (`seed2015`), permite replicar el entrenamiento y analizar la varianza inducida por la semilla en un modelo de escala pequena.
- Investigacion sobre leyes de escala en el extremo pequeno: util como punto de referencia en estudios de relacion entre parametros y rendimiento, gracias a su huella de 124M y su licencia MIT, que permite redistribuir y modificar.
- Generacion de texto en entornos de recursos muy limitados: un modelo de 124M parametros cabe en GPU de consumo y CPU, adecuado para prototipos de generacion textual offline en ingles donde no se requiere calidad de frontera.
- Baseline en benchmarking academico con presupuestos reducidos: sirve como linea base contra la que medir mejoras de tecnicas de tokenizacion, inicializacion o curricula en modelos pequenos.
- Generacion de texto sintetico para experimentos controlados: al estar entrenado con una semilla documentada, puede usarse para producir datos sinteticos reproducibles en pruebas de evaluacion linguistica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32 un modelo de 124M requiere aproximadamente 0,5 GB de pesos; en FP16/BF16 alrededor de 0,25 GB; en cuantizacion de 8 bits o 4 bits, por debajo de 0,2 GB. Estimaciones basadas en el numero de parametros indicado por el nombre, no confirmadas.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente para inferencia en precision estandar; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo y en CPU: si, en practicamente cualquier GPU de consumo (incluidas integradas) y en CPU con RAM suficiente.
- Opciones de despliegue: `transformers` (libreria declarada); vLLM, llama.cpp u Ollama no estan confirmados en la informacion disponible, aunque serian tecnicamente viables si existieran pesos convertidos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| seedling-124m-llama-seed2015 | 124M | no disponible | MIT | Entrenamiento en curso, documentacion pendiente, sin benchmarks publicados |
| GPT-2 (124M) | 124M | 1024 tokens | MIT | Checkpoint clasico de OpenAI, ampliamente evaluado |
| SmolLM2-135M | 135M | no disponible en esta ficha | Apache 2.0 | Alternativa moderna de la misma franja de tamano |

La comparacion se limita a la escala y la disponibilidad, ya que no hay datos de rendimiento del modelo evaluado. No se han encontrado otros modelos comparables directamente en la informacion proporcionada.

## Limitaciones y advertencias

- El entrenamiento estaba en progreso en el momento de la publicacion: los pesos pueden no estar finalizados y la model card no documenta el estado exacto.
- No hay informacion sobre la procedencia de los datos de entrenamiento, con el riesgo asociado de sesgos desconocidos presentes en el corpus.
- Riesgo de alucinacion no evaluado; no existen benchmarks que permitan estimarlo.
- Capacidad linguistica restringida al ingles segun la etiqueta de idioma declarada.
- No se conoce la longitud de contexto soportada, lo que impide garantizar un comportamiento fiable en prompts largos.
- La licencia MIT permite uso comercial sin restricciones, pero el estado de entrenamiento incompleto y la ausencia de evaluacion desaconsejan su uso en produccion sin verificar antes los pesos.
- El repositorio ocupa 18,5 GB, un tamano muy superior al esperado para los pesos de un modelo de 124M, lo que sugiere artefactos adicionales (checkpoints intermedios u otros ficheros) cuya composicion no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2015
- No se encontraron otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
