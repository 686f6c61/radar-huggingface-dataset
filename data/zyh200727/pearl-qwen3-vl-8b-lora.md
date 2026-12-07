# zyh200727/PEARL-Qwen3-VL-8B-LoRA

## Resumen

PEARL-Qwen3-VL-8B-LoRA es un adaptador LoRA publicado por zyh200727 (Yuanhong Zheng y colaboradores) que forma parte del sistema PEARL (Personalized Streaming Video Understanding with Runtime-Defined Concepts). El adaptador se aplica sobre Qwen3-VL-8B-Instruct y ensena al modelo base a responder preguntas sobre conceptos que el usuario define en tiempo de ejecucion en un video en streaming, distinguiendo entre preguntas en tiempo real (sobre el clip actual) y preguntas sobre el pasado (respondidas a partir de clips recuperados de memoria).

El adaptador se entrena sobre PSVU-10K, un conjunto de 10.000 grupos de preguntas construidos a partir de videos de YouTube de 155 obras fuente, con conceptos que son entidades. El adaptador se aplica unicamente a la llamada final de respuesta; las descripciones de conceptos y las reescrituras de preguntas se ejecutan sobre el modelo base sin adaptador. Junto con el adaptador retriever PEARL-Retriever-Qwen3-VL-Embedding-2B-LoRA forma el sistema Qwen3-VL-8B+PEARL reportado en el paper.

