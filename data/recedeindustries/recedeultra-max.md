# RecedeIndustries/RecedeUltra-Max

## Resumen

RecedeUltra-Max es un adaptador LoRA publicado por RecedeIndustries que se aplica sobre el modelo base Qwen/Qwen2.5-7B-Instruct. No se trata de un modelo entrenado desde cero, sino de un ajuste fino supervisado (SFT) mediante la librería TRL y el framework PEFT, cuyo resultado se distribuye como pesos de adaptador en formato safetensors. El repositorio ocupa aproximadamente 0,3 GB, lo que confirma que contiene únicamente los pesos del adaptador y no los del modelo base completo.

El modelo hereda por tanto todas las características arquitectónicas de Qwen2.5-7B-Instruct: un transformer decoder-only de 7.600 millones de parámetros con atención por grupos de consultas (GQA), ventana de contexto de 32.768 tokens y soporte multilingüe. El ajuste SFT busca especializar el comportamiento del modelo base en el estilo y las tareas para las que el autor preparó el conjunto de datos, aunque la model card no documenta ni la composición del dataset ni el número de pasos o épocas de entrenamiento.

La relevancia de esta ficha es limitada en términos de evaluación: se trata de un adaptador con 24 descargas y sin likes, sin licencia declarada, sin idiomas especificados y sin resultados de benchmarks. Resulta útil como caso práctico de cómo se publica un fine-tune LoRA con TRL, pero no como candidato para producción sin una evaluación previa por parte del equipo que lo vaya a adoptar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-7B-Instruct) |
| Parametros totales | 7.600 millones (modelo base) + adaptador LoRA de rango no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible en la model card; el adaptador se distribuye en safetensors y requiere cuantizar el modelo base por separado |
| Idiomas soportados | No disponibles en la model card; el modelo base Qwen2.5 soporta multiples idiomas |
| Licencia | No disponible (la model card incluye un campo ambiguo `licence: license`) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base debe descargarse aparte |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-7B-Instruct, un transformer decoder-only con 7.600 millones de parámetros, atención con GQA y RoPE, normalización RMSNorm y activación SwiGLU. El modelo base fue preentrenado por Alibaba con un corpus multilingüe de 18 billones de tokens y posteriormente ajustado con instrucciones y preferencias. RecedeUltra-Max no modifica esa arquitectura: añade matrices de bajo rango (LoRA) en capas seleccionadas, que se combinan con los pesos congelados del base en tiempo de inferencia.

El entrenamiento documentado es exclusivamente SFT (supervised fine-tuning) mediante TRL 1.12.0 y PEFT 0.20.0, con Transformers 5.16.1, PyTorch 2.11.0+cu128, Datasets 5.0.1 y Tokenizers 0.23.1. La model card no indica el número de ejemplos, la composición del dataset, la configuración de LoRA (rango, alpha, capas objetivo), la tasa de aprendizaje ni el número de épocas. Tampoco se menciona RLHF, DPO ni ninguna innovación técnica adicional. El repositorio incluye, según el autor, los archivos de entrenamiento y los checkpoints intermedios.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base ajustado con instrucciones.
- Razonamiento y resolución de problemas de complejidad media, con el estilo que haya impuesto el dataset de SFT (no documentado).
- Generación de código y matemáticas a nivel del modelo base Qwen2.5-7B-Instruct, sin mejoras verificadas por benchmarks.
- Soporte de tool calling y function calling heredado del modelo base, aunque no se ha validado tras el ajuste.
- Capacidades multilingües del modelo base (chino, inglés y otros idiomas), no confirmadas para el adaptador.
- Modo conversacional con plantilla de chat de Qwen2.5; la model card no menciona un modo de razonamiento extendido ni etiquetas think.
- No se documentan capacidades de visión, audio ni agentes autónomos específicas del adaptador.

## Casos de uso

