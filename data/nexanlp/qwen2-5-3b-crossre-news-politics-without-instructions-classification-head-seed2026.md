# NexaNLP/qwen2.5-3b-crossre-news-politics-without-instructions-classification-head-seed2026

## Resumen

El modelo `NexaNLP/qwen2.5-3b-crossre-news-politics-without-instructions-classification-head-seed2026` es un ajuste fino derivado de la familia Qwen2.5, concretamente de la variante de 3.000 millones de parametros, publicado por el usuario NexaNLP en Hugging Face. Por el nombre del repositorio se infiere que se trata de una cabeza de clasificacion (classification head) entrenada sobre la tarea CrossRE en el dominio de noticias y politica, sin instrucciones, y con la semilla 2026. El modelo se distribuye en formato safetensors con un tamano de repositorio de 6,2 GB y un total de 3.085.948.928 parametros segun los metadatos del Hub.

La relevancia de este modelo es acotada: no es un modelo generalista de proposito multiple, sino un artefacto de investigacion orientado a una tarea concreta de clasificacion de relaciones sobre texto periodistico y politico. Resulta util para desarrolladores e investigadores que necesiten reproducir experimentos de CrossRE con Qwen2.5-3B como backbone, o que quieran disponer de una cabeza de clasificacion ya entrenada para evaluar frente a otros seeds y configuraciones.

La informacion publicada en el Hub es muy escasa: no consta model card descriptiva, ni licencia, ni idiomas declarados, ni pipeline asignado. Todo lo que no figure en los metadatos se indica como "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), con cabeza de clasificacion adicional |
| Parametros totales | 3.085.948.928 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no declarada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,2 GB |
| Tarea | Clasificacion (CrossRE, noticias y politica) |
| Semilla de entrenamiento | 2026 (segun el nombre del repositorio) |

## Arquitectura y entrenamiento

El backbone es Qwen2, la arquitectura transformer decoder-only empleada por la familia Qwen2.5 de Alibaba. Sobre ese backbone se anade una cabeza de clasificacion, lo que convierte al modelo en un clasificador supervisado en lugar de un generador de texto puro. El nombre del repositorio indica que el ajuste se ha realizado sobre la tarea CrossRE (Cross-lingual Relation Extraction, segun la nomenclatura habitual en la literatura) en el ambito de noticias y politica, y que el entrenamiento se ejecuto sin instrucciones, es decir, sin formato instruction-tuning.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Tampoco se especifica si la cabeza de clasificacion es lineal, un MLP o una combinacion con pooling, ni cuantas clases predice. Todos estos datos deben considerarse no disponibles a partir de la informacion publicada.

## Capacidades

