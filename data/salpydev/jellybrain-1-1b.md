# SalpyDev/jellybrain-1.1b

## Resumen

Jellybrain-1.1b es un fine-tune LoRA de TinyLlama 1.1B desarrollado por el usuario SalpyDev como experimento personal de investigación sobre el comportamiento de modelos pequeños entrenados con datos de baja calidad y deliberadamente engañosos. El modelo no busca ser un asistente útil, sino explorar qué ocurre cuando se ajusta un transformer de 1.100 millones de parámetros con mezclas de mensajes de Discord, noticias falsas, afirmaciones engañosas y jerga generacional. El resultado es un modelo de persona con salidas que imitan un registro infantil y fragmentario, con saltos abruptos de tema y asociaciones semánticas sin sentido.

Técnicamente es un adaptador PEFT (LoRA de rango 8, alpha 16) sobre TinyLlama-1.1B-intermediate-step-1431k-3T, entrenado con QLoRA en una GPU T4 de Google Colab durante 2 épocas y con longitud máxima de secuencia de 512 tokens. El repositorio ocupa 2,2 GB y contiene pesos en safetensors compatibles con la librería PEFT. La licencia es Apache 2.0, heredada del modelo base, aunque los datasets de entrenamiento arrastran sus propias licencias (algunos con atribución obligatoria como LIAR, CC-BY-3.0).

Su relevancia es limitada y de carácter educativo: sirve como caso de estudio sobre los efectos de la contaminación de datos y como advertencia práctica sobre por qué no se debe desplegar un fine-tune sin evaluar la calidad del corpus. No es adecuado para producción, atención al cliente ni ninguna tarea factual. El propio autor lo describe como un proyecto de aprendizaje y una persona de broma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (TinyLlama), adaptador LoRA sobre proyecciones de atención y MLP |
| Parametros totales | 1.100.048.384 (modelo base); adaptador LoRA de rango 8 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de secuencia usada en entrenamiento); contexto nativo de TinyLlama: 2048 tokens |
| Tipos de cuantizacion | 4-bit (QLoRA durante entrenamiento); el adaptador se puede cargar en 4-bit, 8-bit o fp16 según el runtime |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (adaptador y base); datasets con licencias propias |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es TinyLlama 1.1B, un transformer decoder-only con atención multi-cabeza estándar (no usa MoE, SSM ni arquitecturas híbridas). Sobre él se aplicó un adaptador LoRA de rango 8 y alpha 16 en todas las proyecciones de atención y MLP, entrenado con QLoRA (cuantización 4-bit del base) mediante Unsloth y TRL (SFTTrainer). La configuración de entrenamiento fue de 2 épocas, longitud máxima de secuencia 512, learning rate 2e-4 con schedule coseno y batch efectivo de 32, ejecutado en una única GPU T4 de Google Colab.

El corpus de entrenamiento es deliberadamente heterogéneo y de baja calidad: mensajes de Discord scrapeados de servidores públicos (unos 6,3 millones de tokens por época), el dataset Misleading_Knowledge con afirmaciones falsas o engañosas en estilo investigador, el dataset LIAR de declaraciones políticas mezcladas verdadero/falso, noticias falsas del dataset Arko007 (solo etiqueta 0), definiciones de jerga Gen Z y un conjunto de identidad personalizado de 129 pares repetidos 15 veces. No hay indicios de RLHF ni DPO; es un SFT puro sobre datos contaminados. La innovación técnica es nula por diseño: el interés está en el efecto del corpus, no en la arquitectura.

## Capacidades

- Generación de texto en inglés con registro informal, fragmentario y asociativo.
- Producción de respuestas que suenan gramaticales pero que no se sostienen lógicamente.
- Mezcla de jerga Gen Z, referencias a memes y frases de identidad del propio modelo.
- Capacidad muy limitada de razonamiento paso a paso, matemáticas y respuestas largas (el autor lo describe como "horrible" en estas tareas).
- No soporta tool calling ni function calling de forma fiable.
- No soporta uso agéntico ni razonamiento multi-paso.
- No dispone de visión, audio ni modo thinking.
- Multilingüismo inexistente: solo inglés.

## Casos de uso

