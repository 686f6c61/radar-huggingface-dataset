# oneiron-dev/Qwen3-4B-DFlash2-GGUF

## Resumen

Qwen3-4B-DFlash2-GGUF es una conversión a formato GGUF del modelo borrador (draft model) AQ-MedAI/Qwen3-4B-DFlash2, publicada por oneiron-dev. No es un modelo de lenguaje autónomo, sino un componente de decodificación especulativa diseñado para acelerar la inferencia de Qwen/Qwen3-4B en llama.cpp mediante el nuevo tipo de especulación `draft-dflash2`. El repositorio incluye dos cuantizaciones, Q4_K_M y Q8_0, con 632 millones de parámetros totales en el caso de la variante Q4_K_M.

El modelo resuelve un problema muy concreto: los borradores GGUF públicos para Qwen3-4B eran checkpoints de DFlash v1, más antiguos y con menor tasa de aceptación. Esta versión DFlash2 (block_size=9) mejora la longitud media de aceptación de tokens y, según las mediciones del autor, ofrece hasta 1,57x de aceleración frente a la decodificación plana en una RTX 4090 con llama.cpp upstream.

Es relevante para desarrolladores que despliegan Qwen3-4B en local con llama.cpp y quieren reducir latencia sin cambiar de cliente ni aplicar parches. Está pensado para inferencia monousuario en GPUs de 8 GB a 24 GB de VRAM, en cargas de código, matemáticas, razonamiento y chat. La licencia es Apache 2.0 y el modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo borrador de decodificación especulativa, DFlash2, block_size=9) |
| Parametros totales | 632.360.192 (variante Q4_K_M, dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; las pruebas se hicieron con `-c 4096` |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen3-4B y AQ-MedAI/Qwen3-4B-DFlash2 |
| Tamano del repo | 1.1 GB |
| Compatibilidad | llama.cpp b12377 o superior, `--spec-type draft-dflash2` |

## Arquitectura y entrenamiento

Se trata de un modelo borrador para decodificación especulativa, no de un modelo generativo completo. Comparte los embeddings y el `lm_head` con el modelo objetivo Qwen3-4B, de modo que el borrador solo aporta las capas transformer necesarias para proponer tokens candidatos que el modelo objetivo verifica después. La variante DFlash2 usa `block_size=9`, lo que permite proponer bloques de tokens por paso de especulación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card no detalla el proceso de entrenamiento del borrador original. La innovación técnica destacable es el soporte nativo de `draft-dflash2` en llama.cpp upstream, que permite cargar el borrador junto al modelo objetivo con `-md` sin parches ni cambios en el cliente. La conversión a GGUF fue realizada y verificada por Oneiron.

## Capacidades

- Aceleración de decodificación especulativa de Qwen3-4B en llama.cpp: propone tokens candidatos que el modelo objetivo verifica.
- Mejora de la longitud media de aceptación (live acc. len) hasta 3,67 tokens en la variante Q4_K_M y 3,77 en Q8_0, frente a 2,58 del borrador DFlash v1.
- Funciona con decodificación greedy y con muestreo no greedy añadiendo `--spec-draft-sampling probabilistic`.
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline de text-generation de llama.cpp.
- Cargas objetivo declaradas: código, matemáticas, razonamiento, extracción, humanidades, roleplay, STEM y escritura.
- No es un modelo de chat autónomo: no genera respuestas por sí mismo, solo acelera al modelo objetivo.
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Servidor local de código con Qwen3-4B: cargar el borrador con `-md` y `--spec-type draft-dflash2` para reducir latencia en autocompletado y generación de código, donde la aceptación medida es de 1,592x frente a decodificación plana.
- Asistente de matemáticas y razonamiento en estación de trabajo: la categoría math alcanza 2,028x de aceleración y una longitud de aceptación de 5,53 tokens, lo que lo hace adecuado para resolver problemas paso a paso en local.
- Extracción de información estructurada: con 1,994x de aceleración y aceptación de 4,72 en la categoría extraction, encaja en pipelines que convierten documentos en JSON o tablas sobre una sola GPU.
- Chat monousuario en GPU de consumo: con 4.062 MiB de VRAM pico usando el objetivo Q4_K_M, borrador ganador y caché KV q8_0, cabe en GPUs de 8 GB como una RTX 4060 Ti o 3070.
- Despliegue en estaciones con RTX 4090 o A100 para prototipado rápido: la aceleración de 1,574x permite iterar más rápido en evaluación de prompts sin cambiar el cliente llama.cpp.
- Sustitución de borradores DFlash v1 en instalaciones existentes: al ser compatible con llama.cpp upstream b12377 o superior, se puede reemplazar el borrador anterior manteniendo el mismo servidor y flujo de trabajo.
- Inferencia por lotes ligera con dos a cuatro slots concurrentes: usando `-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4` se mantiene cierta ventaja, aunque en batching pesado conviene la decodificación plana.

## Benchmarks y rendimiento

Mediciones del autor en run NE-079-qwen3-4b-mtbench80-v3, RTX 4090, llama.cpp upstream, 80 prompts, decodificación greedy, `-c 4096`, caché KV q8_0, orden A/B/B/A balanceado por categorías.

| Arm | tok/s ponderados | vs Plain (IC bootstrap) | vs ngram-mod | vs DFlash v1 | Live acc. len |
|---|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frío) | 205,37 | baseline | — | — | — |
| ngram-mod | 205,08 | 0,999x | baseline | — | — |
| Anbeeld DFlash v1 | 244,03 | 1,188x | — | baseline | 2,58 |
| AQ-MedAI DFlash2 Q4_K_M | 323,14 | 1,574x [1,491; 1,664] | 1,576x | 1,324x | 3,67 |
| AQ-MedAI DFlash2 Q8_0 | 299,16 | 1,457x [1,347; 1,575] | 1,459x | 1,226x | 3,77 |

