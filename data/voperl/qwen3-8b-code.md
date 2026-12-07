# voperl/Qwen3-8B-Code

## Resumen

Qwen3-8B-Code es un ajuste fino (fine-tuning) del modelo Qwen3-8B de Alibaba, desarrollado por el usuario voperl y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un adaptador LoRA entrenado en dos fases: primero un SFT sobre 15.000 trazas sinteticas de codigo (correccion de bugs, modificacion, generacion y prompts ambiguos) y despues un proceso de aprendizaje por refuerzo con recompensa verificable (RLVR) mediante GRPO sobre 997 problemas de programacion en Python con tests de entrada/salida ocultos.

El objetivo del modelo es la generacion de codigo Python conciso y funcionalmente correcto, entrenado especificamente para responder en formato "no-think" (sin cadenas de razonamiento largas) y con la salida en un unico bloque de codigo. La recompensa del RL se basa en la superacion real de tests ocultos en una sandbox aislada, lo que penaliza soluciones que solo parecen correctas.

El modelo es relevante como ejemplo de aplicacion de RLVR a un modelo de 8B parametros con recursos modestos (el piloto se ejecuto en una RTX L4), y por su enfoque en la verificabilidad funcional del codigo generado en lugar de en la calidad superficial del texto. El repositorio contiene unicamente los pesos del adaptador LoRA (0,2 GB), no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B) con adaptador LoRA |
| Parametros totales | 8B (modelo base); adaptador LoRA con r=16 sobre las 7 proyecciones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | en (segun metadatos); las trazas de entrenamiento estan en ruso e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de 8.000 millones de parametros. Sobre el se aplica un adaptador LoRA de rango 16 sobre las siete proyecciones de atencion y MLP, entrenado con el stack Unsloth + TRL (GRPOTrainer) y vLLM para los rollouts. El entrenamiento consta de dos etapas: (1) SFT sobre 15.000 trazas sinteticas de codigo con la plantilla de chat de Qwen3 y cadenas think de aproximadamente 450 tokens; (2) RLVR con GRPO sobre 997 problemas del dataset open-r1/verifiable-coding-problems-python, filtrados con un criterio estricto de gold (la solucion canonica debe pasar el 100% de los tests ocultos, con una tasa de supervivencia de aproximadamente el 50%).

La recompensa del RL combina comparacion del output en tres niveles (exacta, por tokens y numerica con tolerancia 1e-6), tasa de exito parcial sobre casos ocultos, bonus por solucion completa y una pequena recompensa de formato. Los ejemplos publicos del enunciado se excluyen de la recompensa para evitar atajos de hardcoding. El RL se ejecuto en formato `/no_think` con generaciones de 70 a 600 tokens, hiperparametros lr 5e-6, beta 0.0, temperatura 0.7, num_generations 4-8 y max_completion 2048. El piloto de 30 pasos en una RTX L4 hizo subir la media movil de recompensa de +0.09 a +0.52, con reward_std activa (sin colapso) y longitud de generacion estable.

## Capacidades

- Generacion de codigo Python en un unico bloque, con formato conciso y sin cadenas de razonamiento largas (modo no-think).
- Correccion de bugs y modificacion de codigo existente (entrenado explicitamente en tareas de bugfix y modify).
- Resolucion de problemas de programacion competitiva con entrada/salida por stdin/stdout.
- Generacion de codigo con tool-calling durante la fase SFT (aunque el RL se centro en tareas stdin/stdout).
- Razonamiento matematico basico implicito en los problemas de programacion (no es una capacidad entrenada de forma especifica).
- Capacidades multilingues limitadas: el modelo base Qwen3 es multilingue, pero el ajuste fino se entreno con trazas en ruso e ingles y los metadatos declaran solo ingles.
- No dispone de vision ni audio.

## Casos de uso

