# QCuong-SW/bot_coding_2410

## Resumen

Bot Coding 2410 es un adaptador LoRA (PEFT) entrenado sobre el modelo base TinyLlama/TinyLlama-1.1B-Chat-v1.0, desarrollado por el usuario QCuong-SW. El objetivo del proyecto es el ajuste fino del modelo para tareas de preguntas y respuestas sobre conocimientos de tecnologias de la informacion (IT Q&A) en vietnamita, acompanado de un servidor FastAPI que expone un endpoint POST /generate.

El modelo parte de una arquitectura transformer decoder-only de 1.100 millones de parametros con una ventana de contexto de 2.048 tokens (caracteristica de TinyLlama). El ajuste se realiza mediante SFT (Supervised Fine-Tuning) con la libreria TRL SFTTrainer y adaptadores LoRA, lo que permite entrenar con requisitos de computo reducidos. El resultado es un adaptador que puede fusionarse con el modelo base para su despliegue.

Es relevante como ejemplo de pipeline completo de fine-tuning ligero: desde el dataset de instruccion/respuesta hasta la exposicion del modelo mediante API REST, todo con herramientas del ecosistema Hugging Face. Su alcance es limitado (modelo pequeno, dominio especifico en vietnamita), pero ilustra un flujo reproducible de especializacion de un LLM en un dominio concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (TinyLlama) con adaptadores LoRA |
| Parametros totales | 1.100 millones (modelo base TinyLlama-1.1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador LoRA se publica en precision de entrenamiento; el modelo base soporta cuantizacion GGUF/4-bit via herramientas externas) |
| Idiomas soportados | Vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT/LoRA (safetensors); opcion de fusion con el modelo base para obtener pesos completos |

## Arquitectura y entrenamiento

El modelo se basa en TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only con atencion por ventanas deslizantes y RoPE, preentrenado con 3 billones de tokens. Sobre esta base se aplica un ajuste fino supervisado (SFT) mediante LoRA con PEFT y TRL SFTTrainer. El script de entrenamiento (train.py) permite configurar el numero de epocas (el ejemplo usa 8), fusionar los adaptadores con el modelo base y subir el resultado al Hub de Hugging Face.

El dataset de entrenamiento es un conjunto de pares instruccion/respuesta (it_qa.json) centrado en preguntas y respuestas de tecnologia de la informacion en vietnamita. No se especifica el numero de ejemplos ni la composicion detallada del dataset. El entrenamiento no menciona tecnicas de RLHF ni DPO; se trata exclusivamente de SFT con LoRA. La inferencia utiliza la plantilla de chat de TinyLlama.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre conocimientos de IT en vietnamita.
- Ajuste especifico para el dominio de tecnologia de la informacion (IT Q&A).
- Capacidad multilingue limitada a vietnamita e ingles (heredada del modelo base).
- Soporte de conversacion multi-turno mediante la plantilla de chat de TinyLlama.
- Despliegue como API REST mediante FastAPI con endpoint POST /generate.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de preguntas tecnicas en vietnamita: el modelo responde a consultas sobre conceptos de programacion, bases de datos, redes y desarrollo de software, aprovechando el ajuste especifico en IT Q&A. Es adecuado para equipos que necesitan un asistente interno en vietnamita con requisitos de computo minimos.
- Integracion en aplicaciones web mediante API REST: el servidor FastAPI expone el endpoint POST /generate, lo que permite conectar el modelo a frontends o chatbots sin exponer la logica de inferencia. Adecuado para prototipos y entornos de desarrollo.
- Formacion y documentacion tecnica: el modelo puede generar explicaciones de conceptos de IT (por ejemplo, "que es una API RESTful" o "que es un indice en una base de datos") para materiales de estudio o bases de conocimiento internas.
- Prototipado rapido de asistentes especializados: sirve como plantilla reproducible para adaptar TinyLlama a otros dominios mediante el mismo pipeline (train.py con LoRA), reduciendo el coste de experimentacion.
- Soporte en entornos con recursos limitados: al tratarse de un modelo de 1.100 millones de parametros, puede ejecutarse en GPU de consumo o incluso CPU, lo que lo hace viable para pruebas locales y despliegues edge.
- Evaluacion de pipelines de fine-tuning: el repositorio incluye scripts de entrenamiento, inferencia y API, por lo que puede usarse como caso de estudio para validar flujos de SFT con PEFT/TRL antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en FP16 para el modelo base de 1.100 millones de parametros; alrededor de 0,7-1 GB con cuantizacion 4-bit. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (GTX 1650, RTX 3050, RTX 4090); el entrenamiento LoRA requiere algo mas de memoria, pero sigue siendo viable en GPU de consumo de 8-16 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien es ejecutable en CPU con latencia mayor.
- Opciones de despliegue: FastAPI (incluido en el repositorio), llama.cpp/Ollama tras convertir el modelo fusionado a GGUF, vLLM y TGI para el modelo fusionado en formato Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Bot Coding 2410 (este) | 1.100 M | 2.048 | vi, en | Apache 2.0 | Adaptador LoRA sobre TinyLlama, especializado en IT Q&A en vietnamita |
| TinyLlama-1.1B-Chat-v1.0 | 1.100 M | 2.048 | en (principalmente) | Apache 2.0 | Modelo base sin ajuste de dominio; capacidades generales de chat |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 | multilingue (incluye vietnamita) | Apache 2.0 | Mayor contexto y cobertura multilingue, sin ajuste especifico en IT |
| PhoGPT-4B-Chat | 4.000 M | 2.048 | vietnamita | No disponible | Modelo vietnamita de mayor tamano, orientado a chat general |

## Limitaciones y advertencias

- El modelo base TinyLlama tiene un conocimiento limitado y una propension notable a alucinar, especialmente en dominios especializados; las respuestas sobre IT deben verificarse.
- La ventana de contexto de 2.048 tokens limita conversaciones largas y documentos extensos.
- El ajuste se ha realizado sobre un dataset de IT Q&A en vietnamita cuyo tamano y composicion no se detallan; el rendimiento fuera de ese dominio o en otros idiomas puede degradarse.
- El soporte de ingles existe por herencia del modelo base, pero el ajuste se centra en vietnamita, por lo que la calidad en ingles puede verse afectada.
- No se documentan evaluaciones cuantitativas (benchmarks) que respalden el rendimiento del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base TinyLlama tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun asi, conviene revisar las condiciones del modelo base.
- El adaptador requiere fusionarse con el modelo base para un despliegue independiente; el uso directo como adaptador PEFT exige cargar tambien TinyLlama-1.1B-Chat-v1.0.
- No se documenta soporte de tool calling ni capacidades de agente, lo que limita su uso en flujos automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/QCuong-SW/bot_coding_2410
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio TRL: https://github.com/huggingface/trl
