# Xylolabs/LemonDecider-4B-preview-Tenstorrent-Tensix

## Resumen

LemonDecider-4B-preview-Tenstorrent-Tensix es una exportación cuantizada del modelo de clasificación de decisiones `inclusionAI/LemonDecider-4B-preview`, publicada por Xylolabs. No se trata de un modelo generativo al uso: responde preguntas de decisión tipadas (tipo `choice`, `noul` o `score`) sobre un estado de entrada en texto o JSON y devuelve probabilidades calibradas o una puntuación ordinal en un único paso hacia delante, sin bucle de chat ni texto generado. El modelo base es un backbone híbrido Qwen3.5-4B con una cabeza de decisión lineal sobre el estado oculto final.

Esta versión concreta ha sido calibrada para el hardware de Tenstorrent (arquitectura Tensix) y exportada en dos formatos de pesos empaquetados: `bfloat8_b` (bfp8, 5,07 GB) y `bfloat4_b` (bfp4, 3,28 GB). El objetivo es desplegar el modelo en chips Wormhole (12 GB) o Blackhole (28-32 GB) con pérdida de precisión mínima: el export bfp8 mantiene un 100% de coincidencia top-1 frente al modelo BF16 de referencia sobre 75 peticiones retenidas, y el bfp4 baja al 98,67%.

La relevancia de esta ficha radica en que ilustra un caso poco habitual: un modelo de clasificación de decisiones con contexto de 262.144 tokens y hasta 255 opciones por pregunta, empaquetado para aceleradores no-GPU. La licencia es Apache 2.0 para los pesos del backbone y MIT para los componentes del protocolo de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5-4B híbrido (atención lineal + atención completa periódica) con cabeza de decisión lineal (readout) sobre el estado oculto final |
| Parametros totales | 4B (modelo base LemonDecider-4B-preview) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida) |
| Tipos de cuantizacion | bfp8 (`bfloat8_b`) y bfp4 (`bfloat4_b`), con calibración block-16 shared-exponent, Full-Hessian Block-OBS y descenso de coordenadas Jacobi |
| Idiomas soportados | EN, ZH y KO en la calibración y evaluación; el resto no disponible |
| Licencia | Apache 2.0 (pesos del backbone, Qwen3.5, Copyright 2026 Alibaba Cloud); MIT para los componentes del protocolo de decisión (Copyright 2026 Denis Yarats) |
| Formato de pesos | safetensors empaquetado para Tensix (`bfp8/` y `bfp4/`), con `quant4.json`; compatible con `transformers>=5.8,<6`, `torch>=2.9`, `safetensors>=0.8`, `ttnn` / `tensix-runner` |
| Pipeline | text-classification |
| Tamano del repo | 16,8 GB |
| Modalidades | Solo texto y JSON estructurado; rechaza imágenes y vídeo (se omiten 297 tensores `backbone.visual.*`, 0,67 GB) |
| Opciones por pregunta | 1–255 |
| Preguntas por petición | 1–256 |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B en configuración híbrida: capas de atención lineal combinadas con capas de atención completa periódica, usando SDPA y atención no causal en las capas de atención completa. Sobre el estado oculto del último token no de padding se aplica una cabeza de lectura lineal que produce directamente probabilidades sobre hasta 255 opciones, una probabilidad sí/no (`noul`) o una puntuación ordinal (`score`). La precisión nativa es BF16 con post-procesado de probabilidades en FP32.

La innovación principal de esta exportación no está en el entrenamiento del modelo base (no se detalla en la información disponible el volumen de tokens ni la composición del dataset), sino en el proceso de cuantización para Tensix: búsqueda de exponente compartido en bloques de 16, Full-Hessian Block-OBS y descenso de coordenadas Jacobi, calibrado sobre 128 prompts de decisión limpios en EN/ZH/KO sin solapamiento con el conjunto de evaluación. Las 248 matrices 2D del lenguaje son idempotentes bajo el empaquetado de tiles block-16 de Tenstorrent; `readout.weight`, `embed_tokens.weight`, layer norms, `conv1d`, `A_log` y `dt_bias` permanecen en BF16/FP32 sin pérdida. No se menciona RLHF ni DPO en la información proporcionada.

## Capacidades

- Clasificación de decisiones tipadas en un único paso hacia delante: preguntas `choice` (elección entre criterios), `noul` (probabilidad sí/no) y `score` (puntuación ordinal).
- Procesamiento de estado de entrada como cadena, lista u objeto JSON estructurado.
- Hasta 256 preguntas nombradas por petición, cada una con visibilidad del estado completo.
- Hasta 255 opciones por pregunta en modo `choice`.
- Contexto de 262.144 tokens por pregunta, sin truncado silencioso: si se excede el límite se lanza un error.
- Multilingüe en EN, ZH y KO (idiomas de calibración y evaluación).
- No soporta visión ni vídeo: los tensores visuales se han eliminado explícitamente.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de agentes generativos: es un clasificador de decisión, no un generador de texto.
- No hay modo thinking ni generación de texto libre.

## Casos de uso

