# Polygl0t/Tucano3-35B-A3B-Instruct-FP8

## Resumen

Tucano3-35B-A3B-Instruct-FP8 es la version cuantizada en FP8 (E4M3) del checkpoint instruct de la familia Tucano 3, desarrollada por Polyglot (University of Bonn). Se trata de un modelo decoder-only hibrido de tipo Transformer con mezcla de expertos (MoE), construido sobre la arquitectura `Qwen3_5MoeForCausalLM`, con 33.854 millones de parametros totales y aproximadamente 2,65 mil millones activos por token gracias a un enrutamiento top-8 sobre 256 expertos por capa.

El modelo esta orientado principalmente al portugues (con soporte de ingles y codigo), usa un tokenizador disenado especificamente para portugues y soporta una ventana de contexto de 131.072 tokens. La version FP8 reduce el almacenamiento aproximadamente a la mitad respecto al checkpoint BF16 (34,1 GB) y esta pensada para inferencia en GPU con soporte nativo de FP8, principalmente mediante vLLM.

Es relevante porque combina una arquitectura MoE eficiente en coste de inferencia con un enfoque linguistico centrado en portugues, un idioma habitualmente infrarrepresentado en los modelos abiertos de gran tamano, y publica registros de entrenamiento por paso junto con evaluaciones en nueve benchmarks en portugues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only hybrid Transformer con mixture-of-experts (`Qwen3_5MoeForCausalLM`) |
| Parametros totales | 33.854.190.208 (33,9B) |
| Parametros activos | ~2,65B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FP8 (E4M3, escalas de peso por bloques 128x128, escalas de activacion dinamicas); versiones GGUF BF16, Q8_0 y Q4_K_M en el repo GGUF |
| Idiomas soportados | Portugues (principal), ingles, codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only hibrido: de sus 40 capas, 10 usan atencion completa (una de cada cuatro) y las otras 30 usan atencion lineal. La atencion completa emplea 16 cabezas de consulta y 2 cabezas KV (GQA) con dimension de cabeza 256. El bloque MoE tiene 256 expertos enrutados por capa con top-8 por token, tamano de experto 512 y un experto compartido adicional de 512. El vocabulario es de 51.440 tokens con embeddings de entrada y salida no atados (untied). El contexto se extiende a 131.072 tokens mediante escalado lineal de RoPE con factor 8, `rope_theta` = 10.000.000 y factor rotatorio parcial de 0,25.

El entrenamiento parte de Tucano3-35B-A3B-Base y aplica primero SFT sobre aproximadamente 3,8 millones de conversaciones y despues optimizacion de preferencias con APO sobre unas 340.000 parejas. Los datasets asociados son `Polygl0t/gigaverbo-v3-sft` y `Polygl0t/gigaverbo-v3-preferences`. No es un modelo de razonamiento: no genera trazas de razonamiento ni bloques think. La cuantizacion FP8 se realizo cargando el checkpoint BF16 con la receta fine-grained FP8 de Transformers (`FineGrainedFP8Config`), manteniendo en BF16 `lm_head`, `linear_attn.in_proj_a`/`in_proj_b` y `mlp.shared_expert_gate`. La arquitectura, el tokenizador y los datos de entrenamiento no cambian respecto al modelo base.

## Capacidades

- Generacion de texto conversacional en portugues e ingles con plantilla de chat estilo ChatML (`<|im_start|>role` ... `<|im_end|>`).
- Seguimiento de instrucciones y uso como asistente tras SFT y optimizacion de preferencias (APO).
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Tokenizacion eficiente en portugues gracias a un tokenizador disenado para ese idioma.
- Generacion de codigo (el modelo declara soporte de codigo entre sus idiomas).
- Modelo no razonador: no emite bloques think ni trazas de razonamiento.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni uso de agentes.

## Casos de uso

- Atencion al cliente en portugues: el modelo puede gestionar conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite mantener historial extenso de cliente y documentacion de soporte en la misma ventana.
- Procesamiento de documentos largos en portugues: resumen, extraccion y preguntas sobre contratos, informes o expedientes que superen la ventana tipica de 8K-32K tokens, aprovechando el contexto extendido.
- Asistentes de escritura y edicion en portugues: correccion, reescritura y generacion de textos con una tokenizacion mas eficiente para portugues que la de tokenizadores genericos.
- Generacion de codigo asistida: el modelo declara soporte de codigo, por lo que puede integrarse en flujos de autocompletado o explicacion de codigo, aunque sin capacidades documentadas de tool calling.
- Despliegue en produccion con vLLM sobre GPU con FP8 nativo: el formato FP8 reduce el almacenamiento a la mitad (34,1 GB) y permite servir el modelo con menor huella de memoria que el checkpoint BF16.
- Evaluacion e investigacion en PLN portugues: al publicar registros de entrenamiento por paso y evaluaciones en nueve benchmarks en portugues, sirve como referencia reproducible para estudios comparativos.
- Chatbot bilingue portugues-ingles: el modelo soporta ambos idiomas, adecuado para aplicaciones dirigidas a usuarios lusofonos con terminologia tecnica en ingles.

