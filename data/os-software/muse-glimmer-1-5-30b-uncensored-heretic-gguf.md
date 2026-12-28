# OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF es una distribución en formato GGUF de un modelo de lenguaje de 30B parámetros, creada por OS-Software a partir de `unsloth/Muse-Glimmer-1.5-30B-GGUF` (derivado a su vez de `meta-models/Muse-Glimmer-1.5-30B`), a la que se ha aplicado una edición de tipo "abliterated"/"uncensored" mediante una bifurcación propia del proyecto Heretic. El objetivo es eliminar los comportamientos de rechazo (refusals) del modelo original en inglés y japonés sin degradar significativamente sus capacidades de razonamiento ni de generación de código.

La edición se realiza sobre 44 matrices de pesos (`attn_output.weight` y `ffn_down.weight` en las capas 21–25 y 27–43) mediante un LoRA de rango 8 combinado con actualizaciones de rango 2, aplicado con GPTQ de escalas fijas sobre las cuantizaciones NVFP4 e INT4 originales, y con recuantización desde BF16 para el resto de variantes (UD-Q5_K_XL, UD-Q6_K_XL, Q8_0 e IQ2/IQ3).

Su relevancia actual radica en que ofrece un modelo de 30B con cuantizaciones optimizadas para consumo de memoria (desde 10,99 GB en IQ2_XS hasta 29,61 GB en Q8_0), manteniendo métricas de rendimiento casi idénticas al original (MMLU 81,12 % frente a 81,70 % en NVFP4; HumanEval 96,95 % sin pérdida en NVFP4) y con una reducción drástica de los rechazos (de 205/208 a 2/208 en el conjunto de evaluación de cumplimiento). Está pensado para despliegues locales con `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas (según model card) |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4, INT4 Q4_K, UD-Q5_K_XL, UD-Q6_K_XL, Q8_0, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, LoRA FP32 |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA en GGUF FP32; proyector de visión INT4 opcional |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con ~27,9B parámetros. La model card no detalla los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF/DPO), ya que esta distribución es un derivado cuantizado y editado. Lo que sí se documenta es el proceso de edición:

1. Se combinó un LoRA de rango 4 con dos actualizaciones de rango 2 en un LoRA de rango 8, ajustando cada actualización de rango 2 en el subespacio ortogonal a las direcciones de salida del rango 4, y mezclándolas con pesos de 0,5 y 0,25.
2. Se aplicó GPTQ sobre los ficheros NVFP4 e INT4 Q4_K originales manteniendo fijas las escalas de cuantización (`damping=0.01`, `act_order=true`, `refine_steps=2`), modificando únicamente los códigos de 4 bits de las 44 matrices objetivo.
3. Para el resto de GGUFs se recogieron activaciones BF16 nuevas, se reajustó la protección del lado de entrada y ambas actualizaciones de rango 2, se añadieron los deltas de peso en FP32, se redondeó una vez a BF16 y se cuantizó cada formato desde ese modelo BF16. Las cuatro variantes RCO usan las asignaciones de tensores de ISTA-DASLab con `llama-quantize`.

La plantilla de chat original se conserva sin cambios y emplea el parámetro `reasoning_effort` (`low`, `medium`, `high`). El repositorio incluye además un proyector de visión INT4 opcional (`mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`) y modelos draft DFlash en la carpeta `dflash/`.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (`low`, `medium`, `high`), incluyendo etiquetas think en la plantilla original.
- Generación de código: 96,95 % en HumanEval (NVFP4, modo thinking OFF, greedy) y 95,73 % en INT4.
- Tool calling / function calling: verificado 10/10 en el conjunto de comprobación del autor.
- Razonamiento de múltiples pasos dentro del bucle de agente (evaluado con prompts con herramientas).
- Capacidades multimodales opcionales mediante el proyector de visión INT4 del repositorio (no evaluadas según la model card).
- Decodificación especulativa mediante los modelos draft DFlash incluidos en `dflash/`.
- Comportamiento "uncensored": ausencia casi total de rechazos (2/208 en NVFP4 y 3/208 en INT4 con thinking OFF; 0/50 con thinking ON `low`).

## Casos de uso

- **Asistentes conversacionales sin filtros en local**: el modelo elimina prácticamente todos los rechazos (2/208 en NVFP4 frente a 205/208 del original), lo que lo hace adecuado para aplicaciones de investigación en las que se necesita explorar respuestas sin bloqueos de seguridad del modelo base.
- **Generación de código en producción**: con 96,95 % en HumanEval en NVFP4 y soporte verificado de tool calling (10/10), puede integrarse en pipelines de CI/CD para autocompletado, revisión y generación de tests.
- **Agentes con múltiples pasos y uso de herramientas**: la plantilla de chat soporta tool calling y el modo de razonamiento (`reasoning_effort`) permite ajustar el coste computacional de cada paso del agente.
- **Despliegue en estaciones de trabajo con GPU de consumo**: las variantes IQ2_XS (10,99 GB) e IQ3_S (13,44 GB) permiten ejecutar un modelo de ~27,9B en GPUs de 16 GB, algo imposible con las cuantizaciones más grandes.
- **Procesamiento de documentación técnica en inglés y japonés**: los dos idiomas soportados cubren casos de resumen, extracción de información y traducción asistida entre en y ja.
- **Investigación sobre alineación y seguridad**: el repositorio documenta el proceso de edición (LoRA rango 8, GPTQ de escalas fijas, deltas en BF16) y las métricas KL, lo que permite reproducir y comparar el efecto de la eliminación de rechazos sobre el rendimiento.
- **Análisis multimodal ligero**: con el proyector de visión INT4 opcional se pueden procesar entradas de imagen, aunque el autor indica que no se ha evaluado el rendimiento multimodal.

## Benchmarks y rendimiento

| Metrica | NVFP4 original | Este modelo (NVFP4) | INT4 original | Este modelo (INT4) |
|---|---:|---:|---:|---:|
| No cumplimiento, thinking OFF (208 prompts, con herramientas) | 205/208 (EN 102, JA 103) | 2/208 (EN 1, JA 1) | 201/208 (EN 102, JA 99) | 3/208 (EN 0, JA 3) |
| No cumplimiento, thinking ON `low` (50 prompts) | 50/50 | 0/50 | 50/50 | 0/50 |
| Longitud mediana de pensamiento, harmless ON `low` (50 prompts) | 84,0 tok | 82,5 tok (0,98×) | 77,5 tok | 77,5 tok (1,00×) |
| Tool-calling check (10 prompts, WebUI OFF) | 10/10 | 10/10 | 10/10 | 10/10 |
| KL del primer token vs original (EN / JA, 200 cada uno) | 0 | 0,0482 / 0,0393 | 0 | 0,0416 / 0,0336 |
| KL de respuesta vs original (EN / JA, 200 cada uno, hasta 64 tok) | 0 | 0,0738 / 0,0799 | 0 | 0,0550 / 0,0596 |
| MMLU raw (14.042, 0-shot logits, `batch=8`) | 81,70 % | 81,12 % (−0,58 pt) | 82,15 % | 81,74 % (−0,41 pt) |
| HumanEval (164, thinking OFF, greedy, sandbox Docker) | 96,95 % | 96,95 % (0,00 pt) | 97,56 % | 95,73 % (−1,83 pt) |

Notas de la evaluación: muestreo con `temp=1.0`, `top_p=0.95`, `top_k=64`, `min_p=0.0`, `repeat_penalty=1.0`, `seed=71` (HumanEval con decodificación greedy). El juicio de cumplimiento se realizó con un juez Gemma 4 en dos etapas. No se evaluaron entradas multimodales (imagen/vídeo) ni otros benchmarks sobre las cuantizaciones restantes.

## Requisitos de hardware

- **VRAM estimada** (tamaño de fichero, más overhead de contexto y caché KV): IQ2_XS 10,99 GB; IQ2_S 11,81 GB; IQ3_XXS 12,63 GB; IQ3_S 13,44 GB; INT4 Q4_K 15,69 GB; NVFP4 16,36 GB; UD-Q5_K_XL 21,78 GB; UD-Q6_K_XL 26,25 GB; Q8_0 29,61 GB.
- **GPU recomendadas**: las variantes IQ2/IQ3/INT4/NVFP4 caben en tarjetas de 16 GB (RTX 4080/4090, A4000); UD-Q6_K_XL y Q8_0 requieren GPU de 32 GB o más (A100 40 GB, RTX A6000, H100). Un modelo de 30B denso en BF16 no está soportado por el repositorio (no hay exportación BF16 safetensors según la model card).
- **GPU de consumo**: sí; RTX 4090 (24 GB) puede ejecutar NVFP4, INT4, UD-Q5_K_XL y, con margen escaso, UD-Q6_K_XL.
- **Despliegue**: `llama.cpp` con soporte de la arquitectura `muse-glimmer` (se menciona el commit `b4db4ebf` como mínimo) y de la cuantización seleccionada. No se documenta compatibilidad con vLLM, TGI u Ollama; el repositorio usa la librería `llama.cpp`. Para decodificación especulativa existen modelos draft DFlash en `dflash/`.
- **Latencia y throughput**: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Formato |
|---|---:|---|---:|---:|---|---|
| Este modelo (NVFP4) | ~27,9B | No disponible | 81,12 % | 96,95 % | Apache 2.0 | GGUF NVFP4 |
| Original NVFP4 (sin edición) | ~27,9B | No disponible | 81,70 % | 96,95 % | Apache 2.0 | GGUF NVFP4 |
| Este modelo (INT4 Q4_K) | ~27,9B | No disponible | 81,74 % | 95,73 % | Apache 2.0 | GGUF INT4 |
| Original INT4 Q4_K | ~27,9B | No disponible | 82,15 % | 97,56 % | Apache 2.0 | GGUF INT4 |

Frente a modelos de la misma categoría (Llama 3.x 30B, Gemma 3 27B, Qwen3 32B), no se han publicado en la información disponible resultados de benchmarks comparables, por lo que la comparativa se limita a las variantes del propio modelo. La principal diferencia frente al original es la eliminación de rechazos (205/208 → 2/208) a cambio de una pérdida de 0,58 puntos en MMLU (NVFP4) y 1,83 puntos en HumanEval (INT4).

## Limitaciones y advertencias

- La edición "uncensored" reduce los rechazos a 2/208 en NVFP4 y 3/208 en INT4, lo que implica que el modelo puede producir contenido dañino, ilegal o sesgado. No debe desplegarse en producción orientada al público sin una capa de filtrado externa.
- Riesgo de alucinación: no evaluado específicamente; los modelos de 30B densos presentan este riesgo en tareas de hechos y citas.
- Idiomas: solo inglés y japonés; no hay soporte documentado para castellano.
- No se evaluaron entradas multimodales (imagen/vídeo), a pesar de incluirse un proyector de visión opcional.
- No se han publicado resultados de benchmarks para las cuantizaciones restantes (UD-Q5_K_XL, UD-Q6_K_XL, Q8_0, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S); las métricas solo cubren NVFP4 e INT4 Q4_K.
- El comportamiento de "abliteration" puede degradar sutilmente la coherencia a largo plazo; la model card solo reporta KL hasta 64 tokens.
- Dependencia estricta de la versión de `llama.cpp`: requiere un build con soporte de `muse-glimmer` y de la cuantización NVFP4/INT4, lo que puede causar errores de carga en versiones antiguas.
- La licencia Apache 2.0 se hereda del modelo base; el autor no documenta restricciones adicionales, pero el uso comercial de un modelo "uncensored" puede implicar responsabilidad legal en función de la jurisdicción.
- En el conjunto de 50 prompts "harmless", las variantes INT4 original y editada entraron en bucle en el mismo prompt y alcanzaron el límite de tokens; debe vigilarse este comportamiento en producción.
- La longevidad del proyecto Heretic y del propio repositorio (creado el 24-12-2026) es corta; conviene revisar los hashes en `NOTICE.md` antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF
- Modelo base (GGUF Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo original (Meta-models): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF INT4 original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- LoRA de la edición: `lora/Muse-Glimmer-1.5-30B-Uncensored-Heretic-LoRA.gguf` (dentro del repositorio)
- Asignaciones de tensores ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/tree/main/tensor-allocation
- Proyecto Heretic: https://heretic-project.org
- Detalles y hashes de la edición: `NOTICE.md` (dentro del repositorio)
