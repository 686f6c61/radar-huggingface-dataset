# Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Unsloth-abliterated-GGUF es una redistribución en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, cuantizado con las recetas Unsloth Dynamic (UD) y sometido a un proceso de "abliteration" que elimina el subespacio de rechazo de los pesos. El autor de esta ficha es Qwara, que parte del trabajo de abliteración de OrcaRouter (variante Mix-33G) y lo trasplanta sobre las cuantizaciones originales de Unsloth. El resultado es un modelo multimodal (image-text-to-text) sin los mecanismos de rechazo habituales, pensado para ejecución local con llama.cpp.

La arquitectura de base es un transformer híbrido con atención dispersa y capas Gated DeltaNet (SSM), con 41 capas y un bloque MTP (multi-token prediction). El dato de parámetros en safetensors del modelo base es de 56.376.690.560, aunque el nombre comercial indica 35B-A3B, lo que sugiere una topología MoE con aproximadamente 3B de parámetros activos. El repositorio ocupa 102,7 GB e incluye cinco cuantizaciones UD (de IQ1_S a Q4_K_M), un proyector de visión F16 y un sidecar MTP en Q8_0.

La relevancia actual radica en que ofrece una alternativa sin censura para despliegue local en hardware de consumo, con cuantizaciones que van desde 9,75 GB (IQ1_S) hasta 23,66 GB (Q4_K_M), e incluye soporte de visión y decodificación especulativa mediante MTP. La licencia Apache 2.0 permite uso comercial, aunque el propio autor advierte que los ficheros solo se han verificado estructural y numéricamente, sin evaluación de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: atención dispersa + Gated DeltaNet (SSM), 41 capas, bloque MTP |
| Parametros totales | 56.376.690.560 (safetensors del modelo base); nombre comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-IQ1_S, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL, UD-Q4_K_M; proyector visión F16; MTP Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multishard, 2 ficheros por cuantización) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina 10 capas de atención dispersa con 30 capas Gated DeltaNet (un tipo de modelo de espacio de estados), más un bloque MTP para decodificación especulativa. La edición de abliteración de OrcaRouter proyecta un subespacio de rechazo de rango 3 (matriz R de 2048 × 3, compartida por las 41 capas) fuera de todos los pesos que escriben en el flujo residual: `attn_output` (11 tensores), `ssm_out` (30), `ffn_down_shexp` (41), `ffn_down_exps` (41) y `blk.1.ple_value` (1). No se modifican hiperconexiones, gates, up-projections, normas, el indexer, el LM head, los embeddings de tokens ni la tabla de n-gramas.

El proceso de Qwara no es un requantizado completo, sino un trasplante de tensores sobre las cuantizaciones Unsloth. Donde el tipo de cuantización y la forma coinciden, los tensores se copian byte a byte desde Mix-33G; donde difieren, se aplica la misma proyección de rango 3 sobre los pesos desquantizados de Unsloth y se recodifican sobre las escalas originales de Unsloth mediante el método MACaQ-R (noviembre de 2026), extendido de rango 1 a rango 3. El shard 2 de todas las cuantizaciones es una tabla n-gramas IQ4_NL sin modificar, byte-idéntica entre ficheros. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con proyector de visión F16 incluido.
- Razonamiento y matemáticas (capacidades heredadas del modelo base, sin evaluación publicada en esta ficha).
- Generación de código (heredada del modelo base).
- Decodificación especulativa mediante el sidecar MTP en Q8_0, que acelera la inferencia.
- Comportamiento sin rechazo (uncensored) gracias a la eliminación del subespacio de rechazo.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantización UD-Q4_K_M (23,66 GB en shard 1 más 11,52 GB de tabla n-gramas) permite ejecutar el modelo en GPUs con 24 GB o más, usando llama.cpp con soporte de offload parcial.
- Investigación sobre alineación y censura: el modelo permite estudiar el efecto de la eliminación del subespacio de rechazo comparando respuestas frente al Qwen4-35B-A3B original, con la advertencia de que no se ha realizado evaluación de comportamiento.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o material editorial donde los filtros de rechazo del modelo base resultan limitantes.
- Procesamiento de documentos con imagen: al incluir el proyector de visión, puede emplearse para extracción de información de capturas, diagramas o documentos escaneados en pipelines locales.
- Prototipado de asistentes conversacionales privados: al ejecutarse íntegramente en local con llama.cpp, los datos no salen del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Evaluación de cuantizaciones extremas: las variantes IQ1_S (9,75 GB) e IQ3_XXS (17,21 GB) permiten medir la degradación de calidad frente a Q4_K_M en hardware limitado, útil para decidir compromisos tamaño/calidad.
- Aceleración de inferencia con MTP: el sidecar Q8_0 permite probar decodificación especulativa en llama.cpp y medir el incremento de throughput frente a decodificación autoregresiva estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que los ficheros solo se han verificado estructural y numéricamente, no con una evaluación de comportamiento, y recomienda medir el rechazo y la calidad, así como la divergencia KL frente a la cuantización UD original de Unsloth.

