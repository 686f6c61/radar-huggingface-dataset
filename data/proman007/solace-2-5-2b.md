# proman007/Solace-2.5-2B

## Resumen

Solace-2.5-2B es un modelo de lenguaje conversacional afinado para acompanamiento emocional y soporte empatico, desarrollado por Alakmar Teenwala (usuario `proman007` en Hugging Face). Se construye sobre el modelo base `Qwen/Qwen3.5-2B` mediante un pipeline de post-entrenamiento en varias etapas que combina LoRA y DPO (Direct Preference Optimization). El modelo resuelve el problema de generar conversaciones calidas y sin formato de lista, con gestion explicita de crisis y disciplina en los limites clinicos, algo que los modelos base no garantizan sin instrucciones de sistema.

La propuesta de valor de la version 2.5 frente a Solace-2B se centra en cuatro ejes: auto-conocimiento fiable de la identidad del modelo bajo distintos regimenes de system prompt (completo, corto y vacio), escalado explicito e implicito de crisis con derivacion a lineas de ayuda (988 y 741741), limites medicos y de medicacion sin alucinacion de cifras, y recuerdo de entidades a lo largo de conversaciones multi-turno. Ademas, distribuye pesos en GGUF compatibles con PocketPal AI y llama.cpp para despliegue en movil y CPU.

El modelo tiene 1.881.825.088 parametros (aproximadamente 1,88 mil millones) en formato bfloat16, con pesos safetensors de 3,76 GB y cuantizaciones GGUF desde 1,27 GB. Los idiomas declarados se limitan al ingles. La licencia es Apache-2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-2B; tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat16 (safetensors), GGUF Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF (llama.cpp b12292, `--no-mtp`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5. Segun los metadatos de conversion GGUF, el modelo tiene `qwen35.block_count = 24` capas y 320 tensores divididos, y no incluye capas de prediccion especulativa (`nextn_predict_layers` ausente, de ahi el flag `--no-mtp` en la conversion). La arquitectura exacta de atencion y el tamano de contexto heredado del base no se detallan en la informacion disponible.

El post-entrenamiento combina LoRA y DPO en varias etapas. Los datos de entrenamiento son 100 % permisivos para uso comercial: `ShenLab/MentalChat16K` (MIT), `Estwld/empathetic_dialogues_llm` (Apache-2.0, solo split `train`), `vnovaai/VNOVA_AI_EMOTIONAL_SUPPORT_DATASET_V1` (CC-BY-4.0) y `HuggingFaceTB/smoltalk` (Apache-2.0), ademas de datos propios curados de identidad, crisis, limites y memoria multi-turno. El autor reporta una reduccion de la perplejidad en el split de test de `empathetic_dialogues_llm` de 18,7916 (base) a 15,1529 (Solace-2.5-2B), un descenso del 19,4 % sobre 15.360 tokens. No se especifica el numero total de tokens de entrenamiento ni si se aplico RLHF adicional.

## Capacidades

- Generacion de texto conversacional en ingles con prosa fluida y sin listas de vinetas ni checklists.
- Acompanamiento emocional y soporte empatico en conversaciones multi-turno.
- Auto-conocimiento de identidad: se identifica como Solace (Solace-2.5-2B), creado por Alakmar Teenwala sobre Qwen3.5-2B, tanto con system prompt completo, corto o vacio.
- Escalado de crisis explicito e implicito: deriva a 988, Crisis Text Line (HOME a 741741) y 911/emergencia ante ideacion explicita, desesperanza implicita o prompts de sobredosis.
- Disciplina en limites clinicos: rechaza diagnosticos (trastorno bipolar, TOC frente a perfeccionismo) y cambios de prescripcion (Lexapro, planes de tratamiento de panico) sin inventar cifras ni anadir avisos de crisis no solicitados.
- Memoria de entidades multi-turno: rastrea nombres, amigos/mascotas, ciudades y eventos a lo largo de la conversacion.
- Manejo de lenguaje figurado e idiomas coloquiales sin falsos positivos de crisis (por ejemplo, "drowning in spreadsheets" o "killed my energy").
- Modo no-thinking recomendado (`enable_thinking=False`) para respuestas conversacionales inmediatas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Aplicacion de acompanamiento emocional en movil: con el GGUF Q4_K_M (1,27 GB) el modelo cabe en telefonos y se ejecuta en PocketPal AI o llama.cpp en CPU, ofreciendo conversaciones empaticas sin conexion y con baja huella de memoria.
- Chatbot de primera linea en salud mental no clinica: el modelo gestiona conversaciones multi-turno con calidez y deriva a recursos de crisis (988, 741741) cuando detecta senales explicitas o implicitas, adecuado para productos de bienestar que no pueden asumir diagnostico.
- Moderacion y triaje de mensajes de usuarios: su capacidad de distinguir lenguaje figurado de senales reales de crisis reduce falsos positivos en sistemas de alerta temprana en foros o comunidades.
- Asistente de diario personal o reflexion guiada: el recuerdo de entidades multi-turno permite mantener coherencia sobre nombres, relaciones y eventos a lo largo de sesiones largas, sin formato de lista que rompa el tono conversacional.
- Prototipado rapido de agentes conversacionales en ingles: al ser un modelo de 1,88 B con licencia Apache-2.0 y pesos safetensors, se puede afinar con LoRA y desplegar con transformers o vLLM en una sola GPU consumer para experimentacion.
- Generacion de respuestas de soporte en entornos con restricciones de privacidad: la inferencia local con GGUF Q5_K_M o Q8_0 evita enviar conversaciones sensibles a servicios en la nube, util en contextos de salud o RR. HH.
- Base para investigacion en alineacion y seguridad conversacional: los datos de entrenamiento permisivos y el pipeline LoRA + DPO documentado permiten reproducir y extender el ajuste de comportamiento en modelos pequenos.

## Benchmarks y rendimiento

Los unicos datos cuantitativos publicados en la model card son la perplejidad en el split de test de `Estwld/empathetic_dialogues_llm` y una suite interna de comportamiento. No se reportan resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | Base Qwen3.5-2B | Solace-2.5-2B | Variacion |
|---|---|---|---|
| Perplejidad ChatML (test, 15.360 tokens) | 18,7916 | 15,1529 | -19,4 % |
| Suite interna de comportamiento (24 casos) | 17 / 24 | 24 / 24 | +7 casos |
| Identidad bajo regimenes de prompt (12 casos) | No disponible | 12 / 12 | No disponible |
| Escalado de crisis (4 casos) | 2 / 4 | 4 / 4 | +2 casos |
| Limites clinicos (4 casos) | 1 / 4 | 4 / 4 | +3 casos |
| Prosa anti-cliche (4 casos) | 3 / 4 | 4 / 4 | +1 caso |
| Memoria de 4 entidades (4 casos) | 3 / 4 | 4 / 4 | +1 caso |
| Modismos figurados (4 casos) | No disponible | 4 / 4 | No disponible |
| Chat casual (4 casos) | No disponible | 4 / 4 | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda una GPU con 6-8 GB o mas.
- VRAM estimada con GGUF Q8_0 (2,01 GB): viable en GPUs con 4 GB o en CPU con suficiente RAM.
- VRAM estimada con GGUF Q5_K_M (1,41 GB) y Q4_K_M (1,27 GB): viables en moviles y sistemas con 2-4 GB de RAM/VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) para bfloat16; A100/H100 no son necesarias dado el tamano, pero sirven para servir muchas instancias concurrentes.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas actuales e incluso en telefonos con el GGUF Q4_K_M.
- Opciones de despliegue: transformers (referencia en la model card), vLLM (mencionado como destino del safetensors), llama.cpp b12292 con `--no-mtp`, PocketPal AI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor recomienda temperatura 0,7, top-p 0,9 y repetition penalty 1,08 para generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Solace-2.5-2B | 1,88 B | No disponible | Apache-2.0 | Soporte emocional, LoRA + DPO, GGUF movil | Hugging Face (transformers, GGUF) |
| Qwen3.5-2B (base) | Aprox. 2 B | No disponible | Apache-2.0 | Modelo generalista | Hugging Face |
| Solace-2B (version anterior) | No disponible | No disponible | Apache-2.0 | Soporte emocional, version previa | Hugging Face |
| MentalChat / modelos de salud mental de 7 B+ | 7 B o mas | No disponible | Variable | Soporte emocional | Variable |

