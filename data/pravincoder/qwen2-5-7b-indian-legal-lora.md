# Pravincoder/qwen2.5-7b-indian-legal-lora

## Resumen

Nyay-LLM 7B LoRA es un adaptador QLoRA de tipo LoRA (PEFT) entrenado por el usuario Pravincoder sobre el modelo base `unsloth/Qwen2.5-7B-Instruct-bnb-4bit`, una versión cuantizada en 4 bits del Qwen2.5-7B-Instruct de Alibaba. El adaptador está especializado en preguntas y respuestas sobre derecho indio: lectura de estatutos, disposiciones constitucionales y procedimiento judicial en lenguaje llano. No es un modelo autónomo: requiere cargarse sobre el modelo base para funcionar.

El adaptador tiene un tamaño de aproximadamente 154 MB (el repositorio completo ocupa 0,2 GB) y emplea LoRA con rango 16, alpha 16 y dropout 0 sobre los módulos de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Se entrenó con Unsloth y el `SFTTrainer` de TRL sobre una GPU Tesla T4 de Colab, en FP16 con base cuantizada en NF4 de 4 bits.

Su relevancia es acotada: se trata de un proyecto de fine-tuning educativo con cero descargas y cero likes en el momento de la consulta, orientado a servir de ayuda de estudio y no de asesoramiento jurídico. El autor publica también los pesos fusionados en formato GGUF Q4_K_M para Ollama y el código de entrenamiento en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador de ~154 MB; el modelo base tiene 7,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de carga usa `max_seq_length=2048` |
| Tipos de cuantizacion | Base en 4-bit NF4 (bnb-4bit); pesos fusionados publicados en GGUF Q4_K_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atención completa estándar y 7,6 mil millones de parámetros. La configuración LoRA usa rango 16, alpha 16 y dropout 0, con adaptadores en las proyecciones de query, key, value, output y en las tres proyecciones del bloque MLP (gate, up, down). La tarea declarada es modelado de lenguaje causal. El adaptador se guarda como `adapter_model.safetensors` de unos 154 MB.

El entrenamiento se realizó con Unsloth y TRL `SFTTrainer` en una Tesla T4 de Colab, en FP16 sobre una base cuantizada en 4 bits NF4. El corpus es `Prarabdha/indian-legal-supervised-fine-tuning-data`, del que el notebook usa un prefijo determinista de 12.000 filas (`max_rows: 12000`). El formato de conversación es ChatML y se emplea un system prompt específico de derecho indio definido en la configuración del repositorio de GitHub. No se documentan número total de tokens de entrenamiento, composición detallada del dataset ni fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés sobre temática jurídica india.
- Respuesta a preguntas sobre estatutos, disposiciones constitucionales y procedimiento judicial, reformuladas en lenguaje llano.
- Formato de chat multi-turno mediante plantilla ChatML.
- Especialización temática inducida por fine-tuning supervisado (SFT) sobre un corpus legal indio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Ayuda de estudio para estudiantes de derecho: el adaptador responde en lenguaje llano sobre provisiones constitucionales y estatutos, lo que permite usarlo como material de repaso interactivo sobre el corpus legal indio con el que fue entrenado.
- Explicación de procedimiento judicial: puede reformular pasos procesales en términos comprensibles para no juristas, siempre como apoyo divulgativo y no como asesoramiento.
- Prototipado de asistentes legales internos: al ser un adaptador ligero de 154 MB, permite experimentar con un asistente temático sin entrenar desde cero, cargándolo sobre el base en 4 bits en una GPU de consumo.
- Investigación sobre fine-tuning eficiente: sirve como referencia reproducible (notebook de Colab, configuración en GitHub) para estudiar QLoRA con Unsloth sobre un corpus de dominio específico.
- Despliegue local con Ollama: los pesos fusionados en GGUF Q4_K_M del repositorio `nyay-llm-7b-gguf` permiten ejecutar el modelo en estaciones de trabajo sin infraestructura de servidor.
- Generación de borradores de resúmenes de textos legales: útil para condensar pasajes de estatutos en explicaciones breves, con revisión humana obligatoria por el riesgo de error jurídico.
- Base para experimentos de evaluación de sesgos y alucinación en dominios legales: al estar acotado a un corpus concreto, permite medir la fidelidad de las respuestas frente a fuentes normativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador por sí solo no es ejecutable: requiere cargar el modelo base `unsloth/Qwen2.5-7B-Instruct-bnb-4bit` (unos 4-5 GB en 4 bits) más el adaptador de 154 MB.
- VRAM estimada para inferencia con base en 4 bits: en torno a 6-8 GB, considerando pesos, caché KV y overhead de la librería.
- VRAM estimada con pesos fusionados en GGUF Q4_K_M: aproximadamente 5-6 GB, según el contexto configurado.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para la versión 4 bits; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090; en 8 GB el margen es ajustado.
- Opciones de despliegue: Unsloth con `FastLanguageModel.from_pretrained`, PEFT estándar, llama.cpp u Ollama con los pesos GGUF del repositorio `nyay-llm-7b-gguf`; vLLM y TGI no están documentados para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyay-LLM 7B LoRA (este) | Adaptador sobre 7,6 B | No disponible (ejemplo con 2048) | Derecho indio, ingles | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 128 000 tokens (según model card oficial de Qwen) | Generalista, multilingüe | Apache 2.0 | Ampliamente disponible |
| Adaptadores legales comunitarios sobre Llama o Mistral | 7-8 B | Variable según base | Dominios jurídicos diversos | Según base | Variable, generalmente baja difusión |

La comparación con el base es la más directa: este adaptador hereda la arquitectura y el tokenizador de Qwen2.5-7B-Instruct, pero restringe el comportamiento al dominio legal indio y en inglés, y no documenta el contexto nativo del base. No se dispone de datos de rendimiento comparado con otros adaptadores legales.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el base `unsloth/Qwen2.5-7B-Instruct-bnb-4bit` no funciona.
- El autor declara explícitamente que es una ayuda de estudio y no asesoramiento jurídico; no debe usarse para decisiones legales reales.
- Riesgo elevado de alucinación en citas de artículos, secciones y jurisprudencia, dado el dominio y el tamaño del corpus (12.000 filas de un dataset público).
- Solo soporta inglés; no hay evidencia de calidad en otros idiomas, incluido el hindi u otras lenguas de la India.
- Entrenado sobre un prefijo determinista de 12.000 filas, lo que limita la cobertura del ordenamiento jurídico indio.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al base ni frente a alternativas.
- Proyecto con cero descargas y cero likes: sin validación comunitaria ni mantenimiento demostrado.
- La licencia Apache 2.0 del adaptador no exime de verificar las condiciones del dataset de entrenamiento y del modelo base para uso comercial.
- En producción, requiere revisión humana obligatoria y trazabilidad de las fuentes normativas citadas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Pravincoder/qwen2.5-7b-indian-legal-lora
- Pesos GGUF para Ollama: https://huggingface.co/Pravincoder/nyay-llm-7b-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/Prarabdha/indian-legal-supervised-fine-tuning-data
- Repositorio de código y notebook: https://github.com/pravincoder/Nyay-LLM
