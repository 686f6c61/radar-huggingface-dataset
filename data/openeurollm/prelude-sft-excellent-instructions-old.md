# openeurollm/Prelude-SFT-Excellent-Instructions-Old

## Resumen

Prelude-SFT-Excellent-Instructions-Old es un checkpoint de ajuste fino supervisado (SFT) del modelo base birgermoell/oellm-9b-128k-theta32m-prelude-anneal300b, desarrollado por el proyecto OpenEuroLLM. Se trata de un modelo de generacion de texto de aproximadamente 9.100 millones de parametros, orientado a conversacion e instrucciones, entrenado sobre el dataset openeurollm/Propella-Excellent-SFT durante dos epocas. El sufijo "Old" y la propia model card indican que este checkpoint es anterior a la incorporacion de condicionamiento explicito de instrucciones de pensamiento, por lo que puede generar bloques de razonamiento vacios incluso con el modo thinking activado.

La relevancia de este artefacto es principalmente documental y de reproducibilidad: forma parte de la cadena de iteraciones del post-entrenamiento de OpenEuroLLM, un esfuerzo europeo por construir modelos de lenguaje abiertos con infraestructura publica (entrenado en MareNostrum 5). No obstante, para uso en produccion resulta un checkpoint superado por versiones posteriores del mismo linaje, dado su comportamiento defectuoso en el modo de razonamiento.

El modelo hereda la arquitectura del base (etiquetada como qwen3 en los metadatos), un contexto de entrenamiento de 32.768 tokens con packing y un tokenizador propio de 256k entradas. La licencia no esta asignada de forma explicita para este checkpoint, lo que constituye una limitacion relevante para cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (linaje Qwen3, segun tags) |
| Parametros totales | 9.101.947.904 |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | 32.768 tokens (longitud maxima de secuencia en entrenamiento); el base declara 128k en su nombre |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en BF16 en origen; cuantizaciones de la comunidad no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (sin licencia de release asignada; se remite a las del modelo base y dataset) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 18,2 GB |
| Tokenizador | openeurollm/tokenizer-256k (revision 94bae05) |
| Plantilla de chat | plantilla estilo Qwen incluida en el checkpoint |
| Descargas / likes | 68 / 0 |

## Arquitectura y entrenamiento

El checkpoint parte de un transformer decoder-only de ~9,1B parametros (sin indicios de arquitectura MoE en la informacion disponible) y se somete a un ajuste fino supervisado sobre el dataset Propella-Excellent-SFT durante dos epocas, con un total de 55.836 pasos y 58.309.862.656 tokens de entrada procesados. El entrenamiento usa perdida solo sobre turnos del asistente (assistant-only loss), packing de secuencias hasta 32.768 tokens y retiene respuestas supervisadas parcialmente truncadas con accion de aviso (truncated_span_action: warn). La optimizacion emplea AdamW (β1=0,9, β2=0,95, ε=1e-8, weight decay 0), tasa de aprendizaje 8e-5 con decaimiento lineal y 3% de warmup, clipping de gradiente 1,0 y batch efectivo de 32 secuencias empaquetadas.

La infraestructura fue de 32 GPU NVIDIA H100 distribuidas en 8 nodos de MareNostrum 5, con BF16, FlashAttention 3, kernels Liger, DeepSpeed ZeRO-2 (sin solapamiento de comunicacion), checkpointing de gradientes no reentrante y semillas 42. Una innovacion relevante es negativa: este checkpoint carece de asignacion explicita de etiquetas think (ni /think ni /no_think), lo que provoca bloques de pensamiento vacios cuando se activa el modo razonamiento. El repositorio contiene unicamente pesos de inferencia y tokenizador, no estado de optimizador ni de reanudacion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat estilo Qwen.
- Seguimiento de instrucciones derivado del SFT sobre Propella-Excellent-SFT.
- Razonamiento con etiquetas think, aunque de forma defectuosa: puede emitir bloques de pensamiento vacios.
- Capacidades multilingues: no confirmadas en la informacion disponible (el proyecto OpenEuroLLM tiene vocacion multilingue europea, pero no se documentan idiomas concretos para este checkpoint).
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma especifica.
- Capacidades de vision o audio: no disponibles.
- Contexto efectivo de hasta 32.768 tokens en entrenamiento.

## Casos de uso