- Enrutamiento de intenciones en atención al cliente: dado un mensaje o hilo de conversación como `state`, el modelo devuelve la distribución de probabilidad sobre intenciones predefinidas (`refund`, `delivery`, `account`, etc.) en una sola pasada, lo que permite clasificar tickets con latencia de un forward y sin generación autoregresiva.
- Triaje de urgencia en soporte: usando preguntas de tipo `score` con criterios ordinales ("bajo", "medio", "alto"), se obtiene una puntuación calibrada para priorizar colas de tickets sin necesidad de un LLM generativo.
- Moderación y verificación de afirmaciones: preguntas de tipo `noul` ("¿el usuario afirma que el producto está dañado?") permiten obtener probabilidades sí/no calibradas sobre estados de texto o JSON, útiles en pipelines de compliance.
- Extracción de señales estructuradas de JSON: al aceptar objetos JSON como `state`, el modelo puede evaluar campos de un formulario o payload y decidir entre opciones de negocio (aprobación, revisión manual, rechazo) con probabilidades interpretables.
- Despliegue en aceleradores Tenstorrent: el export bfp8 cabe en un único chip Wormhole de 12 GB y el bfp4 en configuraciones multi-instancia de Blackhole, lo que permite servir clasificación de decisiones en entornos sin GPU NVIDIA.
- Procesamiento de documentos largos: con 262.144 tokens de contexto por pregunta, puede clasificar decisiones sobre contratos, expedientes o logs extensos sin trocear el contenido, evitando pérdida de información por truncado.
- Evaluación de agentes y pipelines: al devolver probabilidades calibradas y ser determinista en un solo forward, sirve como componente de decisión en sistemas multi-agente donde se necesita una señal de clasificación reproducible.

## Benchmarks y rendimiento

Resultados medidos frente a PyTorch BF16 exacto (control de auto-KL de 0,000000) sobre 75 peticiones de decisión retenidas (`choice`, `noul`, `score` en EN/ZH/KO más `example.json`):

| Cuantizacion | Subcarpeta | Payload empaquetado | KL de decisión | Coincidencia top-1 | PCC de logits válidos | Suite de ejemplo |
|---|---|---:|---:|---:|---:|---:|
| Xylolabs bfp8 | `bfp8/` | 5,07 GB | 0,000112 | 100,00% (75/75) | 0,999963 | 3/3 |
| Xylolabs bfp4 | `bfp4/` | 3,28 GB | 0,007082 | 98,67% (74/75) | 0,997890 | 3/3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo es un clasificador de decisión y no un modelo generativo, por lo que esas métricas no aplican directamente.

## Requisitos de hardware

- VRAM/payload de inferencia: 5,07 GB (4,72 GiB) para bfp8; 3,28 GB (3,06 GiB) para bfp4.
- Hardware objetivo: un único chip Tenstorrent Wormhole (12 GB) o Blackhole (28-32 GB) para bfp8; Wormhole con restricciones de memoria o Blackhole multi-instancia para bfp4.
- GPU consumer: no es el objetivo de esta exportación; el paquete está empaquetado para Tensix. La model card muestra un ejemplo con `device="cuda:0"` usando `DecisionModel`, pero el formato de pesos está pensado para `ttnn` / `tensix-runner`.
- Opciones de despliegue: `transformers>=5.8,<6` con `trust_remote_code=True` y `modeling_lemondecider.LemonDeciderForDecisionClassification`; `ttnn` / `tensix-runner` leyendo `quant4.json`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LemonDecider-4B-preview-Tenstorrent-Tensix (bfp8/bfp4) | 4B | 262.144 tokens | Clasificador de decisión cuantizado para Tensix | Apache 2.0 + MIT | Hugging Face (Xylolabs) |
| inclusionAI/LemonDecider-4B-preview (BF16) | 4B | 262.144 tokens | Clasificador de decisión en BF16 | Apache 2.0 + MIT | Hugging Face (inclusionAI) |
| Qwen3.5-4B (backbone base) | 4B | no disponible | LLM generativo híbrido | Apache 2.0 | Hugging Face (Qwen) |

No se dispone de datos de benchmarks comparativos con otros clasificadores de decisión en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: devuelve probabilidades o puntuaciones; no es adecuado para tareas de generación, chat o razonamiento multi-paso.
- No soporta imágenes ni vídeo; los tensores visuales han sido eliminados deliberadamente.
- Idiomas evaluados limitados a EN, ZH y KO; el comportamiento en otros idiomas no está documentado.
- El bfp4 introduce una divergencia medible (KL 0,007082, top-1 98,67%); para aplicaciones sensibles a la calibración se recomienda bfp8.
- Si una petición excede el contexto de 262.144 tokens, se lanza un error en lugar de truncar; hay que gestionar ese caso en producción.
- Riesgo de sesgo y alucinación: no documentado en la información disponible, aunque al ser un clasificador con opciones cerradas el riesgo de alucinación de texto es estructuralmente bajo; el sesgo del backbone Qwen3.5 puede propagarse a las probabilidades.
- La licencia Apache 2.0 cubre los pesos del backbone; los componentes del protocolo de decisión están bajo MIT. Verificar el fichero `NOTICE` para obligaciones de atribución.
- Dependencia de versiones concretas (`transformers>=5.8,<6`, `torch>=2.9`, `safetensors>=0.8`) y de `trust_remote_code=True`, lo que implica ejecutar código del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-Tenstorrent-Tensix/blob/main/accuracy-by-size.csv
- Gráfica de KL media por tamano de payload: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-Tenstorrent-Tensix/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de coincidencia top-1: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-Tenstorrent-Tensix/resolve/main/accuracy-top1-dark.png
