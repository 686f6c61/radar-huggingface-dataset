# posterior-learning/vanilla-sft-qwen3-vl-8b-thinking

## Resumen

vanilla-sft-qwen3-vl-8b-thinking es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3-VL-8B-Thinking de Alibaba, publicado por el grupo posterior-learning (vinculado al laboratorio declare-lab). No se trata de un modelo entrenado desde cero, sino de un modelo base al que se le ha fusionado un adaptador LoRA de rango 16, dando como resultado un checkpoint completo de 8.767 millones de parametros listo para cargar con transformers.

El modelo forma parte del trabajo de investigacion "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe" (arXiv:2611.32884), que estudia como los agentes de razonamiento a veces responden en contra de sus propias creencias internas. Este checkpoint concreto actua como linea base de SFT "vanilla" sobre trayectorias de un turno, es decir, el punto de partida frente al cual se comparan las variantes entrenadas con RL.

Su relevancia es fundamentalmente de investigacion: permite reproducir el pipeline de experimentos del paper sobre una arquitectura multimodal de 8B con capacidad de vision y modo de razonamiento. Al ser un fine-tune ligero (50 pasos sobre 32 partidas), su comportamiento es muy cercano al del Qwen3-VL-8B-Thinking original, con un sesgo hacia el formato de conversacion de un solo turno empleado en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-lenguaje, con modo thinking |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; compatible con cuantizacion estandar de transformers/llama.cpp en la practica, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL en su variante de 8B con modo thinking: un transformer multimodal que procesa imagen y texto conjuntamente y que genera una cadena de razonamiento antes de la respuesta final (etiquetas think). El checkpoint publicado es el resultado de fusionar un adaptador LoRA (r=16, alpha=32, escala 2.0) sobre el modelo base Qwen/Qwen3-VL-8B-Thinking. La fusion se realizo en fp32 y se almaceno en bf16, afectando a 252 modulos; el resto de tensores son identicos byte a byte al modelo base, y los ficheros de configuracion, tokenizer y plantilla de chat no se han modificado.

El entrenamiento del adaptador consistio en un SFT por turnos ("vanilla_sft_turn_qwen3vl_8b_thinking_suite"): solo la linea de accion, turnos de una linea, pensamientos del modelo base con temperatura 1.0, learning rate 1e-5, 50 pasos sobre 32 partidas, ejecutado en 2 rangos sobre GPUs Server10 (0 y 2), con fecha 14 de noviembre de 2026. El adaptador sustituye a una version anterior con lr 1e-4. No se especifica el volumen total de tokens de entrenamiento ni si hubo RLHF o DPO; el paper asociado emplea aprendizaje por refuerzo con creencias verificables, pero este checkpoint concreto es la linea base de SFT, no la variante RL.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking (cadena de pensamiento antes de responder).
- Comprension de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Generacion de codigo y matematicas heredada del modelo base Qwen3-VL-8B-Thinking.
- Soporte de conversacion multi-turno mediante la plantilla de chat del modelo base.
- Capacidades de agente en entornos con acciones de un turno, que es el formato exacto sobre el que se entreno el adaptador.
- Soporte de tool calling / function calling: no documentado de forma explicita para este checkpoint; depende del modelo base.
- Capacidades multilingues: no documentadas para este checkpoint; heredadas del base pero sin verificar.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigacion sobre fidelidad de agentes: sirve como linea base de SFT para comparar con variantes entrenadas con RL y medir si el agente actua segun sus creencias internas, que es el objeto del paper arXiv:2611.32884.
- Reproduccion de experimentos: al ser un merge determinista y documentado (hash del adaptador, regla de fusion, MERGE-REPORT.json), permite reproducir exactamente los resultados del paper sobre el mismo checkpoint.
- Evaluacion de razonamiento multimodal: util para probar tareas de image-text-to-text donde se quiere una cadena de pensamiento explicita antes de la respuesta.
- Generacion de acciones en entornos simulados: el adaptador se entreno sobre trayectorias de accion de una linea, por lo que encaja en pipelines de agentes que emiten comandos cortos y estructurados.
- Analisis de degradacion por SFT ligero: con solo 50 pasos sobre 32 partidas, es un caso de estudio de como un ajuste minimo desplaza el comportamiento respecto al base, util para estudiar olvido catastrofico y sesgo de formato.
- Prototipado de asistentes visuales: para demos internas de pregunta-respuesta sobre imagenes con razonamiento visible, aprovechando el modo thinking del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 17,5 GB solo para pesos (el repo ocupa 35,1 GB e incluye duplicados como README.base.md y artefactos de merge); con cache KV y overhead de vision, se recomienda 24 GB o mas.
- En cuantizacion de 8 bits: en torno a 9-10 GB de pesos; en 4 bits: en torno a 5-6 GB, aunque la cuantizacion no esta documentada por el autor.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en bf16 sin comprimir y para lotes grandes; RTX 4090 (24 GB) para bf16 con lote pequeno; RTX 3090/4080 (16-24 GB) viables en cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16 con contexto moderado, y en GPUs de 16 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servido, llama.cpp/Ollama para cuantizacion GGUF (no verificadas para esta variante concreta).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| posterior-learning/vanilla-sft-qwen3-vl-8b-thinking | 8,77B | no disponible | imagen-texto | no disponible | SFT ligero sobre Qwen3-VL-8B-Thinking |
| Qwen/Qwen3-VL-8B-Thinking | ~8B | no disponible | imagen-texto | no disponible | Modelo base sin adaptador; referencia directa |
| Qwen/Qwen3-VL-8B-Instruct | ~8B | no disponible | imagen-texto | no disponible | Variante sin modo thinking del mismo tamano |

La comparacion con otros modelos de 8B multimodales (por ejemplo, Llama 3.2 Vision 11B o Gemma 3 en variantes de vision) no se puede completar con datos verificados en la informacion disponible.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base Qwen3-VL-8B-Thinking antes de cualquier despliegue en produccion.
- El adaptador se entreno con muy pocos pasos (50) sobre 32 partidas, por lo que el ajuste es minimo y puede introducir un sesgo de formato hacia turnos de una linea sin mejorar capacidades generales.
- La fusion en bf16 puede producir diferencias numericas menores respecto a ejecutar base + adaptador en tiempo de ejecucion, segun advierte el propio autor.
- Riesgo de alucinacion inherente al modelo base, no mitigado por este SFT.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue equivalente al del base.
- Longitud de contexto no documentada para este checkpoint; conviene asumir la del modelo base y verificarla.
- Uso previsto de investigacion: no hay evaluaciones de seguridad, sesgo ni robustez publicadas para esta variante.
- El repositorio incluye artefactos de merge (MERGE-REPORT.json, README.base.md) que no son necesarios para la inferencia y aumentan el tamano de descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/vanilla-sft-qwen3-vl-8b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
- Paper: https://arxiv.org/abs/2611.32884
- Pagina del proyecto: https://declare-lab.github.io/RLVB/
