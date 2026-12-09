# OzLabs/newton-rl-e2-main-merged

## Resumen

Newton RL E2 (identificador `OzLabs/newton-rl-e2-main-merged`) es un ajuste fino del modelo abierto `openai/gpt-oss-20b` publicado por OzLabs bajo licencia Apache 2.0. Se trata de un modelo de generación de texto de arquitectura transformer con mezcla de expertos (MoE), 20.914 millones de parámetros totales y aproximadamente 3.600 millones de parámetros activos por token, según los datos declarados por OpenAI para el modelo base. El repositorio ocupa 41,9 GB y se distribuye en formato safetensors con la librería `transformers`.

El modelo hereda del base la filosofía de OpenAI para los gpt-oss: razonamiento configurable en niveles (bajo, medio, alto), acceso completo a la cadena de pensamiento mediante etiquetas think, capacidades de agente (function calling, navegación web, ejecución de código Python y salidas estructuradas) y cuantización nativa MXFP4 en la capa MoE, lo que permite ejecutarlo en torno a 16 GB de memoria. OzLabs ha fusionado pesos (`main-merged`) y aplicado un proceso de refuerzo (RL) sobre esa base, aunque la model card publicada reproduce literalmente la del modelo original de OpenAI y no documenta el proceso de entrenamiento propio.

La relevancia de esta ficha es doble: por un lado, permite evaluar un derivado de uno de los modelos abiertos más citados de 2025; por otro, advierte de que el autor no ha publicado detalles sobre el ajuste, los datos usados ni los benchmarks. Cualquier uso en producción debería validarse empíricamente contra el base `gpt-oss-20b`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el modelo base gpt-oss-20b |
| Parámetros totales | 20.914.757.184 (≈20,9 B) |
| Parámetros activos | ≈3,6 B por token (dato del modelo base) |
| Longitud de contexto | no disponible en la información proporcionada (el base gpt-oss-20b declara 131.072 tokens, pero no se confirma para este derivado) |
| Tipos de cuantización | MXFP4 nativa en capas MoE (heredada del base); se esperan GGUF y otras cuantizaciones vía herramientas de la comunidad, no confirmadas en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del `gpt-oss-20b` de OpenAI: un transformer con mezcla de expertos de 21 B de parámetros totales y unos 3,6 B activos, entrenado con cuantización MXFP4 nativa en las capas MoE. El modelo base fue entrenado con el formato de respuesta harmony, que codifica roles, canales de razonamiento y llamadas a herramientas; OpenAI advierte que el modelo no funciona correctamente fuera de ese formato. También incorpora niveles de esfuerzo de razonamiento configurables (bajo, medio, alto) y expone la cadena de pensamiento completa mediante etiquetas think.

