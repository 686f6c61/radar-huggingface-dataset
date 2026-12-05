# posterior-learning/vbppo-qwen3-vl-8b-thinking

## Resumen

vbppo-qwen3-vl-8b-thinking es un ajuste fino del modelo multimodal Qwen/Qwen3-VL-8B-Thinking, publicado por el grupo posterior-learning (vinculado al laboratorio DECLARE de Soujanya Poria). No se trata de un modelo entrenado desde cero, sino de un merge del adaptador LoRA resultante de un entrenamiento con VB-PPO (Verbalized-Belief PPO) sobre el modelo base, de modo que los pesos finales son idénticos al base salvo en los 252 módulos afectados por el adaptador.

El objetivo del trabajo es corregir el fenómeno que los autores denominan "agentes perezosos": agentes de razonamiento que verbalizan una creencia sobre el estado del entorno pero actúan en contra de ella. Para ello, el entrenamiento introduce un reward específico sobre los tokens de creencia, evaluado por un juez LLM (DeepSeek V4.1 Flash), combinado con el reward de resultado habitual mediante un crítico con GAE. El escenario de entrenamiento son juegos multi-turno (suite_train_v1, 16 juegos por actualización, 50 actualizaciones).

Es relevante porque ofrece un punto de partida reproducible para investigar alineación de creencias y acciones en agentes multimodales con ventanas de contexto largas (hasta 81.920 tokens de respuesta por partida y un límite de 16.384 tokens de pensamiento por turno). El modelo tiene 8.767.123.696 parámetros y un repositorio de 17,5 GB en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-lenguaje; pesos base con LoRA fusionado |
| Parametros totales | 8.767.123.696 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso un limite de 16.384 tokens de pensamiento por turno y partidas de hasta 81.920 tokens de respuesta) |
| Tipos de cuantizacion | No disponible (pesos almacenados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Thinking, un transformer multimodal de tipo vision-lenguaje con modo de razonamiento (etiquetas think). Sobre él se aplicó un adaptador LoRA de rango 16 y alpha 32 sobre las proyecciones q, k, v, o, gate, up y down, entrenado con VB-PPO, una variante de PPO adaptada de Agent-BRACE (arXiv 2605.11436) en su forma por turno: cada turno el modelo emite un pensamiento, un estado de creencia y una acción. Los tokens de creencia reciben un reward de un juez LLM (DeepSeek V4.1 Flash) y el resto de tokens recibe el reward de resultado a través del crítico con GAE.

El entrenamiento se ejecutó en la suite suite_train_v1 (16 juegos por actualización, 50 actualizaciones, checkpoint adapter-50), con rollout asíncrono sobre 4 GPU A100-80GB (2 para entrenamiento, 2 para generación) y una duración aproximada de 17,9 horas. La fusión se realizó con la regla W <- W + (lora_alpha / r) * B @ A (escala 2,0) en fp32 y almacenamiento en bf16; se fusionaron 252 módulos y el resto de tensores (498) quedaron byte-idénticos al base. El total de bytes de tensores coincide con el base (17.534.247.392).

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): acepta imágenes y texto como entrada.
- Modo de pensamiento explícito (etiquetas think), heredado de Qwen3-VL-8B-Thinking.
- Verbalización de estado de creencia por turno, capacidad inducida por el entrenamiento VB-PPO.
- Razonamiento multi-turno y multi-paso orientado a agentes en entornos de juego.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible (se heredaría del base, pero no se documenta).
- Capacidades multilingües: no disponibles en la informacion proporcionada.
- Capacidades especiales adicionales (audio, visión de vídeo): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigación en alineación de agentes: el modelo sirve como referencia para estudiar la coherencia entre creencia verbalizada y acción, comparando su comportamiento con el del base Qwen3-VL-8B-Thinking en los mismos entornos de juego.
- Reproducción de experimentos VB-PPO: al ser un merge determinista del adaptador (sha256 documentado), permite replicar los resultados del paper sin necesidad de reentrenar.
- Evaluación de jueces LLM como reward: útil para analizar cómo un juez externo (DeepSeek V4.1 Flash) moldea el comportamiento de un agente de 8B en tareas de creencia.
- Agentes conversacionales multi-turno con contexto largo: el entrenamiento con partidas de hasta 81.920 tokens de respuesta lo hace adecuado para diálogos prolongados donde el estado debe mantenerse explícito.
- Prototipado de pipelines de RL asíncrono: el esquema de 2 GPU de entrenamiento y 2 de generación sirve de plantilla para configuraciones con recursos limitados.
- Análisis de trayectorias de razonamiento: los tokens de pensamiento y creencia permiten auditar por qué el agente elige una acción, útil en tareas de depuración de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 8.767 millones de parámetros ocupan aproximadamente 17,5 GB de pesos, por lo que se necesitan al menos 20-24 GB de VRAM para inferencia con overhead; en cuantizaciones de 8 bits o 4 bits (no documentadas por el autor) el requisito bajaría, pero no hay datos publicados.
- GPU recomendadas: A100-80GB o H100 para bf16 sin cuantizar y contextos largos; el entrenamiento se realizó en A100-80GB.
- GPU de consumo: una RTX 4090 (24 GB) podría alojar los pesos en bf16 con margen ajustado, pero los contextos de 81.920 tokens harían inviable la inferencia sin cuantización u offloading.
- Opciones de despliegue: transformers (formato nativo); vLLM, llama.cpp, Ollama o TGI no están confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| posterior-learning/vbppo-qwen3-vl-8b-thinking | 8,77B | No disponible | No disponible | Hugging Face (108 descargas) | Merge LoRA VB-PPO sobre Qwen3-VL-8B-Thinking |
| Qwen/Qwen3-VL-8B-Thinking (base) | ~8,8B | No disponible | No disponible | Hugging Face | Modelo base sin ajuste de creencias |
| Agent-BRACE (referencia metodologica) | No disponible | No disponible | No disponible | No disponible | Metodología de la que deriva VB-PPO |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar el base, arrastra los sesgos de Qwen3-VL-8B-Thinking.
- Riesgo de alucinación: presente como en cualquier LLM; el entrenamiento busca reducir la incoherencia creencia-acción, no la alucinación factual.
- Limitaciones de contexto o idioma: no se documentan límites oficiales de contexto ni cobertura idiomática; el entrenamiento se centró en juegos multi-turno, por lo que la generalización fuera de ese dominio es incierta.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar el uso comercial; debe consultarse la licencia del modelo base Qwen3-VL-8B-Thinking.
- Caveat de producción: al ser un merge en bf16, las salidas pueden diferir ligeramente del base más adaptador en tiempo de ejecución.
- El modelo está orientado a investigación; su entrenamiento con un juez LLM específico puede introducir dependencia de ese juez y sobreajuste a la suite de juegos.
- El repositorio tiene solo 108 descargas y 2 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/posterior-learning/vbppo-qwen3-vl-8b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
- Paper: https://arxiv.org/abs/2611.32884
- Página del proyecto: https://declare-lab.github.io/RLVB/
- Referencia Agent-BRACE: arXiv 2605.11436 (citado en la model card, sin enlace directo)
