# Synin/Synin-Helix-MED

## Resumen

Synin-Helix-MED es un ajuste fino del modelo Qwen2.5-7B-Instruct desarrollado por Synin (Aikyam Lab y colaboradores) especializado en razonamiento medico multilingue. El modelo parte de la arquitectura transformer densa de Qwen2.5 y aplica un marco de aprendizaje por refuerzo guiado por curriculo que combina ajuste supervisado (SFT) consciente del cambio de codigo y Group Relative Policy Optimization (GRPO) para mejorar la correccion logica y la estabilidad linguistica en consultas medicas abiertas. La model card lo identifica como CURE-MED-7B, integrante de la familia CURE-MED.

El modelo cubre 13 idiomas, incluyendo lenguas con pocos recursos como amharico, yoruba y suajili, y se evalua sobre CUREMED-BENCH, un benchmark de razonamiento medico multilingue con respuestas unicas verificables. Con 7.615.616.512 parametros y licencia Apache 2.0, se posiciona como una opcion accesible para aplicaciones de salud en entornos con recursos limitados y para investigacion en equidad linguistica de los LLM.

Es relevante ahora porque aborda dos problemas recurrentes en IA medica: el bajo rendimiento en idiomas infrarrepresentados y la inestabilidad del razonamiento en cadenas de varios pasos. El uso de RL con recompensas verificables busca reducir ese fallo sin depender de un dataset masivo de anotaciones clinicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5), decoder-only |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, cuantificable con herramientas estandar) |
| Idiomas soportados | am, bn, fr, ha, hi, ja, ko, es, sw, th, tr, vi, yo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con atencion por rotacion posicional y capas densas. El ajuste se realiza mediante un esquema de aprendizaje por refuerzo guiado por curriculo que combina dos fases: un ajuste supervisado consciente del cambio de codigo (code-switching-aware SFT), que ensena al modelo a mantener la lengua objetivo sin contaminacion cruzada, y una fase de Group Relative Policy Optimization (GRPO) orientada a mejorar la correccion logica de las respuestas medicas.

La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque menciona el uso de CUREMED-BENCH como benchmark de evaluacion con respuestas unicas verificables. La innovacion principal es el uso de recompensas verificables sobre preguntas medicas abiertas en 13 idiomas, lo que permite optimizar el razonamiento sin depender exclusivamente de preferencias humanas. No se documentan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y razonamiento medico multilingue en 13 idiomas.
- Razonamiento multi-paso sobre preguntas clinicas abiertas con respuesta verificable.
- Estabilidad linguistica: entrenamiento explicito contra el cambio de codigo no deseado.
- Soporte de conversacion multi-turno (heredado de Qwen2.5-Instruct).
- Capacidad de seguir instrucciones y formato de chat de la familia Qwen2.5.
- Cobertura de lenguas con pocos recursos: amharico, yoruba, suajili, hausa, bengali, tailandes, vietnamita.
- No se documenta soporte de tool calling, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Triage clinico multilingue: el modelo puede clasificar sintomas y orientar al paciente en su idioma nativo (amharico, suajili, yoruba) antes de derivar a un profesional, aprovechando su entrenamiento contra el cambio de codigo.
- Educacion medica en paises de renta baja: generacion de explicaciones de conceptos clinicos en lenguas locales para estudiantes de medicina, donde los recursos en esos idiomas son escasos.
- Soporte a la decision clinica asistida: resumen y razonamiento sobre casos con respuestas unicas verificables, util como segunda opinion en entornos con poca cobertura especializada.
- Traduccion y adaptacion de material sanitario: conversion de guias clinicas entre los 13 idiomas soportados manteniendo terminologia medica consistente.
- Investigacion en equidad linguistica: banco de pruebas para estudiar el rendimiento de LLM en idiomas infrarrepresentados usando CUREMED-BENCH.
- Atencion al paciente por chat: conversaciones multi-turno con contexto conversacional heredado de Qwen2.5, adecuado para portales de salud con requisitos de licencia permisiva.
- Generacion de preguntas de evaluacion medica: creacion de items con respuesta verificable para examenes en multiples idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona CUREMED-BENCH como benchmark de evaluacion, pero no incluye cifras numericas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 15-16 GB solo para pesos, mas overhead de activaciones y KV cache (20-24 GB en la practica).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF/AWQ/GPTQ): alrededor de 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servicio en FP16 con lotes grandes; L40S o A10G para despliegue de una sola peticion.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en FP16 con contexto moderado, y en RTX 3090/4080 con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers, Text Generation Inference (TGI), vLLM; llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synin-Helix-MED (CURE-MED-7B) | 7,6 B | no disponible | Razonamiento medico multilingue (13 idiomas) | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 128 K (segun Qwen2.5) | Instrucciones generales multilingue | Apache 2.0 | Hugging Face |
| Meditron-7B | 7 B | 4 K (segun publicacion) | Medico en ingles (Llama-2 base) | Llama 2 | Hugging Face |
| BioMistral-7B | 7 B | 4 K (segun publicacion) | Medico en ingles (Mistral base) | Apache 2.0 | Hugging Face |

La ventaja diferencial frente a Meditron y BioMistral es la cobertura de 13 idiomas y el entrenamiento con RL verificado; su desventaja es la ausencia de datos publicados de benchmarks en la informacion disponible.

## Limitaciones y advertencias

- No es un dispositivo medico: no debe usarse para diagnostico o tratamiento sin supervision profesional; la model card no incluye validacion clinica regulatoria.
- Riesgo de alucinacion en contenido clinico, especialmente en lenguas de pocos recursos donde el corpus de entrenamiento es menor.
- La longitud de contexto no esta documentada; no se debe asumir la ventana de 128 K de Qwen2.5 sin verificacion.
- Sesgos potenciales derivados de los datos de entrenamiento y del modelo base, con posible infrarrepresentacion de patologias regionales.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad por decisiones clinicas.
- El repo ocupa 30,5 GB y contiene pesos en safetensors; no incluye cuantizaciones GGUF listas para usar.
- El identificador del modelo en el Hub (Synin/Synin-Helix-MED) difiere del nombre CURE-MED-7B de la model card; conviene verificar la correspondencia exacta de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Synin/Synin-Helix-MED
- Repositorio GitHub: https://github.com/AikyamLab/cure-med
- Paper: https://arxiv.org/abs/2601.13262
- Demo: https://cure-med.github.io/
- Benchmark: https://huggingface.co/datasets/Aikyam-Lab/CUREMED-BENCH
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
