# rlm-exps/nanochat-rlm

## Resumen

nanochat-rlm es un modelo de lenguaje de tipo GPT con memoria latente recurrente (RLM, *recurrent latent memory*), desarrollado por el usuario rlm-exps como un fork experimental del proyecto nanochat de Andrej Karpathy (rama `h100-rlm`). Su particularidad es que reutiliza un backbone GPT de 24 capas sobre fragmentos de texto acotados de 1023 tokens y transfiere 512 vectores de memoria aprendidos entre fragmentos consecutivos, lo que permite procesar conversaciones y contextos que exceden la ventana de un fragmento sin ampliar la arquitectura base.

El modelo tiene 24 capas, 12 cabezas de atencion y una anchura de 1536, con un vocabulario BPE de 32.768 tokens. Se entreno desde cero sobre aproximadamente 5,84B de tokens de texto de ClimbMix durante 5.574 pasos en una unica H100 NVL de 94 GB, y posteriormente se ajusto con SFT sobre una mezcla de SmolTalk, MMLU y GSM8K.

Es relevante ahora como ejemplo de investigacion abierta sobre mecanismos de memoria recurrente en modelos pequenos: el repositorio incluye checkpoints de preentrenamiento y SFT, tokenizador, configuraciones, logs por actualizacion y diagnosticos de gradiente, lo que lo convierte en un artefacto reproducible para estudiar alternativas a la extension del contexto por atencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT de 24 capas con memoria latente recurrente (RLM) entre fragmentos |
| Parametros totales | no disponible (24 capas, 12 cabezas, anchura 1536; el conteo exacto no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1023 tokens de texto por fragmento, con 512 vectores de memoria entre fragmentos; 4 ciclos por episodio de entrenamiento (4092 tokens de texto) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16, `state_dict` de PyTorch) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `state_dict` (`.pt`), tokenizador en `tokenizer.pkl` |

## Arquitectura y entrenamiento

La arquitectura es un transformer GPT de 24 capas, 12 cabezas y anchura 1536, con vocabulario BPE de 32.768 tokens (tokenizador nanochat). En lugar de procesar secuencias largas con atencion completa, el modelo divide la entrada en fragmentos de 1023 tokens y pasa 512 vectores de memoria aprendidos de un fragmento al siguiente. Cada ciclo de entrada se dispone como `[vectores de memoria] [<EOM>] [tokens de texto] [slots de resumen]`. Durante el entrenamiento se usan 4 ciclos por episodio, lo que equivale a 4092 tokens de texto por episodio.

El preentrenamiento consistio en 5.574 pasos de 1.047.552 tokens sobre ClimbMix (aproximadamente 5,84B de tokens de texto) en una unica H100 NVL de 94 GB. El SFT se hizo durante una epoca sobre la mezcla de chat de nanochat (SmolTalk train: 460.341 conversaciones; MMLU auxiliary_train x3: 299.526; GSM8K train x4: 29.892; total 789.759 conversaciones), con la perdida calculada solo sobre los tokens del asistente. Las lecturas de fin de memoria (`<EOM>`) se supervisan unicamente cuando el fragmento siguiente empieza dentro de un turno del asistente. El SFT requirio 504 actualizaciones y 14,5 horas en una H100 NVL compartida, y redujo la perdida held-out de 1,511 a 0,867. Las tasas de aprendizaje se heredaron del preentrenamiento y se escalaron por 0,8, sin warmup, con un warmdown lineal del 50% hasta 0 y weight decay 0.

