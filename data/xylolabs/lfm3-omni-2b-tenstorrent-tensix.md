# Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix

## Resumen

LFM3-Omni-2B-Tenstorrent-Tensix es una cuantización del decodificador de texto del modelo LFM3-Omni-2B de Liquid AI, empaquetada específicamente para aceleradores Tenstorrent con arquitectura Tensix (Blackhole y familia Wormhole). La desarrolla Xylolabs, que aplica GPTQ sobre las proyecciones de atención, compuerta de atención, convolución y MLP para redondearlas a la rejilla de coma flotante por bloques (block floating point, BFP) nativa de Tenstorrent. El resultado son pesos empaquetados en tiles nativos del hardware, con embeddings y normalizaciones en BF16.

El modelo base LFM3-Omni-2B es un modelo multimodal de Liquid AI (texto, audio e imagen) con un decodificador de texto de 24 capas que alterna convoluciones cortas con compuerta, atención completa y atención de ventana deslizante. Esta ficha cubre únicamente el decodificador de texto cuantizado: las entradas de audio e imagen y la salida de voz requieren el checkpoint original de Liquid AI.

Su relevancia es de nicho pero concreta: permite ejecutar un modelo de 2B parámetros en hardware Tenstorrent con una pérdida de calidad mínima respecto a BF16 (KL media de 0,000715 frente a BF16 y 98,6 % de acuerdo top-1), superando ampliamente a una cuantización Q4_K_M estándar de llama.cpp en fidelidad. Está pensado para desarrolladores que despliegan en aceleradores Tensix y necesitan pesos ya empaquetados para ese backend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas con convoluciones cortas con compuerta alternadas con atención completa y atención de ventana deslizante (decodificador de texto de LFM3-Omni-2B) |
| Parametros totales | 2B (modelo base LFM3-Omni-2B; el repo contiene solo el decodificador de texto cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (block floating point de 8 bits) con GPTQ; embeddings y normalizaciones en BF16. BFP4 no se publica |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr (23 idiomas) |
| Licencia | lfm1.0 (LFM Open License v1.0), heredada sin cambios del modelo original |
| Formato de pesos | safetensors empaquetados en tiles nativos de Tenstorrent; requieren desempaquetado a rejilla BF16 antes de cargar |

## Arquitectura y entrenamiento

El decodificador de texto de LFM3-Omni-2B consta de 24 capas que combinan convoluciones cortas con compuerta (gated short convolutions) con capas de atención completa y de ventana deslizante. Esta mezcla reduce el coste computacional en secuencias largas frente a un transformer de atención densa pura. La cuantización de Xylolabs aplica GPTQ para redondear las proyecciones de atención, la compuerta de atención, las convoluciones y el MLP a la rejilla BFP de Tenstorrent, mientras que el embedding de tokens (atado) y los pesos de normalización permanecen en BF16. Los pesos resultantes se empaquetan en tiles nativos del hardware Tensix.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos pertenecen a la model card de Liquid AI, no incluida aquí. La innovación técnica destacable de esta publicación es el pipeline de cuantización: los tensores empaquetados, al decodificarse, reproducen exactamente los valores de la rejilla BF16, y esa rejilla supera la comprobación de capa en el simulador ttsim de Blackhole con un PCC mínimo de 0,99994. En el simulador, los primeros 8 tokens greedy coinciden con Transformers salvo un paso de BFP8 en el que los dos logits superiores estaban dentro del redondeo BF16.

## Capacidades

- Generación de texto en 23 idiomas, incluidos español, inglés, chino, árabe, hindi y coreano.
- Razonamiento con modo thinking: la evaluación de referencia distingue 33 ítems con thinking desactivado y 7 con thinking activado.
- Hereda las capacidades del modelo base LFM3-Omni-2B en el decodificador de texto; las capacidades multimodales (audio, imagen, salida de voz) no están incluidas en este repositorio y requieren el checkpoint original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües amplias (23 idiomas declarados en la model card).

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar los pesos empaquetados con el runner fijado y ejecutar inferencia de texto directamente sobre hardware Tensix (Blackhole o Wormhole), aprovechando los tiles nativos sin reconversión manual.
- Evaluación de fidelidad de cuantización: usar el par BFP8/Q4_K_M como referencia para medir KL media y acuerdo top-1 frente a BF16 en pipelines propios de cuantización sobre hardware no convencional.
- Generación de texto multilingüe en producción: atender consultas en cualquiera de los 23 idiomas soportados con un modelo de 2B parámetros, adecuado para entornos con presupuesto de memoria reducido.
- Asistentes conversacionales de dominio acotado: el modelo base alterna atención completa y de ventana deslizante, lo que lo hace apto para diálogos multi-turno donde el coste de contexto importa.
- Investigación en cuantización BFP: reproducir los experimentos de la tabla de precisión (KL, acuerdo top-1, ítems perdidos) con el harness de Transformers y comparar con Q4_K_M de llama.cpp b13072.
- Pruebas de integración en CI: validar que los pesos desempaquetados coinciden con la rejilla BF16 antes de desplegar en un clúster Tensix, usando el comando de desempaquetado del runner.

## Benchmarks y rendimiento

| Cuantizacion | Tamano (GB) | Bits por peso | KL media a BF16 | Acuerdo top-1 | Respuestas (40 items) | Regla 7 |
|---|---:|---:|---:|---:|---|---|
| Xylolabs BFP8 | 2,083 | 9,64 | 0,000715 | 98,6 % | 28/40 (BF16 28/40), 1 perdido, 0 roto | PASS |
| llama.cpp b13072 Q4_K_M (referencia) | 1,100 | 5,09 | 0,034820 | 89,7 % | 29/40 (BF16 28/40), 2 perdidos, 0 roto | referencia |

Los bits por peso incluyen todos los pesos publicados, incluido el embedding en BF16. La fila Q4_K_M corresponde a la misma revisión BF16 cuantizada con llama.cpp b13072 sin imatrix, dequantizada con gguf-py y evaluada en el mismo harness de Transformers. BFP4 no se publica: perdió 5 de los 40 ítems frente a los 2 de Q4_K_M, con una KL media de 0,0480. En el simulador ttsim de Blackhole, los primeros 8 tokens greedy coincidieron con Transformers salvo un paso de BFP8. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 2,1 GB y la carpeta BFP8 pesa 2,083 GB, por lo que la inferencia en el acelerador requiere al menos esa huella de pesos más estados de activación.
- Hardware objetivo: aceleradores Tenstorrent con arquitectura Tensix (Blackhole y familia Wormhole); la comprobación de capa se realizó en el simulador ttsim de Blackhole.
- GPU consumer: no aplica directamente; los pesos están empaquetados en tiles nativos de Tenstorrent y requieren desempaquetado a rejilla BF16 antes de cargarse.
- Despliegue: runner `tensix-runner` (commit fijado) con Transformers 5.25.0 o superior para LFM3; herramientas `tensix-bfp-gptq` para desempaquetar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-Tenstorrent-Tensix (BFP8) | 2B | no disponible | BFP8 GPTQ (9,64 bits/peso) | lfm1.0 | Hugging Face, repo de 2,1 GB |
| LFM3-Omni-2B (base, BF16) | 2B | no disponible | BF16 | lfm1.0 | Hugging Face, checkpoint original |
| LFM3-Omni-2B en llama.cpp Q4_K_M | 2B | no disponible | Q4_K_M (5,09 bits/peso) | lfm1.0 | Requiere cuantización propia con llama.cpp b13072 |

La comparación relevante es de fidelidad: BFP8 logra una KL media 48 veces menor que Q4_K_M (0,000715 frente a 0,034820) y un acuerdo top-1 de 98,6 % frente a 89,7 %, a costa de casi el doble de bits por peso y del doble de tamaño en disco. No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Solo contiene el decodificador de texto: las entradas de audio e imagen y la salida de voz del modelo base LFM3-Omni-2B no están incluidas y requieren el checkpoint original.
- Dependencia fuerte del hardware: los pesos están empaquetados en tiles Tensix y deben desempaquetarse a rejilla BF16 antes de cargarse; no son utilizables directamente en GPUs convencionales sin ese paso y el runner adecuado.
- Requiere Transformers 5.25.0 o superior y commits fijados del runner y de las herramientas de cuantización.
- BFP4 no se publica por pérdida de calidad: 5 de 40 ítems perdidos frente a 2 de Q4_K_M y KL media de 0,0480.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; deben evaluarse sobre el modelo base de Liquid AI.
- Longitud de contexto no documentada en esta ficha; conviene consultar la model card del modelo original antes de usarlo en tareas de contexto largo.
- Licencia lfm1.0 (LFM Open License v1.0): es una licencia "other" con condiciones específicas; revisar el archivo LICENSE y el NOTICE antes de uso comercial.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Revisión fijada del modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B/tree/8a1db8d1217a2d50931d2b2e65038c9b362e2a83
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/3dfacd6ea5c92272f0d329561a41baac87204b26
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner/tree/16197da3399ba2ed8ff5d816e6e4945eb8fb1c08
- Benchmarks: https://huggingface.co/Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Precisión por tamaño (CSV): https://huggingface.co/Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix/blob/main/NOTICE
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de Liquid AI: https://playground.liquid.ai/talk
- Consola de Liquid AI: https://console.liquid.ai/dashboard
- Paper de referencia: arxiv:2612.00514
