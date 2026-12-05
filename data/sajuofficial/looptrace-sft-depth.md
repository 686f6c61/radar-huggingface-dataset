# sajuofficial/looptrace-sft-depth

## Resumen

`sft-depth` es un ajuste fino supervisado (SFT) del modelo de investigación `thinkingmachines/TML-d24-varloop-research`, publicado por el usuario `sajuofficial` en Hugging Face. El modelo se desarrolló específicamente para la competición White Circle Halo Competition, en la pista `ft-inkling` bajo el lema "Depth on demand", cuyo objetivo es el trazado de código sin cadena de pensamiento (no-CoT code tracing). Es decir, el modelo debe resolver tareas de seguimiento de ejecución de código emitiendo directamente la respuesta, sin generar razonamiento intermedio explícito.

El modelo se ha entrenado con TRL (versión 1.14.2) sobre Transformers 5.24.1 y PyTorch 2.11.0, y el repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo de pequeño tamaño. La información pública disponible es muy limitada: no se especifican parámetros, longitud de contexto, licencia ni idiomas soportados en la model card ni en los metadatos de Hugging Face.

Su relevancia es acotada: se trata de un artefacto de competición orientado a evaluar la capacidad de un modelo base de investigación para realizar trazado de código sin razonamiento explícito. No está pensado como modelo de propósito general ni cuenta con documentación de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/TML-d24-varloop-research; probablemente transformer, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license", sin concretar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `thinkingmachines/TML-d24-varloop-research` en la documentación proporcionada. El nombre del repositorio base incluye "varloop", lo que sugiere alguna variante de bucle variable o mecanismo iterativo, pero no hay confirmación técnica al respecto. El ajuste se realizó mediante SFT con TRL, sobre el framework Transformers 5.24.1 y PyTorch 2.11.0.

El entrenamiento está orientado a una tarea concreta: trazado de código sin cadena de pensamiento (no-CoT code tracing). Esto implica que el modelo se ajustó para producir directamente el resultado del seguimiento de ejecución de un fragmento de código, sin generar pasos intermedios de razonamiento. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO adicionales. La model card no documenta innovaciones técnicas destacables más allá del uso de SFT con TRL.

## Capacidades

- Trazado de código sin cadena de pensamiento (no-CoT code tracing): capacidad principal y objetivo del ajuste, orientada a la competición White Circle Halo.
- Generación de texto condicionada por instrucciones (formato chat, según el ejemplo de `pipeline` de la model card con mensajes con rol `user`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el ajuste está explícitamente orientado a evitar CoT, lo que limita el razonamiento multi-paso explícito.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; el ajuste busca precisamente prescindir de modo thinking.

## Casos de uso

- Trazado de ejecución de código en entornos de evaluación: el modelo puede emplearse para predecir el estado de variables o la salida de un fragmento de código sin generar razonamiento intermedio, lo que encaja en pipelines de verificación automática de ejecución.
- Evaluación comparativa de modelos no-CoT: sirve como referencia en experimentos que miden la capacidad de un modelo para resolver tareas de seguimiento de código sin cadena de pensamiento, gracias a su ajuste específico para esa tarea.
- Investigación en competiciones de modelos: útil como artefacto reproducible para la pista `ft-inkling` de la White Circle Halo Competition, permitiendo replicar o comparar resultados.
- Docencia y demostraciones de SFT: al estar entrenado con TRL y documentar versiones de framework, puede usarse como ejemplo didáctico de ajuste fino supervisado sobre un modelo base de investigación.
- Prototipado de asistentes de depuración de código: en un entorno controlado, podría integrarse en herramientas que muestran el resultado de la ejecución paso a paso de fragmentos pequeños, aunque sin garantías de producción.
- Experimentación con decodificación directa: adecuado para estudiar el trade-off entre latencia (sin tokens de razonamiento) y precisión en tareas de trazado de código, dado que el modelo evita el CoT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeño que probablemente cabe en GPUs de consumo, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es plausible que funcione en GPUs de consumo (RTX 3060, RTX 4090), pero no hay datos publicados.
- ¿Cabe en GPU de consumo?: probablemente sí, dado el tamaño del repositorio, aunque no confirmado.
- Opciones de despliegue: Transformers (con `pipeline` y `device_map="auto"`), según la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (ajustes SFT para trazado de código no-CoT sobre modelos base de investigación).

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan parámetros, contexto, idiomas ni licencia, lo que impide evaluar su idoneidad para producción.
- Licencia no concretada: la model card indica "licence: license" sin especificar términos, por lo que el uso comercial es incierto y requiere consulta al autor.
- Riesgo de alucinación: al ser un ajuste SFT sobre un modelo de investigación sin documentación de evaluación, no hay garantías sobre la fiabilidad del trazado de código en casos límite.
- Orientado a una tarea muy específica: el ajuste no-CoT para trazado de código limita su utilidad como modelo de propósito general.
- Sin datos de sesgos: no se han publicado análisis de sesgo ni de comportamiento en dominios sensibles.
- Sin garantías de producción: es un artefacto de competición, no un modelo validado para despliegue comercial.
- Idiomas no documentados: se desconoce si soporta castellano u otros idiomas distintos del inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sajuofficial/looptrace-sft-depth
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Writeup de la competición: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
- Repositorio TRL: https://github.com/huggingface/trl
