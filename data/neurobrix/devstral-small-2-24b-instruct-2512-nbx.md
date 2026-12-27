# Neurobrix/Devstral-Small-2-24B-Instruct-2512-nbx

## Resumen

Devstral-Small-2-24B-Instruct-2512-nbx es una conversión y redistribución del modelo mistralai/Devstral-Small-2-24B-Instruct-2512 publicada por Neurobrix, orientada a inferencia local sobre GPUs mediante el runtime Triton de la propia librería neurobrix (formato de pesos «nbx»). El modelo base es un LLM de 24 000 millones de parámetros desarrollado por Mistral AI y especializado en tareas de agentes de código: ejecución de comandos, edición de repositorios y razonamiento multi-paso dentro de entornos de desarrollo.

La relevancia de esta variante no está en el modelo en sí (que ya existe en Hugging Face en formato estándar), sino en el empaquetado: Neurobrix distribuye los pesos en su formato propietario nbx con kernels Triton para ejecución local, lo que afecta a las opciones de despliegue y a las herramientas compatibles. El repositorio ocupa 144,2 GB, coherente con pesos en precisión alta (BF16/FP16) más artefactos de cuantización.

Se trata de un repositorio con acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia declarada es Apache 2.0, heredada del modelo base, aunque el uso está condicionado a las cláusulas del acceso gated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Mistral); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 24 000 millones (24B, segun el nombre del modelo y el modelo base) |
| Parametros activos | No aplica: no es un modelo MoE segun la informacion disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el repo de 144,2 GB sugiere pesos en precision alta; no se detallan variantes cuantizadas) |
| Idiomas soportados | No disponible (no se listan idiomas en la model card) |
| Licencia | Apache 2.0 (acceso gated) |
| Formato de pesos | nbx (formato Neurobrix con kernels Triton); no se indica disponibilidad de safetensors o GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base, Devstral-Small-2-24B-Instruct-2512, es un transformer decoder-only de Mistral AI de 24 000 millones de parámetros, afinado para tareas de agentes de software («instruct», con fecha de corte 2512 en el nombre). La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La variante nbx es una conversión de pesos y runtime: Neurobrix vuelca los pesos del modelo base a su formato nbx y los ejecuta con kernels Triton para inferencia local. No se documentan cambios en la arquitectura, el tokenizador ni los pesos respecto al modelo base; la model card no describe innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). Al ser un «finetune» declarado del base_model, las diferencias de rendimiento frente al original deberían ser nulas, pero no se aportan benchmarks que lo verifiquen.

## Capacidades

- Generación de texto y razonamiento en el contexto de tareas de programación y agentes.
- Generación y edición de código en repositorios, orientada a flujos tipo agente (Devstral): el modelo base está diseñado para iterar sobre bases de código reales.
- Ejecución de instrucciones multi-paso, coherente con el uso en agentes de desarrollo de software.
- Modo instruct: sigue instrucciones del usuario en formato conversacional.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles; el pipeline declarado es text-generation.
- Etiquetas think: la información disponible no menciona modo de razonamiento explícito.

## Casos de uso

- Agente de codigo en IDE: integración en asistentes tipo Continue, Cline o similares para leer el repositorio, proponer parches y ejecutar comandos, aprovechando el ajuste del modelo base para tareas agenticas de programación.
- Automatizacion de tareas de mantenimiento de software: refactorizaciones, actualizaciones de dependencias y corrección de tests ejecutadas por el modelo paso a paso dentro de un sandbox.
- Inferencia local en estaciones de trabajo con GPU: el paquete nbx con kernels Triton está pensado para ejecutar el modelo fuera de la nube, útil en entornos con requisitos de confidencialidad del código.
- Pipelines de revisión de codigo: generación de comentarios de revisión y detección de errores en pull requests, con el modelo como componente textual en un servicio interno.
- Prototipado de herramientas de desarrollo: por su licencia Apache 2.0 (sujeta al gating), puede integrarse como componente de producto interno sin obligación de abrir el código, previa revisión legal.
- Investigacion sobre runtimes de inferencia: comparar el rendimiento del runtime Triton de Neurobrix con vLLM o llama.cpp usando los mismos pesos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, SWE-bench ni comparativas frente a otros modelos, ni datos de latencia o throughput del runtime nbx.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia general para 24B en BF16, el peso bruto ronda los 48 GB, por lo que no cabe en GPUs consumer de 24 GB sin cuantización; esta cifra es una estimación estándar y no un dato de la model card.
- GPU recomendadas: no disponible. El uso de Triton implica GPUs NVIDIA, pero no se especifican modelos concretos (A100, H100, RTX 4090).
- Cabe en GPU consumer: no disponible; con 144,2 GB de repo no se distribuye ninguna variante cuantizada en este repositorio.
- Opciones de despliegue: librería neurobrix (runtime con kernels Triton). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato nbx no es estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Devstral-Small-2-24B-Instruct-2512-nbx (este) | 24B | No disponible | Apache 2.0 (gated) | nbx (Neurobrix/Triton); acceso restringido |
| mistralai/Devstral-Small-2-24B-Instruct-2512 | 24B | No disponible | Apache 2.0 | Pesos estándar de Hugging Face; disponible públicamente |
| Otros modelos agenticos de codigo de tamano 20-30B | No disponible | No disponible | No disponible | No disponible: no se proporciona información de terceros |

El único comparable claro es el propio modelo base, que ofrece los mismos pesos en formato estándar sin gating, lo que reduce la dependencia del runtime propietario. Comparativas de rendimiento con otros modelos no están disponibles.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones antes de descargar; automatizaciones de CI o descargas masivas deben gestionar el token de Hugging Face.
- Formato propietario: los pesos en nbx solo se usan con la librería neurobrix; no hay en este repositorio versiones GGUF o safetensors listas para vLLM, llama.cpp u Ollama.
- Licencia: Apache 2.0 en apariencia permisiva, pero las condiciones del gating pueden imponer obligaciones adicionales; revisar la licencia y los términos de acceso antes de uso comercial.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto, datos críticos para desplegar en producción.
- Riesgo de alucinacion: como cualquier LLM, puede generar código incorrecto o explicaciones inventadas; en flujos agenticos con ejecución de comandos conviene validar en sandbox.
- Sesgos conocidos: no documentados en la información disponible.
- Sin benchmarks: no hay evidencia publicada en esta ficha de que el runtime nbx conserve el rendimiento numérico del modelo base; su rendimiento estará condicionado por la implementación de los kernels Triton.
- Tamaño del repo: 144,2 GB de descarga, con requisitos de almacenamiento y ancho de banda elevados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Neurobrix/Devstral-Small-2-24B-Instruct-2512-nbx
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
