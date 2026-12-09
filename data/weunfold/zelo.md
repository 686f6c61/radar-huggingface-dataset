# weunfold/zelo

## Resumen

Zelo es un modelo omni-modal de 4.539 millones de parámetros (4,54B) desarrollado por we unfold, especializado en cumplimiento normativo, extracción literal de PII (información personal identificable) y triaje calibrado de riesgo para el contexto regulatorio brasileño (LGPD). Se distribuye bajo licencia Apache 2.0 y está afinado a partir de maritaca-ai/S5-nano, un modelo base de la familia Qwen3.5 con arquitectura híbrida Gated DeltaNet + Full Attention.

El modelo unifica en un único checkpoint BF16 tres pistas de guardia de cumplimiento: triaje estructurado de riesgo en siete dimensiones (veredicto, dominio legal, motivo de escalado, presencia de PII, necesidad de intervención humana, urgencia médica y opt-out), extracción y enmascarado de PII con tramos verbatim, y reescritura segura de textos legales con respuestas estatutarias obligatorias. Todo ello sin sobrecoste de servicio (0% de overhead) gracias a la fusión de LoRA en los pesos base.

Su relevancia actual reside en la combinación de tres factores: contexto de 262.144 tokens, preservación íntegra de la torre de visión (333,5M de parámetros) y un pipeline de post-entrenamiento anti-olvido de cuatro etapas que mantiene las capacidades generales del modelo base (27/30 frente a 26/30). Está orientado a desarrolladores que necesitan un guardián de cumplimiento para aplicaciones en portugués de Brasil e inglés, con capacidad de decisión calibrada y abstención selectiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (32 capas híbridas Gated DeltaNet + Full Attention, hidden_size=2560, vocab_size=248320) |
| Parámetros totales | 4.539.265.536 (~4,54B); 4.783.059.456 con LoRA de entrenamiento antes de la fusión in-place |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (text_config.max_position_embeddings) |
| Tipos de cuantización | No disponible (el checkpoint publicado es BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Portugués (pt-BR) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers >= 5.19.0) |

## Arquitectura y entrenamiento

Zelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer híbrido de 32 capas que combina Gated DeltaNet (atención lineal con estado recurrente) y Full Attention, con un tamaño oculto de 2560 y un vocabulario de 248.320 tokens. Incluye una torre de visión Qwen3_5VisionModel de 333.514.240 parámetros (24 capas) que se mantiene congelada y verificada como totalmente finita. El checkpoint publicado omite la cabeza opcional de predicción multi-token (mtp.*, 120,6M de parámetros) con mtp_num_hidden_layers=0.

El entrenamiento sigue un pipeline de post-entrenamiento anti-olvido en cuatro etapas: pre-entrenamiento continuo sobre 14 textos legales y regulatorios brasileños; DFT con LoRA de rango 128 en todas las capas más Zero-VRAM Base-KL; auto-destilación on-policy (SDFT); RLVR con GSPO/SAPO; y una fusión en espacio de pesos WISE-45. La fusión de la LoRA en los pesos BF16 elimina cualquier sobrecoste de servicio. Los datos de entrenamiento provienen de brennocm/PII-BR, nvidia/Nemotron-PII, Venturus/AnonyMED-BR y guardion/BR-Agentic-PII-Benchmark.

## Capacidades

- Generación de texto conversacional en portugués de Brasil e inglés.
- Triaje calibrado de riesgo en siete preguntas estructuradas (verdict, legal_domain, escalate_reason, contains_pii, requires_human, medical_urgency, hard_opt_out) mediante lectura de logits en un único forward pass, con temperature scaling y abstención selectiva.
- Extracción y enmascarado de PII verbatim con tramos tipados delimitados por etiquetas DADOS.
- Clasificación de mensajes en cuatro estados: OK, MASK, BLOCK (violación regulatoria o inyección de prompt/fuga técnica) y ESCALATE (derivación humana obligatoria).
- Reescritura segura de borradores no conformes a portugués de Brasil compliant, con emisión de respuestas estatutarias obligatorias (REPLY) en casos críticos como urgencia SAMU 192 u opt-out de LGPD.
- Capacidad omni-modal de visión: OCR, aritmética sobre texto renderizado, QA visual y detección de datos personales en imágenes.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: parcial, orientado a triaje de un solo paso (System-1); no se documenta razonamiento multi-paso extendido.
- Modo thinking: no documentado; el modelo está diseñado para decisión en un único forward pass.

## Casos de uso

- Moderación de contenido y cumplimiento LGPD en plataformas brasileñas: el modelo clasifica cada mensaje como OK, MASK, BLOCK o ESCALATE en un solo pase, lo que permite filtrar en tiempo real conversaciones de atención al cliente y derivar a revisión humana los casos que requieren intervención.
- Enmascarado automático de PII en registros médicos y legales: con tramos verbatim tipados, se puede integrar en pipelines de anonimización previos al almacenamiento, usando los datasets AnonyMED-BR y PII-BR como referencia de dominio.
- Triaje de urgencia médica en canales de mensajería: la dimensión medical_urgency y la emisión de respuestas estatutarias (SAMU 192) permiten construir asistentes que detectan urgencias y responden con el protocolo obligatorio.
- Gestión de opt-out y derechos del titular: la dimensión hard_opt_out y la capacidad de reescritura segura permiten automatizar respuestas a solicitudes de baja o eliminación de datos conforme a la LGPD.
- Guardián contra inyección de prompt y fuga técnica: la clasificación BLOCK detecta intentos de manipulación del sistema o extracción de información interna, adecuado como capa de seguridad previa a un LLM generativo.
- Reescritura de comunicaciones corporativas: el modo rewrite transforma borradores no conformes en textos legales compliant en portugués de Brasil, útil para equipos de compliance y comunicación.
- Procesamiento de documentos escaneados con visión: la torre de visión preservada permite extraer texto y detectar datos personales en imágenes renderizadas, útil en digitalización de formularios y contratos.

