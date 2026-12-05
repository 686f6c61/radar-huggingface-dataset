# rehanmk/era-agent-v1-lora

## Resumen

era-agent-v1-lora es un adaptador LoRA (Low-Rank Adaptation) de tipo SFT (supervised fine-tuning) publicado por el usuario rehanmk en Hugging Face. El adaptador se ha entrenado sobre el modelo base unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit, una versión cuantizada a 4 bits del modelo Qwen2.5-Coder-7B-Instruct de Alibaba, preparada por Unsloth. El nombre del repositorio sugiere un ajuste orientado a comportamiento de agente, aunque la model card no documenta el dataset ni el objetivo concreto del entrenamiento.

El modelo base Qwen2.5-Coder-7B-Instruct es un transformer decoder-only de 7.600 millones de parámetros, especializado en generación de código, con una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 mediante RoPE scaling). Este adaptador hereda esas capacidades y añade un ajuste fino supervisado del que no se detallan hiperparámetros, datos de entrenamiento ni métricas de evaluación. El repositorio ocupa 0,2 GB, lo que corresponde al tamaño típico de los pesos de un adaptador LoRA de rango bajo.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo de adaptador de agente de código de bajo coste, entrenado con el stack Unsloth + TRL + PEFT. No obstante, la ausencia total de documentación (licencia, idiomas, datos, evaluación) impide recomendar su uso en producción sin una validación previa por parte del equipo que lo adopte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.600 millones (modelo base); el adaptador LoRA añade un número no especificado de parámetros entrenables de bajo rango |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (131.072 con RoPE scaling, según especificaciones de Qwen2.5-Coder) |
| Tipos de cuantizacion | El modelo base referenciado está en bnb-4bit; el adaptador puede combinarse con cuantizaciones GGUF/AWQ/GPTQ del base, no documentadas en el repositorio |
| Idiomas soportados | no disponible en el repositorio; el modelo base Qwen2.5-Coder soporta principalmente inglés y chino, con cobertura limitada de otros idiomas |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atención de causalidad completa, 28 capas, 28 cabezas de atención y embeddings de 3.584 dimensiones. El modelo base fue preentrenado por Alibaba con 5,5 billones de tokens e instruido mediante SFT y DPO; incorpora RoPE, SwiGLU, RMSNorm y atención con GQA. La versión referenciada por el adaptador está cuantizada a 4 bits mediante bitsandbytes (bnb-4bit), lo que reduce el peso del base a aproximadamente 4-5 GB.

El adaptador en sí es un LoRA entrenado con SFT usando el stack Unsloth + TRL + PEFT (framework PEFT 0.22.0 según la model card). No se documentan el número de tokens de entrenamiento, la composición del dataset, el rango del LoRA, el alpha, el learning rate ni si hubo etapas de RLHF o DPO posteriores. Tampoco se especifica si el entrenamiento se realizó sobre la versión cuantizada o sobre pesos en bf16. La única información técnica verificable es la librería (peft), el pipeline (text-generation) y el modelo base.

## Capacidades

