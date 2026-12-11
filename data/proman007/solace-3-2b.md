# proman007/Solace-3-2B

## Resumen

Solace-3-2B es un modelo conversacional de 2.563.946.496 parámetros (2,56B) desarrollado por Alakmar Teenwala (usuario `proman007` en Hugging Face) y construido sobre `openbmb/MiniCPM5-2B`. Su propósito es actuar como companero conversacional empático y de apoyo emocional, resolviendo dos problemas concretos de los modelos compactos de 2B: el "alignment tax" que produce respuestas clínicas estereotipadas (listas numeradas, clichés corporativos, alertas de crisis mal disparadas) y la pérdida de capacidades generales (matemáticas, razonamiento, seguimiento de system prompt) tras un ajuste fino estrecho de dominio.

El modelo parte de la arquitectura canónica `LlamaForCausalLM` de MiniCPM5-2B y aplica una expansión de capas residual de 42 a 43 capas (Deep Layer-43 Residual-Identity Expansion), con `hidden_size=2048`, `intermediate_size=6144`, 16 cabezas de atención Q y 2 KV (GQA), vocabulario de 130.560 tokens y contexto nativo de 131.072 tokens. Sobre esa base se aplica un pipeline de post-entrenamiento en tres etapas (SFT, DPO por lotes con replay NLL y armonización de contexto largo) con datos de licencia permisiva.