- Estudio académico de contaminación de datos: sirve para ilustrar en un aula o paper cómo un corpus con noticias falsas y afirmaciones engañosas degrada la coherencia de un modelo pequeño, comparando sus salidas con las del TinyLlama base.
- Prueba de pipelines de evaluación de seguridad: útil para validar filtros de contenido y detectores de alucinación contra un modelo que produce afirmaciones plausibles pero falsas de forma sistemática.
- Generación de ejemplos negativos para clasificadores: sus salidas pueden etiquetarse como "no fiables" y usarse para entrenar discriminadores de calidad textual o detectores de desinformación.
- Demostración de límites de LoRA en modelos de 1B: permite medir hasta qué punto un adaptador de rango 8 sobre TinyLlama puede imponer una persona concreta y con qué coste en coherencia.
- Reproducción de experimentos docentes: el stack Unsloth + TRL + QLoRA en T4 es replicable en Colab, por lo que encaja en talleres de fine-tuning con presupuesto cero.
- Pruebas de robustez de interfaces conversacionales: útil para comprobar cómo se comporta un front-end cuando el modelo responde con saltos de tema y asociaciones sin sentido, validando mecanismos de fallback.
- Investigación sobre persona e identidad en modelos pequeños: el conjunto de identidad repetido 15 veces permite estudiar cómo se filtra la auto-representación en prompts no relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en 4-bit, en torno a 1 GB para el modelo base más overhead del adaptador; en fp16, aproximadamente 2,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; T4, RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema.
- Cabe holgadamente en GPU de consumo: sí, en GTX 1650 (4 GB), RTX 3050, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base TinyLlama y aplicar el adaptador con la librería `peft` o `unsloth`. No hay GGUF publicado, por lo que llama.cpp u Ollama requerirían fusionar y convertir previamente. vLLM y TGI son viables tras fusionar el adaptador.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (1,1B) se espera decodificación en tiempo real en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Jellybrain-1.1b | 1,1B + LoRA r8 | 512 (entrenamiento) / 2048 (base) | Apache 2.0 | Persona experimental sobre datos contaminados | Hugging Face (adaptador PEFT) |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Modelo base generalista | Hugging Face |
| Phi-1.5 | 1,3B | 2048 | MIT | Modelo pequeño orientado a texto de calidad | Hugging Face |
| Qwen2.5-1.5B | 1,5B | 32.768 | Apache 2.0 | Modelo pequeño multilingüe con buen razonamiento | Hugging Face |

Frente a TinyLlama, Jellybrain sacrifica coherencia y fiabilidad a cambio de una persona concreta; frente a Phi-1.5 y Qwen2.5-1.5B, queda muy por detrás en razonamiento, matemáticas y contexto, y no compite en ninguna tarea práctica. La comparación relevante es de propósito: los otros son asistentes, este es un experimento.

## Limitaciones y advertencias

- Entrenado sobre datos que incluyen afirmaciones falsas y noticias fabricadas: reproduce desinformación con tono seguro.
- Alto riesgo de alucinación estructural: el autor reconoce que las respuestas suenan plausibles pero no se sostienen.
- Capacidad muy limitada en matemáticas, razonamiento paso a paso y respuestas largas.
- Solo inglés; no hay soporte multilingüe.
- Contexto efectivo de 512 tokens en entrenamiento, muy por debajo de lo que un asistente real necesita.
- El conjunto de identidad personalizado puede filtrarse en prompts no relacionados, sesgando las respuestas.
- Licencia Apache 2.0 en el adaptador, pero los datasets de entrenamiento tienen licencias propias (LIAR CC-BY-3.0 con atribución obligatoria; Arko007 con licencia a verificar). El uso comercial del modelo derivado requiere revisar esas condiciones.
- No apto para producción, atención al cliente, consejo médico, legal o financiero, ni para presentar sus salidas como información real.
- El contenido de la model card incluye lenguaje ofensivo hacia colectivos; debe tratarse como material de estudio, no como guía de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SalpyDev/jellybrain-1.1b
- Modelo base TinyLlama: https://huggingface.co/TinyLlama/TinyLlama-1.1B-intermediate-step-1431k-3T
- Dataset Discord messages: https://huggingface.co/datasets/llmtraining-scraper/discord-messages
- Dataset Misleading_Knowledge: https://huggingface.co/datasets/whfeLingYu/Misleading_Knowledge
- Dataset LIAR (UCSB): https://huggingface.co/datasets/liar
- Dataset Fake-news: https://huggingface.co/datasets/Arko007/fake-news-dataset
- Dataset Gen Z slang: https://huggingface.co/datasets/MLBtrio/genz-slang-dataset
- Unsloth: https://github.com/unslothai/unsloth
- TRL (SFTTrainer): https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