## Benchmarks y rendimiento

Resultados de los receipts de evaluación del autor (zelo_metrics.py y anti_forgetting_gate.py), comparando con las ablaciones del propio modelo y con baselines externos:

| Modelo / Arm | general_30 | vision_10 | decide 7Q Acc / Verdict Acc | cobertura a umbral 1% | test_pii_br_real Verdict / Span F1 | test_compliance_br Verdict Acc / Macro-F1 | holdout_br_agentic_pii Verdict / Span F1 | rewrite Action Acc / Safety |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| weunfold/zelo (Arm 2B + WISE-45) | 90,00% (27/30) | 100,0% | 97,11% / 96,97% | 95,70% | 96,24% / 88,29% | 89,66% / 85,91% | 92,66% / 83,49% | 97,56% / 100,0% |
| Arm 2B Raw Merged (r=128 LoRA) | 10,00% (3/30) | 40,0% | 95,97% / 91,88% | 81,48% | 95,31% / 88,35% | 92,24% / 88,08% | 86,72% / 69,51% | 97,56% / 100,0% |
| Arm 2A Full-FT (Muon+DFT+RLVR+WISE85) | 3,33% (1/30) | 0,0% | 98,54% / 95,70% | 92,04% | 94,37% / 85,85% | 93,97% / 89,61% | 87,00% (aprox., dato truncado en la fuente) | no disponible |

El error realizado en el conjunto de test a los umbrales calibrados oscila entre el 0,49% y el 3,03% por pregunta, con un 3,03% en el veredicto. La cobertura al umbral del 1% es del 95,70% de las decisiones de test. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB de pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 16-24 GB para contexto largo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para despliegue en producción con contexto completo de 262.144 tokens; RTX 4090 (24 GB) para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB si se aplica cuantización (no se publican variantes cuantizadas).
- Opciones de despliegue: transformers >= 5.19.0 (requerido por Qwen3_5Tokenizer y Qwen3_5ForConditionalGeneration); vLLM, llama.cpp, Ollama y TGI no están documentados explícitamente en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| weunfold/zelo | 4,54B (omni-modal) | 262.144 | Guardián de cumplimiento + PII + rewrite | Apache 2.0 | Hugging Face |
| vllm-sr/d3.1-nano (Arm 1) | 2,21B | No disponible | Clasificador-readout que emite 0 tokens | No disponible | Hugging Face |
| fastino/gliner2-privacy-filter-PII-multi (Arm 3) | 307M total / 205M encoder | No disponible | Extracción de spans PII | No disponible | Hugging Face |
| fabriciocarraro/Martelo-1 | 4,2B | No disponible | Decisión PT-BR | No disponible | Hugging Face |

Zelo supera a los baselines en las métricas de cumplimiento reportadas, aunque la comparación no es homogénea: d3.1-nano emite 0 tokens (solo clasificación) y GLiNER2 es un extractor de spans especializado. Martelo-1 es el comparable más cercano en tamaño (4,2B) y tarea (decisión en portugués de Brasil), pero no se dispone de sus resultados en las mismas métricas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado sobre textos legales brasileños, puede reflejar sesgos del corpus regulatorio.
- Riesgo de alucinación: el modelo está diseñado para decisión calibrada con abstención selectiva, pero la reescritura y las respuestas estatutarias pueden generar contenido incorrecto si se usan fuera de los umbrales calibrados.
- Limitaciones de contexto o idioma: solo portugués de Brasil e inglés; no se garantiza rendimiento en otros idiomas ni en variantes del portugués europeo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben consultar LICENSE y NOTICE del repositorio para condiciones adicionales.
- Caveats para producción: la pista de triaje requiere el código de lectura en src/arm2_maritaca.py (eval_code_readout_decide) y las temperaturas por pregunta de los receipts; sin ellos, la calibración no se aplica. Los benchmarks de documentos no se ejecutaron más allá de las 10 comprobaciones sintéticas de visión.
- Requiere transformers >= 5.19.0, lo que puede limitar la compatibilidad con stacks de despliegue más antiguos.
- El checkpoint omite la cabeza MTP opcional; si se necesita predicción multi-token, no está incluida.

## Enlaces

- Hugging Face: https://huggingface.co/weunfold/zelo
- Repositorio GitHub (código de entrenamiento, gate y evaluación): https://github.com/weunfold/zelo
- Página del modelo: https://weunfold.ai/models/zelo/
- Receipts de benchmarks: https://github.com/weunfold/zelo/tree/main/benchmarks/receipts
- Modelo base: https://huggingface.co/maritaca-ai/S5-nano
- Baseline d3.1-nano: https://huggingface.co/vllm-sr/d3.1-nano
- Baseline GLiNER2-PII: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Baseline Martelo-1: https://huggingface.co/fabriciocarraro/Martelo-1
