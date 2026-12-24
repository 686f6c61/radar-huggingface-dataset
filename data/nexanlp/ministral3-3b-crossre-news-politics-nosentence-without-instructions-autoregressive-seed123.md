# NexaNLP/ministral3-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123

## Resumen
`NexaNLP/ministral3-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123` es un ajuste fino completo (full fine-tuning) del modelo base `Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly`, que a su vez deriva de la familia Ministral 3 de Mistral AI. Lo publica el usuario NexaNLP en Hugging Face el 24 de diciembre de 2026 y esta especializado en la tarea CrossRE (extraccion de relaciones entre entidades) sobre el dominio de noticias y politica, usando el dataset `fahmidiqbal/crossre_without_instructions_news-politics`.

El modelo tiene 3.429.006.336 parametros en pesos completos en formato safetensors (BF16, repositorio de 6,9 GB) y se ha entrenado con la semilla 123 sin el prefijo "Sentence:" en las entradas, segun indica la model card. El autor conserva las diez condiciones de evaluacion en la carpeta `evaluation/` del repositorio. Es relevante como ejemplo de adaptacion de un LLM de ~3B a una tarea estructurada de extraccion de relaciones en un dominio concreto, aunque la informacion publica es muy escasa: no hay licencia declarada, ni idiomas, ni resultados de benchmarks reportados en la ficha.

Se trata de un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, pensado para reproducir un experimento concreto de CrossRE mas que para uso general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la arquitectura de Ministral 3 3B; detalles exactos no disponibles) |
| Parametros totales | 3.429.006.336 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card remite a la licencia del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del base `Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly`, una variante solo texto de Ministral 3 3B Instruct en BF16. No se publican detalles sobre el numero de capas, dimensiones, atencion (GQA/MHA), tipo de tokenizador ni ventana de contexto efectiva. Al tratarse de un fine-tuning completo (no LoRA ni adaptadores), todos los pesos del modelo base se han actualizado durante el entrenamiento.

El entrenamiento parte del dataset `fahmidiqbal/crossre_without_instructions_news-politics`, una version sin instrucciones del corpus CrossRE centrada en noticias y politica, y se ejecuta con la semilla 123 y sin el prefijo "Sentence:" en las entradas, lo que sugiere que el modelo aprende a mapear frases o pares de entidades a etiquetas de relacion sin marcadores explicitos de tarea. La model card no detalla hiperparametros, numero de epocas, tokens de entrenamiento ni si hubo fases de RLHF/DPO (probablemente no, al ser un ajuste supervisado de tarea). El autor guarda diez condiciones de evaluacion en la carpeta `evaluation/`, pero no publica los resultados en la ficha.

## Capacidades
- Extraccion de relaciones (relation extraction) en el dominio de noticias y politica, conforme al esquema CrossRE.
- Generacion de texto autoregresiva (el nombre del modelo incluye "autoregressive").
- Procesamiento de entradas sin prefijo "Sentence:" ni instrucciones explicitas, segun la configuracion de entrenamiento.
- Capacidad de seguir instrucciones heredada del base Instruct, aunque el ajuste puede haberla degradado parcialmente al especializarse.
- Soporte de tool calling y function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se especifica).
- Capacidad especial: el modelo ha sido entrenado para una unica tarea estructurada, no para dialogo abierto.