## Benchmarks y rendimiento

La model card indica que Tucano3-35B-A3B-Instruct se compara con 7 modelos abiertos de otros laboratorios (razonamiento desactivado), todos evaluados en BF16 sobre nueve benchmarks en portugues con la misma configuracion de harness; las puntuaciones se expresan en porcentaje y la media es la media aritmetica de los nueve benchmarks. Sin embargo, en la informacion proporcionada no se incluyen los valores numericos de esa tabla (solo se referencia una imagen SVG de puntuaciones medias). Ademas, los archivos FP8 de este repositorio no se reevaluaron por separado.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio FP8 ocupa 34,1 GB, por lo que se necesita al menos ~35 GB de VRAM para cargar los pesos completos, mas memoria para KV cache y activaciones; con contexto de 131.072 tokens el KV cache puede ser considerable.
- GPU recomendadas: GPUs con soporte nativo de FP8, segun la model card (probado con `vllm>=0.28.0`). No se especifican modelos concretos de GPU en la informacion disponible.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada; el tamano de 34,1 GB supera la VRAM de la mayoria de GPUs de consumo, aunque la version GGUF Q4_K_M del repositorio separado podria reducir la huella.
- Opciones de despliegue: vLLM (>=0.28.0, recomendado para FP8); llama.cpp y aplicaciones compatibles mediante el repositorio GGUF (`Tucano3-35B-A3B-Instruct-GGUF`); Transformers para carga y cuantizacion.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos numericos de los 7 modelos de comparacion mencionados en la model card (solo se indica que son modelos abiertos de otros laboratorios evaluados en BF16 sobre nueve benchmarks en portugues). Comparativa con datos concretos: no disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tucano3-35B-A3B-Instruct-FP8 | 33,9B totales / ~2,65B activos (MoE) | 131.072 | Apache 2.0 | FP8 safetensors | Portugues-first, no razonador |
| Tucano3-35B-A3B-Instruct | 33,9B totales / ~2,65B activos (MoE) | 131.072 | Apache 2.0 | BF16 | Checkpoint original |
| Tucano3-35B-A3B-Instruct-GGUF | 33,9B totales / ~2,65B activos (MoE) | 131.072 | Apache 2.0 | GGUF (BF16, Q8_0, Q4_K_M) | Para llama.cpp |
| Otros modelos de comparacion | no disponible | no disponible | no disponible | no disponible | 7 modelos abiertos citados sin datos numericos |

## Limitaciones y advertencias

- Modelo no razonador: no genera trazas de razonamiento ni bloques think, por lo que no es adecuado para tareas que requieran razonamiento explicito paso a paso.
- Los resultados de evaluacion publicados corresponden al checkpoint BF16 original; los pesos FP8 de este repositorio no se reevaluaron por separado, por lo que puede haber degradacion no medida.
- La cuantizacion FP8 requiere GPUs con soporte nativo de FP8 para un rendimiento adecuado; en hardware sin ese soporte el comportamiento y la eficiencia no estan documentados.
- Cobertura linguistica limitada a portugues, ingles y codigo; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje: no se documentan mecanismos de mitigacion especificos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El contexto de 131.072 tokens depende de escalado lineal de RoPE; el rendimiento en el extremo de la ventana no esta documentado en la informacion disponible.
- No se documentan capacidades de tool calling, agentes ni vision, lo que limita su uso en pipelines que dependan de esas funciones.

## Enlaces

- Repositorio Hugging Face (FP8): https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Instruct-FP8
- Checkpoint BF16 original: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Instruct
- Checkpoint base: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Base
- Repositorio GGUF: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Instruct-GGUF
- Logs de entrenamiento: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Instruct/tree/main/logs
- Dataset SFT: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-sft
- Dataset de preferencias: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-preferences
- Paper referenciado (arxiv:2603.03543): https://arxiv.org/abs/2603.03543