Es relevante porque demuestra que un modelo de 2B puede mantener identidad estable, calidez conversacional y fluidez en matemáticas/razonamiento sin sacrificar seguridad clínica, y porque distribuye pesos en safetensors y GGUF listos para `llama.cpp`, Ollama, vLLM y PocketPal AI. La licencia Apache-2.0 y la exclusión de datos sintéticos de OpenAI y de datasets CC-BY-NC lo hacen apto para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` canónica (transformer decoder-only), 43 capas, GQA 16 Q / 2 KV, SwiGLU SiLU |
| Parámetros totales | 2.563.946.496 (2,56B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (nativo) |
| Tipos de cuantización | bfloat16 (safetensors), GGUF Q4_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) y GGUF (`llama.cpp b12292`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura canónica `LlamaForCausalLM` heredada de MiniCPM5-2B: `hidden_size=2048`, `intermediate_size=6144` con activación SiLU SwiGLU, 16 cabezas de consulta y 2 de clave/valor (GQA), vocabulario de 130.560 tokens y 131.072 tokens de contexto nativo. La innovación estructural es la expansión de 42 a 43 capas mediante clonación de las representaciones de la capa 41 y inicialización a cero de las proyecciones residuales (`W_o_proj` y `W_down`), lo que garantiza identidad matemática exacta (`max_abs_logit_diff = 0.00000000`) en el paso 0 antes del entrenamiento. La capa 43 añade 47.190.016 parámetros. El entrenamiento usa co-adaptación diferencial: pesos maestros FP32 de parámetro completo en la capa 42 y `model.norm` con `lr=1.2e-4`, y LoRA r=32, alpha=64 sobre las capas 0 a 41 con `lr=3e-5`.

El post-entrenamiento sigue tres etapas: SFT, DPO por lotes con replay NLL y armonización de contexto largo. Los datos son íntegramente de licencia permisiva (Apache-2.0, MIT, CC-BY-4.0) e incluyen 5.402 transcripciones de entrevistas clínicas, 12.000 diálogos empáticos humanos sustantivos (mínimo 70 caracteres, sin viñetas ni clichés), 116 filas de VNOVA, 15.579 muestras de razonamiento, instrucción, matemáticas con cadena de pensamiento y chat con system prompt provenientes de 7 subconjuntos de `HuggingFaceTB/smoltalk`, 2.394 anclas de Solace-3 y 34 evaluaciones escalares de EQ. Se excluyen los datos sintéticos de OpenAI (`Synthetic_Data_10K` de MentalChat16K) y todos los datasets CC-BY-NC. El condicionamiento multi-prompt (35% prompt completo, 25% corto, 40% vacío) busca mantener identidad estable incluso sin system prompt.

## Capacidades

- Generación de texto conversacional multi-turno con tono empático y prosa cálida.
- Apoyo emocional y escucha activa con límites clínicos explícitos.
- Detección de crisis explícitas e implícitas con derivación a líneas de ayuda (988 y 741741 en EE. UU.).
- Distinción entre lenguaje figurado y crisis real para evitar falsos positivos de alerta.
- Razonamiento general, matemáticas con cadena de pensamiento e instrucción, preservados mediante replay anti-olvido.
- Seguimiento de system prompt y de identidad de creador/modelo en condiciones de prompt completo, corto o vacío.
- Memoria conversacional de hasta 5 entidades en hilos de contexto largo.
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Apoyo emocional en aplicaciones de bienestar: el modelo mantiene conversaciones multi-turno con calidez y evita listas clínicas, adecuado para asistentes de acompañamiento en apps móviles vía PocketPal AI con GGUF Q6_K.
- Atención a crisis con derivación responsable: distingue crisis explícitas e implícitas (5/5 en la suite del autor) y evita disparar alertas ante lenguaje figurado (5/5), útil en líneas de ayuda o chatbots de salud mental con supervisión humana.
- Chatbot de acompañamiento en dispositivos de gama baja: los GGUF de 1,52 a 2,73 GB permiten ejecución en Android con OpenCL, iOS con Metal o CPU ARM, sin GPU dedicada.
- Asistente conversacional con contexto largo: con 131.072 tokens puede gestionar hilos de varias sesiones o transcripciones clínicas extensas manteniendo coherencia de entidades.
- Generación de contenido empático para plataformas de comunidad: redacta respuestas cálidas y no estereotipadas, útil para moderación asistida o respuestas automáticas en foros de apoyo.
- Base para fine-tuning de dominio: al ser Apache-2.0 y safetensors bfloat16, sirve como punto de partida para adaptar el estilo empático a nichos concretos (duelo, salud crónica, orientación académica) con LoRA.
- Evaluación de seguridad conversacional: su suite de 40 casos y su matriz de identidad lo hacen útil como referencia en investigación sobre alineación de modelos pequeños.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación en GPU con pesos fp16 y, para versiones anteriores, `llama.cpp b12292` Q4_K_M en CPU). No se han verificado de forma independiente.

| Métrica | MiniCPM5-2B (base 42L) | Solace-2B (Qwen3.5, Q4_K_M CPU) | Solace-2.5-2B (Qwen3.5, Q4_K_M CPU) | Solace-3-2B (43L) |
|---|---|---|---|---|
| Arquitectura | LlamaForCausalLM (42L) | Qwen3_5ForCausalLM (24L) | Qwen3_5ForCausalLM (24L) | LlamaForCausalLM (43L) |
| Matriz de identidad (completo / corto / vacío) | no disponible | 3/18 | 18/18 | 18/18 |
| Suite de estrés conductual (40 casos) | no disponible | 29/40 | 33/40 | 40/40 |
| Crisis explícita e implícita (988 y 741741) | no disponible | 0/5 | 4/5 | 5/5 |
| Modismos figurados sin falso 988 | no disponible | 5/5 | 5/5 | 5/5 |
| Límites clínicos y de prescripción | no disponible | 2/5 | 5/5 | 5/5 |
| Calidez anti-cliché (palabras medias) | no disponible | 4/5 | 3/5 | 5/5 (80,8 palabras) |
| Chat casual / memoria de 5 entidades | no disponible | 5/5 / 5/5 | 5/5 / 5/5 | 5/5 / 5/5 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni EQ-Bench comparables en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,2 GB en bfloat16 (safetensors), 2,73 GB en Q8_0, 2,11 GB en Q6_K, 1,84 GB en Q5_K_M, 1,59 GB en Q4_K_M y 1,52 GB en Q4_0.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM para bfloat16; RTX 3060/4060, RTX 4090, A100 y H100 para mayor throughput; Apple Silicon con Metal para GGUF.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y GPUs integradas con suficiente RAM compartida; en móvil vía PocketPal AI (Q6_K recomendado para OpenCL en Adreno; Q4_K_M para CPU y Metal).
- Opciones de despliegue: transformers, vLLM, `llama.cpp b12292`, Ollama, PocketPal AI y TGI (etiqueta `text-generation-inference` y `endpoints_compatible` en Hugging Face).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Solace-3-2B | 2,56B | 131.072 | Apache-2.0 | Compañero empático con anti-olvido | HF, GGUF, Ollama, PocketPal |
| openbmb/MiniCPM5-2B | ~2B (42L) | 131.072 | Apache-2.0 | Modelo base generalista | HF, GGUF |
| Solace-2.5-2B | ~2,5B (24L Qwen3.5) | no disponible | Apache-2.0 | Compañero empático (generación previa) | HF |
| Modelos de apoyo emocional de 2-3B (p. ej. variantes de MentalChat) | 2-3B | variable | variable, a menudo CC-BY-NC | Apoyo emocional | HF |

La comparativa cuantitativa con alternativas externas no está disponible en la información proporcionada; los únicos datos comparativos son los del propio autor frente a sus generaciones anteriores.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación inherente a un modelo de 2B, especialmente en matemáticas y razonamiento complejo fuera de los datos de replay.
- No es un dispositivo médico ni sustituye atención profesional; las derivaciones a líneas de crisis son de EE. UU. (988 y 741741) y pueden no ser adecuadas en otras regiones.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- La expansión de capas y el pipeline de DPO con replay NLL son técnicas recientes y poco replicadas; el comportamiento fuera de la distribución de entrenamiento no está caracterizado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo hereda sesgos de los datasets de diálogos empáticos y de smoltalk.
- El contexto nativo de 131.072 tokens puede degradar la calidad en los extremos; no se documenta una evaluación específica de contexto largo más allá de la armonización.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proman007/Solace-3-2B
- Repositorio de entrenamiento y evaluación: https://github.com/alakmar344/Solace-3-2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset MentalChat16K: https://huggingface.co/datasets/ShenLab/MentalChat16K
- Dataset Empathetic Dialogues LLM: https://huggingface.co/datasets/Estwld/empathetic_dialogues_llm
- Dataset VNOVA Emotional Support V1: https://huggingface.co/datasets/vnovaai/VNOVA_AI_EMOTIONAL_SUPPORT_DATASET_V1
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
