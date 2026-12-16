# Polygl0t/Tucano3-4B-Instruct-GGUF

## Resumen

Tucano3-4B-Instruct-GGUF es la distribucion en formato GGUF del checkpoint instruction-tuned Tucano3-4B-Instruct, desarrollado por Polyglot (University of Bonn). Se trata de un transformer decoder-only de 3.765 millones de parametros orientado principalmente al portugues, con soporte secundario de ingles y codigo, disenado para chat, seguimiento de instrucciones y uso como asistente.

El modelo parte de Tucano3-4B-Base y se entrena en dos fases: SFT sobre aproximadamente 3,8 millones de conversaciones y posterior optimizacion de preferencias con APO sobre unas 340.000 parejas. No es un modelo de razonamiento: no genera trazas de pensamiento ni etiquetas think. Su principal diferenciador tecnico es un tokenizador disenado especificamente para portugues (51.440 tokens), con transplantacion de tokenizer, que mejora la eficiencia de tokenizacion frente a tokenizadores genericos.

Esta publicacion GGUF ofrece tres conversiones para llama.cpp: BF16 (7,53 GB), Q8_0 (4,00 GB) y Q4_K_M (2,28 GB), con arquitectura, tokenizador y datos de entrenamiento sin cambios respecto al checkpoint original. Con 32.768 tokens de contexto y licencia Apache 2.0, es relevante para despliegues en local y en entornos con recursos limitados que necesiten buen rendimiento en portugues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer (`Qwen3ForCausalLM`), atencion completa en todas las capas |
| Parametros totales | 3.765.198.336 (3,765B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (RoPE lineal, factor 4, `rope_theta` = 1.000.000) |
| Tipos de cuantizacion | GGUF BF16, Q8_0, Q4_K_M |
| Idiomas soportados | Portugues (principal), ingles, codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 y FP8 en repositorios separados |

Detalles adicionales de arquitectura: 36 capas, hidden size 2.560, MLP size 9.728, 32 cabezas de query y 8 cabezas KV (GQA), head dim 128, vocabulario de 51.440 tokens con embeddings de entrada/salida atados. Plantilla de chat estilo ChatML (`<|im_start|>role` ... `<|im_end|>`). Tokens especiales: `<|im_start|>` (BOS, id 1), `<|im_end|>` (EOS, id 2), `<|pad|>` (id 49109), `<|unk|>` (id 0).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo `Qwen3ForCausalLM` con 36 capas, atencion completa en todas ellas y Grouped-Query Attention (32 cabezas de query, 8 de KV). El contexto de 32.768 tokens se obtiene mediante escalado lineal de RoPE con factor 4 y `rope_theta` de 1.000.000. El tokenizador Tucano, de 51.440 tokens, se disena con foco en portugues y se incorpora mediante transplantacion de tokenizer, lo que reduce el numero de tokens necesarios para texto en portugues respecto a tokenizadores multilingues genericos.

El entrenamiento parte de Tucano3-4B-Base y se divide en dos etapas: supervised fine-tuning sobre aproximadamente 3,8 millones de conversaciones del dataset `Polygl0t/gigaverbo-v3-sft`, seguido de optimizacion de preferencias con APO sobre aproximadamente 340.000 parejas del dataset `Polygl0t/gigaverbo-v3-preferences`. El autor publica especificaciones y logs de entrenamiento y validacion por paso en el repositorio original. No se documenta en la informacion disponible el numero total de tokens de preentrenamiento ni la composicion detallada del corpus base.

## Capacidades

- Generacion de texto y conversacion multi-turno en portugues como idioma principal.
- Seguimiento de instrucciones y uso como asistente (checkpoint instruction-tuned con SFT y APO).
- Soporte de ingles y codigo como idiomas secundarios.
- Tokenizacion eficiente en portugues gracias al tokenizador Tucano.
- Contexto extendido de hasta 32.768 tokens.
- Plantilla de chat ChatML compatible con llama.cpp y aplicaciones derivadas.
- No es un modelo de razonamiento: no emite trazas de razonamiento ni etiquetas think.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional en portugues: el modelo esta disenado para chat multi-turno con plantilla ChatML y 32.768 tokens de contexto, adecuado para atencion al cliente, soporte o asistentes virtuales en portugues con historiales largos.
- Generacion y resumen de texto en portugues: su tokenizador especifico reduce el coste en tokens de documentos en portugues, util para resumenes, reescritura y clasificacion de textos.
- Despliegue local en equipos con GPU de consumo: la version Q4_K_M (2,28 GB) cabe en GPUs consumer y permite ejecutar el modelo via llama.cpp u Ollama en portatiles o estaciones de trabajo sin GPU dedicada de gran memoria.
- Integracion en aplicaciones de escritorio y moviles: los GGUF de llama.cpp son compatibles con multiples frontends (llama.cpp, Ollama y derivados), lo que facilita asistentes offline en portugues.
- Fine-tuning posterior y experimentacion academica: al publicarse los logs de entrenamiento y la licencia Apache 2.0, es util como base para investigacion en procesamiento de lenguaje natural en portugues.
- Traduccion y asistencia bilingue portugues-ingles: el soporte de ambos idiomas permite tareas de traduccion y asistencia en entornos bilingues, aunque no se documentan benchmarks especificos de traduccion.
- Generacion de codigo basica: el modelo incluye codigo entre sus idiomas, aunque no se documentan resultados de benchmarks de programacion en la informacion disponible.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint BF16 original, evaluado en nueve benchmarks de portugues con la misma configuracion de harness. Las puntuaciones estan en porcentaje y el Average es la media simple de los nueve benchmarks. Los archivos GGUF de este repositorio no se reevaluaron por separado. La tabla proporcionada en la model card aparece truncada en la informacion disponible, por lo que solo se dispone de los encabezados de la familia Tucano3 instruct (0.5B, 1.5B, 4B y 35B-A3B) sin los valores numericos por benchmark.

No se han publicado resultados de benchmarks completos en la informacion disponible para el checkpoint 4B.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB en Q4_K_M, 4,0 GB en Q8_0 y 7,5 GB en BF16, mas el overhead de contexto KV cache para hasta 32.768 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; 8 GB o mas para Q8_0; 12 GB o mas para BF16 con contexto completo. GPUs como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son adecuadas segun la cuantizacion.
- Cabe en GPU consumer: si, en Q4_K_M y Q8_0 en la mayoria de GPUs consumer modernas; BF16 requiere al menos 8-12 GB.
- Opciones de despliegue: llama.cpp (probado con builds recientes), Ollama y aplicaciones compatibles con GGUF. El checkpoint original BF16 es para Transformers y vLLM; la version FP8 para vLLM en GPUs con soporte nativo de FP8.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos externos en la informacion proporcionada. La model card incluye una comparativa interna de la familia Tucano3 instruct (0.5B, 1.5B, 4B y 35B-A3B) en nueve benchmarks de portugues, pero los valores numericos no estan disponibles en la informacion extraida.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tucano3-4B-Instruct-GGUF | 3,765B | 32.768 | Apache 2.0 | GGUF (BF16, Q8_0, Q4_K_M) | Portugues primero, sin modo razonamiento |
| Tucano3-4B-Instruct | 3,765B | 32.768 | Apache 2.0 | BF16 | Checkpoint original para Transformers/vLLM |
| Tucano3-4B-Instruct-FP8 | 3,765B | 32.768 | Apache 2.0 | FP8 | Para vLLM en GPUs con FP8 nativo |
| Tucano3-35B-A3B | no disponible | no disponible | Apache 2.0 | no disponible | Variante MoE de la familia, datos no disponibles |

## Limitaciones y advertencias

- Modelo no razonador: no genera trazas de razonamiento ni etiquetas think; no es adecuado para tareas que requieran cadenas de pensamiento explicitas.
- Enfoque en portugues: aunque soporta ingles y codigo, el rendimiento fuera del portugues no esta documentado con benchmarks.
- Riesgo de alucinacion: como todo modelo de lenguaje de 3,765B, puede generar contenido plausible pero incorrecto; no se documentan mecanismos de mitigacion.
- Sesgos conocidos: no se documentan en la informacion disponible; los sesgos del corpus de entrenamiento (GigaVerbo) no se detallan.
- Evaluacion: los benchmarks publicados corresponden al checkpoint BF16 original y no se reevaluaron los GGUF; las cuantizaciones Q8_0 y Q4_K_M pueden degradar ligeramente el rendimiento.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Contexto: 32.768 tokens; no se documenta el comportamiento mas alla de esa ventana ni la degradacion con contextos muy largos.
- Compatibilidad: probado con builds recientes de llama.cpp; versiones antiguas pueden no soportar la arquitectura o el tokenizador.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Polygl0t/Tucano3-4B-Instruct-GGUF
- Checkpoint original BF16: https://huggingface.co/Polygl0t/Tucano3-4B-Instruct
- Checkpoint FP8: https://huggingface.co/Polygl0t/Tucano3-4B-Instruct-FP8
- Modelo base: https://huggingface.co/Polygl0t/Tucano3-4B-Base
- Logs de entrenamiento: https://huggingface.co/Polygl0t/Tucano3-4B-Instruct/tree/main/logs
- Dataset SFT: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-sft
- Dataset de preferencias: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-preferences
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper (arXiv): https://arxiv.org/abs/2603.03543
