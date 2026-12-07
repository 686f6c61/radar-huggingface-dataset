# waterma/Block-of-Thought-27B-LoRA

## Resumen

Block of Thought 27B LoRA es un adaptador PEFT de tipo LoRA desarrollado por el usuario waterma sobre el modelo base Qwen/Qwen3.8-27B. No se trata de un modelo autónomo, sino de un ajuste fino orientado a una tarea muy concreta: la toma de decisiones estructuradas y autónomas dentro de Minecraft Java Edition, en combinación con el arnés de agente de código abierto Block-of-Thought del mismo autor. El adaptador quedó en tercera posición en la categoría de modelos del certamen 2026 AI Agent for Minecraft Competition.

El adaptador se entrenó mediante un pipeline de destilación QLoRA en dos etapas sobre trayectorias de supervivencia en Minecraft, con supervisión estricta de esquema JSON (campos thought, plan, memory, skill y args). La primera etapa realizó SFT sobre 6.331 trayectorias estructuradas; la segunda aplicó un annealing de alta pureza sobre 1.000 muestras seleccionadas, alcanzando un 100 % de cumplimiento estricto de JSON en el conjunto de validación reservado.

Su relevancia es acotada pero clara: demuestra cómo un adaptador pequeño (unos 934 MB de pesos LoRA) puede especializar un modelo grande de 27B en un protocolo cerrado de ocho habilidades para agentes que juegan, sin necesidad de reentrenar el modelo completo. No está pensado para conversación general ni para aplicaciones críticas de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal Qwen/Qwen3.8-27B; el adaptador cubre 12 módulos lineales (atención, GDN y MLP) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 27B (parámetro nominal) |
| Parametros activos | No disponible (el modelo base no se documenta como MoE en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el autor documenta conversión a GGUF Q8_0 tras fusionar con el base |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 (el modelo base conserva su licencia Apache-2.0 original) |
| Formato de pesos | safetensors (adapter_model.safetensors, ~934 MB); GGUF Q8_0 solo mediante conversión manual |

Otros datos técnicos: r = 32, lora_alpha = 64, lora_dropout = 0.05, bias = none, librería peft 0.21.2, tarea CAUSAL_LM. Checkpoint: Anneal V3, step_1000. Repositorio de 1,0 GB. Revisión del base fijada en 37561816e66b5b9153b1b64c10968c18c1e6f4a0.

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 que se aplica sobre doce proyecciones lineales del modelo base Qwen3.8-27B: q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj, gate_proj, up_proj y down_proj. La presencia de proyecciones in_proj_* y out_proj sugiere que el modelo base incorpora capas de tipo GDN (atención lineal con decaimiento tipo gated delta network), aunque la información disponible no detalla la arquitectura interna completa del base.

El entrenamiento siguió un pipeline de destilación QLoRA en dos etapas. La etapa 1 consistió en SFT sobre 6.331 trayectorias de decisión estructuradas, con supervisión de un esquema JSON estricto de cinco campos. La etapa 2 partió de la etapa 1 (warm start) y aplicó un annealing de una época sobre 1.000 muestras de alta pureza, con lr = 2e-5 y grad_accum = 16, reduciendo la val_loss de 0,9601 a 0,9436. El resultado documentado es un 100 % de cumplimiento estricto de JSON en muestras de validación reservadas. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá del recuento de trayectorias.

## Capacidades

- Selección estructurada de habilidades dentro de un protocolo cerrado de ocho acciones: gather_block, craft_chain, smelt_item, mine_down, explore_move, combat_engage, interact_world y scan_surroundings.
- Generación de decisiones en JSON estricto con los campos thought, plan, memory, skill y args, verificado al 100 % en validación.
- Razonamiento multi-paso orientado a objetivos de supervivencia en Minecraft (recolección, crafteo en cadena, fundición, minería, exploración, combate e interacción con el mundo).
- Uso de herramientas (tool use) mediante la invocación de skills con argumentos tipados.
- Gestión de memoria explícita entre turnos a través del campo memory del esquema de salida.
- Soporte de agentes autónomos en combinación con el arnés Block-of-Thought.
- Capacidades multilingües limitadas a chino e inglés (idiomas declarados en la model card).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido más allá del esquema estructurado.

## Casos de uso

- Agentes que juegan a Minecraft de forma autónoma: el adaptador se integra con el arnés Block-of-Thought para que un agente complete ciclos de supervivencia (recolectar madera, fabricar herramientas, minar, fundir) seleccionando en cada turno una de las ocho skills con argumentos válidos en JSON.
- Investigación en agentes con salida estructurada: sirve como caso de estudio reproducible de cómo un LoRA de rango 32 puede imponer un esquema JSON estricto sobre un modelo de 27B, útil para estudiar conformidad de formato y robustez de parsing.
- Evaluación de pipelines de destilación QLoRA en dos etapas: el par SFT + annealing de alta pureza documentado (con métricas de val_loss y cumplimiento JSON) es un ejemplo concreto para comparar estrategias de ajuste en dominios de acción cerrada.
- Benchmarking de arneses de agentes: al estar acoplado a un protocolo de ocho habilidades y a prompts V5/V6, permite medir la contribución del adaptador frente al modelo base en tareas de planificación de acciones discretas.
- Despliegue local de bajo coste con llama.cpp: el autor documenta la fusión del adaptador con el base y la conversión a GGUF Q8_0 servido con llama-server, con caché de prompt y decodificación especulativa MTP-3, lo que facilita reproducir el entorno de competición en una máquina local.
- Docencia y demostraciones de tool calling: el esquema de cinco campos con skills tipadas es un ejemplo didáctico de function calling restringido a un dominio, útil en talleres sobre agentes y salidas estructuradas.
- Prototipado de controladores de juego por IA: el adaptador puede servir como referencia para diseñar controladores que traduzcan observaciones del entorno en acciones discretas con argumentos verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos aportados por el autor son de entrenamiento y validación interna: val_loss de 0,9601 a 0,9436 en la etapa de annealing y 100 % de cumplimiento estricto de JSON en muestras de validación reservadas. No se ofrecen cifras de MMLU, HumanEval, GSM8K ni métricas específicas de éxito en tareas de Minecraft.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador pesa ~934 MB, pero requiere cargar el modelo base Qwen3.8-27B en bfloat16, lo que implica del orden de 54 GB solo en pesos; con cuantización del base la cifra se reduce, aunque el autor no publica estimaciones.
- GPU recomendadas: no documentadas por el autor. Por el tamaño del base (27B), un despliegue en bfloat16 requiere GPUs de centro de datos con memoria amplia (por ejemplo, A100 80 GB o H100), si bien esta recomendación es una inferencia a partir del tamaño y no un dato publicado.
- ¿Cabe en GPU de consumo? No se confirma. El adaptador por sí solo sí, pero el modelo base completo en bfloat16 no cabe en GPUs de consumo típicas; con cuantización agresiva del base podría ser viable en tarjetas de 24 GB, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: transformers + peft (carga directa del adaptador), y llama.cpp tras fusionar el adaptador con el base y convertir a GGUF Q8_0. El autor documenta el arranque con llama-server, alias qwen3.8-27b-q8_0, puerto 18792, --cache-prompt y decodificación especulativa con --spec-type draft-mtp --spec-draft-n-max 3.
- Latencia y throughput: no disponibles. El autor menciona "inferencia local de baja latencia" como objetivo del despliegue con llama.cpp, pero no aporta números.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador es específico de un dominio (Minecraft) y de un arnés concreto, por lo que las alternativas directas serían otros adaptadores LoRA para el mismo base o para modelos de tamaño similar, de los que no se aportan datos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Block of Thought 27B LoRA | Adaptador sobre base de 27B | No disponible | Apache-2.0 | Hugging Face (adaptador) | Específico de Minecraft y del arnés Block-of-Thought |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se han identificado en la información disponible |

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere el base Qwen/Qwen3.8-27B en la revisión exacta indicada y la librería peft para cargarse.
- Está diseñado exclusivamente para el protocolo de ocho habilidades y los prompts V5/V6 del arnés Block-of-Thought; su uso fuera de ese contexto producirá salidas degeneradas o no conformes.
- No está pensado para conversación general ni para aplicaciones críticas de seguridad, según declara el propio autor.
- Riesgo de alucinación en los campos thought, plan y memory: el 100 % de conformidad JSON no garantiza que el contenido semántico de la decisión sea correcto o ejecutable.
- Idiomas limitados a chino e inglés; no se declara soporte de castellano ni de otros idiomas.
- El repositorio no incluye los pesos completos del base, GGUF preconvertido ni los datos de entrenamiento originales, lo que limita la reproducibilidad completa del pipeline.
- Aunque la licencia es Apache-2.0, el modelo base conserva su propia licencia Apache-2.0; conviene verificar las condiciones del base antes de un uso comercial.
- El adaptador se publicó con cero descargas y cero likes en el momento de la consulta, por lo que no hay validación externa de su comportamiento más allá de la documentación del autor.
- No se documentan sesgos específicos, pero al entrenarse sobre trayectorias de un dominio de juego concreto puede heredar sesgos de las políticas que generaron los datos.

## Enlaces

- Hugging Face: https://huggingface.co/waterma/Block-of-Thought-27B-LoRA
- Repositorio del arnés Block-of-Thought: https://github.com/waterranli/Block-of-Thought
- Documentación de despliegue del arnés: https://github.com/waterranli/Block-of-Thought/blob/main/docs/deployment.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B (revisión 37561816e66b5b9153b1b64c10968c18c1e6f4a0)
