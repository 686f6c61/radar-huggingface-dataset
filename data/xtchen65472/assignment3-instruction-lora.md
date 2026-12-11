# xtchen65472/assignment3-instruction-lora

## Resumen

`xtchen65472/assignment3-instruction-lora` es un adaptador LoRA de instrucciones publicado en Hugging Face por el usuario xtchen65472, construido sobre el modelo base `meta-llama/Llama-2-7b-chat-hf`. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación de bajo rango (Low-Rank Adaptation) pensados para cargarse sobre el checkpoint original de Llama 2 Chat de 7 mil millones de parámetros mediante la librería PEFT. El repositorio tiene un tamaño de 0,0 GB, lo que sugiere que contiene únicamente los ficheros de adaptador (típicamente `adapter_model.safetensors` y `adapter_config.json`) y no los pesos completos del modelo base.

El modelo se enmarca en un contexto académico: la model card lo describe como el resultado de una "assignment" (tarea de un curso) y remite a un checkpoint de entrenamiento alojado en ModelScope, bajo el identificador `shakechen/Llama-2-7b-chat`, que debe convertirse mediante un cuaderno de la asignación antes de cargarse. Esto implica que el adaptador no es autónomo: requiere un proceso previo de conversión y el modelo base original de Meta para funcionar.

