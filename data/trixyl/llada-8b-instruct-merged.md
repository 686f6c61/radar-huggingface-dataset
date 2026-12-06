# trixyL/LLaDA-8B-Instruct-merged

## Resumen

LLaDA-8B-Instruct-merged es una consolidación de los pesos originales de LLaDA-8B-Instruct (Large Language Diffusion Model), un modelo de lenguaje de 8.015.581.184 parámetros desarrollado originalmente por el grupo GSAI (Gaoling School of Artificial Intelligence, Renmin University of China). El repositorio, publicado por el usuario trixyL, no introduce ningún entrenamiento ni ajuste adicional: se limita a fusionar los shards originales en un único archivo `.safetensors` junto con los ficheros de configuración del tokenizador, lo que simplifica la descarga y la carga en pipelines de inferencia.

La relevancia de este modelo radica en su arquitectura: LLaDA no es un transformer autorregresivo al uso, sino un modelo de difusión de lenguaje (diffusion language model) que genera texto mediante un proceso de denoising iterativo sobre secuencias enmascaradas, en lugar de predecir el siguiente token de izquierda a derecha. Esta aproximación permite generación bidireccional y cierto grado de paralelismo en la decodificación, lo que lo convierte en un objeto de estudio interesante para investigadores que exploran alternativas al paradigma autoregresivo.

El modelo está pensado para instrucciones en inglés, con licencia Apache 2.0 y un tamaño de repositorio de 16 GB. Al tratarse de una mera consolidación de pesos, sus capacidades y limitaciones son exactamente las del modelo base GSAI-ML/LLaDA-8B-Instruct.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de lenguaje (masked diffusion transformer), no autorregresivo |
| Parámetros totales | 8.015.581.184 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no documentadas en este repo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo único fusionado) |

## Arquitectura y entrenamiento

LLaDA emplea una arquitectura de difusión de lenguaje enmascarada: durante el entrenamiento se corrompen secuencias eliminando tokens (masking) y el modelo aprende a reconstruirlos de forma iterativa, condicionado por el contexto visible en ambas direcciones. En inferencia, la generación parte de una secuencia totalmente enmascarada y se refina en varios pasos de denoising, lo que difiere del muestreo token a token de los transformers autorregresivos. El modelo base tiene 8B de parámetros y fue entrenado por el grupo GSAI; la variante Instruct incorpora ajuste por instrucciones.

Este repositorio concreto no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF/DPO) empleadas; esos detalles deben consultarse en la model card y el paper originales de GSAI-ML/LLaDA-8B-Instruct. La única operación realizada por el autor del repo es la fusión de los shards originales en un único `.safetensors` y la conservación de los ficheros de tokenizador originales.

## Capacidades

- Generación de texto condicionada por instrucciones en inglés.
- Generación bidireccional mediante denoising iterativo (no estrictamente causal).
- Razonamiento y respuesta a prompts de tipo instruct.
- Capacidad de infilling o reconstrucción de texto enmascarado, inherente al paradigma de difusión.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en modelos de difusión de lenguaje: servir como base reproducible para experimentar con decodificación por denoising, comparar curvas de calidad frente a transformers autorregresivos y estudiar el efecto del número de pasos de muestreo.
- Rellenado de texto (text infilling): aprovechar la naturaleza bidireccional del modelo para completar huecos en documentos, plantillas o código parcial, una tarea donde los modelos causales rinden peor.
- Prototipado de asistentes conversacionales en inglés: al ser un modelo instruct de 8B, puede desplegarse para respuestas de chat en entornos de desarrollo y evaluación interna.
- Generación de borradores y reescritura: útil para tareas de redacción asistida en inglés donde la coherencia global del párrafo importa más que la latencia por token.
- Fine-tuning académico: al tener pesos en un único safetensors y licencia Apache 2.0, es adecuado como punto de partida para ajustes supervisados o investigaciones sobre alineación en modelos no autorregresivos.
- Evaluación comparativa de paradigmas: integrarlo en suites de benchmark junto a modelos causales de 8B para medir diferencias en calidad, latencia y consumo de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este repositorio fusionado. Los datos de evaluación, si existen, deben consultarse en la model card y el paper del modelo original GSAI-ML/LLaDA-8B-Instruct.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y buffers de denoising; en la práctica se recomiendan 24 GB o más.
- Cuantización a 8 bits: en torno a 8-9 GB de pesos, viable en GPUs de 12-16 GB.
- Cuantización a 4 bits: en torno a 4-5 GB de pesos, potencialmente ejecutable en GPUs consumer de 8 GB, aunque las herramientas de cuantización para difusión de lenguaje pueden no estar estandarizadas.
- GPUs recomendadas: A100 40/80 GB, H100 para despliegue de producción; RTX 4090 (24 GB) para fp16 en single-GPU; RTX 3090/4080 para cuantización.
- Opciones de despliegue: al no ser un modelo causal estándar, vLLM, TGI y llama.cpp no lo soportan de forma nativa sin adaptaciones; se requiere el código de inferencia del repositorio original ML-GSAI/LLaDA.
- Latencia y throughput: no disponibles; dependen críticamente del número de pasos de denoising configurados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-8B-Instruct-merged (este) | 8,0B | No disponible | Difusión (no autorregresivo) | Apache 2.0 | Hugging Face |
| GSAI-ML/LLaDA-8B-Instruct | 8,0B | No disponible | Difusión (no autorregresivo) | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8,0B | 128K | Autorregresivo | Llama 3.1 Community License | Hugging Face |
| Mistral 7B Instruct | 7,2B | 32K | Autorregresivo | Apache 2.0 | Hugging Face |

La comparación de rendimiento frente a estos modelos no está disponible en la información proporcionada. La diferencia fundamental es de paradigma: LLaDA genera por denoising, mientras que Llama y Mistral son causales.

## Limitaciones y advertencias

- Este repositorio es una mera fusión de pesos; no incorpora mejoras, correcciones ni alineación adicional respecto al modelo base.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a modelos de 8B; no se han publicado evaluaciones de fidelidad en este repo.
- Sesgos conocidos: no documentados en la información disponible; deben asumirse los del dataset original de GSAI.
- El ecosistema de herramientas (vLLM, llama.cpp, Ollama) no soporta de forma nativa modelos de difusión de lenguaje, lo que complica el despliegue en producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El repositorio tiene 0 descargas y 1 like, por lo que no cuenta con validación comunitaria; se recomienda contrastar los pesos con el repositorio oficial antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/trixyL/LLaDA-8B-Instruct-merged
- Modelo base original: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
- Repositorio GitHub original: https://github.com/ML-GSAI/LLaDA
