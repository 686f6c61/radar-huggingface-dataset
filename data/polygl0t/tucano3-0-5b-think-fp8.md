# Polygl0t/Tucano3-0.5B-Think-FP8

## Resumen

Tucano3-0.5B-Think-FP8 es la version cuantizada en FP8 (E4M3) de Tucano3-0.5B-Think, un modelo de razonamiento de 493 millones de parametros desarrollado por Polyglot (Universidad de Bonn) y orientado al portugues como idioma principal. Se construye a partir de Tucano3-0.5B-Base mediante SFT sobre unos 3,1 millones de conversaciones de razonamiento y posterior optimizacion de preferencias con APO sobre unas 339.000 parejas.

El modelo es un transformer decoder-only con arquitectura Qwen3ForCausalLM, 28 capas, hidden size de 1.024, atencion GQA (16 cabezas de consulta y 8 de clave/valor, dimension 128) y una ventana de contexto de 32.768 tokens. Antes de responder genera una traza de razonamiento en portugues delimitada por etiquetas think, y la plantilla de chat arranca esa traza automaticamente.

La relevancia de esta release concreta es practica: los pesos FP8 ocupan aproximadamente la mitad que el checkpoint BF16 original (unos 546 MB) y estan pensados para inferencia en GPU con soporte nativo de FP8, con `lm_head` mantenido en BF16. La arquitectura, el tokenizador y los datos de entrenamiento no cambian respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM) |
| Parametros totales | 493.142.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (RoPE scaling lineal, factor 4, rope_theta = 1.000.000) |
| Tipos de cuantizacion | FP8 (E4M3) con escalas de peso por bloques 128x128 y escalas de activacion dinamicas; `lm_head` en BF16. Existe tambien version GGUF (BF16, Q8_0, Q4_K_M) en otro repositorio |
| Idiomas soportados | Portugues (principal), ingles, codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

Otros datos tecnicos: 28 capas, hidden size 1.024, MLP size 3.072, 16 cabezas de consulta y 8 de clave/valor (GQA), dimension de cabeza 128, atencion completa en todas las capas. Vocabulario de 51.440 tokens con embeddings de entrada y salida atados. Tokens especiales: `<|im_start|>` (BOS, id 1), `<|im_end|>` (EOS, id 2), `<|pad|>` (id 49109), `<|unk|>` (id 0). Plantilla de chat estilo ChatML.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM: un transformer decoder-only denso de 28 capas con atencion completa en todas ellas, GQA con 16 cabezas de consulta y 8 de clave/valor, y embeddings de entrada/salida atados. La ventana de contexto se extiende hasta 32.768 tokens mediante RoPE scaling lineal con factor 4 y rope_theta de 1.000.000.

El entrenamiento parte de Tucano3-0.5B-Base. Sobre esa base se aplica SFT con aproximadamente 3,1 millones de conversaciones de razonamiento (dataset Polygl0t/gigaverbo-v3-sft) y despues optimizacion de preferencias con APO sobre unas 339.000 parejas (dataset Polygl0t/gigaverbo-v3-preferences). Las trazas de razonamiento se generan en portugues, lo que mantiene toda la cadena de pensamiento en el idioma objetivo. El tokenizador Tucano esta disenado con foco en portugues para lograr una tokenizacion mas eficiente en ese idioma. Los registros de entrenamiento por paso y las especificaciones se publican en el directorio `logs/` del repositorio original.

Esta release FP8 se obtuvo cuantizando el checkpoint BF16 con la receta fine-grained FP8 de Transformers (`FineGrainedFP8Config`), con bloques de peso de 128x128 y escalas de activacion dinamicas.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Razonamiento multi-paso con traza en portugues delimitada por etiquetas think, activada por defecto y sin interruptor para desactivarla.
- Instrucciones y seguimiento de consignas tras SFT y optimizacion de preferencias (APO).
- Capacidades multilingues centradas en portugues, con soporte de ingles y codigo.
- Tokenizacion optimizada para portugues gracias al tokenizador Tucano.
- Contexto largo de hasta 32.768 tokens.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional en portugues: el modelo mantiene conversaciones multi-turno con hasta 32.768 tokens de contexto y genera respuestas tras una traza de razonamiento en portugues, adecuado para atencion al cliente o asistencia en portugues de Brasil o Portugal.
- Razonamiento explicable en portugues: al producir la cadena de pensamiento en el idioma objetivo, facilita la auditoria de respuestas en aplicaciones educativas o de soporte donde se requiere justificar la respuesta.
- Generacion y asistencia de codigo en entornos ligeros: soporta codigo como idioma secundario y puede desplegarse en GPU de gama media o consumer con FP8, util para autocompletado o explicacion de fragmentos.
- Procesamiento de documentos largos en portugues: la ventana de 32.768 tokens permite resumir o extraer informacion de contratos, articulos o informes sin trocear en exceso.
- Clasificacion y extraccion de informacion con instrucciones: el ajuste SFT sobre conversaciones permite usarlo como modelo de instrucciones para tareas de etiquetado o extraccion estructurada en portugues.
- Despliegue en produccion con vLLM: la version FP8 reduce el almacenamiento a la mitad y aprovecha GPUs con soporte nativo de FP8 para servir peticiones concurrentes con menor huella de memoria.
- Prototipado e investigacion: al ser un modelo de 0,5B con licencia Apache 2.0 y registros de entrenamiento publicados, es adecuado para experimentos de razonamiento en portugues y para estudiar el efecto de la cuantizacion FP8.