El modelo resuelve el problema de la comprension de video personalizada en streaming: en lugar de depender de un vocabulario fijo de conceptos, el usuario registra conceptos en tiempo de ejecucion y el sistema debe localizarlos en el clip actual y responder preguntas sobre ellos usando evidencia recuperada de la memoria. Es relevante porque aborda un escenario practico (vigilancia, asistencia en directo, analisis de retransmisiones) que los VLM genericos no cubren bien con un unico prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Qwen3-VL-8B-Instruct (adaptador PEFT) |
| Parametros totales | 15,3 M entrenables en el adaptador (modelo base: 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de entrada maxima en entrenamiento (contexto del modelo base no especificado en la informacion disponible) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base Qwen3-VL-8B-Instruct admite cuantizaciones estandar de la comunidad |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (adaptador); el modelo base se rige por su propia licencia |
| Formato de pesos | adapter_model.safetensors (FP32, 61,4 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 32 y dropout 0,05 aplicado a los modulos `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 36 capas del modelo de lenguaje de Qwen3-VL-8B-Instruct. El codificador visual permanece sin cambios. El adaptador se aplica unicamente a la llamada final de respuesta dentro del pipeline PEARL; las descripciones de conceptos y las reescrituras de preguntas usan el modelo base sin adaptador.

El entrenamiento es un ajuste supervisado (SFT) sobre las respuestas de PSVU-10K: 9.000 preguntas de entrenamiento (3.616 en tiempo real y 5.384 sobre el pasado), con hasta dos clips negativos verificados por entrada y cada pregunta vista bajo cuatro rotaciones de opciones. Se ejecutaron 9.140 pasos (unas dos epocas sobre las cuatro rotaciones), con learning rate 1e-4, AdamW con weight decay 0,01, gradient clipping 1,0, batch efectivo de 8, longitud maxima de entrada de 8.192 tokens, precision BF16 y semilla 42. El split se hace por obra fuente (9k entrenamiento / 1k validacion) para evitar fugas entre videos de la misma obra.

## Capacidades

- Comprension de video en streaming con conceptos definidos en tiempo de ejecucion por el usuario.
- Respuesta a preguntas en tiempo real sobre el clip actual (presencia, comportamiento, apariencia, localizacion, relacion, accion).
- Respuesta a preguntas sobre el pasado a partir de evidencia recuperada de memoria por el retriever PEARL.
- Grounding de conceptos registrados en el clip actual y en la evidencia recuperada.
- Razonamiento de opcion multiple con cuatro rotaciones de opciones (formato de evaluacion de PSVU-Bench).
- Integracion con vLLM mediante LoRARequest y con Transformers + PEFT.
- Capacidades del modelo base Qwen3-VL-8B-Instruct (vision, texto, tool calling, agentes) potencialmente disponibles, aunque no evaluadas en esta ficha.
- No se documentan capacidades de audio ni de thinking mode especificas del adaptador.

## Casos de uso

- Vigilancia y monitorizacion en directo: el usuario registra conceptos como "persona con casco" o "vehiculo azul" y el sistema responde en tiempo real si aparecen en el clip actual, apoyandose en el grounding de conceptos del adaptador.
- Asistencia en retransmisiones deportivas: registrar entidades (jugadores, equipos) y responder preguntas sobre acciones o localizaciones en el clip actual y en clips anteriores recuperados de memoria.
- Analisis de reuniones o clases grabadas en streaming: el usuario define conceptos (oradores, temas) y consulta que se dijo o mostro en un momento pasado, con el retriever aportando la evidencia.
- Moderacion de contenido en directo: registrar conceptos de interes y consultar presencia o comportamiento en el clip actual para disparar alertas.
- Robots o asistentes con camara en tiempo real: definicion de conceptos en runtime para preguntas de presencia y localizacion sobre la escena actual.
- Investigacion en comprension de video personalizada: banco de pruebas reproducible con PSVU-10K y PSVU-Bench para comparar metodos de video QA en streaming.
- Sistemas de memoria de video a largo plazo: combinacion con el retriever PEARL para responder preguntas sobre eventos pasados a partir de clips indexados.

## Benchmarks y rendimiento

Resultados en PSVU-Bench (una pregunta cuenta como correcta solo si las cuatro rotaciones de opciones se responden correctamente). La fila marcada con † indica entrenamiento sobre PSVU-10K con este adaptador y el retriever PEARL.

| Metodo | Presence | Behavior | Appearance | Location | Relation | Action | Real-Time Avg | Event | Time | Past-Time Avg | Overall |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-VL-8B+PEARL | 63,67 | 50,00 | 55,43 | 52,99 | 53,21 | 48,47 | 53,96 | 52,85 | 48,76 | 50,80 | 52,38 |
| Qwen3-VL-8B+PEARL† | 68,49 | 62,50 | 62,50 | 65,67 | 64,22 | 52,37 | 62,62 | 62,18 | 58,21 | 60,19 | 61,41 |

El entrenamiento mejora todas las categorias. La precision en Action sube 3,90 puntos pese a que PSVU-10K no contiene conceptos de accion.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade 15,3 M parametros entrenables (61,4 MB en FP32); el requisito dominante es el del modelo base Qwen3-VL-8B-Instruct.
- GPU recomendadas: A100, H100 o L40S para el pipeline completo con vLLM y el retriever; el modelo base de 8B cabe en GPUs de 24 GB en cuantizacion de 8 bits o 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con cuantizacion del modelo base; en precision completa BF16 se recomienda 40 GB o mas.
- Opciones de despliegue: vLLM con `enable_lora=True` y `max_lora_rank=16`; Transformers + PEFT con `Qwen3VLForConditionalGeneration` y `PeftModel`. El pipeline PEARL requiere ademas el adaptador retriever.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEARL-Qwen3-VL-8B-LoRA (este) | 15,3 M adaptador sobre 8B | 8.192 tokens de entrada en entrenamiento | Video QA personalizado en streaming con conceptos en runtime | Apache-2.0 | Hugging Face y ModelScope |
| Qwen3-VL-8B-Instruct | 8B | no disponible en la informacion | VLM generico multimodal | propia del modelo base | Hugging Face |
| Qwen3-VL-8B+PEARL sin entrenar | 8B | 8.192 tokens | Mismo pipeline sin adaptador entrenado | Apache-2.0 (adaptador) | Hugging Face |

No se dispone en la informacion de otros adaptadores de video QA personalizado directamente comparables.

## Limitaciones y advertencias

- El adaptador esta entrenado solo en ingles; no se documenta soporte multilingue.
- Los conceptos de PSVU-10K son entidades; el comportamiento con conceptos de accion o abstractos no se ha entrenado explicitamente (aunque Action mejora 3,90 puntos).
- El adaptador debe usarse dentro del pipeline PEARL y junto al retriever PEARL-Retriever-Qwen3-VL-Embedding-2B-LoRA; fuera de ese pipeline su rendimiento no esta caracterizado.
- Se aplica solo a la llamada final de respuesta; usarlo para descripciones o reescrituras se sale del diseno previsto.
- Riesgo de alucinacion inherente al modelo base Qwen3-VL-8B-Instruct; no se han publicado evaluaciones especificas de calibracion.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los sesgos del modelo base y de los videos de YouTube de PSVU-10K.
- Restricciones de licencia: el adaptador es Apache-2.0, pero el uso del modelo base queda sujeto a la licencia de Qwen3-VL-8B-Instruct.
- El repositorio tiene 60 descargas y 0 likes; es un artefacto de investigacion reciente (noviembre de 2026) sin validacion comunitaria amplia.
- No se documentan resultados de benchmarks fuera de PSVU-Bench.

## Enlaces

- Hugging Face: https://huggingface.co/zyh200727/PEARL-Qwen3-VL-8B-LoRA
- Paper: https://arxiv.org/abs/2603.20422
- Codigo: https://github.com/Yuanhong-Zheng/PEARL
- Mirror en ModelScope: https://www.modelscope.cn/models/YuanhongZheng/PEARL-Qwen3-VL-8B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset PSVU-10K: https://huggingface.co/datasets/zyh200727/PSVU-10K
