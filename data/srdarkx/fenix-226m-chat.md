# SrDarkX/Fenix-226M-Chat

## Resumen

Fénix-226M-Chat es un modelo de lenguaje de 226,2 millones de parámetros desarrollado por SrDarkX, presentado como el primer miembro experimental de la familia Fénix: modelos entrenados íntegramente desde cero en español, sin partir de pesos preentrenados de terceros. Emplea la arquitectura Llama (`LlamaForCausalLM`) con tokenizador BPE byte-level propio de 32.768 tokens, diseñado específicamente para español (aproximadamente 4,05 caracteres por token).

El modelo se preentrenó desde pesos aleatorios sobre 3,77 mil millones de tokens procedentes de FineWeb-2 (spa_Latn), Wikipedia en español y código abierto (codeparrot-clean), y después recibió un ajuste conversacional supervisado (SFT) combinando el dataset propio `SrDarkX/dataset-es-latam-v1` con conversaciones en español de OpenAssistant (oasst1 y oasst2). Su relevancia radica en ser una prueba de concepto reproducible y con licencia Apache 2.0 de entrenamiento completo desde cero para un idioma distinto del inglés, además de servir como base ligera para fine-tuning en tareas acotadas.

Con un contexto de 2.048 tokens y un tamaño que cabe en cualquier máquina, el modelo está orientado a experimentación, docencia e investigación sobre entrenamiento de LLM en español, no a uso como asistente de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): RoPE, SwiGLU, RMSNorm, GQA |
| Parametros totales | 226.201.472 (226,2 M), `tie_word_embeddings=False` |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF `Q8_0` incluido en el repositorio; otros tipos no disponibles |
| Idiomas soportados | Español (`es`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (`Fenix-226M-Chat-Q8_0.gguf`, ~230 MB) |

Dimensiones internas: `hidden_size=896`, 20 capas, 14 cabezas de atención (2 cabezas KV por GQA), `intermediate_size=2432`. Tokenizador BPE byte-level propio de 32.768 tokens. Tamano del repositorio: 1,1 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso de tipo Llama, con atención de consulta agrupada (GQA, 14 cabezas de consulta y 2 de clave/valor), normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). No usa mezcla de expertos ni mecanismos híbridos: es un transformer estándar de 20 capas y 896 dimensiones ocultas.

El preentrenamiento se realizó desde inicialización aleatoria sobre 3,77 B tokens, una cantidad muy por debajo de lo habitual en modelos de este tamaño (que suelen requerir decenas de miles de millones de tokens para converger), lo que explica su limitado conocimiento del mundo. Las fuentes de datos fueron FineWeb-2 (subconjunto `spa_Latn`), Wikipedia en español y `codeparrot-clean` para código abierto. El post-entrenamiento consistió en un SFT conversacional en español con `SrDarkX/dataset-es-latam-v1` y las conversaciones en español de OpenAssistant oasst1 y oasst2 (Apache 2.0). No se documenta RLHF, DPO ni ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

El formato de chat es ChatML, con plantilla de chat que inserta por defecto el mensaje de sistema "Eres Fénix, un asistente útil en español." cuando no se proporciona uno.

## Capacidades

- Generación de texto en español gramaticalmente fluido para interacciones cortas y saludos.
- Conversación multi-turno básica mediante plantilla ChatML (con degradación a partir de varios turnos).
- Capacidad de seguir instrucciones simples gracias al ajuste SFT.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de razonamiento extendido (thinking), visión, audio ni otras modalidades.
- Multilingüe: no; está entrenado y orientado únicamente a español.
- Razonamiento, matemáticas y código: capacidades muy limitadas según el propio autor.

## Casos de uso