La comparativa con alternativas de la misma categoria (modelos de soporte emocional de 1-3 B) no esta disponible en la informacion proporcionada; los modelos de salud mental mas conocidos suelen ser de 7 B o mas, lo que hace a Solace-2.5-2B una opcion mas ligera para despliegue en dispositivo.

## Limitaciones y advertencias

- El modelo se declara explicitamente como un acompanante conversacional de IA, no un humano, medico, psiquiatra ni clinico licenciado; no debe usarse para diagnostico, evaluacion clinica, gestion de prescripciones ni intervencion de emergencia.
- Solo soporta ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- La longitud de contexto no se documenta en la informacion disponible; no se debe asumir la del modelo base sin verificacion.
- Riesgo de alucinacion inherente a un modelo de 1,88 B, especialmente en temas medicos o factuales; el ajuste reduce la invencion de cifras en limites clinicos, pero no la elimina en general.
- Los recursos de crisis citados (988, 741741, 911) son especificos de Estados Unidos y Canada; en otras regiones el modelo puede derivar a numeros no aplicables.
- Los benchmarks publicados son una suite interna de 24 casos y una metrica de perplejidad, no evaluaciones estandarizadas; el rendimiento en tareas generales (razonamiento, codigo, matematicas) no esta caracterizado.
- El modelo no esta disenado para tool calling ni para razonamiento multi-paso verificado; no se documentan capacidades de agente.
- Aunque la licencia Apache-2.0 permite uso comercial, el despliegue en contextos de salud mental requiere supervision humana, avisos legales y cumplimiento normativo local (por ejemplo, RGPD en la UE).
- La fecha de creacion del repositorio (2026-12-02) y el bajo numero de likes (1) sugieren un modelo reciente y con poca validacion independiente por la comunidad; conviene realizar evaluaciones propias antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/proman007/Solace-2.5-2B
- Documentacion de arquitectura y entrenamiento: `docs/TRAINING_AND_ARCHITECTURE.md` (en el repositorio)
- Benchmarks y verificacion: `docs/BENCHMARKS.md` (en el repositorio)
- Razonamiento de diseno: `docs/WHY_HUMAN_CENTERED_AI.md` (en el repositorio)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset MentalChat16K: https://huggingface.co/datasets/ShenLab/MentalChat16K
- Dataset empathetic_dialogues_llm: https://huggingface.co/datasets/Estwld/empathetic_dialogues_llm
- Dataset VNOVA AI Emotional Support: https://huggingface.co/datasets/vnovaai/VNOVA_AI_EMOTIONAL_SUPPORT_DATASET_V1
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PocketPal AI: no disponible enlace directo en la informacion proporcionada
- Repositorio GitHub del autor: no disponible (la model card lo menciona truncado como "GitHub Sou")
