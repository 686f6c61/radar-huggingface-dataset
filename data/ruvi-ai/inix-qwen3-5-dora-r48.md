# RuVI-AI/inix-qwen3.5-dora-r48

## Resumen

inix-qwen3.5-dora-r48 es un ajuste fino (fine-tune) del modelo base Qwen3.5-4B, publicado por el usuario RuVI-AI en Hugging Face. Se trata de un modelo derivado obtenido mediante SFT (supervised fine-tuning) sobre el checkpoint de Unsloth, utilizando la librería TRL y la técnica DoRA (weight-decomposed low-rank adaptation, indicada por el sufijo "dora" y el rango "r48" del nombre). El resultado es un modelo de aproximadamente 4.000 millones de parámetros empaquetado en formato safetensors, con un repositorio de 4,3 GB.

El modelo hereda la arquitectura y las capacidades del Qwen3.5-4B original, pero incorpora un ajuste adicional orientado a tareas de instrucción. La model card es mínima: no documenta el dataset de entrenamiento, el número de pasos, la composición de los datos ni los hiperparámetros del adaptador, más allá de las versiones de framework empleadas (TRL 1.15.0, Transformers 5.17.0, PyTorch 2.11.0, Datasets 4.8.5, Tokenizers 0.23.3).

Su relevancia es limitada por ahora: cuenta con 0 descargas y 0 likes, y no incluye licencia declarada de forma explícita (el campo aparece como "license" sin valor concreto), lo que condiciona su uso en producción. Resulta útil como ejemplo de pipeline de ajuste con Unsloth + TRL + DoRA sobre un modelo Qwen de 4B, más que como modelo listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B); no se detalla en la model card |
| Parametros totales | ~4.000 millones (derivado de Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el campo "licence" figura como "license" sin valor) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-4B, un checkpoint de Qwen3.5 de 4B parámetros distribuido por Unsloth para facilitar el ajuste eficiente. Sobre esa base se aplicó un fine-tune supervisado (SFT) mediante TRL, según declara la model card. El sufijo "dora-r48" sugiere el uso de DoRA con rango 48, aunque la model card no confirma explícitamente la configuración del adaptador ni si los pesos publicados son el adaptador fusionado o el modelo completo.

No se documenta el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF/DPO ni innovaciones técnicas adicionales. Las únicas referencias técnicas son las versiones de framework: TRL 1.15.0, Transformers 5.17.0, PyTorch 2.11.0, Datasets 4.8.5 y Tokenizers 0.23.3. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Generación de texto conversacional multi-turno, según el ejemplo de `pipeline` incluido en la model card.
- Razonamiento e instrucciones generales, heredadas del modelo base Qwen3.5-4B (no verificadas en esta ficha).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales: el modelo puede emplearse con `transformers.pipeline` para generar respuestas a preguntas abiertas, como muestra el snippet de la model card, lo que facilita pruebas rápidas en local.
- Experimentación con pipelines de ajuste DoRA: sirve como referencia práctica para reproducir un flujo Unsloth + TRL + SFT sobre un modelo Qwen de 4B, útil en investigación de fine-tuning eficiente.
- Generación de texto en entornos con recursos limitados: al tratarse de un modelo de ~4B en safetensors de 4,3 GB, puede cargarse en GPUs de consumo con cuantización adecuada (aunque no se publican GGUF).
- Evaluación comparativa de fine-tunes: puede usarse como punto de partida para medir el impacto de un ajuste SFT frente al Qwen3.5-4B base en tareas concretas.
- Base para nuevos ajustes: al ser un checkpoint intermedio, puede servir como inicialización para experimentos posteriores de SFT o preferencia.
- Docencia y demostraciones: su tamaño moderado y su integración con `transformers` lo hacen apto para talleres sobre fine-tuning y despliegue de LLM pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño (~4B parámetros), en FP16 requeriría aproximadamente 8-9 GB, y en cuantización de 4 bits en torno a 3-4 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en RTX 3090/4090 (24 GB) en FP16 y en GPUs de 8-12 GB con cuantización.
- Cabe en GPU de consumo: probablemente sí en RTX 3060 12 GB o superiores con cuantización, aunque no hay confirmación oficial.
- Opciones de despliegue: `transformers` (confirmado por la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RuVI-AI/inix-qwen3.5-dora-r48 | ~4B | no disponible | no disponible | Hugging Face (0 descargas) |
| unsloth/Qwen3.5-4B (base) | ~4B | no disponible | no disponible | Hugging Face |
| Qwen3.5-4B (original) | ~4B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card es mínima: no documenta dataset, hiperparámetros, evaluación ni procedencia de los datos de entrenamiento, lo que impide auditar sesgos o calidad.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; no se han publicado evaluaciones que lo cuantifiquen.
- Licencia no declarada de forma explícita: el campo figura como "license" sin valor, lo que impide confirmar si se permite uso comercial.
- Idiomas y contexto no declarados: no se puede garantizar soporte multilingüe ni una ventana de contexto concreta.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin trabajo adicional.
- Modelo con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- El nombre sugiere DoRA r48, pero no se confirma si los pesos son el adaptador fusionado o el modelo completo; conviene verificar antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RuVI-AI/inix-qwen3.5-dora-r48
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio TRL: https://github.com/huggingface/trl
