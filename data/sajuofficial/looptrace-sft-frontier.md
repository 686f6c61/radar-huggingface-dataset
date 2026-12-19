# sajuofficial/looptrace-sft-frontier

## Resumen

sft-frontier es un ajuste fino por supervisión (SFT) del modelo base `thinkingmachines/TML-d24-varloop-research`, publicado por el usuario sajuofficial. Se trata de un checkpoint experimental orientado a una tarea muy concreta: el trazado de código sin cadena de pensamiento (no-CoT code tracing), es decir, predecir la traza de ejecución de un fragmento de código sin generar pasos intermedios de razonamiento explícitos. El modelo fue desarrollado para la competición White Circle Halo (track ft-inkling, con el lema "Readable is not causal").

El modelo se distribuye en formato safetensors dentro de la librería Transformers, con un tamaño de repositorio de 0,1 GB, lo que sugiere un modelo de escala reducida. No se han publicado en la información disponible ni el número de parámetros, ni la longitud de contexto, ni los idiomas soportados, ni resultados de benchmarks. Su relevancia es acotada: sirve como artefacto de investigación y demostración para evaluar si un ajuste SFT puede inducir capacidad de trazado causal de código sin razonamiento explícito.

El entrenamiento se realizó con TRL 1.14.2 sobre Transformers 5.24.1 y PyTorch 2.11.0, y el modelo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/TML-d24-varloop-research) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura del modelo no está documentada en la información disponible. El checkpoint deriva del modelo base `thinkingmachines/TML-d24-varloop-research`, del que no se detallan ni el tipo de arquitectura (transformer, MoE, SSM o híbrida) ni el número de parámetros. El nombre del base sugiere un diseño orientado a bucles variables ("varloop"), pero no se aporta confirmación técnica en la model card.

El procedimiento de entrenamiento es un ajuste fino supervisado (SFT) ejecutado con TRL 1.14.2, Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1 y Tokenizers 0.23.1. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas adicionales de RLHF o DPO. La model card tampoco describe innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva mediante la librería Transformers y el pipeline `text-generation`.
- Trazado de código sin cadena de pensamiento (no-CoT code tracing), tarea objetivo del ajuste fino.
- Razonamiento sobre ejecución de programas sin pasos intermedios explícitos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre razonamiento causal en código: el modelo permite estudiar si un ajuste SFT puede inducir trazas de ejecución correctas sin generar cadena de pensamiento, comparando sus salidas con las de modelos que sí razonan explícitamente.
- Evaluación de competición y reproducción de resultados: sirve para reproducir los experimentos del track ft-inkling de la White Circle Halo Competition y verificar las conclusiones del writeup asociado.
- Análisis estático asistido de fragmentos pequeños: puede emplearse para predecir el estado final de variables en funciones cortas, siempre que el tamaño del modelo y el contexto lo permitan (no confirmado).
- Docencia y formación en interpretabilidad: útil como ejemplo práctico de ajuste SFT con TRL sobre un modelo base de investigación.
- Prototipado de pipelines de verificación de código: integrable en scripts que comparen la traza predicha con la ejecución real para detectar discrepancias.
- Base para experimentos de destilación: al ser un checkpoint pequeño (0,1 GB), puede servir como punto de partida para estudiar la transferencia de capacidades de trazado a modelos de menor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,1 GB) sugiere que el modelo cabe en GPU de consumo, pero no se confirma el número de parámetros ni la precisión de los pesos.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del checkpoint, aunque no está confirmado.
- Opciones de despliegue: Transformers con `pipeline("text-generation", device_map="auto")`; vLLM, llama.cpp, Ollama y TGI no están documentados para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no evaluado; al ser un ajuste SFT sobre una tarea de trazado de código, las salidas pueden ser plausibles pero incorrectas sin que el modelo genere pasos de verificación.
- Limitaciones de contexto o idioma: no disponibles; no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base puede tener condiciones adicionales no reflejadas en esta ficha.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, no presenta pipeline declarado y su model card no documenta métricas de calidad; no se recomienda su uso en producción sin una evaluación propia.
- La model card incluye un ejemplo de código con `model="None"`, lo que indica que el fragmento no está listo para ejecutarse tal cual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sajuofficial/looptrace-sft-frontier
- Writeup de la competición: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Repositorio TRL: https://github.com/huggingface/trl