- Prototipado de asistentes conversacionales especializados: el adaptador puede cargarse sobre Qwen2.5-7B-Instruct con PEFT para experimentar con un estilo de respuesta concreto sin reentrenar el modelo completo, útil en fases de validación de producto.
- Investigación sobre fine-tuning eficiente: sirve como ejemplo reproducible de un pipeline SFT con TRL y PEFT, incluyendo checkpoints, para estudiar cómo afecta el ajuste LoRA al comportamiento del modelo base.
- Generación de texto en dominios de nicho: si el dataset del autor cubre un vertical concreto (no documentado), el adaptador puede emplearse para redactar contenido en ese estilo, siempre tras evaluar la calidad con un conjunto propio.
- Chatbot interno de bajo coste: al requerir solo el adaptador además del base, se puede desplegar en una GPU de 24 GB con cuantización de 4 bits para tareas de asistencia interna no críticas.
- Base para ajustes posteriores: el adaptador puede combinarse con otros LoRA o continuar el entrenamiento con datos propios, aprovechando que el repositorio incluye los archivos de entrenamiento.
- Evaluación comparativa de adaptadores: útil en equipos que comparan múltiples fine-tunes sobre el mismo base para decidir cuál integrar en un pipeline de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia del modelo base en FP16/BF16: aproximadamente 15-16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 24 GB o más.
- VRAM con cuantización de 8 bits: en torno a 8-9 GB de pesos; con 4 bits, alrededor de 4-5 GB, más caché KV proporcional al contexto utilizado.
- GPU recomendadas: A100 40/80 GB o H100 para contexto largo y throughput alto; RTX 4090 (24 GB) para FP16 con contextos moderados; RTX 3090, 4080 o 4070 Ti Super para cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, con cuantización de 4 u 8 bits en tarjetas de 12-24 GB; en FP16 requiere al menos 24 GB.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM con soporte de LoRA, TGI, llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RecedeUltra-Max | 7,6 B (base) + LoRA | 32.768 | Adaptador LoRA sobre Qwen2.5-7B-Instruct | No disponible | Hugging Face, 24 descargas |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Modelo completo ajustado con instrucciones | Apache 2.0 (modelo base) | Hugging Face, ampliamente utilizado |
| Mistral-7B-Instruct v0.3 | 7,2 B | 32.768 | Modelo completo ajustado con instrucciones | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8 B | 128.000 | Modelo completo ajustado con instrucciones | Licencia comunitaria Llama 3.1 | Hugging Face y Meta |

## Limitaciones y advertencias

- Ausencia total de datos de evaluación: no hay benchmarks, ni comparación con el modelo base, ni métricas de calidad que justifiquen el ajuste.
- Licencia no disponible: la model card incluye un campo ambiguo que no aclara las condiciones de uso comercial; no debe adoptarse en producción sin aclaración legal.
- Idiomas no declarados: aunque el base es multilingüe, no se sabe si el SFT ha degradado el rendimiento en idiomas distintos del usado en el dataset.
- Riesgo de alucinación heredado del modelo base de 7 B, sin mitigaciones documentadas ni evaluaciones de fidelidad.
- Dataset de entrenamiento no documentado: imposibilita estimar sesgos, cobertura temática o riesgo de sobreajuste a un estilo concreto.
- Configuración LoRA no publicada (rango, alpha, capas): dificulta reproducir el entrenamiento o combinarlo con otros adaptadores.
- Repositorio de 0,3 GB con checkpoints: conviene revisar que no contenga datos sensibles del dataset de entrenamiento.
- Adopción muy baja (24 descargas, 0 likes): sin validación por parte de la comunidad, lo que aumenta el riesgo de comportamientos no deseados.
- La plantilla de chat debe ser la de Qwen2.5; usar otra plantilla puede degradar gravemente la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RecedeIndustries/RecedeUltra-Max
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
- Documentación de PEFT: https://huggingface.co/docs/peft
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
