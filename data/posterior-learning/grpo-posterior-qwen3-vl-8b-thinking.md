# posterior-learning/grpo-posterior-qwen3-vl-8b-thinking

## Resumen

grpo-posterior-qwen3-vl-8b-thinking es un ajuste fino del modelo multimodal Qwen3-VL-8B-Thinking, publicado por el colectivo posterior-learning. Se trata de un modelo resultante de fusionar (merge) un adaptador LoRA entrenado con GRPO sobre el modelo base, orientado a un problema concreto de razonamiento en agentes: la discrepancia entre lo que un agente cree y lo que finalmente responde. El trabajo se enmarca en el articulo arXiv:2611.32884, centrado en el aprendizaje por refuerzo con creencias verificables.

El modelo conserva la arquitectura y el peso del Qwen3-VL-8B-Thinking original (8.767 millones de parametros), por lo que mantiene sus capacidades de vision-lenguaje y su modo de razonamiento extendido. La intervencion se limita a 252 modulos LoRA fusionados en bf16, con el resto de tensores identicos byte a byte al modelo base. El entrenamiento se detuvo de forma temprana por una guarda de divergencia KL, tras 35 de las 50 actualizaciones previstas.

Es relevante para investigadores interesados en RL aplicado a agentes con herramientas y en la alineacion entre creencias internas y acciones externas. Al ser un merge de pesos completos, puede desplegarse con el mismo stack que el modelo base (transformers, vLLM, etc.), aunque su licencia no esta declarada de forma explicita en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL), con modo thinking |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; el modelo base admite cuantizacion GGUF/AWQ, pero no se confirma para este merge) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Thinking, un transformer multimodal que procesa imagen y texto y que incorpora un modo de razonamiento extendido con etiquetas think. Sobre esa base se entreno un adaptador LoRA de rango 16 y alpha 32 mediante GRPO (Group Relative Policy Optimization) con clip 20, epsilon 0.2 y normalizacion 1, usando atencion flash_attention_3. El objetivo de recompensa combina terminos line_wide, line_target (0.1) y score_presence (1), con un tope de razonamiento de 8192 tokens. El entrenamiento uso 8 juegos y 50 actualizaciones previstas, con learning rate 1e-5, temperatura 1.0 y penalizacion de presencia 1.5.

El run se detuvo por una guarda KL de 0.015 nats por token en la actualizacion 35 (las actualizaciones 36 a 50 se omitieron). El adaptador final se fusiono en el modelo base con la regla W <- W + (lora_alpha / r) * B @ A (escala 2.0), calculada en fp32 y almacenada en bf16, afectando a 252 modulos. Las comprobaciones de merge (MERGE-REPORT.json) verifican que 3 modulos aleatorios estan dentro del redondeo bf16 y que 498 tensores restantes son identicos byte a byte al base.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Modo thinking con etiquetas think, con tope de 8192 tokens durante el entrenamiento.
- Razonamiento de varios pasos orientado a agentes que usan herramientas.
- Alineacion entre creencias internas y respuestas/acciones (objetivo del paper).
- Procesamiento de imagenes junto a texto (heredado de Qwen3-VL-8B-Thinking).
- Soporte de conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponibles de forma explicita en la informacion.

## Casos de uso

- Investigacion en RL para agentes: reproducir o extender el experimento del paper sobre creencias verificables, usando este merge como punto de partida o referencia.
- Evaluacion de coherencia creencia-accion: medir si el agente actua conforme a lo que "cree" en tareas con herramientas, comparando con el modelo base.
- Analisis de razonamiento multimodal: estudiar como el modo thinking afecta a tareas de image-text-to-text en las que se requiere justificar decisiones.
- Prototipado de agentes con tool calling: integrar el modelo en pipelines que requieran pasos intermedios de razonamiento y verificacion.
- Comparativas de ajuste fino: usar el modelo como ejemplo de merge LoRA con control de divergencia KL y validacion byte a byte.
- Docencia y divulgacion: ilustrar el efecto de GRPO y de las guardas KL en un modelo de 8.7B parametros con capacidades de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bf16, los 8.767 millones de parametros ocupan aproximadamente 17.5 GB de pesos, por lo que se necesitan del orden de 18 a 24 GB de VRAM para inferencia, mas el overhead de cache KV y del procesador de vision.
- GPU recomendadas: A100 (40/80 GB), H100, L40S; en consumer, RTX 4090 (24 GB) puede ser ajustada en bf16 y mas holgada con cuantizacion.
- Cabe en consumer GPU: si, en RTX 4090 y en GPUs de 24 GB con cuantizacion; en 16 GB requeriria cuantizacion agresiva (no confirmada para este merge).
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI previsiblemente compatibles al mantener la arquitectura del base; llama.cpp/Ollama requeririan conversion a GGUF no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| grpo-posterior-qwen3-vl-8b-thinking | 8.767 M | no disponible | no disponible | Merge LoRA GRPO sobre Qwen3-VL-8B-Thinking |
| Qwen/Qwen3-VL-8B-Thinking | 8.767 M | no disponible | no disponible | Modelo base, sin ajuste GRPO |
| Alternativas de 8B multimodales | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- El entrenamiento se detuvo por la guarda KL en la actualizacion 35; el adaptador final corresponde a ese punto, no a las 50 actualizaciones previstas.
- El merge en bf16 puede producir diferencias numericas ligeras frente a base + adaptador en tiempo de ejecucion.
- Licencia no declarada: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas soportados no declarados; el comportamiento multilingue depende del modelo base.
- Riesgo de alucinacion inherente a modelos de lenguaje y a modos thinking largos (hasta 8192 tokens).
- Sesgos no documentados en la informacion disponible.
- Modelo de investigacion con pocas descargas (71) y sin benchmarks publicados; no recomendado para produccion sin evaluacion propia.
- El ajuste esta orientado a un objetivo muy especifico (creencias verificables en agentes); su ventaja frente al base en tareas generales no esta cuantificada.

## Enlaces

- Hugging Face: https://huggingface.co/posterior-learning/grpo-posterior-qwen3-vl-8b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
- Paper: https://arxiv.org/abs/2611.32884
- Project page: https://declare-lab.github.io/RLVB/