## Requisitos de hardware

- VRAM estimada para inferencia (sumando shard 1 y shard 2, más proyector y MTP si se usan):
  - UD-IQ1_S: 9,75 GB + 11,52 GB = 21,27 GB (más 0,90 GB de visión y 2,01 GB de MTP opcional).
  - UD-IQ3_XXS: 17,21 GB + 11,52 GB = 28,73 GB.
  - UD-IQ3_S: 18,29 GB + 11,52 GB = 29,81 GB.
  - UD-Q3_K_XL: 19,36 GB + 11,52 GB = 30,88 GB.
  - UD-Q4_K_M: 23,66 GB + 11,52 GB = 35,18 GB.
- GPU recomendadas: para Q4_K_M completa, A100 40 GB, H100 o RTX 6000 Ada; para cuantizaciones bajas con offload parcial, RTX 4090 (24 GB) o RTX 3090 (24 GB).
- En GPU de consumo: IQ1_S puede caber en 24 GB solo si se omite parte del shard 2 o se hace offload a CPU; Q4_K_M requiere offload parcial en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y otros frontends compatibles con GGUF; los tags indican endpoints_compatible.
- Latencia y throughput: no disponibles. El sidecar MTP está pensado para mejorar la velocidad de decodificación, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF | 56,4B totales (aprox. 3B activos) | No disponible | Apache 2.0 | GGUF (5 cuantizaciones UD) | Abliterado, multimodal, con MTP |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales (aprox. 3B activos) | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo original con rechazo intacto |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B totales (aprox. 3B activos) | No disponible | Apache 2.0 | GGUF (UD) | Cuantizaciones Unsloth sin abliterar |
| orcarouter/Qwen4-35B-A3B-abliterated-GGUF | 56,4B totales (aprox. 3B activos) | No disponible | Apache 2.0 | GGUF (Mix-33G) | Fuente de la abliteración de rango 3 |

## Limitaciones y advertencias

- No se ha realizado evaluación de comportamiento: el autor solo verificó estructura y valores numéricos. El nivel real de rechazo residual y la degradación de calidad son desconocidos.
- La abliteración puede degradar capacidades generales (razonamiento, coherencia, seguimiento de instrucciones) de forma no medida; se recomienda comparar KL frente a la cuantización UD original de Unsloth.
- Riesgo de alucinación inherente al modelo base, sin evaluar en esta variante.
- Las cuantizaciones IQ1_S e IQ3_XXS son muy agresivas y pueden producir pérdida notable de calidad frente a Q4_K_M.
- El shard 2 (tabla n-gramas IQ4_NL de 11,52 GB) es idéntico en todas las cuantizaciones y debe descargarse junto al shard 1; no es opcional para el funcionamiento correcto.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros de rechazo puede ser inapropiado; la responsabilidad de despliegue recae en el usuario.
- El modelo está pensado para llama.cpp; otros runners pueden no soportar la arquitectura híbrida con MTP o el proyector de visión incluido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fuente de la abliteración (OrcaRouter Mix-33G): https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
