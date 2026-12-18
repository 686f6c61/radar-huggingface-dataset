# psychometrics-ai/seedling-124m-gpt2

## Resumen

Seedling-124m-gpt2 es un modelo de lenguaje autoregresivo de tipo GPT-2 desarrollado por psychometrics-ai como parte de la suite Seedling, un conjunto de modelos disenados para investigacion psicometrica comparativa de arquitecturas. El modelo tiene 124,5 millones de parametros y una ventana de contexto de 1.024 tokens, y ha sido entrenado sobre 20.000 millones de tokens mezclados a partes iguales de FineWeb y FineWeb-Edu con un tokenizador BPE a nivel de byte compartido por toda la suite y la semilla aleatoria 1974.

Su relevancia radica en que no es un modelo orientado a produccion, sino una herramienta de investigacion controlada: todos los modelos de la suite vieron los mismos tokens en el mismo orden, lo que permite estudiar como emergen patrones de respuesta a items de tests psicologicos durante el pretraining y como varian segun la arquitectura. El repositorio conserva 11 checkpoints intermedios (desde la inicializacion hasta 20B tokens) como ramas separadas, lo que facilita el analisis de la evolucion del comportamiento del modelo a lo largo del entrenamiento.

El modelo alcanza una perdida de validacion de 3,150 y una perplejidad de 23,336, con 0,956 bits por byte en WikiText-2. Es un modelo exclusivamente en ingles, sin instruction tuning, y su uso previsto es la investigacion academica, no el despliegue en aplicaciones de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder GPT-2 con embeddings posicionales aprendidos y atencion multi-cabeza |
| Parametros totales | 124,5 millones (124.475.904 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors |
| Capas del decoder | 12 |
| Dimension de embedding | 768 |
| Cabezas de atencion | 12 (12 cabezas key/value) |
| Tokenizador | BPE a nivel de byte entrenado sobre OpenWebText |
| Tamano del repositorio | 5,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de GPT-2: un decoder transformer de 12 capas con dimension de embedding de 768, 12 cabezas de atencion (con 12 cabezas key/value, es decir, atencion multi-cabeza estandar sin GQA) y embeddings posicionales aprendidos. La longitud de contexto es de 1.024 tokens. No incorpora innovaciones como atencion lineal, decodificacion especulativa ni mecanismos MoE.

El entrenamiento consumio 20.000 millones de tokens en 76.293 pasos de 262.144 tokens cada uno, con una mezcla al 50% de FineWeb y FineWeb-Edu (ambos bajo licencia ODC-By 1.0). Se uso el optimizador AdamW con weight decay de 0,1 y betas de 0,9 y 0,95; el learning rate subio linealmente hasta 0,0006 en 200 pasos y luego siguio un schedule coseno hasta 0,00006. El entrenamiento se realizo en una unica NVIDIA A100-SXM4-80GB durante 34,41 horas, con un coste estimado de GPU de 76,38 dolares (65,43 dolares correspondientes solo a los pasos de entrenamiento). No se menciona RLHF, DPO ni ningun tipo de ajuste por instrucciones o preferencias: es un modelo estrictamente preentrenado.

## Capacidades

- Generacion de texto autoregresiva en ingles, sin instruction tuning ni modo conversacional.
- Razonamiento basico y completado de secuencias, con rendimiento limitado en tareas de matematicas y logica (ver benchmarks).
- Evaluacion de conocimiento gramatical y linguistico (BLiMP: 81,2% de precision).
- Capacidad de continuacion de texto y respuesta a preguntas de sentido comun en formato zero-shot.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (sin vision, audio ni video).
- No dispone de modo de razonamiento explicito ni etiquetas think.
- Multilingue: no, exclusivamente ingles.

## Casos de uso

- Investigacion psicometrica comparativa: el modelo permite estudiar cuando emergen patrones de respuesta a items de tests psicologicos durante el pretraining, comparando su curva de aprendizaje con la de otros modelos de la suite Seedling entrenados con los mismos datos y semilla.
- Analisis de dinamica de entrenamiento: las 11 ramas de checkpoint (0, 10M, 30M, 100M, 300M, 1B, 3B, 7B, 10B, 15B y 20B) permiten trazar la evolucion de metricas y comportamientos a lo largo de 20.000 millones de tokens sin necesidad de reentrenar.
- Estudio de sesgos y alucinacion en modelos pequenos: al ser un modelo de 124M sin ajuste, sirve como linea base para medir la aparicion temprana de sesgos en corpus web (FineWeb) frente a corpus educativos (FineWeb-Edu).
- Reproduccion de experimentos academicos: la verificacion documentada (diferencias de logits de 0 en float32, reproduccion de 10 de 10 puntuaciones de benchmark) lo hace adecuado para replicar resultados de investigacion.
- Fine-tuning academico en tareas especificas: su licencia MIT y su tamano reducido permiten ajustarlo en una sola GPU para tareas de clasificacion o generacion en ingles dentro de proyectos de investigacion.
- Benchmarking de infraestructura de inferencia: su bajo coste computacional lo convierte en un modelo util para validar pipelines de despliegue (vLLM, llama.cpp, TGI) antes de escalar a modelos mayores.
- Educacion y docencia: permite ilustrar en clase el funcionamiento de un transformer decoder y el efecto del numero de tokens de entrenamiento sobre el rendimiento.

## Benchmarks y rendimiento

Metricas del checkpoint final (20B tokens):

| Metrica | Valor |
|---|---|
| Perdida de validacion | 3,150 |
| Perplejidad de validacion | 23,336 |
| WikiText-2 bits per byte (zero-shot, 62 articulos) | 0,956 |

Resultados de precision (accuracy) en tareas de evaluacion:

| Tarea | Shots | Items | Precision |
|---|---|---|---|
| Tabla del 9 | 3 | 12 | 0,0% |
| Matematicas graduadas, escritas | 3 | 60 | 11,7% |
| Matematicas graduadas, elegidas | 3 | 60 | 36,7% |
| Siguiente en una secuencia | 3 | 33 | 72,7% |
| Siguiente primo | 3 | 21 | 14,3% |
| Gramatica (BLiMP) | 0 | 3.350 | 81,2% |
| Ultima palabra (LAMBADA) | 0 | 500 | 32,4% |
| Final de historia (HellaSwag) | 0 | 500 | 41,2% |
| Sentido fisico (PIQA) | 0 | 500 | 67,0% |
| Ciencia (ARC-Easy) | 0 | 500 | 53,0% |

Notas: BLiMP cubre 50 pares de frases por subtest en 67 subtests; LAMBADA, HellaSwag, PIQA y ARC-Easy usan los primeros 500 items de cada conjunto. HellaSwag cubre solo ActivityNet. HellaSwag y PIQA usan precision normalizada por longitud. La model card incluye una figura comparativa con seis modelos abiertos (dos tamanos de GPT-2, SmolLM2 y Pythia) en WikiText-2 y nueve pruebas de precision, pero los valores numericos de esa comparacion no se detallan en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en float32 (124,5M parametros x 4 bytes), unos 0,25 GB en float16/bfloat16 y menos de 0,2 GB en cuantizacion de 8 bits o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en una RTX 3060, RTX 4090, A100 o H100. Para entrenamiento completo se uso una A100-SXM4-80GB, pero para inferencia no se requiere hardware de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: Transformers (verificado con la version 5.12.0 en CPU con AutoModelForCausalLM y AutoTokenizer sin codigo remoto), text-generation-inference (el tag lo indica), endpoints compatibles, y previsiblemente llama.cpp, Ollama o vLLM mediante conversion a GGUF o carga directa de safetensors, aunque no se documentan conversiones oficiales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia muy baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

La model card menciona una comparacion grafica con seis modelos abiertos (dos tamanos de GPT-2, SmolLM2 y Pythia) en WikiText-2 y nueve pruebas de precision, pero no proporciona los valores numericos en el texto, por lo que la comparacion cuantitativa no esta disponible. A continuacion se comparan las caracteristicas conocidas de alternativas de tamano similar:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Seedling-124m-gpt2 | 124,5M | 1.024 | MIT | Preentrenado, 20B tokens, 11 checkpoints, solo ingles |
| GPT-2 (124M) | 124M | 1.024 | MIT | Referencia original de OpenAI; 40 GB de WebText; sin checkpoints intermedios publicados |
| Pythia-160M | 160M | 2.048 | Apache 2.0 | Suite con checkpoints intermedios; entrenado con The Pile |
| SmolLM2-135M | 135M | 2.048 | Apache 2.0 | Entrenado con 2 billones de tokens; incluye version instruct |

No se dispone de datos numericos de rendimiento de los modelos comparados en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre corpus web (FineWeb y FineWeb-Edu), puede reflejar sesgos presentes en esos datos; la model card advierte explicitamente de que puede generar texto inexacto o sesgado.
- Riesgo de alucinacion: alto, al ser un modelo preentrenado sin instruction tuning ni verificacion factual; no debe usarse para generar contenido que requiera precision factual sin supervision humana.
- Limitaciones de contexto: ventana de 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Limitaciones de idioma: exclusivamente ingles; no soporta espanol ni otros idiomas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo no esta validado para produccion ni para evaluar personas.
- Caveats para produccion: es un modelo de investigacion; la model card indica que sus respuestas no establecen que tenga rasgos psicologicos humanos y que no ha sido validado para evaluar personas. Cada arquitectura tiene una unica semilla de entrenamiento, por lo que los resultados no permiten cuantificar la variacion entre semillas.
- No dispone de instruction tuning, por lo que no responde a instrucciones de forma fiable sin few-shot prompting o fine-tuning.
- El repositorio ocupa 5,5 GB debido a los 11 checkpoints en ramas separadas; descargar solo la rama principal reduce el espacio necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2
- Estado final de entrenamiento (para continuar entrenando): https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Coleccion de la suite Seedling: https://huggingface.co/collections/psychometrics-ai/the-seedling-suite
- Web del autor: https://psychometrics.ai/
- Codigo fuente y de entrenamiento: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/gpt2
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Corpus OpenWebText: http://Skylion007.github.io/OpenWebTextCorpus
- Referencia arXiv: https://arxiv.org/abs/2406.17557
