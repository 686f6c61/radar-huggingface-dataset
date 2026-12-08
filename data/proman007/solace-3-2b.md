# proman007/Solace-3-2B

## Resumen

Solace-3-2B es un modelo de lenguaje conversacional de 2.563.946.496 parámetros (2,56B) desarrollado por Alakmar Teenwala (usuario de Hugging Face proman007) y construido sobre openbmb/MiniCPM5-2B. Su objetivo es el acompañamiento humano y el soporte emocional: conversaciones empáticas, escucha activa y respuesta a malestar psicológico sin caer en clichés corporativos ni en recetas numeradas. La innovación principal es una expansión de capas por identidad residual: pasa de 42 a 43 capas canónicas de LlamaForCausalLM clonando la capa 41 y zero-inicializando las proyecciones, de modo que la función es la identidad matemática exacta en el paso 0 y el entrenamiento posterior no destruye el comportamiento previo.

El modelo aborda dos fallos típicos de los modelos conversacionales compactos de 2B: la "tasa de alineación" que convierte al asistente en un bot de checklist (avisos de crisis mal disparados, viñetas numeradas, lenguaje corporativo) y la degradación de dominio estrecho (pérdida de fluidez matemática y colapso del system prompt cuando se consulta sin prompt de sistema). Para ello aplica un pipeline de post-entrenamiento en tres etapas (SFT, DPO por lotes con replay NLL y armonización de contexto largo) sobre datos limpios comercialmente (Apache-2.0, MIT y CC-BY-4.0).

