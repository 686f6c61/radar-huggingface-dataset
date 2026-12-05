# OpenLLM-France/Luciole-8B-KD-Math-Thinking-1.1

## Resumen

Luciole-8B-KD-Math-Thinking-1.1 es un modelo de lenguaje causal de 8.360 millones de parámetros, desarrollado por LINAGORA y el consorcio OpenLLM-France en el marco del proyecto OpenLLM France, financiado por BPI France a través del programa France 2030. Se trata de la primera iteración post-entrenada del modelo base Luciole-8B-KD-Math-Base, orientada a instrucciones con trazas de razonamiento (thinking) y con un foco declarado en matemáticas, ciencia, código, chat general, RAG y traducción.

El modelo parte de una arquitectura transformer tipo Nemotron (según los tags del repositorio) y ha sido post-entrenado en dos fases: un ajuste supervisado (SFT) sobre 2,6 millones de muestras con trazas de pensamiento y una fase de alineación por preferencias con DPO sobre 103.000 muestras. El entrenamiento se realizó en el supercomputador Jean Zay de GENCI, gestionado por IDRIS, con secuencias de hasta 16.384 tokens.

Su relevancia actual reside en que publica pesos, receta de entrenamiento y datos bajo licencia Apache 2.0, lo que lo convierte en un bloque de construcción abierto para investigación y para proyectos que necesiten un modelo bilingüe francés-inglés con capacidad de razonamiento explícito. Es un modelo pequeño (8B) que cabe en hardware de consumo con cuantización, y su enfoque en trazas de razonamiento lo sitúa en la estela de los modelos con modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Nemotron, segun tags del repo) |
| Parametros totales | 8.360.209.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; pesos en safetensors compatibles con cuantizacion estandar (GGUF/AWQ/GPTQ via herramientas externas) |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,7 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de identificarlo como un modelo de lenguaje causal multilingue de la familia Nemotron. Con 8.360 millones de parametros y pesos en safetensors de 16,7 GB, se deduce un entrenamiento en precision bf16/fp16. El modelo base es Luciole-8B-KD-Math-Base, y la variante Thinking-1.1 anade el post-entrenamiento con trazas de razonamiento.