## Benchmarks y rendimiento

La model card indica que las evaluaciones corresponden al checkpoint BF16 original sobre nueve benchmarks en portugues, con la misma configuracion de harness, y que los archivos FP8 de este repositorio no se reevaluaron por separado. En la informacion proporcionada no se incluyen las cifras concretas de esa tabla de resultados.

No se han publicado resultados de benchmarks detallados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan unos 546 MB; con overhead de activaciones y cache KV para 32.768 tokens, el consumo se situa en el rango de 1 a 2 GB segun lote y longitud de contexto.
- GPU recomendadas: GPUs con soporte nativo de FP8, como H100, H200, L40S, Ada Lovelace (RTX 4090) y Blackwell. El modelo se ha probado con `vllm>=0.28.0`.
- Cabe en GPU consumer: si, en RTX 4090 y GPUs con FP8 nativo; para GPUs sin FP8 nativo conviene usar la version BF16 o las conversiones GGUF.
- Opciones de despliegue: vLLM (recomendado para FP8), Transformers; llama.cpp y aplicaciones compatibles mediante la version GGUF (BF16, Q8_0, Q4_K_M) del repositorio Tucano3-0.5B-Think-GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tucano3-0.5B-Think-FP8 | 493M | 32.768 | Apache 2.0 | FP8 | Version cuantizada, foco en portugues |
| Tucano3-0.5B-Think | 493M | 32.768 | Apache 2.0 | BF16 | Checkpoint original, evaluado en 9 benchmarks en portugues |
| Tucano3-0.5B-Think-GGUF | 493M | 32.768 | Apache 2.0 | GGUF (BF16, Q8_0, Q4_K_M) | Para llama.cpp |
| Tucano3-0.5B-Base | 493M | no disponible | Apache 2.0 | no disponible | Modelo base previo a SFT y APO |

No se dispone en la informacion proporcionada de comparativas con modelos de otros desarrolladores de tamano similar.

## Limitaciones y advertencias

- Riesgo de alucinacion propio de un modelo de 493 millones de parametros; conviene validar respuestas factuales.
- El razonamiento esta activado por defecto y no existe interruptor para desactivarlo, lo que incrementa la longitud de las respuestas y el coste de inferencia.
- El foco principal es el portugues; el rendimiento en otros idiomas distintos del portugues, el ingles y codigo no esta documentado.
- Los resultados de benchmarks publicados corresponden al checkpoint BF16; la version FP8 no se ha reevaluado, por lo que puede haber diferencias de calidad por la cuantizacion.
- La cuantizacion FP8 requiere GPUs con soporte nativo de FP8 para aprovechar el formato; en hardware sin ese soporte es preferible usar BF16 o GGUF.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Polygl0t/Tucano3-0.5B-Think-FP8
- Modelo original BF16: https://huggingface.co/Polygl0t/Tucano3-0.5B-Think
- Conversion GGUF: https://huggingface.co/Polygl0t/Tucano3-0.5B-Think-GGUF
- Modelo base: https://huggingface.co/Polygl0t/Tucano3-0.5B-Base
- Registros de entrenamiento: https://huggingface.co/Polygl0t/Tucano3-0.5B-Think/tree/main/logs
- Dataset SFT: Polygl0t/gigaverbo-v3-sft
- Dataset de preferencias: Polygl0t/gigaverbo-v3-preferences
- Paper referenciado en las etiquetas: arxiv:2603.03543