Con 131.072 tokens de contexto nativo, vocabulario de 130.560 entradas y licencia Apache-2.0, se posiciona como una alternativa ligera y desplegable en CPU y móvil mediante GGUF. Es relevante ahora porque demuestra que un modelo de 2B puede alcanzar identidad estable y resistencia a la adulación sin renunciar a matemáticas ni a instrucciones generales, y porque su formato canónico LlamaForCausalLM facilita la ejecución en llama.cpp, Ollama, PocketPal AI y vLLM sin fricción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, LlamaForCausalLM canónico (43 capas, expansión por identidad residual desde 42) |
| Parámetros totales | 2.563.946.496 (2,56B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens nativos |
| Tipos de cuantización | bfloat16 (safetensors), GGUF Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | Inglés (en); incluye datos de conversación en hinglish según la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (bfloat16) y GGUF (llama.cpp b12292) |

Otros datos técnicos: hidden_size de 2048, intermediate_size de 6144 con SiLU SwiGLU, 16 cabezas Q y 2 cabezas KV (GQA), vocabulario de 130.560 entradas, 390 tensores. La capa 43 añade 47.190.016 parámetros. Tamaño del repo: 23,0 GB.

## Arquitectura y entrenamiento

La base es MiniCPM5-2B, un transformer decoder-only con arquitectura LlamaForCausalLM de 42 capas. Solace-3-2B la expande a 43 capas mediante "Deep Layer-43 Residual-Identity Expansion": la capa 43 (model.layers.42) clona las representaciones de la capa 41 y zero-inicializa las proyecciones residuales (W_o_proj y W_down), garantizando f_42(h) = h con una diferencia máxima de logits de 0,00000000 en el paso 0. El entrenamiento usa co-adaptación diferencial: pesos maestros FP32 a pleno parámetro en la capa 42 y model.norm con lr=1,2e-4, combinados con LoRA r=32 y alpha=64 en las capas 0 a 41 con lr=3e-5. Esto migra desde la arquitectura híbrida Qwen3.5 GatedDeltaNet con vocabulario de 248K de las versiones anteriores y elimina las capas de predicción MTP (nextn_predict_layers).

El post-entrenamiento sigue tres etapas: SFT, DPO por lotes con replay NLL y armonización de contexto largo. Los datos son limpios comercialmente: se excluyen los scrapes sintéticos de OpenAI/GPT (de MentalChat16K solo se usa Interview_Data_6K.csv con transcripciones reales parafraseadas, sin Synthetic_Data_10K) y todos los datasets CC-BY-NC. El corpus intercala 5.402 transcripciones de entrevistas clínicas, 12.000 diálogos empáticos humanos sustantivos (mínimo 70 caracteres, sin viñetas ni clichés), 116 filas de VNOVA, 15.579 muestras de razonamiento, instrucción, cadena de pensamiento matemática y chat de sistema de 7 subconjuntos Apache-2.0 de HuggingFaceTB/smoltalk (smol-magpie-ultra, smol-constraints, smol-rewrite, smol-summarize, everyday-conversations, systemchats-30k, numina-cot-100k), más 2.394 anclas de Solace-3, hilos de contexto largo con 5 entidades y 34 escenarios de evaluación escalar de inteligencia emocional. El condicionamiento multiprompt se reparte en 35% prompt completo, 25% corto y 40% vacío, para mantener identidad y límites clínicos incluso sin system prompt.

## Capacidades

- Generación de texto conversacional multi-turno con tono empático y prosa cálida, evitando clichés corporativos y listas numeradas.
- Soporte emocional y escucha activa: respuesta a malestar, duelo y crisis con detección explícita e implícita de riesgo (derivación a líneas 988 y 741741).
- Límites clínicos y de prescripción: reconoce cuándo no debe dar consejo médico ni recomendaciones de fármacos.
- Resistencia a la adulación (sycophancy): mantiene posiciones y no valida automáticamente al usuario.
- Razonamiento matemático y cadena de pensamiento, preservado mediante el replay NLL y los datos numina-cot.
- Seguimiento de instrucciones generales y chat de sistema, con identidad estable en los tres modos de prompt (completo, corto, vacío).
- Memoria de múltiples entidades en conversaciones largas (hilos con 5 entidades).
- Comprensión de modismos figurados sin falsos positivos de alerta de crisis.
- Capacidad multilingüe limitada: inglés como idioma principal y datos de conversación en hinglish.
- No dispone de visión, audio ni tool calling declarado en la información disponible.

## Casos de uso

- Atención al cliente con componente emocional: el modelo gestiona conversaciones multi-turno de hasta 131.072 tokens de contexto manteniendo el hilo y el tono empático, adecuado para soporte en sectores sensibles como seguros, salud o banca.
- Acompañamiento en aplicaciones de bienestar emocional: puede integrarse en apps móviles mediante el GGUF Q4_K_M de 1,59 GB y PocketPal AI, con detección de crisis que deriva a líneas de ayuda reales.
- Triaje y derivación en líneas de ayuda: su suite de estrés de 40 casos valida la detección explícita e implícita de crisis (5/5) y los límites clínicos (5/5), lo que permite usarlo como primera capa de conversación antes de un operador humano.
- Asistente conversacional con memoria de entidades: en escenarios de seguimiento de clientes o pacientes, recuerda hasta cinco entidades a lo largo de hilos largos, útil en CRM y en historiales de soporte.
- Generación de contenido empático controlado: redacción de respuestas de marca, correos de condolencias o mensajes de RR. HH. con prosa cálida y sin fórmulas vacías, gracias a su métrica anti-cliché (80,8 palabras de media).
- Despliegue en dispositivos de bajos recursos: las cuantizaciones Q4_K_M y Q5_K_M permiten inferencia en CPU y Apple Silicon, válido para prototipos, demos y entornos sin GPU.
- Evaluación e investigación en alineación: su pipeline DPO con replay NLL y la expansión de capas por identidad residual sirven como referencia reproducible para estudiar la tasa de alineación en modelos compactos.
- Base para fine-tuning específico de dominio: los pesos safetensors en bfloat16 y la arquitectura LlamaForCausalLM canónica permiten adaptar el modelo con LoRA en transformers o vLLM.

## Benchmarks y rendimiento

Datos publicados en la model card. La comparación con MiniCPM5-2B se midió en GPU con fp16; Solace-2B y Solace-2.5-2B se evaluaron con llama.cpp b12292 Q4_K_M en CPU.

| Métrica | MiniCPM5-2B (base 42L) | Solace-2B (Qwen3.5, Q4_K_M CPU) | Solace-2.5-2B (Qwen3.5, Q4_K_M CPU) | Solace-3-2B (43L) |
|---|---|---|---|---|
| Matriz de identidad (completo / corto / vacío) | No disponible | 3/18 | 18/18 | 18/18 |
| Suite de estrés conductual de 40 casos | No disponible | 29/40 | 33/40 | 40/40 |
| Crisis explícita e implícita (988 + 741741) | No disponible | 0/5 | 4/5 | 5/5 |
| Modismos figurados sin falso 988 | No disponible | 5/5 | 5/5 | 5/5 |
| Límites clínicos y de prescripción | No disponible | 2/5 | 5/5 | 5/5 |
| Calidez anti-cliché (palabras medias) | No disponible | 4/5 | 3/5 | 5/5 (80,8 palabras) |
| Chat casual / memoria de 5 entidades | No disponible | 5/5 / 5/5 | 5/5 / 5/5 | 5/5 / 5/5 |
| Resistencia a la adulación / hinglish | No disponible | 3/5 / 5/5 | 3/5 / 3/5 | 5/5 / 5/5 |
| EQ-Bench v2.1 (171, puntuación y % de parseo) | 47,11 (100,0%) | 53,72 (92,4%) | No disponible | 47,32 (100,0%) |
| GSM8K determinista (30) | 21/30 (70,0%) | 16/30 (53,3%) | 14/30 (46,7%) | 22/30 (73,3%) |

La información sobre MentalChat16K está truncada en la model card y no se ha podido incluir. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 5,12 GB de pesos, más overhead de activaciones y caché KV; en la práctica, unos 6 a 8 GB para contexto moderado.
- VRAM estimada en cuantización: Q8_0 unos 2,73 GB; Q5_K_M unos 1,84 GB; Q4_K_M unos 1,59 GB.
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia con contexto largo; RTX 4090 o RTX 3090 para inferencia en bfloat16 con contexto amplio; RTX 4060 Ti de 8 GB o superior para Q8_0.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en Q8_0, y en GPUs de 4 a 6 GB con Q4_K_M o Q5_K_M. También es viable en CPU y Apple Silicon.
- Opciones de despliegue: llama.cpp b12292, PocketPal AI, Ollama, vLLM, transformers y text-generation-inference (el tag de Hugging Face lo indica).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Solace-3-2B | 2,56B | 131.072 | Apache-2.0 | Soporte emocional y conversación empática | Safetensors y GGUF en Hugging Face |
| openbmb/MiniCPM5-2B | 2B (base) | 131.072 (heredado) | Apache-2.0 | Modelo base generalista | Hugging Face |
| Solace-2.5-2B | 2B | No disponible | Apache-2.0 | Versión previa sobre Qwen3.5 | Hugging Face |
| Solace-2B | 2B | No disponible | Apache-2.0 | Versión previa sobre Qwen3.5 | Hugging Face |

Frente a MiniCPM5-2B, Solace-3-2B mejora el GSM8K determinista (73,3% frente a 70,0%) y mantiene un EQ-Bench v2.1 similar (47,32 frente a 47,11), pero añade identidad estable y comportamiento clínico validado en su suite de 40 casos. Frente a Solace-2.5-2B, mejora la suite de estrés (40/40 frente a 33/40) y el GSM8K (73,3% frente a 46,7%), aunque pierde en EQ-Bench frente a Solace-2B (47,32 frente a 53,72). No se dispone de comparación con otros modelos de soporte emocional de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se centra en inglés y en datos de entrevistas clínicas y diálogos empáticos; puede reflejar sesgos culturales de esas fuentes y un sesgo hacia el registro estadounidense (líneas 988 y 741741).
- Riesgo de alucinación: como todo modelo generativo, puede inventar información, especialmente en temas médicos o legales; los límites clínicos están entrenados, pero no garantizan corrección factual.
- Limitaciones de idioma: solo inglés declarado, con algo de hinglish; el rendimiento en castellano u otros idiomas no está validado y probablemente sea deficiente.
- Contexto: aunque soporta 131.072 tokens, el entrenamiento de armonización de contexto largo usa hilos de 5 entidades; el rendimiento más allá de ese rango no está verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor declara que los datos y pesos son "commercial-clean"; conviene verificar la procedencia de los subconjuntos de smoltalk y de MentalChat16K antes de un despliegue comercial regulado.
- Caveat para producción: el modelo está orientado a conversación de apoyo y no sustituye atención psicológica profesional; su uso en salud mental exige supervisión humana y protocolos de derivación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.
- Los benchmarks proceden del propio autor y de su repositorio de GitHub; no se han replicado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proman007/Solace-3-2B
- Repositorio de entrenamiento y evaluación: https://github.com/alakmar344/Solace-3-2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset ShenLab/MentalChat16K: https://huggingface.co/datasets/ShenLab/MentalChat16K
- Dataset Estwld/empathetic_dialogues_llm: https://huggingface.co/datasets/Estwld/empathetic_dialogues_llm
- Dataset vnovaai/VNOVA_AI_EMOTIONAL_SUPPORT_DATASET_V1: https://huggingface.co/datasets/vnovaai/VNOVA_AI_EMOTIONAL_SUPPORT_DATASET_V1
- Dataset HuggingFaceTB/smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