- Prueba de concepto de entrenamiento desde cero en español: sirve para reproducir y estudiar el pipeline completo (tokenizador propio, preentrenamiento y SFT) en un entorno de recursos reducidos, con 3,77 B tokens y 226 M de parámetros.
- Fine-tuning en tareas acotadas de clasificación o extracción simple: al ser pequeño y con licencia Apache 2.0, puede adaptarse con pocos recursos a tareas de etiquetado, extracción de entidades o clasificación de texto en español.
- Docencia e investigación sobre tokenización en español: su tokenizador BPE propio de 32.768 tokens y ~4,05 caracteres por token permite analizar el impacto de la tokenización específica de idioma frente a tokenizadores multilingües.
- Despliegue local en CPU para pruebas de latencia: el GGUF `Q8_0` (~230 MB) se ejecuta con llama.cpp a más de 100 tokens/s en hardware de escritorio convencional, útil para validar pipelines de inferencia.
- Generación de respuestas cortas en entornos sin GPU: con ~230 MB en RAM en `Q8_0`, puede integrarse en prototipos de chat o demos educativas en máquinas modestas.
- Evaluación comparativa de bases pequeñas en español: como referencia para medir el efecto de escalar a la siguiente versión de la familia (Fenix-500M-Instruct, en entrenamiento).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor no reporta métricas de MMLU, HumanEval, GSM8K ni similares. El único dato de rendimiento documentado es la velocidad de inferencia en CPU con llama.cpp y GGUF `Q8_0`: más de 100 tokens/s en hardware de escritorio convencional.

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, aproximadamente 450 MB de pesos (226 M parámetros × 2 bytes); en GGUF `Q8_0`, ~230 MB.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre es suficiente; el modelo no requiere A100, H100 ni RTX 4090. Funciona en GPUs de gama baja y en CPU.
- Cabe en cualquier GPU de consumo, incluidas integradas, y en CPU con llama.cpp.
- Opciones de despliegue: `transformers` (con `LlamaForCausalLM`), llama.cpp / `llama-server` con el GGUF incluido, y text-generation-inference (el repositorio está marcado como compatible con endpoints).
- Latencia y throughput: más de 100 tokens/s en CPU con `Q8_0` según el autor; no se documentan cifras en GPU.
- Configuración de generación recomendada por el autor: `temperature=0.4`, `top_p=0.9`, `repetition_penalty=1.18`, `max_new_tokens=160`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Fenix-226M-Chat | 226,2 M | 2.048 | es | Apache 2.0 | Entrenado desde cero en español, 3,77 B tokens, GGUF Q8_0 |
| Fenix-500M-Instruct | 489,29 M | no disponible | es | no disponible | En entrenamiento según la model card (~10,5 B tokens) |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de benchmarks ni de modelos comparables documentados en la información proporcionada; la única referencia directa es la propia familia Fénix.

## Limitaciones y advertencias

- Conocimiento del mundo muy limitado: 226 M de parámetros y 3,77 B tokens de preentrenamiento implican alucinaciones frecuentes ante preguntas abiertas o técnicas.
- Razonamiento, matemáticas y código: falla en aritmética, lógica y programación real; no debe confiarse en sus respuestas factuales ni en el código generado.
- Estabilidad conversacional: tras varios turnos puede entrar en bucles de repetición o perder el hilo; se recomienda temperatura baja (0,3–0,4) y `repeat-penalty` mayor o igual que 1,15.
- Contexto corto: 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Monolingüe: solo español; no se garantiza un comportamiento correcto en otros idiomas.
- No apto para producción ni para consultas médicas, legales o financieras, según el propio autor.
- Sin tool calling, sin agentes y sin modo de razonamiento; no cubre casos de uso que requieran esas capacidades.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo no está diseñado ni validado para producción.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con FineWeb-2 y Wikipedia en español, es previsible que herede sesgos de esas fuentes, aunque no se cuantifican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SrDarkX/Fenix-226M-Chat
- Dataset propio: https://huggingface.co/datasets/SrDarkX/dataset-es-latam-v1
- OpenAssistant oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- OpenAssistant oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- GGUF incluido en el repositorio: `Fenix-226M-Chat-Q8_0.gguf` (~230 MB)
