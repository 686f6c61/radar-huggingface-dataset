# qalduaij/lolo_Q8y_Dialect_v3_31B

## Resumen

lolo_Q8y_Dialect_v3_31B es un ajuste fino (fine-tuning) del modelo Gemma 4 31B de Google, desarrollado por Qusai Al-duaij (qalduaij) como parte de la familia de modelos "lolo" orientada al dialecto kuwaití. El modelo se presenta como el primero especializado en preservar y documentar el dialecto kuwaití auténtico, su patrimonio marítimo y social, y en la redacción de guiones radiofónicos, televisivos y dramáticos en dicho dialecto. Es relevante para la comunidad arabófona porque aborda una tarea de nicho escasamente cubierta: la generación de texto dialectal kuwaití con fidelidad fonológica y léxica, evitando la contaminación con otros dialectos árabes.

Arquitectura basada en Gemma 4 31B Dense, con 31.273.088.876 parámetros totales según los pesos en safetensors. El ajuste se realizó mediante LoRA con r=64 y alpha=128 sobre el modelo base unsloth/gemma-4-31B-it. El repositorio distribuye pesos en formato GGUF (librería gguf) y safetensors, con un tamaño total de 115,9 GB. Soporta árabe e inglés, y se distribuye bajo licencia Apache 2.0.

El modelo está pensado para producción de contenido en medios de comunicación kuwaitíes: narración continua en voz de presentador o narrador, sin instrucciones de dirección incrustadas, lo que facilita su integración en pipelines de TTS para estudio. El autor declara que se trata de un esfuerzo individual y que el modelo sigue en desarrollo, por lo que no debe asumirse un rendimiento perfecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 31B Dense) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye pesos GGUF; niveles concretos no disponibles) |
| Idiomas soportados | ar, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de unsloth/gemma-4-31B-it, un transformer denso de 31B parámetros. Sobre esa base se aplicó un ajuste fino con LoRA de rango 64 y alpha 128, orientado a especializar el modelo en el dialecto kuwaití y en la redacción de guiones de radiodifusión y drama. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las cifras que se indican a continuación.

El corpus de entrenamiento declarado incluye 2.368 entradas léxicas verificadas, estudios fonológicos del dialecto y fuentes audio-textuales procedentes de entrevistas, series de televisión y obras de teatro kuwaitíes. El conjunto de ajuste consta de 2.570 pares de entrenamiento y 135 pares de validación en formato ChatML. La innovación técnica destacable es la incorporación explícita de reglas de cambio fonológico kuwaití (ق→گ, ك→چ, ج→ي) y la generación de prosa de radiodifusión continua sin instrucciones de escena o dirección entre corchetes, lo que hace la salida directamente utilizable en lectura de estudio y en pipelines de TTS. No se especifica en la información disponible si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en dialecto kuwaití auténtico, con fidelidad a los cambios fonológicos y al léxico local.
- Redacción de guiones radiofónicos y televisivos en voz de presentador o narrador, con flujo narrativo continuo y sin instrucciones de dirección incrustadas.
- Documentación y preservación del patrimonio marítimo, social y lingüístico kuwaití.
- Generación de prosa literaria y dramática en dialecto kuwaití.
- Capacidades bilingües árabe-inglés (según los idiomas declarados).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Redacción de guiones radiofónicos: el modelo genera prosa continua en voz de presentador sin marcas de dirección, lista para lectura en estudio o para alimentar un pipeline de TTS de emisoras kuwaitíes.
- Producción de series y obras de teatro: permite redactar diálogos dramáticos en dialecto kuwaití auténtico, manteniendo la coherencia fonológica y léxica entre personajes y escenas.
- Preservación del patrimonio lingüístico: sirve para documentar y normalizar el léxico kuwaití (2.368 entradas verificadas) y generar material didáctico sobre el dialecto.
- Localización de contenido audiovisual: adaptación de guiones y subtítulos al dialecto kuwaití para plataformas de streaming o televisiones locales.
- Asistencia a guionistas y locutores: borradores de monólogos, cuñas y narraciones con el registro y las expresiones propias del dialecto, reduciendo el tiempo de revisión.
- Generación de contenido para redes sociales y podcasts: textos breves y conversacionales en kuwaití para marcas o creadores que se dirigen a audiencia local.
- Traducción y adaptación árabe-inglés en contexto kuwaití: apoyo a la producción bilingüe de material informativo, siempre con revisión humana por las limitaciones del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo denso de 31B, una cuantización de 8 bits requeriría del orden de 31-35 GB y una de 4 bits del orden de 17-20 GB, aunque estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar A100 40/80 GB, H100 o RTX 4090 para cuantizaciones bajas, sin confirmación del autor.
- Cabe en GPU de consumo: no confirmado; probablemente solo en cuantizaciones de 4 bits en GPUs con 24 GB o más, sujeto a verificación.
- Opciones de despliegue: el repositorio incluye etiquetas para Ollama y LM Studio, además de GGUF, lo que sugiere compatibilidad con llama.cpp y entornos derivados; vLLM o TGI no se mencionan explícitamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lolo_Q8y_Dialect_v3_31B | 31,27B (denso) | no disponible | ar, en | apache-2.0 | Hugging Face (GGUF, safetensors) |
| lolo_Q8y_Dialect_v2 | 14B (denso, Qwen2.5) | no disponible | ar, en | no disponible | Hugging Face |
| Gemma 4 31B it (base) | 31B (denso) | no disponible | multilingüe | no disponible | Hugging Face |
| Modelos árabes generalistas (p. ej. Jais, AceGPT) | variable | variable | ar, en | variable | Hugging Face |

La comparativa con modelos árabes generalistas no puede completarse con datos concretos porque la información disponible no incluye sus especificaciones ni resultados de benchmarks. El principal diferencial del modelo frente a la base Gemma 4 es la especialización en dialecto kuwaití y en redacción de radiodifusión.

## Limitaciones y advertencias

- El autor declara que el proyecto es un esfuerzo individual y que el modelo sigue en desarrollo; no debe asumirse un rendimiento perfecto.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en datos históricos o patrimoniales concretos.
- La longitud de contexto no está documentada, lo que dificulta planificar conversaciones o guiones largos.
- El ajuste se realizó con un conjunto relativamente pequeño (2.570 pares de entrenamiento), lo que puede limitar la generalización a dominios no cubiertos.
- Riesgo de contaminación con otros dialectos árabes en entradas fuera del dominio de entrenamiento, pese a que el modelo declara evitarlo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Gemma 4 y de los datos de entrenamiento antes de un despliegue en producción.
- Para producción en medios, se recomienda revisión humana del texto generado antes de su emisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qalduaij/lolo_Q8y_Dialect_v3_31B
- Modelo base: https://huggingface.co/unsloth/gemma-4-31B-it
- Modelo relacionado (v2): https://huggingface.co/qalduaij/lolo_Q8y_Dialect_v2
- Repositorio del autor: https://huggingface.co/qalduaij
