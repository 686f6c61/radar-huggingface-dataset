# Rohan0412/mdh-assistant

## Resumen

MDH Assistant es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, desarrollado por Rohan Pandey en el laboratorio de la asignatura Senior IT Project de la Mediadesign Hochschule (MDH). Se trata de un ejercicio didactico, no de un servicio oficial de la institucion, orientado a demostrar el flujo completo de entrenamiento con Unsloth y el despliegue de adaptadores PEFT y pesos cuantizados en formato GGUF.

El modelo parte de la arquitectura Qwen2.5 de 0,5 mil millones de parametros, un transformer decoder-only con atencion de causalidad estandar y ventana de contexto de 32.768 tokens en su version original. El ajuste se realizo con LoRA de rango 16 y alpha 16 sobre el modelo base, con el objetivo de especializar al asistente en un dominio concreto de la asignatura mediante SFT (supervised fine-tuning).

Su relevancia practica es limitada: se publica como material docente y de demostracion tecnica, con cero descargas y un unico like en el momento de la consulta. Resulta util como referencia de como adaptar un modelo pequeno con Unsloth y exportarlo a GGUF para su uso en LM Studio o llama.cpp, pero no esta pensado para produccion ni para tareas generales de alta exigencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste LoRA sobre el modelo base |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | GGUF Q8_0 publicado; el resto de cuantizaciones no disponibles |
| Idiomas soportados | en, de |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo fusionado en Q8_0) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros con atencion causal estandar, normalizacion RMSNorm y activacion SwiGLU. Sobre el se aplico un adaptador LoRA con rango 16 y alpha 16, entrenado mediante SFT (supervised fine-tuning) en el entorno de Unsloth, una libreria que optimiza el entrenamiento de modelos pequenos reduciendo el uso de memoria y acelerando el paso de gradiente.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. El autor publica un `trainer_state.json` con el registro de entrenamiento, pero su contenido no se detalla en la model card. La innovacion tecnica destacable es el propio flujo: adaptador LoRA exportable y modelo fusionado en GGUF Q8_0 para inferencia local en LM Studio o llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles y aleman, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones de complejidad baja, limitado por el tamano del modelo.
- Generacion de codigo sencillo y resolucion de problemas matematicos elementales, con fiabilidad limitada.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explicita; el modelo base no esta optimizado para ello.
- Capacidades multilingues limitadas a ingles y aleman segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Demostracion docente de ajuste fino: el modelo sirve como ejemplo completo del flujo LoRA + Unsloth + exportacion GGUF para cursos de ingenieria de IA, permitiendo a los alumnos reproducir el pipeline con recursos minimos.
- Asistente conversacional de dominio restringido: puede desplegarse en LM Studio o llama.cpp como chatbot de demostracion para un conjunto cerrado de preguntas sobre la asignatura, con contexto limitado y sin garantias de produccion.
- Pruebas de integracion de PEFT: util para validar como cargar un adaptador LoRA sobre Qwen2.5-0.5B-Instruct con la libreria PEFT o Unsloth antes de escalar a modelos mayores.
- Evaluacion comparativa de cuantizaciones: el peso GGUF Q8_0 permite medir latencia y calidad en hardware de consumo frente al modelo base sin cuantizar.
- Prototipado rapido de chatbots en aleman e ingles: adecuado para validar interfaces de usuario y flujos de conversacion antes de invertir en un modelo mayor.
- Entrenamiento de modelos pequenos en hardware modesto: sirve como caso de referencia para equipos que quieran repetir el proceso con sus propios datos y un presupuesto de GPU reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es el "Dev score: 9/13" mencionado en la model card, que corresponde a una prueba interna del autor sin detalle sobre las tareas evaluadas ni la metodologia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en cuantizacion Q8_0 para el modelo fusionado, y en torno a 1-1,5 GB en FP16 para el modelo base mas el adaptador.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; tambien es viable en CPU mediante llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 Ti, RTX 3050, RTX 4090, etc.) e incluso en equipos integrados con suficiente RAM.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (previa conversion), y PEFT o Unsloth para cargar el adaptador sobre el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MDH Assistant | 494 M | no disponible (base: 32.768) | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| SmolLM2-360M-Instruct | 360 M | 8.192 | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para MDH Assistant. Frente al modelo base, la unica diferencia documentada es el ajuste LoRA y el "Dev score" interno de 9/13, sin benchmark publico que permita una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo de 0,5 mil millones de parametros: capacidad de razonamiento, codigo y matematicas muy limitada en comparacion con modelos de mayor tamano.
- Riesgo elevado de alucinacion en preguntas abiertas o fuera del dominio de entrenamiento.
- Idiomas soportados restringidos a ingles y aleman; el rendimiento en castellano no esta garantizado.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor y al modelo base.
- Es un ejercicio docente, no un servicio oficial de la MDH; el autor lo declara explicitamente.
- Sin datos publicos de evaluacion estandarizada ni de sesgos conocidos.
- El adaptador LoRA requiere cargar el modelo base; el GGUF Q8_0 es la opcion mas sencilla para inferencia local.
- Contexto efectivo no documentado en la model card; conviene asumir el del modelo base y validar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rohan0412/mdh-assistant
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
