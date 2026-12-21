# Neurobrix/Voxtral-Mini-3B-2507-nbx

## Resumen

Neurobrix/Voxtral-Mini-3B-2507-nbx es una conversión al formato NBX (Neurobrix) del modelo Voxtral-Mini-3B-2507 de Mistral AI, orientada a inferencia local con kernels Triton. Se trata de un modelo multimodal audio-texto-a-texto de 3B parámetros que combina un encoder de audio con un modelo de lenguaje basado en la familia Mistral para transcribir, comprender y responder preguntas sobre audio en una sola pasada.

El modelo resuelve tareas de comprensión de audio (transcripción, resumen, QA sobre grabaciones, análisis de llamadas, etc.) sin necesidad de pipelines separados de ASR más LLM. La versión NBX mantiene la arquitectura y los pesos del original, pero se empaqueta para el runtime Neurobrix con soporte de Triton, lo que facilita su despliegue en entornos locales con GPU.

Es relevante porque ofrece una alternativa de 3B parámetros, licencia Apache 2.0 y ejecución local para tareas de audio-LLM, un nicho donde la mayoría de alternativas son propietarias o de mayor tamaño. El repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-LLM multimodal (encoder de audio + LLM transformer tipo Mistral) |
| Parametros totales | 3B (según nombre del modelo; desglose exacto no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (formato NBX propietario; cuantizaciones estándar no listadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | NBX (runtime Neurobrix); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mistralai/Voxtral-Mini-3B-2507: un encoder de audio acoplado a un LLM de 3B parámetros de la familia Mistral, con proyección entre ambos para permitir el paso de representaciones de audio al espacio de tokens del LLM. El pipeline declarado es `audio-text-to-text`, lo que confirma que la entrada combina audio (y opcionalmente texto) y la salida es texto.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del empaquetado NBX con kernels Triton para inferencia local. El modelo es un finetune/conversión del base_model `mistralai/Voxtral-Mini-3B-2507`, por lo que su comportamiento debe ser equivalente al original salvo diferencias de precisión o runtime.

## Capacidades

- Comprensión de audio: transcripción y respuesta a preguntas sobre contenido hablado.
- Generación de texto condicionada a audio (audio-text-to-text).
- Procesamiento multimodal audio + texto en una sola pasada.
- Inferencia local con kernels Triton mediante el runtime Neurobrix.
- Capacidades de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no listados).
- Modo thinking, visión o audio de salida: no disponible.

## Casos de uso

- Transcripción y resumen de reuniones: el modelo recibe el audio de una reunión y devuelve un resumen estructurado con acuerdos y tareas, evitando encadenar un ASR y un LLM separados.
- Atención al cliente sobre grabaciones: análisis de llamadas para extraer intención, quejas y datos clave, útil en auditoría de calidad con inferencia local por privacidad.
- QA sobre podcasts y clases: el usuario sube un audio y formula preguntas concretas; el modelo responde citando el contenido del audio.
- Accesibilidad: generación de descripciones y transcripciones para contenido audiovisual en entornos sin conexión a la nube.
- Análisis de notas de voz en flujos internos: integración en pipelines locales donde no se permite enviar audio a servicios externos.
- Prototipado de asistentes de voz: uso como componente de comprensión en asistentes con despliegue en GPU consumer, gracias a su tamaño de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de 3B parámetros se espera que quepa en GPU consumer de 8-16 GB en cuantizaciones reducidas, aunque el repo ocupa 28.1 GB en disco (pesos sin cuantizar más artefactos).
- GPU recomendadas: no especificadas en la información; el runtime usa Triton, por lo que se orienta a GPU NVIDIA.
- Cabe en consumer GPU: previsiblemente sí en RTX 3090/4090 o superiores, sujeto a la cuantización disponible en formato NBX (no documentada).
- Opciones de despliegue: runtime Neurobrix (librería `neurobrix`); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neurobrix/Voxtral-Mini-3B-2507-nbx | 3B | no disponible | Apache 2.0 | Gated en HF, formato NBX |
| mistralai/Voxtral-Mini-3B-2507 | 3B | no disponible en esta ficha | Apache 2.0 | HF (modelo base) |
| Alternativas audio-LLM de 3B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Repositorio gated: requiere aceptar condiciones en Hugging Face antes de descargar.
- Formato NBX propietario: no es directamente compatible con ecosistemas estándar (safetensors, GGUF); requiere el runtime Neurobrix.
- Idiomas soportados no documentados: riesgo de rendimiento desigual fuera de los idiomas principales del modelo base.
- Riesgo de alucinación inherente a los LLM, especialmente en transcripciones con ruido o audio de baja calidad.
- Sin benchmarks publicados para esta conversión: el rendimiento real frente al modelo base no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del runtime Neurobrix.
- 28.1 GB de repo: requiere espacio en disco considerable aunque el modelo sea de 3B.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Voxtral-Mini-3B-2507-nbx
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-3B-2507
