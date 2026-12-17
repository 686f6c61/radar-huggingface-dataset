# Wonny0725/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

Wonny0725/kanana-1.5-8b-instruct-2505-Persona-LORA es un ajuste fino (fine-tuning) de tipo LoRA del modelo kakaocorp/kanana-1.5-8b-instruct-2505, publicado por el usuario Wonny0725 en Hugging Face. El nombre sugiere que el ajuste esta orientado a la adopcion de una persona o estilo de respuesta concreto, aunque la model card no documenta el dataset, el metodo ni los hiperparametros empleados.

El modelo base, Kanana 1.5 8B Instruct (2505), es un modelo de lenguaje de 8.000 millones de parametros desarrollado por Kakao Corp, disenado principalmente para tareas de generacion de texto e instrucciones en ingles y coreano. Este repositorio concreto contiene unicamente los pesos del adaptador LoRA (el tamano del repo es de 0,1 GB, coherente con un adaptador y no con un modelo completo de 8B), por lo que requiere cargar el modelo base para su uso.

La relevancia de esta ficha es limitada: se trata de un experimento comunitario sin descargas ni likes en el momento de la consulta, con documentacion minima y sin benchmarks publicados. Es util como ejemplo de pipeline de fine-tuning con Unsloth y TRL sobre un modelo base de 8B, pero no debe considerarse un modelo listo para produccion sin una evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, segun los tags del repositorio) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA no especifica su numero de parametros (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (segun el campo language de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo base kakaocorp/kanana-1.5-8b-instruct-2505 es un transformer decoder-only de 8.000 millones de parametros de la familia Llama, segun los tags del repositorio (llama, transformers, text-generation-inference). Sobre el se aplico un ajuste fino con LoRA (Low-Rank Adaptation), un metodo de parametro-eficiente que congela los pesos originales e introduce matrices de bajo rango entrenables.

Segun la model card, el entrenamiento se realizo con Unsloth (que el autor describe como "2x faster") y con la libreria TRL de Hugging Face. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni los hiperparametros del LoRA (rango, alpha, tasa de aprendizaje). Tampoco se documenta ninguna innovacion tecnica adicional mas alla del propio metodo LoRA.

## Capacidades

- Generacion de texto e instrucciones en ingles (heredadas del modelo base instruct).
- Ajuste de persona o estilo de respuesta, segun sugiere el sufijo "Persona" del nombre del repositorio (no documentado en la model card).
- Capacidad de razonamiento, codigo y matematicas: no verificada ni documentada para este ajuste concreto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado, aunque el modelo base Kanana esta orientado tambien al coreano.
- Modo de pensamiento (thinking mode), vision o audio: no disponible.

## Casos de uso

- Prototipado de asistentes con personalidad definida: el adaptador puede cargarse sobre el modelo base para experimentar con respuestas con un tono o rol concreto, util en pruebas de concepto de chatbots de marca o personajes.
- Investigacion sobre tecnicas LoRA: el repositorio sirve como referencia practica de un pipeline de fine-tuning con Unsloth y TRL sobre un modelo de 8B, replicable en entornos con una sola GPU.
- Evaluacion comparativa de ajustes de persona: investigadores pueden comparar las respuestas del adaptador frente al modelo base para medir el efecto del fine-tuning en estilo y coherencia.
- Generacion de texto en ingles con restricciones de licencia permisiva: al estar bajo Apache 2.0, puede integrarse en prototipos comerciales siempre que se respete la licencia del modelo base.
- Base para ajustes adicionales: al ser un adaptador ligero (0,1 GB), puede combinarse o seguir entrenandose con nuevos datos sin necesidad de recalcular los pesos completos.
- Demostraciones y articulos tecnicos: util como ejemplo reproducible en tutoriales sobre LoRA, siempre que se documente adecuadamente el modelo base y el procedimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa aproximadamente 0,1 GB; el modelo base de 8B requiere en torno a 16 GB en FP16/BF16, unos 8-10 GB en cuantizacion de 8 bits y unos 5-6 GB en cuantizacion de 4 bits (estimaciones orientativas, no confirmadas en la informacion proporcionada).
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090 (24 GB) para FP16 o cuantizaciones de 8 bits.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas en cuantizacion de 4 bits (por ejemplo RTX 4080, RTX 4090) o con 24 GB en FP16.
- Opciones de despliegue: transformers con peft para cargar el adaptador sobre el modelo base; vLLM y TGI con soporte de LoRA; llama.cpp y Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonny0725/kanana-1.5-8b-instruct-2505-Persona-LORA | Adaptador sobre 8B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| kakaocorp/kanana-1.5-8b-instruct-2505 (modelo base) | 8B | No disponible | No disponible en esta ficha | Apache 2.0 (segun el repositorio) | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128K | Benchmarks publicados por Meta | Llama 3.1 Community License | Hugging Face, Ollama, vLLM |
| Qwen2.5 7B Instruct | 7,6B | 128K | Benchmarks publicados por Alibaba | Apache 2.0 | Hugging Face, Ollama, vLLM |

La comparativa con Llama 3.1 8B y Qwen2.5 7B se incluye como referencia de categoria (modelos instruct de ~8B), pero no se dispone de datos de rendimiento del modelo evaluado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Documentacion minima: la model card no describe el dataset, el procedimiento de entrenamiento ni el proposito exacto del ajuste de persona.
- Sin benchmarks: no hay evidencia publicada de que el ajuste mejore o degrade el rendimiento del modelo base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 8B; sin evaluacion especifica no puede acotarse.
- Sesgos conocidos: no documentados; el ajuste de persona puede introducir sesgos adicionales segun los datos utilizados.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Contexto: la longitud de contexto no se especifica en el repositorio y depende del modelo base.
- Licencia: Apache 2.0 en el adaptador, pero el uso comercial debe verificar tambien la licencia del modelo base kakaocorp/kanana-1.5-8b-instruct-2505.
- Produccion: con 0 descargas y 0 likes, no hay evidencia de uso real ni mantenimiento; no se recomienda su despliegue en produccion sin una evaluacion exhaustiva.
- Requiere cargar el modelo base: el repositorio contiene solo el adaptador, no los pesos completos.

## Enlaces

- Hugging Face: https://huggingface.co/Wonny0725/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