Sobre el proceso específico de OzLabs no hay información publicada: la model card es una copia de la de OpenAI y no describe el dataset de RL, el número de pasos, la composición de datos ni si se aplicó DPO, RLHF u otra técnica. El sufijo `main-merged` sugiere una fusión de pesos (posiblemente de adaptadores LoRA o de checkpoints intermedios), y las etiquetas `unsloth` y `halo` apuntan a herramientas de fine-tuning eficiente, pero se trata de inferencias, no de datos confirmados. Tampoco se documenta si se preservó el tokenizador, la plantilla de chat harmony ni la configuración de razonamiento del base.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del base gpt-oss-20b.
- Razonamiento con niveles de esfuerzo configurables (bajo, medio, alto) y cadena de pensamiento accesible mediante etiquetas think.
- Soporte nativo de function calling y tool calling en formato harmony.
- Capacidades de agente: navegación web, ejecución de código Python y salidas estructuradas (structured outputs), según la documentación del base.
- Generación de código y matemáticas (capacidad declarada del base, sin benchmarks específicos para este derivado).
- Compatibilidad con vLLM (endpoints compatibles con la API de OpenAI) y con el ecosistema `transformers`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional con razonamiento visible: el modelo puede exponer su cadena de pensamiento (etiquetas think) para depuración en entornos de desarrollo, ajustando el nivel de esfuerzo según la latencia tolerada.
- Automatización de agentes con tool calling: integrable en pipelines que requieran llamadas a funciones externas, consultas a APIs o ejecución de código Python, aprovechando el formato harmony del base.
- Generación de código en entornos de CI/CD: el modelo puede producir parches y explicaciones, y validarse contra el base gpt-oss-20b antes de desplegarlo en producción.
- Procesamiento de documentos largos: si se confirma la ventana de 131k tokens del base, sería adecuado para resumir contratos, informes técnicos o hilos de soporte extensos; conviene verificar la longitud efectiva en este derivado.
- Despliegue local en estación de trabajo: con cuantización MXFP4 y ~16 GB de memoria, cabe en GPUs de consumo alto (RTX 4090 de 24 GB) o en Mac con memoria unificada suficiente, mediante Ollama o llama.cpp.
- Experimentación académica con RL: al ser un checkpoint fusionado de un proceso de refuerzo, sirve como punto de partida para estudiar la variabilidad de comportamiento respecto al base, siempre que se documente la comparación.
- Chatbot de soporte técnico especializado: si OzLabs ha ajustado el modelo a un dominio concreto (no documentado), podría emplearse en atención al cliente; sin esa información, se recomienda tratar el modelo como un gpt-oss-20b genérico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reproduce la del `gpt-oss-20b` de OpenAI sin añadir métricas propias del ajuste de OzLabs, y no se aportan datos de MMLU, HumanEval, GSM8K ni de evaluaciones de agente para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB con cuantización MXFP4 nativa (dato del base gpt-oss-20b); en FP16/BF16 el peso completo ronda los 42 GB, por lo que requiere múltiples GPU o memoria unificada amplia.
- GPU recomendadas: H100 (80 GB) para FP16 con margen; A100 40/80 GB; RTX 4090 (24 GB) viable con MXFP4 o cuantizaciones GGUF Q4/Q5.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y en Mac con memoria unificada ≥32 GB; en GPUs de 16 GB puede requerir cuantización agresiva y offloading.
- Opciones de despliegue: vLLM (con el wheel específico `vllm==0.10.1+gptoss`), `transformers` (pipeline o `transformers serve`), Ollama (`ollama pull gpt-oss:20b`), LM Studio y llama.cpp para GGUF.
- Latencia y throughput estimados: no disponibles para este derivado; en el base, la cuantización MXFP4 está pensada para baja latencia en una sola GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| OzLabs/newton-rl-e2-main-merged | 20,9 B | ≈3,6 B | no disponible | Apache 2.0 | Ajuste RL de gpt-oss-20b; sin benchmarks publicados |
| openai/gpt-oss-20b | 21 B | ≈3,6 B | 131.072 tokens (según el base) | Apache 2.0 | Modelo original; referencia obligada para comparar |
| openai/gpt-oss-120b | 117 B | 5,1 B | 131.072 tokens (según el base) | Apache 2.0 | Versión mayor para producción en una H100 |
| Qwen2.5-32B / Llama 3.3 70B | 32 B / 70 B | densos | 32k–128k | Apache 2.0 / licencia comunitaria | Alternativas densas de la misma categoría; no comparables directamente en MoE |

La comparación más honesta es contra el propio `gpt-oss-20b`: sin benchmarks del derivado, no hay evidencia de mejora. Frente a modelos densos de 30–70 B, el gpt-oss-20b ofrece menor coste de inferencia por los 3,6 B activos, a cambio de una calidad que en el base ya se sitúa por debajo de los modelos frontera.

## Limitaciones y advertencias

- La model card no documenta el proceso de ajuste de OzLabs: se desconoce el dataset de RL, la metodología y si se preservaron las capacidades del base. Riesgo alto de regresión no medida.
- No hay benchmarks publicados para este checkpoint; cualquier afirmación de mejora respecto al base carece de respaldo empírico.
- Riesgo de alucinación inherente al base gpt-oss-20b, especialmente en tareas de razonamiento largo y en dominios especializados.
- El modelo base requiere el formato harmony; usarlo con otra plantilla de chat puede degradar gravemente la calidad. No se confirma que este derivado mantenga dicha plantilla.
- Sesgos conocidos del base (sesgos de género, raza y sesgos occidentales en los datos de entrenamiento) que el ajuste de OzLabs no corrige necesariamente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene auditar el checkpoint antes de producción.
- Idiomas soportados no declarados; el rendimiento en castellano no está verificado y podría ser inferior al del base.
- El repositorio tiene 17 descargas y 0 likes, lo que sugiere escasa validación comunitaria; no se recomienda como dependencia crítica sin pruebas propias.
- Las etiquetas `unsloth` y `halo` sugieren un pipeline de fine-tuning concreto, pero no se aporta configuración reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OzLabs/newton-rl-e2-main-merged
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Colección gpt-oss: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- System card: https://openai.com/index/gpt-oss-model-card
- Cookbook de gpt-oss: https://cookbook.openai.com/topic/gpt-oss
- Guía de vLLM: https://cookbook.openai.com/articles/gpt-oss/run-vllm
- Guía de Ollama: https://cookbook.openai.com/articles/gpt-oss/run-locally-ollama
- Guía de Transformers: https://cookbook.openai.com/articles/gpt-oss/run-transformers
- Lista de recursos de la comunidad: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
