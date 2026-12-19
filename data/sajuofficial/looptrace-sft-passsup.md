# sajuofficial/looptrace-sft-passsup

## Resumen

`sajuofficial/looptrace-sft-passsup` es un ajuste fino por supervisión (SFT) del modelo base `thinkingmachines/TML-d24-varloop-research`, desarrollado por el usuario `sajuofficial` para la competición White Circle Halo (pista ft-inkling, "Readable is not causal"). El objetivo declarado es el trazado de código sin cadena de pensamiento (no-CoT code tracing), es decir, predecir el resultado de la ejecución de un fragmento de código sin generar pasos intermedios de razonamiento explícitos.

El modelo se entrenó con TRL 1.14.2 sobre Transformers 5.24.1 y PyTorch 2.11.0+cu130, y se publica en formato safetensors bajo licencia Apache 2.0. El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo de pequeño tamaño, aunque no se especifican parámetros totales ni longitud de contexto en la información disponible. Su relevancia es acotada: se trata de un artefacto de competición e investigación, no de un modelo de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: `thinkingmachines/TML-d24-varloop-research`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | ~0,1 GB |
| Libreria | transformers |
| Framework de entrenamiento | TRL 1.14.2 (SFT) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base `thinkingmachines/TML-d24-varloop-research` en la información proporcionada. El nombre del modelo base sugiere un diseño orientado a bucles variables ("varloop"), pero no se confirma en la documentación disponible.

El ajuste se realizó mediante SFT (supervised fine-tuning) con TRL, según la model card. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del ajuste más allá del objetivo declarado de trazado de código sin CoT.

## Capacidades

- Trazado de código sin cadena de pensamiento (no-CoT code tracing): el modelo está ajustado específicamente para predecir resultados de ejecución de código sin generar pasos intermedios de razonamiento.
- Generación de texto: heredada del modelo base mediante el pipeline `text-generation` de Transformers.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el ajuste está orientado explícitamente a evitar el razonamiento explícito.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de trazado de código sin CoT: el modelo se usaría para predecir el resultado de ejecutar fragmentos de código sin generar pasos intermedios, como banco de pruebas para investigar si un modelo puede razonar de forma implícita sobre la ejecución.
- Investigación en competiciones de IA: sirve como artefacto de referencia en la pista ft-inkling de la White Circle Halo Competition para comparar enfoques de SFT frente a otros métodos.
- Experimentos de reproducibilidad: al publicarse con versiones concretas de TRL, Transformers y PyTorch, permite reproducir el entrenamiento y analizar la sensibilidad a hiperparámetros.
- Análisis de la relación entre "legibilidad" y causalidad: el modelo puede usarse para estudiar si las representaciones internas capturan la causalidad de la ejecución aunque la salida no la explicite.
- Base para ajustes posteriores: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para experimentos de SFT adicionales en tareas de trazado de código.
- Docencia e investigación académica: útil en cursos o proyectos sobre interpretabilidad y razonamiento implícito en modelos de lenguaje pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa ~0,1 GB en safetensors, lo que sugiere que el modelo cabe en GPU consumer de gama media o incluso en CPU, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: probablemente sí dado el tamaño del repositorio, pero no confirmado.
- Opciones de despliegue: pipeline `text-generation` de Transformers con `device_map="auto"`; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la información proporcionada; el modelo base `thinkingmachines/TML-d24-varloop-research` es el único punto de referencia documentado, y no se dispone de sus especificaciones ni de benchmarks para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de competición e investigación: no está pensado para uso en producción ni para tareas generales.
- Sin datos de benchmarks ni de evaluación: no hay evidencia publicada de su rendimiento fuera del contexto de la competición.
- Sin información sobre sesgos, idiomas soportados ni calidad multilingüe.
- Riesgo de alucinación: no evaluado; al ser un modelo pequeño ajustado con SFT, es esperable que genere resultados incorrectos en código fuera de la distribución de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no reflejadas en la información disponible; conviene verificar la licencia de `thinkingmachines/TML-d24-varloop-research`.
- Longitud de contexto desconocida: limita el tamaño de los fragmentos de código que puede procesar.
- Sin cuantizaciones publicadas: el despliegue en entornos con recursos limitados requeriría generar cuantizaciones propias.
- El ejemplo de la model card usa `model="None"`, lo que indica que la documentación de uso rápido está incompleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sajuofficial/looptrace-sft-passsup
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Writeup de la competición: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
- Repositorio TRL: https://github.com/huggingface/trl
