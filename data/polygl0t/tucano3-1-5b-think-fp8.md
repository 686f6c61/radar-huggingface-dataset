# Polygl0t/Tucano3-1.5B-Think-FP8

## Resumen

Tucano3-1.5B-Think-FP8 es la versión cuantizada a FP8 (formato E4M3) del checkpoint de razonamiento Tucano3-1.5B-Think, desarrollado por Polyglot (Universidad de Bonn). Se trata de un transformer decoder-only de 1.514.759.168 parámetros, construido sobre Tucano3-1.5B-Base mediante fine-tuning supervisado (SFT) con datos de razonamiento y posterior optimización de preferencias con APO. Su rasgo diferencial es que genera la traza de razonamiento en portugués antes de responder, lo que lo convierte en un modelo orientado a portugués con capacidad de razonamiento multi-paso.

La cuantización FP8 reduce el almacenamiento aproximadamente a la mitad respecto al checkpoint BF16 (1,62 GB frente a los ~3 GB del original), manteniendo arquitectura, tokenizador y datos de entrenamiento sin cambios. El modelo está pensado para despliegue en GPUs con soporte nativo de FP8 (vLLM >= 0.28.0) y para tareas de chat, seguimiento de instrucciones y razonamiento en portugués, con una ventana de contexto de 32.768 tokens y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`) |
| Parametros totales | 1.514.759.168 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (RoPE lineal, factor 4, `rope_theta` = 1.000.000) |
| Tipos de cuantizacion | FP8 (E4M3, bloques 128×128 con escalas dinámicas de activación; `lm_head` en BF16). Existe también versión GGUF (BF16, Q8_0, Q4_K_M) y BF16 |
| Idiomas soportados | Portugués (principal), inglés, código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 28 capas, tamaño oculto de 2.048 y MLP de 6.144. La atención usa 16 cabezas de consulta y 8 cabezas KV (GQA) con dimensión de cabeza 128 y atención completa en todas las capas. El vocabulario es de 51.440 tokens con el tokenizador Tucano, diseñado específicamente para portugués, y embeddings de entrada/salida compartidos (tied). La longitud de contexto de 32.768 tokens se logra mediante escalado lineal de RoPE con factor 4.

El entrenamiento parte de Tucano3-1.5B-Base y aplica SFT sobre aproximadamente 3,1 millones de conversaciones de razonamiento, seguido de optimización de preferencias con APO sobre unas 339.000 parejas. Los datasets utilizados son `Polygl0t/gigaverbo-v3-sft` y `Polygl0t/gigaverbo-v3-preferences`. La cuantización FP8 se realizó cargando el checkpoint BF16 con la receta de FP8 de grano fino de Transformers (`FineGrainedFP8Config`), con bloques de pesos de 128×128 y escalas dinámicas de activación. El razonamiento está activado por defecto y no existe un interruptor para desactivarlo.

## Capacidades

- Generación de texto y chat conversacional en portugués e inglés.
- Razonamiento multi-paso con traza explícita en portugués entre etiquetas think antes de la respuesta final.
- Seguimiento de instrucciones (instruction following) tras SFT y optimización de preferencias.
- Generación de código (el modelo declara soporte de código como idioma).
- Tokenización eficiente en portugués gracias al tokenizador Tucano.
- Ventana de contexto extendida de 32.768 tokens para conversaciones largas y documentos extensos.
- Plantilla de chat estilo ChatML (`<|im_start|>role` ... `<|im_end|>`), con prompt de generación que termina en `<|im_start|>assistant\n` seguido de la apertura de la etiqueta think.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de agentes en la información disponible.

## Casos de uso

- Atención al cliente en portugués: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, lo que permite mantener historiales largos de cliente y documentación de soporte en la misma ventana.
- Asistentes de razonamiento en portugués: para consultas que requieren descomposición en pasos (matemáticas, lógica, análisis), la traza de razonamiento en portugués facilita la depuración y la explicación al usuario final.
- Generación y revisión de código en entornos lusófonos: el modelo puede asistir en tareas de programación con instrucciones en portugués, integrándose en editores o pipelines de revisión.
- Procesamiento de documentos largos en portugués: resumen, extracción de información y preguntas y respuestas sobre contratos, informes o artículos gracias a la ventana de 32.768 tokens.
- Despliegue en producción con vLLM: al ser un formato FP8 compatible con vLLM >= 0.28.0 en GPUs con FP8 nativo, es adecuado para servicios de inferencia con requisitos de memoria reducidos.
- Educación y tutoría: explicaciones paso a paso en portugués con razonamiento visible, útil para plataformas de aprendizaje que quieran mostrar el proceso de resolución.
- Prototipado en local con GGUF: la versión GGUF del mismo modelo (Q4_K_M, Q8_0) permite ejecutar el modelo en equipos sin GPU con FP8 mediante llama.cpp.

## Benchmarks y rendimiento

La model card incluye una sección de resultados de evaluación sobre nueve benchmarks en portugués, pero los datos concretos de la tabla no están disponibles en la información proporcionada. Se indica que las puntuaciones corresponden al checkpoint BF16 original y que los archivos FP8 de este repositorio no fueron reevaluados por separado.

No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB para los pesos FP8, más overhead de activaciones y KV cache; con 32.768 tokens de contexto el KV cache añade varios GB adicionales según el batch.
- GPU recomendadas: GPUs con soporte nativo de FP8, como H100, H200, L40S, L4 o RTX 4090 (Ada Lovelace). El modelo está probado con `vllm>=0.28.0`.
- Cabe en GPU de consumo: sí, en GPUs con FP8 nativo como la RTX 4090; para GPUs sin FP8 nativo se recomienda la versión BF16 o GGUF.
- Opciones de despliegue: vLLM (recomendado para FP8), Transformers, llama.cpp y aplicaciones compatibles con GGUF (usando la versión GGUF del modelo), y text-generation-inference según los tags del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Tucano3-1.5B-Think-FP8 | 1,51B | 32.768 | pt, en | Apache 2.0 | FP8 (safetensors) |
| Tucano3-1.5B-Think (BF16) | 1,51B | 32.768 | pt, en | Apache 2.0 | BF16 |
| Tucano3-1.5B-Think-GGUF | 1,51B | 32.768 | pt, en | Apache 2.0 | GGUF (BF16, Q8_0, Q4_K_M) |
| Tucano3-1.5B-Base | 1,51B | no disponible | pt, en | Apache 2.0 | BF16 |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El razonamiento está activado por defecto y no existe un interruptor para desactivarlo, lo que implica un coste adicional de tokens en cada respuesta.
- La traza de razonamiento se genera en portugués; en consultas en inglés el modelo puede mezclar idiomas en la traza.
- Riesgo de alucinación inherente a modelos de 1,5B parámetros, especialmente en tareas factuales y matemáticas complejas.
- Los benchmarks publicados corresponden al checkpoint BF16; el rendimiento de la versión FP8 no ha sido evaluado de forma independiente y puede degradarse ligeramente.
- La cuantización FP8 requiere GPUs con soporte nativo; en hardware sin FP8 el modelo puede no ejecutarse o hacerlo con menor eficiencia.
- El modelo está orientado a portugués; su rendimiento en otros idiomas distintos del inglés no está documentado.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones adicionales conocidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Polygl0t/Tucano3-1.5B-Think-FP8
- Modelo base BF16: https://huggingface.co/Polygl0t/Tucano3-1.5B-Think
- Versión GGUF: https://huggingface.co/Polygl0t/Tucano3-1.5B-Think-GGUF
- Modelo base original: https://huggingface.co/Polygl0t/Tucano3-1.5B-Base
- Logs de entrenamiento: https://huggingface.co/Polygl0t/Tucano3-1.5B-Think/tree/main/logs
- Dataset SFT: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-sft
- Dataset de preferencias: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-preferences
- Paper (arXiv:2603.03543): https://arxiv.org/abs/2603.03543
