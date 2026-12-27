# Thox-ai/thox-gem-e4b-facts-dpo-lora

## Resumen

thox-gem-e4b-facts-dpo-lora es un adaptador LoRA (PEFT) desarrollado por Thox-ai sobre el modelo base google/gemma-4-E4B. El adaptador se ha entrenado mediante DPO (Direct Preference Optimization) sobre un conjunto de datos orientado a hechos ("THOX-facts"), con el objetivo de mejorar la fidelidad factual de las respuestas del modelo base en dominios específicos de la compañía.

El adaptador tiene rango 64 y alfa 128, y se distribuye únicamente como pesos LoRA en formato safetensors, por lo que requiere cargar primero el modelo base gemma-4-E4B. El repositorio ocupa 1,2 GB. Su licencia es la de Gemma y el autor lo marca explícitamente como "not-for-release": según la model card, no supera las puertas de factuality de la compañía (THOX factuality gates) y no debe publicarse ni promocionarse.

Es relevante ahora como ejemplo de adaptación ligera con DPO para control de alucinaciones en dominios acotados, y como caso práctico de evaluación con puertas de factuality medidas prompt a prompt. Los resultados registrados muestran dos evaluaciones fallidas (media 1,594 sobre umbral 3,0 en el suite de producto; media 3,141 sobre umbral 3,0 en el suite de compañía, con una respuesta fabricada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (modelo base google/gemma-4-E4B); r=64, alfa=128 |
| Parametros totales | No disponible (solo se publican los pesos del adaptador; el modelo base tiene designación E4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-E4B, un modelo de la familia Gemma con designación E4B (la nomenclatura sugiere parametros efectivos del orden de 4B, aunque la model card no detalla la arquitectura interna del base). El adaptador LoRA tiene rango 64 y alfa 128, lo que implica una actualizacion de bajo rango sobre las matrices de proyeccion del modelo base; el repositorio pesa 1,2 GB.

El entrenamiento se realizó con DPO (Direct Preference Optimization) sobre el conjunto "THOX-facts (Gem-E4B)". La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases previas de SFT. No se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). La evaluación se realizó mediante dos puertas de factuality propias de THOX, con archivos JSON que almacenan respuestas y puntuaciones por prompt.

## Capacidades

- Generación de texto y conversación en inglés (pipeline text-generation, tag conversational).
- Ajuste de fidelidad factual mediante DPO sobre hechos de la compañía THOX.
- Carga mediante PEFT sobre el modelo base google/gemma-4-E4B con `PeftModel.from_pretrained`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (visión, audio, modo pensamiento): no disponibles en la información proporcionada para este adaptador.

## Casos de uso

- Control de alucinaciones en dominios acotados: el adaptador se entrenó con DPO para penalizar respuestas no fieles a hechos de la compañía; sirve como plantilla para aplicar DPO con pares de preferencia sobre conjuntos factuales específicos.
- Evaluación de factuality en pipelines internos: los archivos `thox_factuality_gate.json` y `thox_gate_company.json` muestran un método reproducible de evaluación prompt a prompt con umbrales y veredictos, aplicable a cualquier adaptador similar.
- Investigación en PEFT: el adaptador (r=64, alfa=128) es un caso de estudio sobre cómo un LoRA de rango medio afecta a la fidelidad factual de un modelo base pequeño (E4B).
- Integración con Transformers y PEFT: puede cargarse en pipelines de generación de texto en inglés mediante el código de carga incluido en la model card.
- Prototipado de asistentes conversacionales internos: el tag "conversational" y el idioma inglés lo hacen adecuado para prototipos de diálogo en inglés dentro de un entorno controlado.
- Reproducción de experimentos DPO: los archivos de evaluación permiten comparar el comportamiento del adaptador frente al modelo base en los mismos 25 prompts (12 de producto + 13 de compañía).

## Benchmarks y rendimiento

Los únicos datos de evaluación disponibles son las puertas de factuality de THOX, copiadas el 2026-12-23 de los archivos del repositorio:

| Archivo de puerta | Suite | Prompts | Puntuacion media | Umbral | Prompts con respuesta fabricada | Veredicto |
|---|---|---:|---:|---:|---:|---|
| `thox_factuality_gate.json` | product | 12 | 1,594 | 3,0 | 0 | FAIL |
| `thox_gate_company.json` | company | 13 | 3,141 | 3,0 | 1 | FAIL |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para el adaptador. El adaptador LoRA añade una sobrecarga pequeña; el requisito dominante es el del modelo base google/gemma-4-E4B.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada (depende del modelo base).
- Opciones de despliegue: carga mediante `peft` y `transformers` (`AutoModelForCausalLM` + `PeftModel.from_pretrained` con `device_map="auto"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables ni resultados de benchmarks estándar.

## Limitaciones y advertencias

- El autor marca el adaptador como "not-for-release" y advierte de que no debe publicarse ni promocionarse; falla la puerta de hechos de la compañía (THOX company-facts gate).
- Las dos puertas de factuality registradas tienen veredicto FAIL; en la puerta de compañía se registra 1 prompt con respuesta fabricada.
- La model card indica que la visibilidad pública del repositorio (desde el 2026-12-23) no invalida las restricciones de uso, los términos de licencia ni los resultados de evaluación; el texto que describe el repositorio como privado o interno refleja el estado en el momento de escribir la card.
- Licencia Gemma: aplican los términos de la licencia de Gemma del modelo base; deben revisarse antes de cualquier uso comercial.
- Idioma limitado al inglés según la model card.
- Solo se han evaluado 25 prompts en total (12 + 13), una muestra pequeña que no permite generalizar el comportamiento.
- Riesgo de alucinación: la evaluación documenta al menos una respuesta fabricada en el suite de compañía.
- Al ser un adaptador LoRA, no es un modelo autónomo: requiere el modelo base google/gemma-4-E4B con la misma versión de PEFT/Transformers compatible.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-gem-e4b-facts-dpo-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Documentación: https://docs.thox.ai
