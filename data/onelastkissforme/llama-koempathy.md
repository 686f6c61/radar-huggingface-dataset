# onelastkissforme/Llama-KoEmpathy

## Resumen

Llama-KoEmpathy es un ajuste fino (fine-tuning) del modelo Meta Llama-3.1-8B orientado a la generacion de respuestas empaticas en coreano. Lo desarrolla el usuario onelastkissforme y se distribuye en Hugging Face bajo la licencia Llama 3.1 Community License. El modelo parte de la version no cuantizada de Unsloth (unsloth/Meta-Llama-3.1-8B) y se entrena sobre el dataset AIHub 공감형대화 (dialogos de tipo empatico) para especializarlo en conversaciones de apoyo emocional.

El problema que aborda es concreto: los modelos genericos multilingues tienden a responder en coreano con un registro formal y distante, poco adecuado para escenarios de acompanamiento emocional. Este ajuste busca producir respuestas mas cercanas, con reconocimiento explicito del estado emocional del usuario y un tono conversacional. Es relevante para quien necesite un chatbot coreano de bajo coste computacional (8.000 millones de parametros) desplegable en infraestructura modesta.

La arquitectura subyacente es la de Llama 3.1 (transformer decoder-only denso), con 8.030.261.248 parametros totales y una ventana de contexto nativa de 128.000 tokens en el modelo base; el entrenamiento de este ajuste se realizo con una longitud maxima de secuencia de 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenado con max_seq_length de 2.048 |
| Tipos de cuantizacion | GGUF q8_0 (mencionado en la configuracion de entrenamiento); safetensors en precision completa |
| Idiomas soportados | Coreano (ko) como idioma objetivo; el modelo base soporta multilingue |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA (r=16, alpha=16) sobre Llama-3.1-8B. La configuracion de entrenamiento declarada incluye: longitud maxima de secuencia de 2.048 tokens, tamano de batch de 128, 4 pasos de acumulacion de gradiente, tasa de aprendizaje de 2e-4, optimizador AdamW de 8 bits y 3 epocas. El dataset empleado es AIHub 공감형대화, un corpus coreano de dialogos orientados a la empatia.

No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla del uso de LoRA para un ajuste eficiente. El autor indica que aumentar el tamano del dataset o el numero de epocas podria mejorar los resultados, lo que sugiere un ajuste de alcance limitado.

## Capacidades

- Generacion de texto conversacional en coreano con enfasis en respuestas empaticas.
- Reconocimiento y reflejo del estado emocional del usuario (segun los ejemplos de la model card).
- Dialogo multi-turno basado en la ventana de contexto del modelo base.
- Capacidades heredadas de Llama-3.1-8B: razonamiento general, codigo y matematicas (no especificamente optimizadas por este ajuste).
- Soporte de tool calling y function calling: no documentado para este ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado para este ajuste.
- Capacidades multilingues: el modelo base las posee, pero el ajuste esta orientado exclusivamente al coreano.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Chatbot de acompanamiento emocional en coreano: el modelo genera respuestas de validacion emocional en conversaciones de apoyo, aprovechando el ajuste sobre dialogos empaticos.
- Primera linea de atencion en servicios de salud mental o bienestar: puede ofrecer respuestas de contencion inicial antes de derivar a un profesional, con el tono cercano que el ajuste proporciona.
- Aplicaciones de diario emocional: el modelo puede responder a entradas del usuario reconociendo su estado de animo y formulando preguntas de seguimiento.
- Prototipado rapido de asistentes conversacionales coreanos: al tener 8.000 millones de parametros, es viable desplegarlo en una unica GPU para pruebas y demos.
- Investigacion sobre empatia en modelos de lenguaje: sirve como referencia de ajuste LoRA sobre un dataset coreano especifico para estudios comparativos.
- Educacion y practica de conversacion: puede simular interlocutores en coreano para practicar habilidades de escucha y respuesta empatica.
- Integracion en plataformas de mensajeria: mediante la API de transformers o TGI, se puede conectar a un backend de chat para responder en coreano con baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en fp16 (8.000 millones de parametros); en cuantizacion de 8 bits, en torno a 8-9 GB; en 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en precision completa y alto throughput; RTX 4090 (24 GB) para fp16; RTX 3090/4080 para cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en cuantizacion de 8 bits, y en tarjetas de 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (como en el ejemplo de la model card), llama.cpp/Ollama mediante los pesos GGUF, vLLM y Text Generation Inference (TGI), dado que el modelo esta etiquetado como compatible con text-generation-inference y endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Llama-KoEmpathy | 8.030 millones | 128.000 (base); entrenado a 2.048 | Llama 3.1 Community | Empatia en coreano |
| meta-llama/Llama-3.1-8B | 8.030 millones | 128.000 | Llama 3.1 Community | Proposito general multilingue |
| Modelos coreanos especializados de 7-8B | no disponible | no disponible | no disponible | Conversacion en coreano |

La comparacion directa con alternativas especificas de empatia en coreano no esta disponible en la informacion proporcionada. Frente al modelo base, Llama-KoEmpathy sacrifica generalidad a cambio de un registro conversacional mas cercano en coreano.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un unico dataset coreano, puede heredar los sesgos de ese corpus.
- Riesgo de alucinacion: presente como en cualquier modelo de 8.000 millones de parametros; no se ha evaluado su tasa de alucinacion.
- Limitaciones de contexto: aunque el modelo base soporta 128.000 tokens, el ajuste se realizo con secuencias de 2.048 tokens, por lo que el rendimiento en contextos largos puede degradarse.
- Limitaciones de idioma: el ajuste esta orientado solo al coreano; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: uso sujeto a la Llama 3.1 Community License y a la Acceptable Use Policy de Meta; se requiere licencia adicional de Meta si el producto supera los 700 millones de usuarios activos mensuales.
- Caveat para produccion: el modelo tiene solo 80 descargas y 2 likes, sin evaluacion independiente publicada; no se recomienda su uso en produccion sin validacion previa.
- El autor reconoce que un mayor volumen de datos o mas epocas de entrenamiento mejorarian los resultados, lo que indica un ajuste de alcance limitado.

## Enlaces

- Hugging Face: https://huggingface.co/onelastkissforme/Llama-KoEmpathy
- Repositorio de codigo de entrenamiento: https://github.com/byeolki/Llama-KoEmpathy
- Dataset AIHub 공감형대화: https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71305
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Politica de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Modelo base (Unsloth): https://huggingface.co/unsloth/Meta-Llama-3.1-8B