- Generacion de funciones Python para problemas con formato stdin/stdout: el modelo esta entrenado para producir un unico bloque de codigo que pasa tests ocultos, ideal para plataformas de evaluacion automatica o jueces en linea.
- Correccion automatica de bugs en pipelines de CI: puede recibir un fragmento de codigo defectuoso y devolver una version corregida en un bloque, integrándose en un paso de pre-revision antes de los tests del repositorio.
- Asistente de programacion en IDE con respuestas cortas: al responder en modo no-think y en un solo bloque, reduce la latencia y el coste de tokens frente a modelos que generan cadenas de razonamiento largas.
- Generacion de soluciones candidatas para ensembles de codigo: util como uno de varios generadores en un sistema que filtra por ejecucion de tests, aprovechando su sesgo hacia codigo funcional verificado.
- Prototipado rapido de scripts de procesamiento de datos: para tareas de transformacion de entrada/salida (parseo, calculo, formateo) donde el modelo ha sido reforzado con recompensa basada en tests.
- Evaluacion de tecnicas RLVR en entornos con GPU modesta: el modelo sirve como referencia reproducible para experimentos de GRPO con recompensa verificable, dado que el piloto cabe en una RTX L4.
- Generacion de casos de prueba o soluciones de referencia en docencia: puede producir soluciones concisas a problemas de programacion que luego se validan contra un juez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la evolucion de la recompensa durante el piloto de RL (media movil de +0.09 a +0.52 en 30 pasos), sin metricas estandar como HumanEval, MBPP, MMLU ni GSM8K.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; requiere cargar el modelo base Qwen3-8B completo para inferencia.
- VRAM estimada para el modelo base en BF16: aproximadamente 16 GB; en cuantizacion 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB (estimaciones habituales para un modelo denso de 8B, no confirmadas en la model card).
- GPU recomendadas: A100, H100 o RTX PRO 6000 (Blackwell) para el entrenamiento completo; RTX L4 fue suficiente para el piloto de 30 pasos de GRPO.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 o cuantizado, y en RTX 3090/4080 con cuantizacion 4-8 bits.
- Opciones de despliegue: transformers con PEFT, vLLM (usado para los rollouts del entrenamiento), llama.cpp/Ollama tras fusionar el adaptador y convertir a GGUF, TGI.
- Latencia y throughput: no disponibles; el entrenamiento limito las generaciones a 70-600 tokens, lo que sugiere respuestas cortas y baja latencia relativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voperl/Qwen3-8B-Code | 8B (LoRA r=16) | no disponible | RLVR sobre tests stdin/stdout, modo no-think | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3-8B | 8B | no disponible en esta ficha | Modelo base generalista con thinking mode | Apache 2.0 | Hugging Face |
| open-r1/verifiable-coding-problems-python | no aplica (dataset) | no aplica | Dataset de problemas verificables usado en el entrenamiento | no disponible | Hugging Face |

La comparacion con alternativas como CodeQwen, DeepSeek-Coder o Qwen2.5-Coder no esta disponible en la informacion proporcionada; no se aportan datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El RL se entreno exclusivamente en tareas stdin/stdout en formato no-think; en otros dominios (tool-calling, revisiones de codigo extensas del SFT) el comportamiento puede degradarse.
- La recompensa se basa en pasar tests, no en la correccion del razonamiento: el modelo puede llegar a soluciones validas con razonamiento impreciso, lo que dificulta auditar su cadena de decision.
- Riesgo de sobreajuste a los formatos de problema del dataset de entrenamiento (entrada/salida por stdin/stdout) y de alucinacion en problemas fuera de distribucion.
- Sesgos conocidos: no documentados en la model card; al entrenarse con trazas en ruso e ingles, el rendimiento en castellano no esta garantizado.
- La model card esta redactada principalmente en ruso; la documentacion en ingles es parcial.
- El repositorio contiene solo el adaptador LoRA, no el modelo fusionado; el despliegue requiere descargar Qwen3-8B por separado y aplicar el adaptador.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3-8B y del dataset de entrenamiento antes de uso comercial.
- No hay datos publicados de benchmarks que permitan estimar su calidad frente a alternativas; el uso en produccion deberia acompanarse de evaluacion propia contra tests.
- La fecha de creacion del repositorio (2026-11-06) y el bajo numero de descargas (60) y likes (1) indican que es un experimento reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voperl/Qwen3-8B-Code
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/verifiable-coding-problems-python
- Unsloth (stack de entrenamiento): https://github.com/unslothai/unsloth
- TRL (GRPOTrainer): https://github.com/huggingface/trl
- vLLM: https://github.com/vllm-project/vllm