Su relevancia práctica es limitada fuera del ámbito educativo del que procede. No hay información publicada sobre el dataset de instrucciones utilizado, el número de pasos de entrenamiento, hiperparámetros del LoRA (rango, alpha, dropout) ni evaluación de capacidades. Se trata, por tanto, de un artefacto de aprendizaje más que de un modelo listo para producción, y su interés principal es documental o formativo para quienes quieran reproducir el flujo de conversión y carga de adaptadores LoRA sobre Llama 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only Llama 2 |
| Parametros totales | No disponible (el adaptador no declara su número de parámetros; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del adaptador (el modelo base Llama 2 soporta 4.096 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Tamano del repositorio | 0,0 GB |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

El adaptador emplea la técnica LoRA, que congela los pesos del modelo base e inserta matrices de descomposición de bajo rango en determinadas capas (habitualmente las proyecciones de atención y, en algunas configuraciones, las de MLP). Esto permite ajustar el comportamiento del modelo con un coste de memoria y cómputo muy inferior al de un fine-tuning completo. El modelo subyacente es Llama 2 Chat de 7B, un transformer decoder-only con normalización RMSNorm, activación SwiGLU y atención con RoPE, preentrenado por Meta y posteriormente alineado mediante RLHF para conversación.

No se dispone de información sobre el proceso de entrenamiento del adaptador: se desconoce el número de tokens de instrucciones utilizados, la composición del dataset, si se aplicó DPO o RLHF adicional, la configuración de LoRA (rango, alpha, capas objetivo, tasa de aprendizaje) o el número de épocas. La model card únicamente indica que el checkpoint de entrenamiento se aloja en ModelScope bajo el identificador `shakechen/Llama-2-7b-chat` y que debe convertirse con el cuaderno de la asignación antes de cargarse con `PeftModel.from_pretrained`. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional heredada del modelo base Llama 2 Chat 7B.
- Seguimiento de instrucciones en la medida en que el adaptador LoRA las haya reforzado, sin datos publicados que lo confirmen.
- Razonamiento básico y respuesta a preguntas, limitado por la capacidad del modelo base de 7B.
- Generación de código y matemáticas elementales, sujeto a las capacidades del checkpoint original.
- Soporte de tool calling: no documentado en el adaptador (Llama 2 Chat base no incluye formato nativo de function calling).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; el modelo base está entrenado mayoritariamente en inglés.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reproducción de un flujo académico de fine-tuning: el adaptador sirve para practicar la conversión de un checkpoint de ModelScope, la carga con PEFT y la evaluación de un LoRA sobre Llama 2, tal como describe la model card.
- Experimentación docente con LoRA: permite a estudiantes comparar el comportamiento del modelo base frente al ajustado sin necesidad de GPUs de gran memoria, ya que solo se cargan los pesos del adaptador.
- Pruebas de integración de PEFT en pipelines propios: útil para validar el código de carga (`PeftModel.from_pretrained`) y el merge de adaptadores antes de invertir en entrenamientos mayores.
- Generación de texto conversacional en prototipos internos: con el modelo base cargado en cuantización de 4 u 8 bits, puede emplearse para demostraciones de chatbot en entornos controlados.
- Evaluación comparativa de adaptadores: sirve como referencia para medir la degradación o mejora que introduce un LoRA concreto frente al checkpoint original en tareas de instrucciones.
- Estudio de licencias y trazabilidad: al derivar de Llama 2, es un caso práctico para analizar cómo se propaga la licencia llama2 a los adaptadores y qué obligaciones impone en su redistribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa muy poco espacio (el repositorio marca 0,0 GB), pero requiere cargar el modelo base Llama 2 7B completo para funcionar.
- VRAM estimada para inferencia del modelo base en FP16: aproximadamente 14 GB; en cuantización de 8 bits, unos 7-8 GB; en 4 bits, unos 4-5 GB.
- GPU recomendadas: A100 40 GB o H100 para FP16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para FP16; RTX 3090/4080 (16-24 GB) para 8 bits; RTX 3060 12 GB o similar para 4 bits.
- Cabe en GPU de consumo con cuantización: sí, en tarjetas de 8-12 GB usando 4 bits (bitsandbytes o GPTQ/AWQ si se dispone de versiones cuantizadas del base).
- Opciones de despliegue: transformers + PEFT (carga del adaptador), llama.cpp/Ollama solo si se fusiona el adaptador con el base y se convierte a GGUF, vLLM y TGI tras fusionar los pesos con `merge_and_unload`.
- Latencia y throughput: no disponibles; dependerán del hardware y del grado de cuantización del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| xtchen65472/assignment3-instruction-lora | Adaptador sobre 7B | No disponible (base 4.096) | llama2 | Hugging Face, 0 descargas | Adaptador académico, requiere conversión previa |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4.096 | llama2 | Hugging Face, ampliamente usado | Modelo base oficial de Meta |
| Adaptadores LoRA comunitarios sobre Llama 2 (p. ej. variantes de instrucciones) | Variable | 4.096 | llama2 | Hugging Face | Requieren el mismo base y PEFT; calidad variable según dataset |
| Mistral-7B-Instruct-v0.2 | 7B | 32.768 | Apache 2.0 | Hugging Face | Alternativa de código abierto con contexto mayor y licencia permisiva |

## Limitaciones y advertencias

- No es un modelo autónomo: necesita el modelo base `meta-llama/Llama-2-7b-chat-hf` y un proceso de conversión previo del checkpoint de ModelScope descrito en la model card.
- Ausencia total de documentación sobre datos de entrenamiento, hiperparámetros y evaluación, lo que impide conocer qué comportamientos ha modificado el adaptador.
- Riesgo de alucinación inherente al modelo base Llama 2 7B, agravado por la falta de evaluación del ajuste.
- Sesgos conocidos del modelo base (género, raza, religión, orientación sexual) que el adaptador no corrige y podría amplificar.
- Idiomas: sin datos; el modelo base está orientado al inglés y su rendimiento en castellano es limitado.
- Licencia llama2: el uso comercial está sujeto a la Llama 2 Community License, con restricciones para empresas de más de 700 millones de usuarios mensuales y obligaciones de atribución.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validación por parte de la comunidad.
- No apto para producción sin una evaluación exhaustiva previa y sin fusionar y validar los pesos en el pipeline de destino.

## Enlaces

- Hugging Face: https://huggingface.co/xtchen65472/assignment3-instruction-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Checkpoint de entrenamiento en ModelScope: https://modelscope.cn/models/shakechen/Llama-2-7b-chat
- Librería PEFT: https://github.com/huggingface/peft
- Licencia Llama 2: https://ai.meta.com/llama/license/