- Clasificacion de texto en el dominio de noticias y politica, presumiblemente orientada a la tarea CrossRE.
- Extraccion de relaciones o etiquetado de pares de entidades, segun la definicion estandar de CrossRE.
- Inferencia sobre el backbone Qwen2.5-3B, que en su version base soporta generacion de texto, razonamiento, codigo y matematicas; sin embargo, al haberse sustituido o complementado con una cabeza de clasificacion, estas capacidades generativas no estan garantizadas en este checkpoint.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados en el Hub).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Reproduccion de experimentos de CrossRE: el modelo sirve como checkpoint de referencia para comparar resultados entre distintas semillas (en este caso, seed 2026) y configuraciones de ajuste fino sobre Qwen2.5-3B.
- Clasificacion de noticias politicas: puede emplearse para etiquetar articulos o pares de entidades en corpus periodisticos, siempre que el formato de entrada coincida con el usado durante el entrenamiento.
- Evaluacion de cabezas de clasificacion: util para investigadores que quieran medir el impacto de anadir una cabeza supervisada sobre un backbone Qwen2.5-3B frente a alternativas como clasificadores lineales sobre embeddings congelados.
- Analisis de sesgo en medios: al estar entrenado sobre noticias y politica, puede emplearse en estudios sobre cobertura mediatica, aunque sin garantias de neutralidad ni de calidad calibrada.
- Generacion de datasets etiquetados: el modelo puede actuar como etiquetador automatico para preanotar corpus y luego revisar manualmente, reduciendo el coste de anotacion.
- Investigacion academica en procesamiento de lenguaje natural: publicacion de resultados comparables con otros seeds y backbones en tareas de extraccion de relaciones.
- Integracion en pipelines de analisis documental: si se confirma el esquema de entrada y salida, podria insertarse en un pipeline de procesamiento de noticias para clasificar relaciones entre entidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 12,3 GB solo para pesos, mas overhead de activaciones y contexto.
- VRAM estimada en fp16/bf16: aproximadamente 6,2 GB para pesos, mas overhead; en la practica se recomienda al menos 8-10 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,1 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 1,6 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX A6000 para inferencia en fp16; GPUs consumer de 8 GB o mas para cuantizacion.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16, y en tarjetas de 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: al ser un modelo con cabeza de clasificacion y no un generador puro, las herramientas habituales (vLLM, TGI, llama.cpp, Ollama) pueden no soportarlo directamente sin adaptaciones. La via mas directa es cargarlo con `transformers` y ejecutar inferencia en PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/qwen2.5-3b-crossre-news-politics-without-instructions-classification-head-seed2026 | 3.085.948.928 | no disponible | Clasificacion CrossRE | no disponible | Hugging Face |
| Qwen/Qwen2.5-3B | 3.090 millones aprox. | 32.768 tokens (version base) | Generacion de texto | Apache 2.0 (version base) | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3.090 millones aprox. | 32.768 tokens (version base) | Generacion con instrucciones | Apache 2.0 (version base) | Hugging Face |
| Alternativas de clasificacion CrossRE sobre BERT/RoBERTa | 110-355 millones | 512 tokens tipicamente | Clasificacion CrossRE | variable | Hugging Face |

La comparativa con la version base de Qwen2.5-3B es la mas directa: mismo backbone, pero el checkpoint de NexaNLP anade una cabeza de clasificacion y pierde (presumiblemente) la capacidad generativa. Frente a clasificadores basados en BERT o RoBERTa, este modelo es aproximadamente un orden de magnitud mayor en parametros, lo que puede traducirse en mejor rendimiento pero tambien en mayores requisitos de hardware.

## Limitaciones y advertencias

- No hay model card ni documentacion asociada: se desconocen el esquema exacto de entrada, el numero de clases, el formato de las etiquetas y el procedimiento de entrenamiento.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor. La licencia del backbone Qwen2.5-3B es Apache 2.0, pero el checkpoint derivado no declara licencia propia.
- Idiomas no declarados: aunque el backbone Qwen2.5 soporta multiples idiomas, no hay garantia de que el ajuste fino haya preservado esa cobertura.
- Riesgo de alucinacion: al ser un clasificador, el riesgo se traslada a predicciones erroneas o mal calibradas, especialmente en dominios distintos al de entrenamiento (noticias y politica).
- Sesgos conocidos: no disponibles, pero al entrenarse sobre noticias politicas es probable que herede sesgos del corpus utilizado.
- Longitud de contexto no disponible: no se puede planificar su uso en documentos largos sin verificar experimentalmente el limite efectivo.
- Al haberse entrenado "without instructions", no debe esperarse que responda a prompts conversacionales; su uso esta restringido a la tarea de clasificacion para la que fue ajustado.
- El numero de descargas (23) y likes (0) sugiere que es un artefacto de investigacion con validacion limitada por parte de la comunidad.
- No se especifica si la cabeza de clasificacion esta congelada, si se entrena junto al backbone o si se aplica pooling sobre la ultima capa oculta.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/qwen2.5-3b-crossre-news-politics-without-instructions-classification-head-seed2026
- Repositorio base Qwen2.5-3B (referencia del backbone): https://huggingface.co/Qwen/Qwen2.5-3B
- Repositorio base Qwen2.5-3B-Instruct (referencia del backbone): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
