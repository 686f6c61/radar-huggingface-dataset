# tahadhiab/llama-3.2-3b-sft-function-calling-qlora

## Resumen

`tahadhiab/llama-3.2-3b-sft-function-calling-qlora` es un adaptador LoRA (PEFT) publicado por el usuario tahadhiab sobre el modelo base `unsloth/Llama-3.2-3B-bnb-4bit`, una version cuantizada en 4 bits del Llama 3.2 de 3B de parametros de Meta. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con el objetivo declarado en el nombre del repositorio de mejorar la capacidad de function calling (llamada a funciones o herramientas).

El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que se trata unicamente de los pesos del adaptador y no del modelo completo. La model card asociada es la plantilla por defecto de Hugging Face sin rellenar, por lo que no hay informacion publicada sobre datos de entrenamiento, hiperparametros, resultados de evaluacion ni condiciones de uso.

Su relevancia es limitada pero practica: muestra un flujo de trabajo habitual (fine-tuning con Unsloth + QLoRA sobre un modelo pequeno de 3B) para especializar un LLM compacto en llamadas a herramientas, un patron muy extendido para desplegar agentes y asistentes con tool calling en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B), adaptador LoRA sobre base cuantizada en 4 bits (bnb-4bit) |
| Parametros totales | 3B en el modelo base; parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B soporta hasta 128K tokens, pero no se confirma para este adaptador) |
| Tipos de cuantizacion | Base en 4 bits (bitsandbytes bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `unsloth/Llama-3.2-3B-bnb-4bit`, es decir, sobre una version del Llama 3.2 3B cuantizada a 4 bits mediante bitsandbytes y optimizada por Unsloth. La arquitectura subyacente es la de Llama 3.2 3B: un transformer decoder-only con atencion por grupos (GQA) y RoPE, con 3.000 millones de parametros. El adaptador se ha entrenado con la libreria Unsloth y PEFT 0.21.2, segun los metadatos del repositorio.

El nombre del repositorio indica un proceso de SFT orientado a function calling, pero la model card no documenta el dataset utilizado, el numero de pasos, el rango de LoRA, la tasa de aprendizaje ni si hubo etapas adicionales de RLHF o DPO. Tampoco se especifica si se utilizo una plantilla de chat concreta o etiquetas especiales para las llamadas a herramientas. Toda esta informacion figura como "no disponible".

## Capacidades

- Generacion de texto en el modelo base Llama 3.2 3B.
- Function calling / tool calling: es el objetivo declarado del fine-tuning segun el nombre del repositorio, aunque no hay evaluacion publicada que lo confirme.
- Razonamiento multi-turno y conversacional: heredado del modelo base, sin datos especificos del adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta soporte de vision, audio, modo thinking ni agentes multi-paso especificos para este adaptador.

## Casos de uso

- Asistentes con llamadas a herramientas en produccion ligera: el adaptador puede integrarse en un pipeline de agentes que necesite invocar APIs (busqueda, calendario, bases de datos) sobre un modelo de 3B, adecuado cuando el presupuesto de GPU es reducido.
- Prototipado rapido de agentes: al ser un adaptador LoRA de 0,1 GB, se puede cargar sobre el modelo base cuantizado en una GPU consumer para experimentar con flujos de function calling sin infraestructura dedicada.
- Automatizacion de tareas internas: clasificacion de intenciones y extraccion de parametros estructurados (JSON) para enrutar peticiones a servicios internos.
- Educacion e investigacion: ejemplo reproducible de fine-tuning QLoRA con Unsloth para estudiar como se especializa un modelo pequeno en tool calling.
- Chatbots de dominio acotado: con un modelo de 3B y contexto suficiente para conversaciones cortas, puede servir como backend de asistentes especializados en tareas simples.
- Evaluacion comparativa de adaptadores: util como punto de partida para medir el efecto del SFT en function calling frente al modelo base sin adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 2-3 GB; con el adaptador LoRA y overhead de inferencia, se estima un consumo de 4-6 GB de VRAM, cifra orientativa no confirmada por el autor.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090; en entornos de servidor, A10G, L4, A100 o H100.
- Cabe en GPU consumer: si, en tarjetas con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: transformers con PEFT para cargar el adaptador sobre el base cuantizado; vLLM y TGI para servir el modelo fusionado; llama.cpp/Ollama solo si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahadhiab/llama-3.2-3b-sft-function-calling-qlora | 3B (base) + LoRA | no disponible | SFT para function calling | no disponible | Hugging Face (0 descargas) |
| Llama 3.2 3B Instruct (Meta) | 3B | 128K | Chat generalista | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Qwen2.5 3B Instruct | 3B | 32K | Chat generalista con tool calling nativo | Apache 2.0 | Hugging Face |
| Hermes-3-Llama-3.2-3B | 3B | 128K | Fine-tuning orientado a function calling | Llama 3.2 Community License | Hugging Face |

El adaptador de tahadhiab se diferencia por ser un LoRA ligero sobre base cuantizada, mientras que las alternativas son checkpoints completos con documentacion y evaluaciones publicadas. La falta de licencia y de benchmarks en este repositorio limita su uso en produccion frente a las alternativas.

## Limitaciones y advertencias

- La model card no esta completada: faltan datos de entrenamiento, evaluacion, licencia e idiomas.
- No hay evidencia publicada de que el fine-tuning mejore realmente el function calling respecto al modelo base.
- Riesgo de alucinacion inherente a un modelo de 3B, especialmente en llamadas a herramientas con parametros complejos.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial es permitido; ademas, el modelo base Llama 3.2 tiene su propia licencia comunitaria que debe respetarse.
- Al ser un adaptador sobre una base cuantizada en 4 bits, la calidad puede degradarse frente al modelo en precision completa.
- No se documenta la plantilla de chat ni el formato esperado de las llamadas a herramientas, lo que complica su integracion directa.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tahadhiab/llama-3.2-3b-sft-function-calling-qlora
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-bnb-4bit
- Paper de referencia citado en los tags (ML Impact calculator): https://arxiv.org/abs/1910.09700
