# Rohan0412/mdh-assistant

## Resumen

MDH Assistant es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, desarrollado por Rohan Pandey en el marco de la asignatura Senior IT Project de la Mediadesign Hochschule (MDH). Se trata de un ejercicio didáctico orientado a demostrar el flujo completo de entrenamiento con Unsloth: adaptacion LoRA, fusion de pesos y exportacion a GGUF para su uso en LM Studio o llama.cpp. El modelo resuelve una tarea acotada de asistencia conversacional en ingles y aleman, no un proposito general de produccion.

El modelo base es un transformer decoder-only de Qwen2.5 con 494.032.768 parametros (~0,5B), una familia conocida por su buen rendimiento en tareas de instruccion a escalas pequenas. El repositorio incluye el adaptador LoRA (r=16, alpha=16) y una version fusionada en cuantizacion Q8_0 GGUF, con un tamano total de 0,6 GB. La relevancia actual es principalmente educativa: sirve como referencia de como adaptar un modelo pequeno con recursos minimos y desplegarlo en hardware de consumo.

El autor declara una puntuacion de desarrollo de 10/13, sin especificar el conjunto de evaluacion ni la metrica exacta. No se dispone de informacion sobre licencia, pipeline declarado ni resultados de benchmarks estandar. Cualquier uso en produccion debe considerar estas carencias documentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA (r=16, alpha=16) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | Q8_0 (GGUF); adaptador LoRA en safetensors |
| Idiomas soportados | en, de |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo fusionado Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar y 494 millones de parametros. Sobre esa base se aplico un ajuste fino supervisado (SFT) con LoRA de rango 16 y alpha 16, utilizando la libreria Unsloth para acelerar el entrenamiento. El repositorio incluye el adaptador LoRA por separado y una version fusionada exportada a GGUF en cuantizacion Q8_0, pensada para su carga directa en LM Studio o llama.cpp.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se detalla si el ajuste se realizo sobre el modelo Instruct completo o sobre una variante. El unico dato de evaluacion es la puntuacion de desarrollo de 10/13 declarada por el autor, sin desglose de tareas ni metodologia. No se documentan innovaciones tecnicas adicionales mas alla del uso de Unsloth para el entrenamiento eficiente.

## Capacidades

- Generacion de texto conversacional en ingles y aleman, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Seguimiento de instrucciones basicas y respuestas multi-turno de corta extension.
- Capacidad limitada de razonamiento y matematicas, acotada por el tamano de 0,5B parametros del modelo base.
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card; el modelo base Qwen2.5 lo soporta, pero no se confirma que el ajuste lo preserve.
- Soporte de agentes y razonamiento multi-paso: no disponible ni documentado.
- Capacidades multilingues: limitadas a ingles y aleman segun los tags del repositorio.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Demostracion educativa de ajuste fino con LoRA: el repositorio sirve como ejemplo reproducible del flujo Unsloth + PEFT + exportacion a GGUF para estudiantes y docentes.
- Prototipado rapido de asistentes conversacionales en aleman e ingles: adecuado para validar interfaces y flujos de dialogo antes de invertir en modelos mayores.
- Despliegue en hardware de consumo: la version Q8_0 GGUF de 0,6 GB cabe en cualquier GPU moderna y en CPU, lo que permite probar asistentes en portatiles sin GPU dedicada.
- Pruebas de integracion con LM Studio y llama.cpp: util para verificar pipelines de inferencia local y comparar latencias con otros modelos pequenos.
- Generacion de respuestas breves en entornos con recursos restringidos: por ejemplo, asistentes embebidos o demos en dispositivos de bajas prestaciones.
- Comparativa de tecnicas de cuantizacion: el par adaptador LoRA + GGUF Q8_0 permite estudiar la perdida de calidad frente al modelo fusionado en precision completa.
- Base para experimentos de ajuste adicional: el adaptador puede recargarse con PEFT o Unsloth para seguir entrenando sobre dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la puntuacion de desarrollo de 10/13 declarada por el autor, sin especificar el conjunto de prueba ni la metrica.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en cuantizacion Q8_0 GGUF; en torno a 1 GB en fp16 para el modelo fusionado.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (mediante importacion del GGUF) y PEFT/Unsloth para cargar el adaptador sobre el modelo base.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera inferencia en tiempo real en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MDH Assistant (este modelo) | 494 M | no disponible | no disponible | Hugging Face (adaptador + GGUF) |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 (segun Qwen) | Hugging Face |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens (segun documentacion) | Apache 2.0 (segun documentacion) | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens (segun documentacion) | Apache 2.0 (segun documentacion) | Hugging Face |

La comparativa se limita a datos publicos de los modelos base; no hay benchmarks del MDH Assistant que permitan contrastar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Modelo de 0,5B parametros: capacidad de razonamiento, matematicas y codigo muy limitada frente a modelos de mayor tamano; riesgo elevado de respuestas incorrectas o superficiales.
- Riesgo de alucinacion alto, especialmente en dominios especializados o preguntas factuales.
- Idiomas restringidos a ingles y aleman; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido. El modelo base Qwen2.5 se distribuye bajo Apache 2.0, pero el autor no declara la licencia del ajuste.
- Documentacion incompleta: sin dataset de entrenamiento, sin metodologia de evaluacion y sin contexto declarado; dificil de auditar para produccion.
- Proyecto didactico: el propio autor lo describe como un ejercicio de ensenanza, no como un servicio oficial de la MDH.
- Sin soporte confirmado de tool calling ni de razonamiento multi-paso tras el ajuste.
- Fecha de creacion del repositorio (2026-12-08) posterior a la fecha actual de referencia; conviene verificar la integridad y vigencia de los artefactos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rohan0412/mdh-assistant
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Documentacion de PEFT: https://huggingface.co/docs/peft
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
