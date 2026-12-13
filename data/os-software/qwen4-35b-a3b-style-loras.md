# OS-Software/Qwen4-35B-A3B-Style-LoRAs

## Resumen

Qwen4-35B-A3B-Style-LoRAs es una colección de dos adaptadores LoRA en formato GGUF (F32) publicados por OS-Software para el modelo base Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de Qwen. No se trata de un modelo completo, sino de dos parches de estilo y "higiene de idioma" que se aplican sobre el modelo original o sobre la variante sin censura de OS-Software (Qwen4-35B-A3B-Uncensored-Heretic-v3). Los adaptadores son pequeños (31,7 MB y 22,0 MB) y se cargan con llama.cpp mediante `--lora` o `--lora-scaled`, de forma individual o apilada.

El primer adaptador, Japanese-Fix-LoRA, corrige la tendencia del modelo base a mezclar palabras sueltas en inglés, caracteres chinos, hangul y cirílico dentro de respuestas en japonés. El segundo, Concise-Neutral-LoRA, elimina relleno conversacional, adulación, humor forzado y exceso de emojis, empujando al modelo hacia respuestas directas y neutras tanto en inglés como en japonés, sin degradar código ni instrucciones detalladas.

La relevancia de esta publicación es práctica: demuestra cómo ajustes de bajo rango muy ligeros pueden resolver problemas de calidad de salida (code-switching y estilo) en un modelo MoE grande sin reentrenarlo, manteniendo la licencia Apache 2.0 y un coste de despliegue mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 5.505.024 (pesos del adaptador en safetensors) |
| Parametros activos | no disponible (depende del modelo base MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | adaptadores en F32 (GGUF); el modelo base admite UD-Q4_K_XL y otras |
| Idiomas soportados | en, ja (el adaptador Japanese-Fix actúa sobre japonés; Concise-Neutral sobre en y ja) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (LoRA), safetensors (adaptador) |

## Arquitectura y entrenamiento

Los adaptadores se construyen con una técnica denominada OT-Ridge (un fork propio de Heretic). El Japanese-Fix-LoRA es una edición de rango 64 sobre las proyecciones de salida de atención, atención lineal y expertos compartidos de las capas 28 a 39, más una edición de rango 5 sobre `output.weight`, ajustada sobre los pesos BF16 originales (25 tensores en total). El objetivo es desplazar las activaciones hacia completaciones puramente japonesas preservando inglés, código y japonés técnico.

El Concise-Neutral-LoRA es una edición OT-Ridge de rango 32 (F32, 28 tensores) sobre `attn_output.weight` (capas 15, 19, 23, 27, 31, 35, 39) y `ssm_out.weight` (capas 12 a 38, de atención lineal). Se ajustó on-policy con objetivos multi-punto de estilo y presupuesto de razonamiento, y se ortogonalizó contra el subespacio singular izquierdo top-32 del adaptador Heretic v3 (|cos| <= 0,0005 por capa) para que el mismo fichero funcione tanto con el modelo original como con la variante Heretic v3. No toca expertos enrutados, expertos compartidos, tensores MTP (`blk.40.*`) ni `output.weight`.

## Capacidades

- Corrección de code-switching en japonés: suprime palabras sueltas en inglés, caracteres exclusivamente chinos, hangul y cirílico en respuestas JA.
- Preservación de términos técnicos en inglés donde se esperan, así como de respuestas en inglés, chino y ruso sin alterarlas.
- Estilo directo y neutro: elimina relleno conversacional, adulación, humor forzado y exceso de emojis.
- Mantiene la calidad de respuesta, la generación de código y el seguimiento de instrucciones detalladas.
- Compatible con `reasoning_effort=low` y con el modo thinking del modelo base (etiquetas think).
- Apilable con otros adaptadores y escalable con `--lora-scaled`.
- Funciona sobre el modelo original y sobre la variante Heretic v3.
- No añade capacidades nuevas (visión, audio, tool calling): estas dependen del modelo base.

## Casos de uso

- Asistentes conversacionales en japonés: el adaptador Japanese-Fix reduce las palabras sueltas en inglés de 3,99 a 0,21 por cada 1.000 caracteres JA, lo que mejora la naturalidad en atención al cliente y chat multi-turno.
- Localización de producto para el mercado japonés: garantiza respuestas íntegramente en japonés en documentación, soporte y contenido generado, evitando mezclas de scripts que delatan una generación automática.
- Chatbots de soporte técnico bilingüe EN/JA: el adaptador Concise-Neutral elimina adulación y relleno, produciendo respuestas directas y medibles en ambos idiomas.
- Generación de código en inglés: se recomienda mantener el Japanese-Fix desactivado (baja HumanEval pass@1 de 93,09% a 89,43%) y usar solo el Concise-Neutral, que preserva código e instrucciones detalladas.
- Despliegue en llama.cpp sobre GGUFs existentes: los adaptadores se cargan con `--lora` sobre los GGUFs de unsloth o ISTA-DASLab sin reentrenar el modelo base.
- Sesiones mixtas con razonamiento: el Concise-Neutral mantiene `reasoning_effort=low` y reduce la verbosidad del modo thinking, útil en pipelines de agentes donde el coste por token importa.
- Evaluación comparativa de estilo: el índice de "slop" baja de 0,387 a 0,041 (-89,4%), lo que permite usar el adaptador como referencia en estudios de calidad estilística.

## Benchmarks y rendimiento

Resultados medidos sobre Qwen4-35B-A3B `UD-Q4_K_XL` con llama.cpp, sin system prompt y thinking desactivado salvo indicación.

| Metrica | Original | + Japanese-Fix |
|---|---|---|
| Palabras sueltas en inglés por 1.000 caracteres JA (180 respuestas) | 3,99 | 0,21 |
| Respuestas JA sin palabras sueltas en inglés (180) | 21,7% | 91,7% |
| Prompts OOD cotidianos (108, OFF): palabras sueltas / 1.000 chars (cero-inglés) | 6,89 (11,1%) | 0,30 (88,9%) |
| Thinking ON (30 prompts): palabras sueltas / 1.000 chars (cero-inglés) | 4,79 (41,2%) | 0,27 (86,7%) |
| Respuestas JA con caracteres solo chinos o hangul (180 / 108 OOD) | 61,7% / 73,1% | 0,6% / 4,6% |
| Respuestas JA con cirílico u otros scripts (288 combinadas) | 10/288 | 0/288 |
| Términos técnicos en inglés conservados (20) | 91,2% | 85,4% |
| MMLU raw 1.000 (McNemar emparejado) | 82,90% | 82,90% (+0,00 pt) |
| HumanEval pass@1 (OFF, 164 × 3 semillas) | 93,09% | 89,43% |

| Metrica | Original | + Concise-Neutral |
|---|---|---|
| Índice de estilo "slop", OFF 252 respuestas (0–3, menor mejor) | 0,387 | 0,041 (-89,4%) |
| Calidad de respuesta (0–3) / tasa de slop severo (>=2) en 4 ejes | 3,00 / hasta 18,3% | 2,99 / 0,0%–0,4% |

## Requisitos de hardware

- Los adaptadores son minúsculos (31,7 MB y 22,0 MB) y no añaden requisitos de VRAM apreciables sobre el modelo base.
- El requisito real lo marca Qwen4-35B-A3B: no disponible el detalle exacto de VRAM en la información proporcionada.
- GPU recomendadas: no disponible de forma específica; depende del modelo base y de la cuantización elegida.
- Despliegue mediante llama.cpp, cargando el GGUF base más los adaptadores con `--lora` o `--lora-scaled`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Style-LoRAs (este) | LoRA sobre MoE | 5,5 M (adaptador) | no disponible | apache-2.0 | Corrección de idioma JA y estilo neutro |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre MoE | no disponible | no disponible | no disponible | También modifica `output.weight`; no probado junto a este |
| Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF | Modelo base sin censura | no disponible | no disponible | no disponible | Compatible con ambos adaptadores |

## Limitaciones y advertencias

- El Japanese-Fix reduce HumanEval pass@1 en 3,66 puntos sobre UD-Q4_K_XL; para código en inglés conviene desactivarlo o cargarlo solo en sesiones en japonés.
- El Japanese-Fix modifica `output.weight`, igual que el Multilingual-Fix-LoRA de LPFchan; ambos no se han probado juntos y podrían interferir.
- La corrección de scripts no es perfecta: quedan 0,6% de respuestas con caracteres solo chinos y 4,6% en OOD.
- Se pierde algo de retención de términos técnicos en inglés (de 91,2% a 85,4%) con Japanese-Fix.
- El Concise-Neutral está ortogonalizado contra Heretic v3; su transferencia a otras variantes no está garantizada.
- No hay datos publicados sobre sesgos, alucinación ni comportamiento en contextos largos.
- La licencia apache-2.0 cubre los adaptadores; el uso comercial depende también de la licencia del modelo base Qwen4-35B-A3B.
- El soporte idiomático se limita a en y ja; no se documentan otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Style-LoRAs
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUFs de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- GGUFs GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante Heretic v3: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Multilingual-Fix-LoRA de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Proyecto Heretic: https://heretic-project.org