- Generación de texto y código: hereda las capacidades de Qwen2.5-Coder-7B-Instruct, incluyendo generación, completado, refactorización y explicación de código en múltiples lenguajes (Python, JavaScript, Java, C++, Go, Rust, SQL, etc.).
- Razonamiento matemático y lógico: el modelo base muestra buen rendimiento en tareas de matemáticas y razonamiento de varios pasos, aunque el adaptador no documenta mejoras específicas.
- Tool calling / function calling: el modelo base Qwen2.5-Coder-Instruct soporta function calling estructurado; se desconoce si el adaptador preserva o modifica este comportamiento.
- Comportamiento de agente: el nombre "era-agent" sugiere un ajuste orientado a flujos multi-paso y uso de herramientas, pero no hay evidencia documentada en la model card.
- Multilingüismo: limitado a los idiomas del base (inglés y chino principalmente); no se documenta soporte de castellano.
- Modo thinking: no disponible en el modelo base Qwen2.5-Coder (el modo de razonamiento explícito con etiquetas think llegó con Qwen3).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de código en IDE: el adaptador puede integrarse en extensiones tipo Continue o Cursor para autocompletado y generación de funciones, aprovechando la especialización en código del base y el posible ajuste a flujos de agente. Requiere validación empírica previa.
- Automatización de tareas de refactorización: dado un repositorio y una instrucción, el modelo puede proponer cambios multi-archivo; el ajuste SFT podría haber especializado el formato de salida, aunque esto no está documentado.
- Agente de resolución de issues: en pipelines de CI/CD, el adaptador podría generar parches candidatos a partir de descripciones de bugs, siempre que se valide su tasa de acierto frente al base sin ajustar.
- Generación de tests unitarios: el modelo base es competente generando tests en pytest, JUnit o Jest; el adaptador podría haberse entrenado para formatos específicos de proyecto, pero no hay evidencia.
- Chat de soporte técnico sobre código: con 32K tokens de contexto, puede mantener conversaciones multi-turno con fragmentos de código largos, útil para asistencia a desarrolladores.
- Prototipado de agentes con tool calling: si el adaptador preserva las capacidades del base, puede usarse en frameworks como LangGraph o AutoGen para tareas de consulta a APIs y ejecución de comandos, con la cautela de que no hay evaluación publicada.
- Fine-tuning posterior como punto de partida: al ser un adaptador LoRA ligero (0,2 GB), sirve como base para experimentos de ajuste adicional en dominios específicos con coste reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación, ni comparación con el modelo base, ni resultados en MMLU, HumanEval, GSM8K o similares. Tampoco se documenta el impacto del ajuste SFT sobre el rendimiento del base.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bnb-4bit ocupa aproximadamente 4-5 GB; con el adaptador LoRA cargado, el total ronda los 5-6 GB en 4 bits. En bf16 completo, el base requiere ~15 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB) para inferencia cómoda en 4 bits o bf16; A100 40 GB o H100 para servir en producción con mayor throughput; L4 o T4 (16 GB) pueden servir en 4 bits con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y superiores, usando cuantización 4 bits.
- Opciones de despliegue: vLLM y TGI para servir en producción (requieren fusionar el adaptador con el base o usar PEFT nativo); llama.cpp/Ollama si se convierte el adaptador a GGUF y se fusiona; transformers + PEFT para prototipado.
- Latencia y throughput estimados: no disponibles. Como referencia, Qwen2.5-Coder-7B en una RTX 4090 en 4 bits suele generar entre 40 y 80 tokens/s según configuración, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rehanmk/era-agent-v1-lora | 7,6B (base) + LoRA | 32K (base) | no disponible | Hugging Face, 0 descargas | Adaptador SFT sin documentación ni evaluación |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 32K (131K con RoPE scaling) | Apache 2.0 | Hugging Face, ampliamente usado | Base oficial, con benchmarks publicados (HumanEval, MBPP, etc.) |
| Qwen2.5-Coder-7B-Instruct-bnb-4bit (Unsloth) | 7,6B | 32K | Apache 2.0 (heredada) | Hugging Face | Versión cuantizada del base, usada como punto de partida de este adaptador |
| DeepSeek-Coder-V2-Lite-Instruct | 16B (2,4B activos, MoE) | 128K | DeepSeek License | Hugging Face | Alternativa MoE con mayor contexto y rendimiento en código |

## Limitaciones y advertencias

- Documentación inexistente: la model card es una plantilla sin rellenar; no hay información sobre datos de entrenamiento, hiperparámetros, evaluación ni uso previsto.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido. El modelo base Qwen2.5-Coder es Apache 2.0, pero el adaptador no declara licencia propia, lo que genera incertidumbre legal.
- Riesgo de alucinación: como todo modelo generativo, especialmente en código, puede producir APIs inexistentes, imports falsos o lógica incorrecta que compile pero falle en tiempo de ejecución.
- Sesgos del modelo base: Qwen2.5-Coder se entrenó mayoritariamente con datos en inglés y chino; el rendimiento en castellano y otros idiomas es inferior y puede producir código con comentarios o nombres de variables en inglés.
- Sin evaluación del ajuste: no hay evidencia de que el adaptador mejore al base en tareas de agente; podría degradar capacidades si el dataset SFT fue de baja calidad o muy estrecho.
- Contexto limitado a 32K por defecto: aunque el base soporta 131K con RoPE scaling, esta configuración no está documentada para el adaptador y puede degradar el rendimiento si se fuerza.
- Repositorio sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta; no hay garantía de soporte ni actualizaciones.
- Uso en producción desaconsejado sin validación: al no haber benchmarks, cualquier despliegue debería ir precedido de una evaluación propia contra el modelo base sin ajustar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rehanmk/era-agent-v1-lora
- Modelo base (Unsloth, bnb-4bit): https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
- Paper de Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación de TRL: https://huggingface.co/docs/trl
- Unsloth: https://github.com/unslothai/unsloth
- Calculadora de impacto ambiental (referenciada en la model card): https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