El repositorio incluye ademas dos ejecuciones de preentrenamiento posteriores con el empaquetador de datos corregido (5.574 actualizaciones cada una, con la tabla de embeddings de entrada congelada durante el 90% de las actualizaciones) y un SFT recurrente mixto con episodios de 4, 12 y 24 ciclos. La ejecucion `pretrain-1023-c4/` alcanzo una perdida final de entrenamiento de 2,34 y una perdida held-out tras SFT de 0,931; la ejecucion `pretrain-c511-m128/` (fragmento de 511 tokens, 128 vectores de memoria) alcanzo 2,37 y 1,161 respectivamente. Los checkpoints de chat recomendados por el autor son los fine-tunes estabilizados en `pretrain-*/sft-clip1-lr04-shuffle/`.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con memoria recurrente entre fragmentos de 1023 tokens.
- Razonamiento y matematicas basicas, reforzados con datos de GSM8K en el SFT.
- Conocimiento general y respuesta a preguntas de opcion multiple, reforzados con datos de MMLU.
- Seguimiento de instrucciones de chat (formato de conversacion nanochat).
- Procesamiento de conversaciones que exceden la ventana de un fragmento mediante los vectores de memoria, con episodios de hasta 24 ciclos en las ejecuciones de SFT mixto.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre memoria recurrente: el modelo permite estudiar como los vectores de memoria latente sustituyen a la atencion de contexto largo, comparando las ejecuciones 1023/512, 511/128 y 511/256 incluidas en el repositorio.
- Reproduccion de experimentos de preentrenamiento a pequena escala: con 5,84B de tokens y una sola H100 NVL, sirve como banco de pruebas para recetas de entrenamiento, tasas de aprendizaje y congelacion de embeddings.
- Evaluacion de SFT sobre mezclas de chat: los logs por actualizacion (`updates.jsonl`) y las metricas held-out permiten analizar el efecto de distintas mezclas de SmolTalk, MMLU y GSM8K.
- Experimentos de dialogo multi-turno con contexto extendido: los episodios de 12 y 24 ciclos del SFT mixto supervisan conversaciones largas que de otro modo se descartarian.
- Docencia y formacion: el repositorio es autocontenido (tokenizador, checkpoints, configuraciones y contratos de memoria) y sirve para explicar el ciclo completo de preentrenamiento y SFT de un LLM.
- Base para fine-tuning especifico de dominio en ingles: al ser un modelo pequeno con licencia Apache 2.0 y pesos en `state_dict`, es facil de adaptar en entornos con una sola GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de perdida held-out durante el SFT (1,511 antes y 0,867 despues en la ejecucion principal; 1,522 a 0,931 en `pretrain-1023-c4/`; 1,558 a 1,161 en `pretrain-c511-m128/`) y la perdida final de entrenamiento de cada ejecucion de preentrenamiento (2,34 y 2,37).

## Requisitos de hardware

- El entrenamiento se realizo en una unica H100 NVL de 94 GB, tanto para el preentrenamiento como para el SFT.
- El tamano del repositorio es de 67,7 GB, ya que contiene multiples checkpoints en bfloat16; cada checkpoint individual pesa bastante menos, pero el peso exacto no esta disponible.
- No se proporcionan estimaciones de VRAM para inferencia ni requisitos minimos de GPU.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI); la carga se hace con `load_rlm_checkpoint` de la libreria nanochat, que requiere PyTorch.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos ni resultados de benchmarks que permitan establecer una comparativa con alternativas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- Es un modelo pequeno entrenado con aproximadamente 5,84B de tokens, por lo que su conocimiento general y su calidad de generacion son limitados en comparacion con modelos de mayor escala.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de fidelidad.
- La longitud de contexto efectiva depende del mecanismo de memoria recurrente: 1023 tokens por fragmento mas los vectores de memoria, cuyo comportamiento a largo plazo no esta evaluado con benchmarks.
- El repositorio contiene multiples ejecuciones y checkpoints; el autor recomienda usar los fine-tunes estabilizados en `pretrain-*/sft-clip1-lr04-shuffle/`, lo que implica que otros checkpoints pueden presentar inestabilidades.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan clausulas adicionales ni avisos de uso responsable.
- Modelo experimental de investigacion con 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso en produccion.
- La carga requiere la libreria nanochat y el formato `state_dict` de PyTorch, no formatos estandar como GGUF o safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/rlm-exps/nanochat-rlm
- Fork de nanochat (rama `h100-rlm`): https://github.com/ifsheldon/nanochat/tree/h100-rlm
- Issue #2 del fork (correccion del empaquetador de datos): https://github.com/ifsheldon/nanochat/issues/2
- Dataset ClimbMix: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
