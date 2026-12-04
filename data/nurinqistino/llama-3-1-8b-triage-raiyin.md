# nurinqistino/Llama-3.1-8B-triage-RaiYin

## Resumen

Llama-3.1-8B-triage-RaiYin es un adaptador LoRA sobre Llama 3.1 8B Instruct, desarrollado por el usuario nurinqistino, orientado a una tarea muy concreta: clasificar mensajes de clientes de una tienda online malasia en un JSON con tres campos (`category`, `urgency`, `needs_human`). No es un modelo generalista, sino un clasificador de triaje de atención al cliente afinado con QLoRA sobre 490 mensajes etiquetados manualmente, la mayoría en inglés y algunos en malayo.

El modelo parte de la versión cuantizada a 4 bits de Llama 3.1 8B Instruct publicada por Unsloth, y se distribuye como adaptador PEFT (safetensors) de 0,4 GB, no como pesos completos. Su relevancia es acotada: sirve como ejemplo reproducible de fine-tuning con recursos limitados (una RTX 5080 de 16 GB) y como demostración de que un adaptador pequeño puede mejorar de forma drástica el cumplimiento de formato y la coherencia de etiquetas frente al modelo base en una tarea de clasificación cerrada.

La arquitectura subyacente es la de Llama 3.1 8B (transformer decoder-only denso, 8.030 millones de parámetros, contexto nativo de 128.000 tokens), aunque el autor recomienda trabajar con `max_seq_length=4096`. La licencia es la Llama 3.1 Community License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1 8B) con adaptador LoRA |
| Parametros totales | 8.030 millones (modelo base); el adaptador LoRA ocupa 0,4 GB en el repo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; el autor configura 4.096 en el ejemplo de uso |
| Tipos de cuantizacion | El adaptador se entrena sobre base bnb-4bit; el autor usa `load_in_4bit=True`. No se publican otros formatos |
| Idiomas soportados | Ingles y malayo (segun model card); el modelo base soporta mas idiomas, pero el afinado solo cubre estos dos |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft (entrenado con Unsloth y TRL) |
| Tamano del repo | 0,4 GB |
| Descargas | 18 |
| Fecha de publicacion | 27 de noviembre de 2026 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Llama-3.1-8B-Instruct-unsloth-bnb-4bit`, una version del Llama 3.1 8B Instruct con pesos cuantizados a 4 bits para reducir el uso de VRAM durante el entrenamiento. El entrenamiento se realizo con QLoRA en Unsloth Studio: 3 epocas, learning rate 2e-4, rango LoRA 32, batch size 2 con acumulacion de gradientes 4, sobre una unica GPU RTX 5080 de 16 GB. No se especifica la composicion exacta del dataset de instrucciones del modelo base ni si hubo fases de RLHF o DPO adicionales; el autor solo documenta el proceso de fine-tuning supervisado sobre su propio dataset.

El dataset de entrenamiento consta de 490 mensajes de clientes, de los cuales 157 proceden de un conjunto de clase y el resto fueron generados con ayuda de IA y revisados manualmente contra una guia de etiquetado. La mayoria estan en ingles y algunos en malayo. El autor itero el entrenamiento varias veces anadiendo ejemplos de los casos fallidos (mensajes en malayo, clientes que escriben dos veces sobre el mismo problema), lo que elevo su puntuacion en el test de clase del 70% al 78%. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el interes esta en el proceso de curado de datos y en el formato de salida estrictamente JSON.

## Capacidades

- Clasificacion de mensajes de clientes en tres dimensiones: categoria del problema, nivel de urgencia y necesidad de intervencion humana.
- Salida en JSON estricto con el esquema `{"category": ..., "urgency": ..., "needs_human": ...}`.
- Comprension de mensajes en ingles, malayo y mezclas de ambos idiomas en un mismo texto.
- Manejo de mensajes con contexto conversacional de atención al cliente (quejas, incidencias de envio, devoluciones, cobros duplicados).
- Inferencia determinista recomendada con temperatura 0 para evitar variabilidad en las etiquetas.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo thinking.
- No se documenta soporte de agentes ni de function calling; el modelo esta disenado para una unica llamada de clasificacion.

## Casos de uso

- Triaje automatico de bandeja de entrada de atencion al cliente: el modelo recibe cada mensaje entrante y devuelve categoria, urgencia y si requiere agente humano, permitiendo enrutar los tickets al equipo adecuado sin lectura manual previa. Es adecuado porque el formato JSON cerrado simplifica la integracion con sistemas de ticketing.
- Priorizacion de incidencias urgentes: al clasificar la urgencia en una escala discreta, permite que los mensajes marcados como urgentes se escalen automaticamente a un agente senior o a un canal de respuesta rapida.
- Filtrado de mensajes que requieren intervencion humana: el campo `needs_human` permite derivar automaticamente los casos sensibles (disputas, reembolsos, amenazas legales) a un operador, mientras el resto puede gestionarse con respuestas automatizadas.
- Soporte bilingue en el sudeste asiatico: al cubrir ingles y malayo, encaja en tiendas online de Malasia que reciben mensajes en ambos idiomas o en mezcla de los dos.
- Etiquetado asistido para reentrenamiento: las salidas del modelo pueden usarse como preetiquetas para que un humano las revise y amplie el dataset, reduciendo el coste de anotacion en un flujo de mejora continua.
- Prototipado rapido de clasificadores de texto: al ser un adaptador de 0,4 GB sobre un modelo de 8B cuantizado a 4 bits, se puede desplegar en una GPU de consumo para validar un flujo de triaje antes de invertir en un modelo mayor o en datos propios.
- Demostracion educativa de fine-tuning con QLoRA: sirve como referencia reproducible para cursos o talleres que ensenan a adaptar un Llama 3.1 8B a una tarea cerrada con recursos limitados.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre 180 mensajes de prueba no vistos durante el entrenamiento, comparando el modelo afinado con el Llama 3.1 8B Instruct sin afinar, usando el mismo prompt:

| Modelo | Acierto en las tres etiquetas | Casos dificiles |
|---|---|---|
| Llama 3.1 8B Instruct (sin afinar) | 25% | 18% |
| Llama-3.1-8B-triage-RaiYin | 92% | 90% |

Ademas, el autor reporta un 78% en el test de evaluacion del curso de Unsloth. El propio autor advierte que el 92% esta inflado porque los 180 mensajes de prueba se parecen a los de entrenamiento, y que el 78% es la cifra mas representativa del rendimiento esperado en mensajes nuevos. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor entrena y prueba con `load_in_4bit=True`, lo que requiere aproximadamente 6-8 GB de VRAM para el modelo base cuantizado mas el adaptador; con cuantizacion de 8 bits o fp16 las necesidades suben a 10-16 GB o 16-20 GB respectivamente.
- GPU recomendadas: el autor valida el uso en una T4 gratuita de Google Colab y entrena en una RTX 5080 de 16 GB. Para produccion con concurrencia se recomienda A100 40 GB, H100 o L40S.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM usando cuantizacion 4 bits (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 5080, etc.).
- Opciones de despliegue: el ejemplo oficial usa Unsloth (`FastLanguageModel`) con `load_in_4bit=True`. Al ser un adaptador PEFT sobre Llama 3.1, tambien puede servirse con vLLM o TGI fusionando el adaptador al modelo base, o con llama.cpp/Ollama si se convierte a GGUF (no se proporciona ese formato en el repo).
- Latencia y throughput: no se publican mediciones. Con `max_new_tokens=64` y temperatura 0, la generacion es corta y el cuello de botella sera la carga del modelo, no la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-triage-RaiYin | 8B (adaptador LoRA de 0,4 GB) | 128k (4k en uso) | Clasificacion de triaje en JSON | Llama 3.1 Community | Hugging Face (18 descargas) |
| Llama 3.1 8B Instruct | 8B | 128k | Instruccion general | Llama 3.1 Community | Amplia, en multiples formatos |
| Mistral 7B Instruct | 7B | 32k | Instruccion general | Apache 2.0 | Amplia, en multiples formatos |
| Qwen2.5 7B Instruct | 7B | 128k | Instruccion general, multilingue | Apache 2.0 | Amplia, en multiples formatos |

Frente a los modelos generalistas de la tabla, este adaptador no compite en capacidades generales: su ventaja esta en el cumplimiento estricto de un esquema JSON cerrado y en la coherencia de etiquetas para una tarea concreta. Para clasificacion generica de tickets en produccion, un modelo generalista con prompt engineering o un clasificador dedicado (por ejemplo, DeBERTa fine-tuned) suele ser mas robusto y barato. No se dispone de comparaciones publicadas con otros adaptadores de triaje.

## Limitaciones y advertencias

- El autor reconoce que el modelo falla al contar dias en las reglas de reembolso de 14 dias y de plazo de 2 dias.
- Dificultad con mensajes que contienen dos problemas distintos en un mismo texto.
- Entrenado solo con 490 mensajes sinteticos o semisinteticos; la redaccion atipica o fuera de distribucion puede confundir al modelo.
- El 92% de acierto en su test interno esta sesgado por la similitud con los datos de entrenamiento; el propio autor considera el 78% mas realista.
- Requiere revision humana obligatoria: una urgencia mal clasificada podria retrasar la atencion de un cliente con un problema real.
- Cobertura limitada a ingles y malayo; no se ha validado en castellano ni en otros idiomas.
- Licencia Llama 3.1 Community: permite uso comercial con condiciones (atribucion, restricciones de uso, limite de 700 millones de usuarios mensuales para el titular de la licencia). Es necesario revisar el texto completo antes de desplegar en produccion.
- El repo no incluye pesos completos ni formato GGUF; para usarlo con llama.cpp u Ollama habria que fusionar el adaptador y convertir los pesos.
- No hay garantia de mantenimiento por parte del autor ni issues documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nurinqistino/Llama-3.1-8B-triage-RaiYin
- Repositorio con codigo, datos y resultados: https://github.com/nurinqistino99/Llama-3.1-8B-triage-RaiYin
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct-unsloth-bnb-4bit
- Modelo original Llama 3.1 8B Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- TRL (framework de fine-tuning): https://github.com/huggingface/trl