## Casos de uso
- Extraccion de relaciones en articulos de prensa politica: el modelo toma pares de entidades o frases del texto y devuelve la relacion segun el esquema CrossRE, util para construir grafos de conocimiento a partir de hemerotecas.
- Analisis de cobertura mediatica: permite anotar automaticamente miles de noticias para medir que relaciones (por ejemplo, "critica", "apoya", "pertenece a") aparecen entre actores politicos.
- Enriquecimiento de bases de datos de actualidad: integracion en pipelines ETL que procesan noticias diarias y almacenan tripletas (sujeto, relacion, objeto) en una base de datos de grafos.
- Investigacion academica en PLN: al estar entrenado con semilla 123 y guardar diez condiciones de evaluacion, es reproducible para experimentos que comparen variantes con y sin instrucciones.
- Anotacion asistida para periodistas y analistas: el modelo propone relaciones que un humano revisa antes de publicar, reduciendo el coste de anotacion manual.
- Generacion de datasets sinteticos para entrenar modelos mas pequenos: las etiquetas predichas pueden servir para destilacion o como senales debiles en active learning.
- Clasificacion de menciones en redes sociales o boletines politicos, reutilizando el esquema aprendido para filtrar contenido de interes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El autor indica que las diez condiciones de evaluacion se guardan en la carpeta `evaluation/` del repositorio, pero no se incluyen tablas numericas en la model card. No hay datos de MMLU, HumanEval, GSM8K ni de metricas especificas de CrossRE (F1, precision, recall) en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 6,9 GB solo de pesos, por lo que hace falta una GPU con 8 GB o mas (con overhead de activaciones y KV cache, entorno a 8-10 GB en contexto corto).
- Cuantizacion en 8 bits: ~3,5-4 GB de pesos, cabria en GPU consumer de 6 GB en condiciones controladas.
- Cuantizacion en 4 bits (GGUF/AWQ/GPTQ, no publicada por el autor): ~2 GB de pesos, cabria en tarjetas de 4 GB.
- GPU recomendadas: A100 40/80 GB o H100 para lotes grandes en servidor; RTX 4090 (24 GB) para inferencia de baja latencia; RTX 3090/4080 (16-24 GB) suficiente; RTX 3060 12 GB viable en BF16 con contexto corto.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con precision completa, y en 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (mediante conversion a GGUF) y Transformers de Hugging Face; no hay pesos cuantizados publicados en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/ministral3-3b-crossre-news-politics-... | 3,43B | no disponible | Extraccion de relaciones (CrossRE, noticias/politica) | no disponible | Hugging Face, 0 descargas |
| Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly (base) | ~3B | no disponible | Instrucciones generales solo texto | no disponible | Hugging Face |
| Ministral 3 3B Instruct (original de Mistral AI) | ~3B | no disponible en la ficha | Instrucciones generales, vision en algunas variantes | licencia Mistral (segun version) | Hugging Face / API de Mistral |
| Modelos especificos de relation extraction (por ejemplo, REBEL o variantes de BERT) | 110M-3B | 512-4096 tokens tipicos | Extraccion de relaciones en esquemas especificos | variable (MIT, Apache, etc.) | Hugging Face |

La comparativa se apoya en caracteristicas generales conocidas de los modelos base; para el modelo especializado en CrossRE no hay metricas publicadas que permitan afirmar superioridad o inferioridad frente a alternativas.

## Limitaciones y advertencias
- Especificidad de dominio: entrenado solo con el dataset CrossRE de noticias y politica, por lo que su rendimiento fuera de ese dominio (biomedicina, legal, tecnico) es incierto.
- Ausencia de licencia declarada en la ficha: la model card remite a la licencia del modelo base, que a su vez no figura en los metadatos; es imprescindible verificar la licencia de `Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly` y de Ministral 3 antes de cualquier uso comercial.
- Riesgo de alucinacion en etiquetas: al ser un modelo generativo, puede producir relaciones fuera del esquema CrossRE o inventar relaciones no presentes en el texto.
- Sensibilidad al formato: entrenado sin el prefijo "Sentence:" y sin instrucciones, por lo que introducir ese prefijo o prompts conversacionales puede degradar el rendimiento.
- Reproducibilidad limitada: se indica la semilla 123 y las diez condiciones de evaluacion en el repo, pero no se publican hiperparametros de entrenamiento ni resultados.
- Idiomas y sesgos: no se informa de cobertura idiomatica; al heredar el base, puede reproducir sesgos de genero, ideologia o nacionalidad presentes en el corpus de noticias politicas, con riesgo particular en tareas de analisis politico.
- Estado del repositorio: 0 descargas y 0 likes, creado el 24-12-2026; no hay evidencia de validacion independiente.
- Contexto desconocido: sin la longitud de contexto confirmada, no es seguro usarlo con articulos largos sin truncado previo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/NexaNLP/ministral3-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123
- Modelo base: https://huggingface.co/Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly
- Dataset de entrenamiento: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
- Otros enlaces (paper, blog, demo): no disponibles en la informacion proporcionada.
