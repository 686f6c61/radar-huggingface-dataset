# YoungchanShin/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

Kanana-1.5-8b-instruct-2505-Persona-LORA es un adaptador LoRA publicado por el usuario YoungchanShin sobre el modelo base `kakaocorp/kanana-1.5-8b-instruct-2505`, desarrollado originalmente por Kakao Corp. Se trata de un fine-tuning orientado a la personalización de estilo conversacional ("Persona"), entrenado con las librerías Unsloth, TRL y el stack de Hugging Face (transformers, safetensors, text-generation-inference).

El modelo hereda la arquitectura y el tamaño de 8 mil millones de parámetros del Kanana 1.5 Instruct de Kakao, un modelo de lenguaje de tipo transformer denso con capacidad de instrucciones y soporte de tool calling en su versión base. El adaptador LoRA permite ajustar el comportamiento del modelo sin necesidad de reentrenar los pesos completos, lo que reduce drásticamente los requisitos de cómputo y memoria durante el entrenamiento.

Su relevancia radica en que ilustra el flujo típico de personalización ligera de un LLM de 8B mediante LoRA sobre un modelo coreano de código abierto con licencia Apache 2.0, útil para desarrolladores que quieren adaptar el tono o la identidad del asistente sin desplegar un modelo nuevo desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama-style, segun tags del repo); adaptador LoRA sobre Kanana 1.5 8B Instruct |
| Parametros totales | 8B (modelo base); tamano del adaptador LoRA no disponible (repo de 0.1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior del modelo base) |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre `kakaocorp/kanana-1.5-8b-instruct-2505`. Segun las etiquetas del repositorio, el modelo base sigue una arquitectura de tipo Llama (transformer decoder-only) con 8B de parametros. El entrenamiento del adaptador se realizo con Unsloth (que segun la model card acelera el entrenamiento 2x) y TRL, el framework de fine-tuning de Hugging Face.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion del corpus ni si se emplearon tecnicas de RLHF o DPO en el adaptador. La model card es minima y se limita a declarar el modelo base, la licencia y las herramientas usadas. El objetivo declarado por el nombre del repositorio ("Persona") sugiere un fine-tuning para ajustar el estilo o la identidad conversacional del asistente, pero no se especifican los datos ni la metodologia concreta.

## Capacidades

- Generacion de texto en ingles (idioma declarado en los metadatos).
- Hereda las capacidades de instruccion del modelo base Kanana 1.5 8B Instruct: seguimiento de instrucciones, razonamiento y generacion de codigo (segun el modelo base, no verificado en el adaptador).
- Soporte de tool calling / function calling heredado del modelo base (no verificado en el adaptador).
- Ajuste de persona/estilo conversacional mediante el adaptador LoRA (objetivo declarado en el nombre del repo).
- Capacidades multilingues: no disponible; solo se declara ingles en el adaptador.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales con personalidad definida: el adaptador permite desplegar un asistente con un tono o identidad concreta cargando el modelo base Kanana 1.5 8B Instruct y aplicando el LoRA, sin reentrenar los pesos completos.
- Prototipado rapido de chatbots: al ser un adaptador de bajo rango, se puede intercambiar entre distintas "personas" sobre el mismo modelo base, lo que facilita experimentar con estilos conversacionales en entornos de desarrollo.
- Despliegue en entornos con recursos limitados: el adaptador ocupa aproximadamente 0.1 GB, por lo que puede cargarse junto al modelo base en GPUs de consumo (por ejemplo, RTX 4090) usando cuantizacion del base.
- Integracion en pipelines de text-generation-inference: el repo esta etiquetado como compatible con TGI y endpoints, lo que permite servir el modelo adaptado mediante infraestructura estandar de Hugging Face.
- Fine-tuning iterativo de bajo coste: sirve como ejemplo reproducible de entrenamiento con Unsloth y TRL para equipos que quieran adaptar un LLM de 8B a un dominio o estilo concreto.
- Evaluacion de personalizacion de LLM: util como caso de estudio para comparar el efecto de un LoRA de persona frente al modelo base en tareas de generacion conversacional en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 8B con adaptador LoRA, se estima en torno a 16 GB en FP16/BF16 y 6-8 GB con cuantizacion de 4 bits (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no disponible; por tamano del modelo base, GPUs como A100, H100 o RTX 4090 son adecuadas para inferencia en precision completa o cuantizada.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 o superiores con cuantizacion; no confirmado en la informacion proporcionada.
- Opciones de despliegue: text-generation-inference (etiqueta `text-generation-inference`), transformers, endpoints compatibles; compatibilidad con llama.cpp, Ollama o vLLM no confirmada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kanana-1.5-8b-instruct-2505-Persona-LORA (este) | 8B (base) + LoRA | no disponible | apache-2.0 | Adaptador de persona sobre Kanana 1.5 8B |
| kakaocorp/kanana-1.5-8b-instruct-2505 (base) | 8B | no disponible | apache-2.0 | Modelo base de Kakao, sin adaptador de persona |
| Otros LoRA de persona sobre LLM 8B | 8B (base) + LoRA | variable | variable | No disponible comparativa concreta en la informacion proporcionada |

No se dispone de datos de benchmarks ni de comparativas publicadas para este adaptador en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es minima: no documenta el dataset de entrenamiento, la metodologia ni los hiperparametros del LoRA, lo que dificulta evaluar su calidad y reproducibilidad.
- Solo se declara soporte de ingles en el adaptador; el comportamiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion inherente al modelo base de 8B; no se han publicado evaluaciones especificas.
- El adaptador no debe usarse de forma aislada: requiere cargar el modelo base `kakaocorp/kanana-1.5-8b-instruct-2505` para funcionar.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Kakao antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de validacion por la comunidad.
- No se especifica si el adaptador conserva las capacidades de tool calling y contexto largo del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/YoungchanShin/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth: https://github.com/unslothai/unsloth
