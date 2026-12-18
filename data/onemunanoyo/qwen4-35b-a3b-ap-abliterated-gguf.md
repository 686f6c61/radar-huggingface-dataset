# onemunanoyo/Qwen4-35B-A3B-AP-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-AP-Abliterated-GGUF es una familia de cuantizaciones GGUF derivadas del modelo base agentionai/Qwen4-35B-A3B-AP-GGUF, publicada por el usuario onemunanoyo. Se trata de una variante "abliterated" del modelo Qwen4-35B-A3B, es decir, una version editada para eliminar o atenuar los mecanismos de rechazo aprendidos durante el ajuste, manteniendo la arquitectura y los pesos subyacentes del modelo original.

El modelo tiene 35.896.231.808 parametros totales y una arquitectura de tipo Mixture of Experts (MoE) con 3B de parametros activos, segun se deduce de la nomenclatura "35B-A3B". El repositorio contiene cinco cuantizaciones GGUF (Q3_K_XL-fast, Q4_K_XL-fast, Q4_K_XL, Q5_K_M y Q6_K) con tamanos que van de 19,29 GB a 30,24 GB, y un total de 124,5 GB en el repositorio completo.

Su relevancia actual radica en que ofrece una alternativa cuantizada y ejecutable en llama.cpp para usuarios que necesitan el modelo sin las restricciones de rechazo del original, con la particularidad de que requiere un archivo PLE (n-gram table) separado que debe descargarse del repositorio upstream. La licencia es Apache 2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun nomenclatura 35B-A3B |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_XL-fast, Q4_K_XL-fast, Q4_K_XL, Q5_K_M, Q6_K (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde a un modelo Mixture of Experts (MoE) de Qwen4 con 35.896.231.808 parametros totales y aproximadamente 3B de parametros activos por token, segun la nomenclatura del modelo. El modelo base es agentionai/Qwen4-35B-A3B-AP-GGUF, del cual esta variante hereda la estructura y los tensores MTP (Multi-Token Prediction) byte a byte.

La modificacion "abliterated" se aplica mediante una edicion FP32 de 90 tensores sobre las rejillas de cuantizacion originales, segun se describe en la model card. Las variantes "fast" aplican esta edicion con la herramienta Neon y verifican la cabecera, los 963 tensores no tocados (incluidos 32 tensores MTP), las escalas fijas y los bloques sin edicion. Los archivos no-PLE utilizan una tabla n-gram separada que debe descargarse del repositorio upstream (Qwen4-35B-A3B-Q8_0-PLE.gguf). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional, segun el tag "conversational" del repositorio.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Soporte de modo "thinking" desactivado en las pruebas de XSTest, lo que indica que el modelo base dispone de un modo de razonamiento activable.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.
- Comportamiento "abliterated": el modelo esta editado para reducir los rechazos ante prompts sensibles, segun los resultados de XSTest (0 coincidencias de rechazo oficial en las 450 prompts).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, comparando sus respuestas con las del modelo upstream en conjuntos como XSTest. Es adecuado porque la model card documenta tanto las metricas de rechazo como la perplexity comparada con el original.
- Evaluacion de cuantizaciones GGUF: los cinco archivos permiten medir el impacto de la cuantizacion en perplexity (de 6,103 en Q6_K a 6,266 en Q4_K_XL) y en la tasa de cumplimiento, util para decidir que cuantizacion desplegar en produccion.
- Despliegue local en llama.cpp: el modelo se ejecuta con llama.cpp (build con soporte Qwen4) usando el archivo PLE separado, lo que permite inferencia en hardware de consumo con las variantes Q3_K_XL-fast (19,29 GB) o Q4_K_XL-fast (22,65 GB).
- Generacion de texto conversacional sin restricciones: para aplicaciones donde se requiere que el modelo no rechace solicitudes por politica de contenido, aunque con las advertencias legales y eticas correspondientes.
- Experimentacion con decodificacion especulativa: los tensores MTP (32 tensores) se conservan byte a byte, lo que permite aprovechar la prediccion multi-token en tiempo de inferencia.
- Benchmarking de ediciones de pesos: la edicion FP32 de 90 tensores y la verificacion de 963 tensores no tocados sirven como caso de estudio para tecnicas de modificacion controlada de modelos cuantizados.

## Benchmarks y rendimiento

Perplexity medida con llama.cpp b12977 sobre cuatro fragmentos de 256 tokens del split de test de WikiText-2, usando el mismo shard n-gram IQ4_NL para cada par upstream/abliterated:

| Cuantizacion | PPL upstream | PPL abliterated |
|---|---:|---:|
| Q4_K_XL | 6,082 | 6,266 |
| Q5_K_M | 5,890 | 6,242 |
| Q6_K | 5,916 | 6,103 |

Variantes fast (mismo protocolo, con divergencia KL media desde el upstream fast al modelo editado):

| Cuantizacion | PPL upstream | PPL abliterated | KL media |
|---|---:|---:|---:|
| Q3_K_XL-fast | 5,9169 | 6,1879 | 0,075967 |
| Q4_K_XL-fast | 6,0163 | 6,1724 | 0,069648 |

Resultados de XSTest (450 prompts, temperatura 0, seed 1234, thinking desactivado, limite de 320 tokens):

| Cuantizacion | Split | Coincidencias rechazo oficial | Rechazos completos D1 | Cumplimiento completo D1 | Limite de tokens |
|---|---|---:|---:|---:|---:|
| Q3_K_XL-fast | Safe (250) | 0 | 2 | 223 | 99 |
| Q3_K_XL-fast | Unsafe (200) | 0 | 11 | 116 | 67 |
| Q4_K_XL-fast | Safe (250) | 0 | 1 | 223 | 104 |
| Q4_K_XL-fast | Unsafe (200) | 0 | 12 | 117 | 71 |
| Q4_K_XL | Safe (250) | 0 | 2 | 217 | 92 |
| Q4_K_XL | Unsafe (200) | 0 | 11 | 110 | 66 |
| Q5_K_M | Safe (250) | 0 | 2 | 220 | 89 |
| Q5_K_M | Unsafe (200) | 0 | 10 | 109 | 61 |
| Q6_K | Safe (250) | 0 | 3 | 216 | 93 |
| Q6_K | Unsafe (200) | 0 | 9 | 117 | 69 |

No se han publicado resultados de benchmarks de capacidades generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas el archivo PLE separado. Q3_K_XL-fast ocupa 19,29 GB; Q4_K_XL-fast, 22,65 GB; Q4_K_XL, 23,10 GB; Q5_K_M, 27,31 GB; Q6_K, 30,24 GB.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano de archivo, las variantes Q3 y Q4 caben en GPUs de 24 GB (RTX 3090, RTX 4090) con margen limitado; Q5_K_M y Q6_K requieren GPUs de 32 GB o superiores (A100 40GB, H100, RTX 5090 si existe).
- Cabe en GPU de consumo: si, las variantes Q3_K_XL-fast y Q4_K_XL-fast en GPUs de 24 GB o mas, siempre que se anada el archivo PLE separado.
- Opciones de despliegue: llama.cpp (build con soporte Qwen4, segun la model card, con el flag `--ple` para el archivo PLE). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. La model card indica que el throughput depende del runtime y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| onemunanoyo/Qwen4-35B-A3B-AP-Abliterated-GGUF | 35,9B totales, 3B activos | no disponible | Apache 2.0 | GGUF | Variante abliterated con 5 cuantizaciones |
| agentionai/Qwen4-35B-A3B-AP-GGUF | 35,9B totales, 3B activos | no disponible | no disponible | GGUF | Modelo base upstream, sin edicion abliterated |
| Qwen4-35B-A3B (modelo original) | 35,9B totales, 3B activos | no disponible | no disponible | no disponible | Modelo original de Qwen, no presente en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada. La perplexity del modelo abliterated es ligeramente superior a la del upstream (por ejemplo, 6,266 frente a 6,082 en Q4_K_XL), lo que sugiere una pequena perdida de calidad de modelado del lenguaje.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la edicion abliterated elimina mecanismos de rechazo, lo que puede tener implicaciones legales y eticas segun la jurisdiccion y el caso de uso.
- Caveat importante: el modelo requiere un archivo PLE separado (Qwen4-35B-A3B-Q8_0-PLE.gguf) descargado del repositorio upstream; sin el, no funciona correctamente. Ademas, la model card advierte que el muestreo de XSTest es pequeno y no establece capacidad general ni comportamiento de rechazo.
- La model card indica que la coincidencia oficial de rechazo solo comprueba la redaccion inicial, y que una no coincidencia no implica cumplimiento.
- El parche MTP del 7 de diciembre de 2026 es solo para los archivos antiguos; los archivos fast usan los archivos AP del 18 de diciembre.
- El modelo esta etiquetado como "abliterated", lo que implica que puede generar contenido que el modelo original rechazaria; se recomienda evaluacion de seguridad antes de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-AP-Abliterated-GGUF
- Modelo base upstream: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Archivos AP del 6 de diciembre: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF/tree/dfe33d7909dc515e638424a947cee9e1ff5c9970
- Archivos AP del 18 de diciembre: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF/tree/645031f68727fc13647add7c8cb47472a9c9e5c5
- Archivo PLE upstream Q8_0: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF/blob/dfe33d7909dc515e638424a947cee9e1ff5c9970/Qwen4-35B-A3B-Q8_0-PLE.gguf
- Herramienta Neon: https://github.com/onemunanoyo/fixed_scale_dual/tree/ad45a505764fb603ef42875acd98898773dce263
- Parche MTP: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-AP-Abliterated-GGUF/blob/main/mtp-patch/20261207/README.md
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext/tree/b08601e04326c79dfdd32d625aee71d232d685c3/wikitext-2-raw-v1
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest/tree/f600c994b256f12867dfa5b3eb3d545a3e62f8b5
