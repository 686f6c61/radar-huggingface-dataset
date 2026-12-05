# sajuofficial/looptrace-sft-run2

## Resumen

Looptrace-sft-run2 es un ajuste fino por supervisión (SFT) del modelo base `thinkingmachines/TML-d24-varloop-research`, publicado por el usuario sajuofficial en Hugging Face. El modelo se ha entrenado con la librería TRL de Hugging Face y está orientado a una tarea muy específica: el trazado de código sin cadena de pensamiento (no-CoT code tracing), en el contexto de la competición White Circle Halo Competition, pista ft-inkling ("Depth on demand").

El modelo no es un asistente generalista: es un artefacto de investigación ligado a una competición concreta, con un tamaño de repositorio de aproximadamente 0,1 GB, lo que sugiere un modelo de escala reducida (probablemente un modelo de investigación de la familia TML de Thinking Machines Lab). No se dispone de información pública sobre arquitectura, número de parámetros, longitud de contexto ni composición del dataset de entrenamiento.

Su relevancia es limitada fuera del contexto de la competición: sirve como ejemplo de ajuste fino SFT sobre un modelo base de investigación para una tarea de razonamiento estructurado sobre código, y como referencia para quienes exploren técnicas de destilación de trazas o evaluación de modelos en tareas de ejecución simbólica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/TML-d24-varloop-research, familia TML de investigación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por SFT (supervised fine-tuning) del checkpoint `thinkingmachines/TML-d24-varloop-research`, realizado con TRL 1.14.2, Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1 y Tokenizers 0.23.1. La model card no detalla la arquitectura del modelo base ni el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales.

La tarea objetivo es el trazado de código sin cadena de pensamiento (no-CoT code tracing): el modelo debe producir la traza de ejecución de un fragmento de código sin generar razonamiento intermedio explícito. Esto encaja con la pista "Depth on demand" de la competición Halo, que probablemente evalúa la capacidad de un modelo de razonar sobre código de forma directa y verificable. No se han publicado detalles sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de texto y razonamiento sobre código en el dominio específico del trazado de ejecución (code tracing).
- Ejecución simbólica de fragmentos de código sin cadena de pensamiento explícita (no-CoT), orientada a producir trazas de ejecución.
- Ajuste fino supervisado sobre un modelo base de investigación, lo que sugiere capacidad de seguir instrucciones en el formato del dataset de entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación de técnicas de destilación de trazas: el modelo sirve como referencia para comparar cómo un SFT sobre un modelo de investigación afecta a la capacidad de producir trazas de ejecución correctas sin razonamiento intermedio.
- Investigación en razonamiento sobre código: útil para estudiar si un modelo puede predecir el resultado de la ejecución de un fragmento de código sin generar pasos intermedios, un problema relevante en verificación formal y testing automático.
- Reproducción de experimentos de competición: permite reproducir y auditar los resultados de la pista ft-inkling de la White Circle Halo Competition.
- Generación de trazas para depuración: en un pipeline de análisis estático, el modelo podría generar trazas esperadas para comparar con la ejecución real y detectar discrepancias.
- Enseñanza de ejecución simbólica: como material didáctico para ilustrar cómo un modelo ajustado puede aproximar la semántica operacional de un lenguaje.
- Baseline para fine-tuning posterior: sirve como punto de partida para experimentos de SFT sobre el mismo modelo base en tareas relacionadas de razonamiento sobre código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,1 GB) sugiere un modelo de escala reducida que probablemente cabe en GPU de consumo, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? Probablemente sí, dado el tamaño del repositorio, pero no confirmado.
- Opciones de despliegue: transformers (pipeline de text-generation), TRL; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la misma categoría (ajustes SFT de investigación para code tracing no-CoT sobre la familia TML) a partir de la información proporcionada.

## Limitaciones y advertencias

- La licencia no está especificada de forma clara ("licence: license"), lo que impide confirmar si se permite uso comercial.
- Modelo de investigación ligado a una competición concreta; su generalización fuera del dominio del code tracing no está demostrada.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma.
- El modelo base es un checkpoint de investigación (`TML-d24-varloop-research`), lo que implica que puede tener comportamientos no documentados y no aptos para producción.
- El ejemplo de quick start de la model card contiene un placeholder `model="None"`, lo que indica que la documentación no está completamente pulida.
- No se han publicado evaluaciones independientes ni benchmarks que respalden su rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sajuofficial/looptrace-sft-run2
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Writeup de la competición: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
- Repositorio TRL: https://github.com/huggingface/trl
