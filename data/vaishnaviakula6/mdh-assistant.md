# vaishnaviakula6/mdh-assistant

## Resumen

MDH Assistant es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, desarrollado por Vaishnavi Akula en el laboratorio de la asignatura Senior IT Project de la Mediadesign Hochschule (MDH). Se trata de un ejercicio didactico orientado a demostrar el flujo completo de entrenamiento con Unsloth y PEFT sobre un modelo base pequeno, no de un modelo de proposito general ni de un servicio oficial de la institucion.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-0.5B, con aproximadamente 494 millones de parametros, y anade un adaptador LoRA con rango 16 y alpha 16 entrenado mediante SFT (supervised fine-tuning). El repositorio distribuye tanto el adaptador en formato PEFT como una version fusionada y cuantizada a GGUF Q8_0 para su uso en LM Studio o llama.cpp.

Su relevancia es limitada fuera del ambito academico: con 90 descargas y un unico "like", se trata de una publicacion de portafolio. Resulta util como referencia practica de como ajustar un modelo de menos de 1.000 millones de parametros en hardware de consumo y como empaquetar el resultado en GGUF para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, segun la documentacion de Qwen) |
| Tipos de cuantizacion | GGUF Q8_0 disponible en el repo; el adaptador se puede fusionar y cuantizar a otros formatos |
| Idiomas soportados | en, de |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (modelo fusionado Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings de tipo RoPE. Sobre esa base se aplico un adaptador LoRA de rango 16 y alpha 16, entrenado con la libreria Unsloth, que optimiza el entrenamiento de adaptadores de bajo rango mediante kernels personalizados y reduccion de memoria.

El entrenamiento consistio en un SFT (supervised fine-tuning) sobre un dataset no detallado en la model card, orientado al dominio de asistencia de la propia institucion (MDH). No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El autor reporta una puntuacion de desarrollo de 13/13, aunque no se especifica la naturaleza del conjunto de evaluacion ni la metrica empleada, por lo que el dato debe interpretarse con cautela. No se describen innovaciones tecnicas adicionales mas alla del uso de Unsloth y LoRA.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Instruct.
- Ajuste especifico al dominio de asistencia de la MDH (respuestas sobre procedimientos o informacion institucional, segun el dataset de SFT no documentado).
- Soporte multilingue limitado a ingles y aleman, segun los metadatos del modelo.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio.
- Capacidad de codigo y matematicas limitada por el tamano del modelo base (0,5B), no validada en la informacion disponible.

## Casos de uso

- Demostracion academica de fine-tuning con LoRA: el repositorio sirve como ejemplo reproducible de como ajustar Qwen2.5-0.5B con Unsloth y exportar el resultado a GGUF para LM Studio.
- Asistente de FAQ institucional: dado su ajuste SFT sobre el dominio MDH, puede emplearse para responder preguntas frecuentes de la institucion en ingles o aleman, siempre con supervision humana.
- Prototipado rapido en local: al caber en cualquier GPU de consumo e incluso en CPU con la cuantizacion Q8_0, permite validar flujos conversacionales antes de escalar a modelos mayores.
- Pruebas de integracion de PEFT: util para verificar pipelines que cargan adaptadores LoRA sobre modelos base y los fusionan en produccion.
- Educacion y formacion de desarrolladores: sirve como material didactico para explicar el ciclo completo de SFT, evaluacion y empaquetado de un modelo.
- Evaluacion comparativa de tecnicas de cuantizacion: permite medir el impacto de Q8_0 frente a otros formatos en un modelo pequeno con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la puntuacion de desarrollo de 13/13 reportada por el autor, sin especificar el conjunto de prueba ni la metrica, por lo que no es comparable con benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB para los pesos (494M parametros x 2 bytes), mas overhead de contexto y activaciones.
- VRAM estimada en GGUF Q8_0: alrededor de 0,5-0,6 GB para los pesos, mas overhead.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU o CPU con llama.cpp.
- Despliegue recomendado: llama.cpp o LM Studio con el archivo GGUF Q8_0; PEFT o Unsloth para cargar el adaptador sobre el modelo base.
- vLLM y TGI son compatibles con el modelo fusionado, aunque su uso esta sobredimensionado para este tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada; en un modelo de 0,5B se espera una latencia muy baja (decenas de milisegundos por token en GPU moderna), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MDH Assistant (este modelo) | 494M | no disponible (base: 32.768) | no disponible | Hugging Face, 90 descargas |
| Qwen2.5-0.5B-Instruct (base) | 494M | 32.768 tokens | Apache 2.0 (Qwen) | Hugging Face, ampliamente usado |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1B | 2.048 tokens | Apache 2.0 | Hugging Face |

El modelo se diferencia de sus alternativas por ser un ajuste de dominio sobre Qwen2.5-0.5B, no por capacidades superiores. Frente a SmolLM2-360M o TinyLlama-1.1B, ofrece un contexto potencialmente mayor (heredado de Qwen2.5) pero carece de licencia declarada y de evaluacion publica, lo que limita su uso en produccion frente a las alternativas con licencia Apache 2.0.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del modelo ni del adaptador, lo que impide confirmar si el uso comercial esta permitido. El modelo base Qwen2.5-0.5B-Instruct es Apache 2.0, pero el ajuste no lo declara.
- Riesgo elevado de alucinacion: con 0,5B de parametros, el modelo tiene capacidad limitada para mantener coherencia factual en conversaciones largas.
- Dataset de entrenamiento no documentado: se desconoce la composicion, el tamano y la calidad de los datos de SFT, lo que impide evaluar sesgos y cobertura.
- Evaluacion no reproducible: la puntuacion 13/13 carece de contexto sobre el conjunto de prueba y la metrica.
- Cobertura idiomatica limitada a ingles y aleman; no se garantiza un rendimiento adecuado en castellano.
- Proyecto academico: el propio autor lo describe como "un ejercicio didactico, no un servicio oficial de la MDH", por lo que no debe desplegarse como asistente institucional real sin validacion adicional.
- Sin soporte documentado de tool calling ni agentes, lo que restringe su integracion en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vaishnaviakula6/mdh-assistant
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct
- Unsloth (libreria de entrenamiento): https://github.com/unslothai/unsloth
- PEFT (libreria de adaptadores): https://github.com/huggingface/peft
- llama.cpp (inferencia GGUF): https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
- Documentacion de Qwen2.5: https://qwen.readthedocs.io
