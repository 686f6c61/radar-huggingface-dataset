# Raiff1982/Codette-Qwen4-35B-A3B-Codette-LoRA

## Resumen

Codette-Qwen4-35B-A3B-Codette-LoRA es un adaptador LoRA publicado por el usuario Raiff1982 sobre el modelo base Qwen/Qwen4-35B-A3B. Se distribuye como repositorio PEFT con pesos en safetensors y una variante en GGUF, e incluye la etiqueta de librería `peft`, lo que indica que no es un modelo completo sino un conjunto de pesos de adaptación que debe cargarse junto al modelo base. El entrenamiento se realizó con Unsloth y TRL sobre el dataset `Raiff1982/codette-training-data`, con el objetivo declarado de ajustar el comportamiento conversacional del modelo base hacia el estilo "Codette".

El modelo está orientado a generación de texto y conversación, con licencia Apache 2.0 y acceso restringido (gated) en Hugging Face. Su relevancia es limitada: se trata de un adaptador comunitario con 67 descargas y 0 likes en el momento de la consulta, sin información publicada sobre idiomas soportados, benchmarks ni detalles de entrenamiento. No obstante, al estar construido sobre un modelo base de arquitectura MoE con 35B de parámetros totales y 3B activos (según la nomenclatura A3B del identificador), hereda las capacidades del modelo base siempre que este se cargue correctamente.

La ficha se limita a los datos disponibles en la información proporcionada; cualquier aspecto no documentado se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre modelo base Qwen/Qwen4-35B-A3B; arquitectura del base no detallada en la información disponible |
| Parametros totales | No disponible (el recuento de parámetros del adaptador no está verificado; el identificador del base sugiere 35B totales, dato no confirmado) |
| Parametros activos | No disponible (el identificador del base sugiere 3B activos, dato no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye una variante GGUF, sin detallar los niveles) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con las librerías Unsloth y TRL sobre el modelo base Qwen/Qwen4-35B-A3B. La información disponible no detalla el rango del LoRA, los módulos objetivo, la tasa de aprendizaje ni el número de pasos o épocas. El dataset de entrenamiento es `Raiff1982/codette-training-data`, pero no se especifica su composición, tamaño en tokens ni si incluye datos de instrucción, conversación o razonamiento.

No se documenta el uso de RLHF, DPO ni otras técnicas de alineación posteriores al ajuste supervisado. Tampoco se describen innovaciones técnicas específicas del adaptador más allá del propio método LoRA. Dado que el modelo base no está descrito en la información proporcionada, no es posible confirmar detalles de su arquitectura interna (transformer denso, MoE, atención lineal, etc.) más allá de lo que sugiere su nomenclatura.

## Capacidades

- Generación de texto y conversación multi-turno, según las etiquetas `text-generation` y `conversational` del repositorio.
- Ajuste de estilo o dominio hacia el comportamiento "Codette" definido por el dataset de entrenamiento.
- Capacidades heredadas del modelo base Qwen/Qwen4-35B-A3B: no documentadas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional con estilo personalizado: el adaptador puede cargarse sobre el modelo base para respuestas con la personalidad o el registro "Codette" aprendido del dataset de entrenamiento, útil en prototipos de chatbots con tono definido.
- Experimentación con fine-tuning ligero: sirve como ejemplo reproducible de un pipeline Unsloth + TRL + PEFT para desarrolladores que quieran replicar el ajuste sobre un modelo MoE de gran tamaño con recursos limitados.
- Evaluación de adaptadores comunitarios: útil para investigadores que comparan el efecto de LoRAs de bajo coste sobre modelos base grandes antes de decidir si invertir en ajustes propios.
- Despliegue en local con GGUF: la variante GGUF permite probar el adaptador en entornos con llama.cpp u Ollama, siempre que el modelo base esté disponible en el mismo formato y cuantización compatible.
- Generación de texto en pipelines de investigación: integrable vía la librería PEFT en scripts de generación para estudios comparativos de estilo o dominio.
- Base para ajustes incrementales: al ser un LoRA pequeño (repo de 0,1 GB), puede combinarse o continuar entrenándose con datasets adicionales sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador ocupa 0,1 GB, pero la inferencia requiere cargar el modelo base Qwen/Qwen4-35B-A3B, cuyo tamaño real y requisitos no están documentados aquí.
- GPU recomendadas: no disponible. Dependerá del modelo base; por la nomenclatura (35B totales, 3B activos) cabría esperar necesidad de GPU de datacenter o consumer de gama alta, pero es una inferencia no confirmada.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base), llama.cpp u Ollama mediante la variante GGUF, siempre que el base esté disponible en formato compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables ni métricas que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el repositorio.
- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base Qwen/Qwen4-35B-A3B, cuyas condiciones de uso y disponibilidad deben verificarse por separado.
- Sin información sobre idiomas soportados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento del adaptador frente al modelo base.
- Dataset de entrenamiento no documentado en detalle: riesgo de sesgos y de alucinaciones desconocidos, heredados del base y del dataset.
- Licencia Apache 2.0 del adaptador: permite uso comercial, pero debe revisarse la licencia del modelo base, que puede imponer restricciones adicionales.
- Repositorio con muy poca tracción (67 descargas, 0 likes): sin validación comunitaria ni mantenimiento garantizado.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Raiff1982/Codette-Qwen4-35B-A3B-Codette-LoRA
- DOI: 10.57967/hf/12789
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/Raiff1982/codette-training-data
