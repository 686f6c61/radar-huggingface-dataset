# thegoddo/nanochat-colab-uv-d4

## Resumen

nanochat-colab-uv-d4 es un modelo de lenguaje de tipo GPT decoder-only desarrollado por el usuario thegoddo como una ejecucion de prueba del proyecto nanochat de Andrej Karpathy. Se trata de un transformer de 4 capas con 256 dimensiones de embedding, aproximadamente 5 millones de parametros y una longitud de contexto de 512 tokens, entrenado mediante SFT (supervised fine-tuning) para chat en una GPU de Google Colab con el entorno gestionado a traves de uv.

El modelo emplea un tokenizador BPE propio de nanochat con un vocabulario de solo 2.048 tokens, lo que implica que el texto se fragmenta en muchos tokens y el contexto de 512 tokens cubre muy poco texto real. El checkpoint corresponde al paso 199 de un entrenamiento de 200 iteraciones SFT con batch total de 1.024 tokens, lo que lo convierte en una prueba de extremo a extremo del pipeline mas que en un asistente funcional.

Su relevancia es exclusivamente educativa y experimental: permite verificar que la cadena completa de nanochat (tokenizacion, entrenamiento, checkpoints y scripts de chat CLI/web) funciona correctamente en un entorno Colab con uv. El autor advierte explicitamente de que la salida es mayoritariamente incoherente y de que no debe usarse como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (nanochat GPT) |
| Parametros totales | ~5 millones (segun model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (checkpoint nativo PyTorch en fp32/fp16 segun state dict) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Checkpoint nativo nanochat `.pt` (state dict de PyTorch), no compatible con `transformers` |

Especificaciones adicionales del modelo:

| Parametro | Valor |
|---|---|
| Capas (`n_layer`) | 4 |
| Cabezas de atencion (`n_head` / `n_kv_head`) | 4 / 4 |
| Dimension de embedding (`n_embd`) | 256 |
| Tamano de vocabulario | 2.048 (tokenizador BPE de nanochat) |
| Patron de ventana de atencion | `L` (atencion completa/larga) |
| Paso del checkpoint | 199 |
| Bits por byte de validacion (`val_bpb`) | 4,103 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT con 4 capas, 4 cabezas de atencion (sin GQA, ya que `n_head` y `n_kv_head` coinciden en 4), dimension de embedding de 256 y atencion completa sobre una ventana de 512 tokens. El tokenizador es un BPE entrenado ad hoc por nanochat con 2.048 entradas de vocabulario, muy por debajo de los 32.000-150.000 tokens habituales en modelos de produccion, lo que penaliza la eficiencia de representacion del texto.

El entrenamiento consistio en una fase de SFT para chat de 200 iteraciones con longitud maxima de secuencia 512, batch por dispositivo de 2, batch total de 1.024 tokens, fraccion inicial de learning rate 0,8, warmup ratio 0,0, warmdown ratio 0,5 y fraccion final de learning rate 0,0, ejecutado en CUDA sobre Google Colab. No se documenta el numero total de tokens de preentrenamiento, la composicion del dataset de SFT ni el uso de RLHF o DPO. El valor de validacion de 4,103 bits por byte es coherente con un modelo muy pequeno y poco entrenado. La configuracion completa esta en `chatsft_checkpoints/colab-uv-d4/meta_000199.json`.

## Capacidades

- Generacion de texto en ingles con calidad muy baja: el autor indica que la salida es mayoritariamente incoherente.
- Chat basico mediante SFT, accesible a traves de los scripts `chat_cli` y `chat_web` de nanochat.
- Razonamiento, codigo, matematicas y capacidades multilingues: no disponibles de forma fiable por el tamano y el entrenamiento tan limitado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Evaluacion de bits por byte (`val_bpb`) como metrica de seguimiento del pipeline de entrenamiento.

## Casos de uso

- Validacion del pipeline de nanochat en Colab: el modelo sirve para comprobar de extremo a extremo que la tokenizacion, el entrenamiento SFT, el guardado de checkpoints y la carga en los scripts de chat funcionan con el entorno gestionado por uv.
- Docencia y aprendizaje sobre transformers: con 4 capas y 256 dimensiones de embedding, el modelo es lo bastante pequeno para inspeccionar pesos, activaciones y el flujo completo de un GPT desde cero en un portatil o en una GPU consumer.
- Pruebas de integracion de scripts CLI y web: permite verificar que `scripts.chat_cli` y `scripts.chat_web` arrancan, cargan el checkpoint y responden, antes de lanzar entrenamientos mas largos.
- Experimentos de tokenizacion: su vocabulario de 2.048 tokens permite estudiar el efecto de vocabularios pequenos en la longitud efectiva del contexto y en la metrica de bits por byte.
- Reproduccion de configuraciones de entrenamiento: el archivo `meta_000199.json` documenta hiperparametros concretos (warmdown 0,5, LR inicial 0,8) que pueden reutilizarse como punto de partida en ejecuciones mayores.
- Base para fine-tuning posterior: al incluir el estado del optimizador (`optim_000199_rank0.pt`), el checkpoint permite reanudar el entrenamiento y continuar desde el paso 199 en lugar de partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de evaluacion es el `val_bpb` de 4,103 bits por byte en validacion, que no es comparable directamente con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los pesos del modelo (~5 millones de parametros); el repositorio completo ocupa 0,1 GB incluyendo tokenizador y estado del optimizador.
- GPU recomendadas: cualquier GPU con CUDA es suficiente; el entrenamiento se ejecuto en una GPU de Google Colab.
- Cabe en cualquier GPU consumer, incluidas integradas y modelos muy antiguos, y tambien en CPU.
- Opciones de despliegue: exclusivamente mediante el codigo de nanochat (`uv run python -m scripts.chat_cli -i sft -g colab-uv-d4` o `scripts.chat_web`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos son un state dict nativo de PyTorch y no un formato `transformers` ni GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo serian del orden de milisegundos por token en cualquier hardware moderno.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa. A nivel estructural, el modelo se situa en la categoria de modelos GPT educativos de muy pequeno tamano:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nanochat-colab-uv-d4 | ~5M | 512 | MIT | Checkpoint nanochat (.pt) | Prueba de pipeline, salida incoherente |
| nanochat (base, configuraciones de Karpathy) | Variable (configurable) | Configurable | MIT | Checkpoint nanochat (.pt) | Mismo framework, escalable en capas y embedding |
| GPT-2 small | 124M | 1.024 | MIT | `transformers` / safetensors | 25 veces mas parametros, ecosistema estandar |
| Modelos GPT minimos tipo nanoGPT | ~10M-100M | Configurable | MIT | Checkpoint PyTorch | Misma filosofia educativa, sin SFT de chat |

La comparativa con GPT-2 small o nanoGPT es solo estructural: no hay benchmarks publicados de este checkpoint que permitan afirmar superioridad o inferioridad en tareas concretas.

## Limitaciones y advertencias

- Calidad de salida muy baja: el autor indica explicitamente que la salida es mayoritariamente incoherente y que el modelo no es un asistente util.
- Tamano minimo: aproximadamente 5 millones de parametros y solo 200 iteraciones SFT, muy lejos de lo necesario para generar texto coherente de forma sostenida.
- Vocabulario reducido: 2.048 tokens hacen que el texto se fragmente en muchos tokens y que el contexto de 512 tokens cubra muy poco contenido real.
- Solo ingles: el modelo esta entrenado y etiquetado unicamente para ingles.
- Sin evaluacion de seguridad: no se ha evaluado para sesgos, toxicidad ni uso indebido; no debe usarse en produccion ni con usuarios finales.
- Riesgo de alucinacion: muy alto por la escasa capacidad del modelo; no es fiable para ninguna tarea factual.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el propio autor desaconseja cualquier uso mas alla del aprendizaje y la experimentacion.
- Compatibilidad limitada: los pesos son checkpoints nativos de nanochat y no se cargan con `transformers`, vLLM, llama.cpp ni Ollama; requieren clonar el repositorio de nanochat y usar sus scripts.
- Caveat de produccion: el checkpoint incluye estado del optimizador (`optim_000199_rank0.pt`) pensado para reanudar entrenamiento, no para despliegue; en inferencia solo se necesita `model_000199.pt` y el tokenizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thegoddo/nanochat-colab-uv-d4
- Repositorio nanochat (Andrej Karpathy): https://github.com/karpathy/nanochat
