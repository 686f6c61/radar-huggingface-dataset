# richmondsin/Qwen3.5-4B-RLVB-EM

## Resumen

Qwen3.5-4B-RLVB-EM es un ajuste fino del modelo multimodal Qwen/Qwen3.5-4B, publicado por el investigador Richmond Sin Jing Xuan en colaboración con Peilin Feng, Wenbin Wang y Soujanya Poria (Declare Lab). El modelo se obtiene fusionando un adaptador LoRA entrenado con una técnica de aprendizaje por refuerzo denominada Posterior Learning (PL), cuyo objetivo es que el agente actúe de forma coherente con sus propias creencias internas en lugar de contradecirlas en la respuesta final. El problema que aborda es el de los "agentes perezosos" que responden en contra de lo que su representación interna indica, un fallo relevante en tareas de razonamiento multi-paso y planificación.

Técnicamente es un transformer multimodal de tipo image-text-to-text con 4.659.865.088 parámetros (aproximadamente 4,66 mil millones), derivado íntegramente del Qwen3.5-4B. La fusión se realizó en bf16 sobre 200 módulos LoRA, manteniendo el resto de tensores byte-idénticos al modelo base. El resultado es un checkpoint estándar de transformers, sin dependencia de PEFT en tiempo de inferencia, lo que simplifica su despliegue.

