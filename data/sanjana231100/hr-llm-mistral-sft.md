# sanjana231100/hr-llm-mistral-sft

## Resumen

hr-llm-mistral-sft es un adaptador LoRA (Low-Rank Adaptation) para el modelo base Mistral-7B-v0.1, desarrollado por el usuario sanjana231100 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de la primera etapa de un pipeline de alineamiento de tres fases (SFT, modelo de recompensa y DPO) orientado a preguntas y respuestas del dominio de recursos humanos y desarrollo profesional. El adaptador se entrena mediante supervisión fina (supervised fine-tuning) sobre un conjunto de datos de pares pregunta-respuesta del ambito de RRHH.

El modelo resuelve el problema de adaptar un LLM generalista de 7.000 millones de parametros a un dominio vertical concreto sin necesidad de reentrenar todos los pesos. Al ser un adaptador PEFT de rango bajo, el repositorio ocupa apenas 0,1 GB, lo que permite cargar el adaptador sobre el modelo base congelado y desplegarlo con un coste de almacenamiento minimo. La arquitectura subyacente es la del transformer decoder-only de Mistral-7B-v0.1, con una ventana de contexto de 8.192 tokens.

La relevancia de esta ficha es doble: por un lado, documenta un caso practico de alineamiento por etapas con metricas de evaluacion publicadas (ROUGE-L, BERTScore, perplejidad y juicio LLM por pares); por otro, advierte de que el rendimiento del juicio LLM apenas separa el modelo ajustado del base, lo que ilustra las limitaciones de las metricas de solapamiento n-grama en tareas generativas abiertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Mistral-7B-v0.1 |
| Parametros totales | 7.000 millones (modelo base) + adaptador LoRA de rango 16 (tamano del repo: 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada de Mistral-7B-v0.1) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar, pero no se documenta en la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Mistral-7B-v0.1, un transformer decoder-only de 7.000 millones de parametros con atencion de ventana deslizante y contexto de 8.192 tokens. La configuracion LoRA emplea rango 16, alpha 32, dropout 0,05 y aplica las matrices de bajo rango a las proyecciones q, k, v y o de la atencion. El entrenamiento se realiza en tres fases segun el repositorio hr-llm-alignment: primero un SFT sobre pares de preguntas y respuestas de RRHH y carrera profesional; despues un modelo de recompensa entrenado con pares de preferencia (precision 0,612); y finalmente DPO sobre 2.435 pares de preferencia.

La innovacion tecnica principal no reside en la arquitectura del modelo, sino en el pipeline de alineamiento documentado de extremo a extremo, que permite comparar las tres etapas con las mismas metricas. El modelo de recompensa alcanza una precision de 0,612, un valor ligeramente superior al azar que sugiere una senal de preferencia debil, lo que explica que el DPO no supere al SFT en las metricas de solapamiento. No se documenta el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto en el dominio de recursos humanos y desarrollo profesional (preguntas sobre politicas, carrera, entrevistas, etc.).
- Respuesta a preguntas de tipo conversacional de un solo turno o multi-turno, limitada por la ventana de contexto de 8.192 tokens del modelo base.
- Razonamiento basico y generacion de texto generalista heredados de Mistral-7B-v0.1.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues: no disponibles (no se especifican idiomas en la model card).
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Asistente interno de RRHH para empleados: el adaptador puede responder preguntas frecuentes sobre politicas de empresa y procesos internos, aunque requiere validacion humana por el riesgo de alucinacion en datos concretos.
- Generacion de borradores de respuestas a candidatos: util para redactar correos de seguimiento en procesos de seleccion, con revision posterior por parte del equipo de RRHH.
- Simulacion de entrevistas: el modelo puede generar preguntas y respuestas de practica para candidatos, aprovechando el ajuste sobre Q&A de carrera profesional.
- Base para experimentacion en alineamiento: sirve como punto de partida documentado para reproducir el pipeline SFT, reward model y DPO del repositorio hr-llm-alignment.
- Prototipado rapido de chatbots de dominio vertical: al ser un adaptador de 0,1 GB, se puede cargar sobre Mistral-7B-v0.1 en entornos de desarrollo con recursos limitados para validar la viabilidad de un asistente de RRHH.
- Investigacion academica sobre metricas de evaluacion: el modelo incluye resultados comparativos de ROUGE-L, BERTScore, perplejidad y juicio LLM que permiten estudiar la discrepancia entre metricas de solapamiento y evaluacion por pares.