El post-entrenamiento consta de dos fases documentadas en la model card. La primera es un SFT con thinking sobre 2,6 millones de muestras, 4 epocas, learning rate maximo de 2,0e-5 y minimo de 2,0e-6, scheduler coseno, batch de 2048 y longitud maxima de secuencia de 16.384 tokens. La segunda es un DPO con thinking sobre 103.000 muestras, 1 epoca, learning rate maximo de 3,0e-8 con scheduler lineal, batch de 128 y la misma longitud de secuencia. Los datos de post-entrenamiento cubren matematicas, ciencia, codigo, chat general, RAG y traduccion, y estan publicados en el dataset Luciole-PostTraining-Dataset-1.1. No se especifica el numero total de tokens de preentrenamiento ni la composicion exacta del corpus base.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en frances e ingles.
- Razonamiento con trazas de pensamiento explicitas (etiquetas think), entrenado mediante SFT y DPO sobre datos con thinking.
- Razonamiento matematico y cientifico, aunque la model card advierte que se requeriria entrenamiento adicional para tareas especificas de resolucion de problemas matematicos.
- Generacion de codigo, con la misma advertencia: el entrenamiento se ha centrado en seguir instrucciones generales.
- Tool calling / function calling experimental: el modelo ha visto datos de tool calling, pero tiende a rechazar en exceso las peticiones de llamada a herramientas.
- Soporte de RAG: el modelo fue entrenado con datos de RAG y la model card recomienda integrarlo en pipelines de recuperacion aumentada.
- Traduccion frances-ingles.
- Capacidades multilingues limitadas a fr y en.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Razonamiento matematico asistido en entornos educativos: el modelo puede generar cadenas de razonamiento paso a paso gracias a su entrenamiento con trazas de thinking, util para explicar procedimientos y no solo dar la respuesta final.
- Generacion de codigo en prototipado: adecuado para tareas de autocompletado y explicacion de fragmentos en frances e ingles, siempre con revision humana dado que el entrenamiento en codigo es secundario.
- Traduccion frances-ingles en documentacion tecnica: el modelo cubre ambos idiomas de forma nativa y puede integrarse en pipelines de traduccion de contenido interno.
- Chat general y atencion al cliente en frances: con 16.384 tokens de contexto puede gestionar conversaciones multi-turno y documentos adjuntos de tamano moderado, aunque requiere pruebas de seguridad antes de produccion.
- Pipeline RAG para consulta documental: la model card recomienda explicitamente integrarlo en RAG para compensar su limitada memoria de conocimiento; encaja en asistentes sobre corpus internos en frances.
- Analisis de problemas cientificos con razonamiento explicito: util en entornos de investigacion donde se quiere auditar la cadena de razonamiento del modelo, no solo la salida final.
- Base para fine-tuning especifico: al ser Apache 2.0 y publicar receta y datos, sirve como punto de partida para adaptar un modelo 8B bilingue a dominios concretos con presupuesto de GPU limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el informe tecnico esta "coming soon" y no incluye tablas de evaluacion (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 17 GB solo para pesos, mas overhead de KV cache; se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en produccion con contexto completo; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16 con contexto reducido, y en GPUs de 8-12 GB con cuantizacion 4 bits.
- Opciones de despliegue: la model card documenta Ollama y vLLM; tambien es compatible con llama.cpp y TGI mediante conversion a los formatos correspondientes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Luciole-8B-KD-Math-Thinking-1.1 | 8,36B | 16.384 | fr, en | Apache 2.0 | Thinking mode, datos y receta abiertos |
| Luciole-8B-KD-Math-Base | 8B (no confirmado) | no disponible | fr, en | Apache 2.0 | Modelo base sin post-entrenamiento |
| Alternativas de 8B con thinking | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El modelo fue post-entrenado casi exclusivamente con datos en ingles; el rendimiento en frances puede ser inferior al esperado por el soporte declarado.
- Aunque ha pasado alineacion de seguridad durante la fase DPO, puede generar salidas inseguras ante determinadas entradas.
- No ha sido entrenado con prompts de identidad, por lo que puede responder incorrectamente sobre su propio nombre u origen.
- Tiende a rechazar en exceso las peticiones de tool calling; esta capacidad es experimental.
- Entrenamiento en codigo y matematicas es secundario respecto a seguir instrucciones generales; requiere entrenamiento adicional para uso intensivo en esas tareas.
- Limitada memoria de conocimiento por su tamano (8B); propenso a alucinaciones, mitigable con RAG.
- Contexto de 16.384 tokens: insuficiente para documentos muy largos o conversaciones extensas sin estrategias de troceado.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda probar exhaustivamente el modelo en el caso de uso objetivo antes de integrarlo en pipelines industriales.
- Proyecto en desarrollo activo: se anuncian futuras iteraciones con mayor proporcion de datos en frances, por lo que esta version puede quedar obsoleta rapidamente.

## Enlaces

- Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-8B-KD-Math-Thinking-1.1
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-8B-KD-Math-Base
- Dataset de post-entrenamiento: https://huggingface.co/datasets/OpenLLM-France/Luciole-PostTraining-Dataset-1.1
- Repositorio de entrenamiento: https://github.com/OpenLLM-France/Luciole-Training/tree/main/finetune
- Proyecto OpenLLM France: https://openllm-france.fr/
- Labs de LINAGORA: https://labs.linagora.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- GENCI: https://www.genci.fr/
- IDRIS: http://www.idris.fr/docs/idris/missions
- BPI France: https://www.bpifrance.fr/
- France 2030: https://www.info.gouv.fr/grand-dossier/france-2030
- Contacto: contact@openllm-france.fr
