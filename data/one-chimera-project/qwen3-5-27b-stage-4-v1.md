# one-chimera-project/Qwen3.5-27B-Stage-4-v1

## Resumen

Qwen3.5-27B-Stage-4-v1 es un ajuste fino (SFT) del modelo base unsloth/Qwen3.5-27B, publicado por el usuario one-chimera-project en Hugging Face. El entrenamiento se realizó con TRL (versión 1.20.0) sobre hardware rtx-pro-6000 a través de Hugging Face Jobs, y se trata de la cuarta etapa ("Stage 4") de una serie de fine-tunings del mismo autor. El repositorio ocupa 8,4 GB y se distribuye en formato safetensors compatible con la librería transformers.

El modelo hereda la arquitectura, el tamaño (27B parámetros) y la ventana de contexto del Qwen3.5-27B original de Unsloth, aunque la model card no detalla ninguno de estos datos. Su relevancia es limitada: se trata de un experimento de ajuste supervisado con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni documentación sobre el dataset de entrenamiento. Es útil como referencia para quienes sigan la serie de fine-tunings de este autor o quieran reproducir el pipeline de TRL + HF Jobs, pero no hay evidencia publicada de mejoras sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen3.5-27B; no se detalla en la model card) |
| Parametros totales | 27B (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card contiene el campo `licence: license`, sin especificar términos) |
| Formato de pesos | safetensors (repositorio de 8,4 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; únicamente indica que deriva de unsloth/Qwen3.5-27B mediante un ajuste fino supervisado (SFT) con TRL 1.20.0 sobre Transformers 5.27.1, PyTorch 2.11.0+cu128, Datasets 5.2.0 y Tokenizers 0.23.3. El entrenamiento se ejecutó en hardware rtx-pro-6000 mediante Hugging Face Jobs.

No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo etapas previas de RLHF/DPO ni ninguna innovación técnica (decodificación especulativa, atención lineal, etc.). El nombre "Stage-4" sugiere que forma parte de una secuencia de ajustes, pero no hay documentación pública de las etapas anteriores ni de los objetivos de cada una.

## Capacidades

- Generación de texto conversacional (el ejemplo de la model card usa `pipeline("text-generation")` con mensajes en formato chat).
- Capacidades heredadas de Qwen3.5-27B: no documentadas en la model card; se asumen las del modelo base, pero no hay confirmación explícita.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Evaluación de pipelines de SFT con TRL: el modelo sirve como ejemplo reproducible de un ajuste fino ejecutado con Hugging Face Jobs y TRL 1.20.0, útil para validar configuraciones de entrenamiento antes de escalar a datasets propios.
- Investigación sobre fine-tunings incrementales: al tratarse de una "Stage 4", puede emplearse para estudiar cómo evoluciona el comportamiento del modelo a lo largo de etapas sucesivas de SFT, comparando con las etapas anteriores si el autor las publica.
- Generación de texto conversacional en prototipos: el snippet de la model card muestra uso directo con `transformers.pipeline` y `device_map="auto"`, adecuado para pruebas rápidas en entornos con GPU.
- Punto de partida para ajustes adicionales: al estar en safetensors y ser compatible con transformers, puede cargarse como base para nuevos fine-tunings con TRL o Unsloth.
- Benchmarking de modelos de 27B: útil como referencia en comparativas internas frente a Qwen3.5-27B original y otros fine-tunings de la misma familia.
- Docencia y demostraciones de SFT: por su documentación mínima y su tamaño manejable en GPUs profesionales (rtx-pro-6000), sirve para ilustrar el flujo completo de publicación de un modelo ajustado en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por el tamaño del repositorio (8,4 GB en safetensors) y los 27B parámetros indicados en el nombre, se requeriría cuantización para caber en GPUs de consumo, pero no hay datos oficiales.
- GPU recomendadas: el entrenamiento se realizó en rtx-pro-6000; no se indican GPUs de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: compatible con transformers (según la model card); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-27B-Stage-4-v1 | 27B (según nombre) | no disponible | no disponible | Hugging Face, 0 descargas |
| unsloth/Qwen3.5-27B (base) | 27B (según nombre) | no disponible | no disponible | Hugging Face |
| Otros fine-tunings de Qwen3.5-27B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluación, por lo que no es posible valorar su calidad frente al modelo base.
- Riesgo de alucinación: no evaluado; al ser un SFT sin benchmarks publicados, no hay evidencia de mejora o degradación respecto a Qwen3.5-27B.
- La licencia no está especificada (el campo `licence: license` no define términos), lo que impide confirmar si el uso comercial está permitido.
- No se indican idiomas soportados ni longitud de contexto; no se debe asumir que herede las capacidades del modelo base sin verificación.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- No hay información sobre el dataset de entrenamiento ni sobre las etapas previas de la serie "Stage", lo que dificulta la reproducibilidad.
- Para producción se recomienda validar el modelo frente al base con un conjunto de evaluación propio antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/one-chimera-project/Qwen3.5-27B-Stage-4-v1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-27B
- Repositorio TRL: https://github.com/huggingface/trl