## Benchmarks y rendimiento

Evaluado sobre 201 prompts de test reservados, segun la model card:

| Metrica | Base | SFT | DPO |
|---|---|---|---|
| ROUGE-L | 0,131 | 0,446 | 0,429 |
| BERTScore | 0,091 | 0,572 | 0,557 |
| Perplejidad | 3,62 | 2,40 | 2,46 |

Juicio LLM por pares:

| Comparacion | Victorias | Derrotas | Empates |
|---|---|---|---|
| DPO vs SFT | 73 | 8 | 120 |
| SFT vs base | 46 | 45 | 110 |

El SFT mejora claramente al modelo base en ROUGE-L, BERTScore y perplejidad, pero el juicio LLM apenas lo separa del base (46 victorias frente a 45 derrotas y 110 empates). El DPO obtiene peores resultados que el SFT en ROUGE-L y BERTScore, aunque gana el juicio por pares frente al SFT con 73 victorias y solo 8 derrotas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Mistral-7B-v0.1 requiere aproximadamente 14-16 GB en precision FP16/BF16; en cuantizacion de 4 bits, alrededor de 4-5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en FP16 con throughput alto; RTX 4090 (24 GB) para FP16 en una sola GPU; RTX 3090 (24 GB) tambien es suficiente en FP16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion de 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers + peft (documentado en la model card), vLLM y TGI para servir el modelo base fusionado con el adaptador, llama.cpp y Ollama para cuantizaciones GGUF del modelo base fusionado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| hr-llm-mistral-sft | 7.000 M (base) + LoRA r=16 | 8.192 | Apache 2.0 | Adaptador LoRA de dominio RRHH |
| Mistral-7B-Instruct-v0.1 | 7.000 M | 8.192 | Apache 2.0 | Modelo instructivo generalista |
| Zephyr-7B-beta | 7.000 M | 8.192 | MIT | SFT + DPO sobre Mistral-7B |
| Llama-2-7B-chat | 7.000 M | 4.096 | Llama 2 Community License | Chat generalista |

La comparacion con Mistral-7B-Instruct-v0.1 y Zephyr-7B-beta es la mas directa por compartir arquitectura base y tamano. El adaptador hr-llm-mistral-sft se diferencia por su especializacion en RRHH y por su naturaleza de adaptador ligero (0,1 GB) que requiere cargar el modelo base por separado. No se dispone de datos de benchmarks comparativos directos con estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en datos concretos: la model card advierte explicitamente que el modelo puede inventar correos electronicos de RRHH, detalles de politicas o numeros de telefono. No debe usarse para preguntas reales de RRHH o legales sin supervision humana.
- Dataset de dominio pequeno: el entrenamiento se realizo sobre un conjunto de datos reducido y la evaluacion se limita a 201 prompts, lo que limita la fiabilidad de las conclusiones.
- El juicio LLM apenas separa el SFT del modelo base (46 victorias, 45 derrotas, 110 empates), lo que sugiere que la mejora percibida por un evaluador LLM es marginal pese a la mejora en metricas de solapamiento.
- El DPO empeora las metricas de solapamiento respecto al SFT, lo que indica que la etapa de preferencia no consolida las mejoras del SFT en todos los ejes.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que impide evaluar sesgos de genero, edad o culturales en el dominio de RRHH.
- No se especifican los idiomas soportados; el modelo base Mistral-7B-v0.1 esta principalmente orientado al ingles, por lo que el rendimiento en castellano no esta garantizado.
- No es sustituto del consejo de un profesional de RRHH o legal, segun la propia model card.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base Mistral-7B-v0.1 tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanjana231100/hr-llm-mistral-sft
- Repositorio del proyecto hr-llm-alignment: https://github.com/sanjana231100/hr-llm-alignment
- Modelo base Mistral-7B-v0.1: https://huggingface.co/mistralai/Mistral-7B-v0.1