Desglose por categoría para DFlash2 Q4_K_M (diez prompts por categoría):

| Categoria | vs Plain | Live acc. len |
|---|---:|---:|
| coding | 1,592x | 3,84 |
| extraction | 1,994x | 4,72 |
| humanities | 1,281x | 2,94 |
| math | 2,028x | 5,53 |
| reasoning | 1,596x | 3,75 |
| roleplay | 1,386x | 3,06 |
| stem | 1,534x | 3,41 |
| writing | 1,478x | 3,35 |

VRAM pico con objetivo Qwen3-4B-Q4_K_M, borrador ganador y caché KV q8_0 (`-c 4096`): 4.062 MiB.

## Requisitos de hardware

- VRAM estimada: 4.062 MiB pico medidos con objetivo Qwen3-4B Q4_K_M, borrador Q4_K_M y caché KV q8_0 a 4.096 tokens de contexto.
- GPU probada: RTX 4090 (mediciones del autor). Por tamaño, cabe en GPUs de 8 GB a 24 GB de VRAM según la model card.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más (RTX 3060 Ti, 3070, 4060 Ti, 4070, 4080, 4090).
- Despliegue: llama.cpp b12377 o superior con `llama-server` y `--spec-type draft-dflash2`. No requiere parches ni cambios de cliente.
- Flags recomendadas: `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-draft-n-max 8 --spec-draft-p-min 0`.
- Throughput medido: 323,14 tok/s ponderados con Q4_K_M frente a 205,37 tok/s en decodificación plana en RTX 4090.
- Concurrencia: para dos a cuatro slots usar `-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4`; en batching pesado la decodificación plana es más rápida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceleracion medida (RTX 4090) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Qwen3-4B-DFlash2-GGUF (este) | 632 M (Q4_K_M) | no disponible (probado a 4.096) | 1,574x vs plain; 1,324x vs DFlash v1 | apache-2.0 | GGUF |
| Anbeeld/Qwen3-4B-DFlash-b16-GGUF (DFlash v1) | no disponible | no disponible | 1,188x vs plain | no disponible en la informacion | GGUF |
| ngram-mod (especulacion n-grama de llama.cpp) | n/a | n/a | 0,999x vs plain | n/a (llama.cpp) | integrado en llama.cpp |

No se dispone de datos de otros borradores DFlash2 comparables en la información proporcionada.

## Limitaciones y advertencias

- Prompts largos: la caché KV del borrador de atención completa crece con la longitud del prompt y la aceptación cae en entradas largas. Se recomienda desactivar `-md` en prompts de varios miles de tokens.
- Alta concurrencia: con dos a cuatro slots hay que ajustar flags (`-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4`); en batching pesado la decodificación plana es más rápida.
- Empates cercanos en greedy: la verificación multi-fila puede alterar argmax en empates próximos en matmuls cuantizados. El autor indica que todos los prompts divergentes del run se replicaron secuencialmente sobre el objetivo plano y se confirmó 0 divergencias con margen de logit superior a 0,50.
- No es un modelo autónomo: no genera respuestas por sí mismo; requiere cargar Qwen3-4B como objetivo.
- Idioma: solo declara inglés; no hay soporte multilingüe verificado.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en cargas distintas a las medidas.
- Requiere llama.cpp b12377 o superior; versiones anteriores no soportan `--spec-type draft-dflash2`.
- No se han publicado datos de sesgos ni de tasas de alucinación del borrador; al no generar texto de forma autónoma, el riesgo de alucinación recae en el modelo objetivo Qwen3-4B.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-4B-DFlash2-GGUF
- Modelo base del borrador: https://huggingface.co/AQ-MedAI/Qwen3-4B-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-4B
- GGUF del objetivo: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Borrador DFlash v1 comparado: https://huggingface.co/Anbeeld/Qwen3-4B-DFlash-b16-GGUF
- Sitio del autor: https://oneiron.dev
- llama.cpp (repositorio upstream): https://github.com/ggml-org/llama.cpp