- Evaluacion comparativa de checkpoints de post-entrenamiento: util para investigadores que reconstruyan la curva de mejora entre versiones del linaje Prelude y necesiten medir el impacto de eliminar el condicionamiento de pensamiento explicito.
- Reproduccion de experimentos de SFT: el checkpoint documenta hiperparametros, revisiones de datos y tokenizador, lo que permite replicar el pipeline con el repositorio OpenEuroLLM/post-training.
- Generacion de texto conversacional en prototipos internos: con 9,1B parametros y contexto de 32k, puede gestionar dialogos multi-turno en entornos de prueba donde no se requiera razonamiento explicito.
- Investigacion sobre fallos en modos de razonamiento: su comportamiento de bloques think vacios lo convierte en un caso de estudio controlado para analizar degradacion en cadenas de pensamiento.
- Fine-tuning posterior como punto de partida: al ser un SFT intermedio, puede servir de base para ajustes especificos de dominio en laboratorio, siempre que se resuelva la cuestion de licencia.
- Benchmarking de infraestructura en MareNostrum 5: util para validar throughput y estabilidad de despliegues BF16 con FlashAttention 3 y Liger en hardware H100.
- Educacion y divulgacion: ejemplo didactico de ficha de modelo y de trazabilidad de un pipeline de post-entrenamiento abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18,2 GB solo para pesos, mas cache KV; se recomienda al menos 24 GB para contexto corto y 40-80 GB para contextos largos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 9-10 GB de pesos; en 4 bits, unos 5-6 GB, aunque no se confirman cuantizaciones oficiales.
- GPU recomendadas: NVIDIA H100 o A100 (80 GB) para BF16 con contexto completo; A100 40 GB o L40S para contexto moderado.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto limitado o en cuantizaciones de 8/4 bits; en RTX 3090 (24 GB) de forma similar.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan GGUF (no confirmados en el repo); transformers con FlashAttention 3 y Liger para maxima fidelidad al entrenamiento.
- Latencia y throughput: no disponibles; el entrenamiento uso 32 H100 en 8 nodos, dato no trasladable a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Prelude-SFT-Excellent-Instructions-Old | 9,1B | 32.768 (entrenamiento) | no disponible | Checkpoint intermedio con fallo en modo thinking |
| Prelude-SFT-Propella-Excellent-v0.2 | no disponible | no disponible | no disponible | Version posterior del mismo linaje citada en la model card |
| birgermoell/oellm-9b-128k-theta32m-prelude-anneal300b | ~9B | 128k (segun nombre) | no disponible | Modelo base sin SFT |

No se dispone de datos de benchmarks ni de comparativas con modelos de otros linajes en la informacion proporcionada.

## Limitaciones y advertencias

- Modo de razonamiento defectuoso: puede producir bloques de pensamiento vacios al activar thinking, por ausencia de condicionamiento explicito en el entrenamiento.
- Licencia sin asignar: no hay licencia de release para el checkpoint; el uso comercial queda condicionado a las licencias del modelo base y del dataset, no verificadas aqui.
- Idiomas no documentados: no se especifica cobertura linguistica, lo que impide garantizar calidad multilingue.
- Riesgo de alucinacion: inherente a modelos de ~9B ajustados por SFT, sin datos de evaluacion que lo acoten.
- Contexto de entrenamiento limitado a 32.768 tokens pese al nombre 128k del base: el uso mas alla de esa longitud no esta validado.
- Respuestas truncadas retenidas durante el entrenamiento con aviso: puede introducir patrones de finalizacion abrupta.
- Sin datos de benchmarks, sesgos ni evaluaciones de seguridad publicadas.
- Repositorio solo con pesos de inferencia: no permite reanudar el entrenamiento.
- Bajo uso comunitario (68 descargas, 0 likes): escasa validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/Prelude-SFT-Excellent-Instructions-Old
- Modelo base: https://huggingface.co/birgermoell/oellm-9b-128k-theta32m-prelude-anneal300b/tree/c5b5a9fffdb8d09fe5071c5fa99028bdd76eb235
- Dataset de entrenamiento: https://huggingface.co/datasets/openeurollm/Propella-Excellent-SFT/tree/c4ee55804f256c5f8cc4a6ef3fdecbe4a4ea95e0
- Tokenizador: https://huggingface.co/openeurollm/tokenizer-256k/tree/94bae05cf351c4feb435d6a73c2aa8edfd88ae04
- Repositorio de post-entrenamiento: https://github.com/OpenEuroLLM/post-training
- Codigo de entrenamiento (main): https://github.com/OpenEuroLLM/post-training/tree/main
- Detalles del experimento (Taskboard #416): https://github.com/OpenEuroLLM/Taskboard/issues/416
- Checkpoint similar con metricas de supervision: https://huggingface.co/openeurollm/Prelude-SFT-Propella-Excellent-v0.2