Su relevancia radica en que introduce una metodología de entrenamiento verificable (RLVB, Reinforcement Learning with Verifiable Beliefs) aplicada a un modelo pequeño y desplegable en hardware de consumo, con mejoras medibles en suites de evaluación de agentes. El modelo está asociado al artículo arXiv:2611.32884 y mantiene compatibilidad con endpoints estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-4B |
| Parámetros totales | 4.659.865.088 (~4,66 B) |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible (el base Qwen3.5-4B define el contexto; no se especifica en la ficha) |
| Tipos de cuantización | no disponible (pesos en bf16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), librería transformers |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamaño del repo | 9,3 GB |
| Módulos LoRA fusionados | 200 |
| Escala de fusión | lora_alpha / r = 32 / 16 = 2,0 (fp32, almacenado en bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B, un transformer multimodal capaz de procesar entradas de imagen y texto. Sobre esta base se aplicó un adaptador LoRA de rango 16 y alpha 32, entrenado con la técnica Posterior Learning (PL) bajo la configuración `suite_qwen35_4b_presence_8k`. El entrenamiento empleó 8 juegos de la suite, un learning rate de 1e-5, temperatura 1.0, penalización de presencia 1.5 y un límite de razonamiento ("thinking cap") de 8.192 tokens. La configuración incluye `line_wide`, `line_target` 0.1 y `score_presence` 1.

La innovación central es el aprendizaje por refuerzo con creencias verificables (RLVB): se entrena al agente para que su acción final sea consistente con la creencia que ha expresado internamente, penalizando la discrepancia entre ambas. La fusión se realizó siguiendo la regla `W <- W + (lora_alpha / r) * B @ A` en fp32 y almacenamiento en bf16, con verificación en `MERGE-REPORT.json`: 3 módulos aleatorios dentro del redondeo bf16 esperado, 538 tensores byte-idénticos al base y un total de bytes de tensores igual al del modelo original (9.319.737.856 bytes). Los ficheros no-peso (config, tokenizer, chat template, processor, generation config) son los del modelo base sin modificar.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del base.
- Razonamiento multi-paso con modo de pensamiento ("thinking") limitado a 8.192 tokens en el entrenamiento.
- Coherencia creencia-acción mejorada: el modelo tiende a actuar según su creencia interna verificable, objetivo central del ajuste.
- Capacidades de agente en entornos tipo juego (RoboQuest, suites de integración).
- Soporte de tool calling / function calling: no disponible explícitamente en la información; se asume el del base Qwen3.5-4B, sin confirmar.
- Capacidades multilingües: no disponibles en la ficha.
- Compatibilidad con endpoints (`endpoints_compatible`).

## Casos de uso

- Agentes de razonamiento en entornos simulados: el modelo está entrenado específicamente para mantener coherencia entre creencia y acción, lo que lo hace adecuado para tareas de planificación donde el agente debe actuar según lo que cree saber, como RoboQuest o suites de integración.
- Evaluación de investigación en RL con retroalimentación verificable: sirve como checkpoint de referencia para reproducir los resultados del paper arXiv:2611.32884 y comparar contra el base Qwen3.5-4B.
- Asistentes conversacionales multimodales: al heredar el pipeline image-text-to-text, puede gestionar diálogos que combinan imágenes y texto, útil en soporte técnico con capturas o documentación visual.
- Prototipado de agentes en hardware de consumo: con ~4,66 B de parámetros en bf16 (unos 9,3 GB), cabe en GPUs de gama alta de consumo y permite experimentar con razonamiento multi-paso sin infraestructura de datacenter.
- Investigación sobre alineación creencia-acción: permite estudiar cómo un ajuste LoRA pequeño modifica el comportamiento de un modelo base en tareas de consistencia interna.
- Despliegue en pipelines de transformers: al ser un checkpoint fusionado estándar, se integra directamente en `transformers` sin necesidad de cargar adaptadores PEFT, simplificando el serving.
- Fine-tuning posterior: sirve como punto de partida para nuevos ajustes, ya que mantiene la estructura y ficheros del base.

## Benchmarks y rendimiento

Resultados reportados en la model card (split de validación de los 8 juegos: 512 episodios, 2 semillas; test: 3 semillas, turno de creencia + acción):

| Benchmark | Qwen3.5-4B-RLVB-EM | Qwen/Qwen3.5-4B |
|---|---|---|
| Validación (8 juegos) | 0,506 | 0,433 |
| RoboQuest (test) | 47,3 | 41,5 |
| Integration expansion (test) | 28,1 | 24,3 |
| test_suite games (test) | 45,6 | 39,3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: ~9,3 GB solo para pesos; con overhead de activaciones y KV cache, se recomienda 16-24 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 para serving de alta concurrencia; RTX 4090 (24 GB) para inferencia individual en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización (no publicada oficialmente).
- Opciones de despliegue: transformers (nativo), vLLM y TGI (compatibles con checkpoints estándar, aunque no verificados en la ficha), llama.cpp/Ollama solo si se generan cuantizaciones GGUF (no disponibles).
- Latencia y throughput: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-RLVB-EM | ~4,66 B | no disponible | Multimodal + RL creencia-acción | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B | ~4,66 B | no disponible | Multimodal base | no disponible | Hugging Face |
| Alternativas de ~4 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es contra su modelo base, Qwen/Qwen3.5-4B, sobre el que mejora en todos los benchmarks reportados (validación 0,506 vs 0,433; RoboQuest 47,3 vs 41,5). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base Qwen3.5-4B y la del checkpoint fusionado.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del base y no está verificado.
- Riesgo de alucinación inherente a modelos de ~4 B; el ajuste no elimina este comportamiento, solo mejora la coherencia creencia-acción en las suites evaluadas.
- Los benchmarks reportados son específicos de juegos y suites del paper (RoboQuest, Integration expansion, test_suite games), no de tareas generales; la generalización a otros dominios no está demostrada.
- La fusión en bf16 puede producir diferencias numéricas menores frente a base + adaptador en tiempo de ejecución.
- El "thinking cap" de 8.192 tokens durante el entrenamiento puede limitar el razonamiento en tareas que requieran cadenas más largas.
- Sesgos conocidos: no documentados; se heredan los del modelo base, no auditados en esta ficha.
- Solo 73 descargas y 2 likes en el momento de la consulta: comunidad pequeña, soporte limitado.
- Contexto máximo no especificado en la ficha; debe consultarse la configuración del base.

## Enlaces

- Hugging Face: https://huggingface.co/richmondsin/Qwen3.5-4B-RLVB-EM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Página del proyecto: https://declare-lab.github.io/RLVB/
