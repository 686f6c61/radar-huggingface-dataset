# Polygl0t/Tucano3-0.5B-Think

## Resumen

Tucano3-0.5B-Think es un modelo de razonamiento de 0,5 mil millones de parametros (493.142.016 parametros exactos) desarrollado por Polyglot (Universidad de Bonn). Se construye a partir de Tucano3-0.5B-Base mediante ajuste fino supervisado (SFT) sobre datos de razonamiento y posterior optimizacion de preferencias con APO. Su rasgo diferencial es que genera trazas de razonamiento en portugues entre etiquetas think antes de responder, lo que lo convierte en una propuesta orientada a un publico portugues-parlante.

La arquitectura es un transformer decoder-only de la familia Qwen3 (`Qwen3ForCausalLM`), con 28 capas, dimension oculta de 1024 y MLP de 3072, atencion con GQA (16 cabezas de consulta, 8 de clave-valor) y ventana de contexto de 32.768 tokens. El tokenizador Tucano, con 51.440 tokens, esta disenado especificamente para portugues, con embeddings de entrada y salida atados.

Es relevante porque demuestra que es posible entrenar un modelo de razonamiento pequeno y eficiente en un idioma de menor representacion como el portugues, con registros de entrenamiento publicados y licencia Apache 2.0, lo que facilita su uso en produccion y su inspeccion academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`) |
| Parametros totales | 493.142.016 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (RoPE lineal, factor 4, `rope_theta` = 1.000.000) |
| Tipos de cuantizacion | BF16 (original), FP8, GGUF (BF16, Q8_0, Q4_K_M) |
| Idiomas soportados | Portugues (principal), ingles, codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); variantes FP8 y GGUF publicadas |

Datos adicionales: 28 capas, dimension oculta 1024, MLP 3072, 16 cabezas de consulta y 8 de clave-valor (GQA), dimension de cabeza 128, atencion completa en todas las capas, vocabulario de 51.440 tokens con embeddings atados. Tokens especiales: `<|im_start|>` (BOS, id 1), `<|im_end|>` (EOS, id 2), `<|pad|>` (id 49109), `<|unk|>` (id 0). Plantilla de chat estilo ChatML.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen3, con atencion completa en todas las 28 capas y GQA para reducir el coste de la cache de clave-valor. El contexto de 32.768 tokens se obtiene mediante escalado lineal de RoPE con factor 4 y `rope_theta` de 1.000.000. El tokenizador Tucano esta optimizado para portugues, lo que segun el autor produce una tokenizacion mas eficiente en portugues que otros tokenizadores.

El entrenamiento parte de Tucano3-0.5B-Base y aplica dos fases: SFT sobre aproximadamente 3,1 millones de conversaciones de razonamiento (dataset `Polygl0t/gigaverbo-v3-sft`) y posterior optimizacion de preferencias con APO sobre aproximadamente 339.000 pares (dataset `Polygl0t/gigaverbo-v3-preferences`). El razonamiento esta activado por defecto y no existe un interruptor para desactivarlo. Se entrenó en precision mixta BF16 con matmuls TF32. Los registros de entrenamiento y validacion por paso estan publicados en la carpeta `logs/` del repositorio.

## Capacidades

- Generacion de texto en portugues e ingles, con foco en portugues.
- Razonamiento multi-paso: genera una traza de razonamiento en portugues entre etiquetas think antes de la respuesta final.
- Seguimiento de instrucciones orientado a conversacion (chat).
- Razonamiento en portugues: la cadena de pensamiento se mantiene en el idioma objetivo.
- Tokenizacion eficiente para portugues gracias al tokenizador Tucano.
- Soporte de contexto largo de hasta 32.768 tokens.
- Capacidad de generacion de codigo (listado como idioma soportado).
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en portugues: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, util para historiales largos de soporte en portugues de Brasil o Portugal.
- Tutorizacion y explicaciones paso a paso: la traza de razonamiento en portugues permite mostrar al usuario el proceso de resolucion de problemas matematicos o logicos en su idioma.
- Clasificacion y extraccion de informacion en documentos portugueses: el tokenizador optimizado para portugues reduce el numero de tokens frente a tokenizadores genericos, abaratando el procesamiento de corpus en portugues.
- Generacion de codigo asistida en entornos de desarrollo: al soportar codigo y portugues, puede emplearse en asistentes de programacion para desarrolladores lusofonos.
- Despliegue en entornos con recursos limitados: con 0,5B de parametros y cuantizacion Q4_K_M o Q8_0 en GGUF, puede ejecutarse en CPU o en GPU de consumo para tareas de chat y razonamiento ligero.
- Investigacion academica sobre razonamiento en idiomas de menor representacion: los registros de entrenamiento publicados y la licencia Apache 2.0 permiten reproducir y auditar el proceso.
- Generacion aumentada por recuperacion (RAG) en portugues: el contexto de 32.768 tokens permite incluir varios fragmentos recuperados y mantener el razonamiento en portugues.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion en BF16 sobre nueve benchmarks en portugues para toda la familia Tucano3 think (0.5B, 1.5B, 4B y 35B-A3B). De la informacion proporcionada solo se dispone de forma completa del primer benchmark (BlueX); el resto de filas de la tabla no estan disponibles en el extracto.

| Benchmark | Tucano3-0.5B-Think | Tucano3-1.5B-Think | Tucano3-4B-Think | Tucano3-35B-A3B-Think |
|---|---|---|---|---|
| BlueX | 29,35 | 45,62 | 64,81 | 81,08 |

No se han proporcionado resultados completos de los otros ocho benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1 GB de pesos (986 MB) mas cache de clave-valor; con 32.768 tokens de contexto la cache puede crecer de forma apreciable, por lo que se recomienda GPU con al menos 4-8 GB de VRAM para contextos largos.
- En cuantizacion Q4_K_M o Q8_0 (GGUF), el modelo cabe holgadamente en GPU de consumo como RTX 3060, RTX 4060 o superiores, y puede ejecutarse en CPU.
- GPU recomendadas para produccion: A100, H100 o L40S para servir en BF16 o FP8 con vLLM; GPUs con soporte nativo de FP8 para la variante FP8.
- Cabe en GPU de consumo (RTX 4090, RTX 3090, RTX 4060 Ti) incluso en BF16 para contextos moderados.
- Opciones de despliegue: Transformers (`transformers>=5.14.0`), vLLM (`vllm>=0.28.0`), llama.cpp y aplicaciones compatibles con GGUF. Compatible con text-generation-inference y endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos externos a la familia Tucano3 en la informacion proporcionada. Dentro de la propia familia, la tabla de evaluacion muestra que Tucano3-0.5B-Think obtiene 29,35 en BlueX frente a 45,62 de la variante 1.5B, 64,81 de la 4B y 81,08 de la 35B-A3B, lo que refleja la brecha esperada por escala.

| Modelo | Parametros | Contexto | BlueX | Licencia |
|---|---|---|---|---|
| Tucano3-0.5B-Think | 493M | 32.768 | 29,35 | Apache 2.0 |
| Tucano3-1.5B-Think | no disponible | no disponible | 45,62 | no disponible |
| Tucano3-4B-Think | no disponible | no disponible | 64,81 | no disponible |
| Tucano3-35B-A3B-Think | no disponible (MoE) | no disponible | 81,08 | no disponible |

## Limitaciones y advertencias

- El razonamiento esta activado por defecto y no hay interruptor para desactivarlo, lo que implica un coste adicional de tokens en cada respuesta.
- Al ser un modelo de 0,5B de parametros, su capacidad de razonamiento es limitada en comparacion con modelos de mayor escala; los benchmarks muestran una brecha amplia frente a las variantes 1.5B, 4B y 35B-A3B.
- El foco principal es el portugues; el rendimiento en ingles y en otros idiomas puede ser inferior.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas de conocimiento factual.
- La traza de razonamiento se genera en portugues, lo que puede no ser adecuado para usuarios que esperen razonamiento en otro idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (`gigaverbo-v3-sft` y `gigaverbo-v3-preferences`) por si imponen requisitos adicionales.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.
- La cache de clave-valor con contexto de 32.768 tokens puede consumir VRAM significativa en despliegues de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Polygl0t/Tucano3-0.5B-Think
- Modelo base: https://huggingface.co/Polygl0t/Tucano3-0.5B-Base
- Variante FP8: https://huggingface.co/Polygl0t/Tucano3-0.5B-Think-FP8
- Variante GGUF: https://huggingface.co/Polygl0t/Tucano3-0.5B-Think-GGUF
- Dataset SFT: Polygl0t/gigaverbo-v3-sft
- Dataset de preferencias: Polygl0t/gigaverbo-v3-preferences
- Paper referenciado en los tags: arxiv:2603.03543 (no se dispone de URL directa en la informacion proporcionada)
- Registros de entrenamiento: carpeta `logs/` del repositorio
