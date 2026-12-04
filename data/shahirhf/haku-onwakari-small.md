# ShahirHF/haku-onwakari-small

## Resumen

Haku Onwakari Small es un modelo compacto de reconocimiento fonético multilingüe desarrollado por ShahirHF que transcribe audio directamente a representaciones IPA (Alfabeto Fonético Internacional), sin pasar por texto ortográfico. Con 362,8 millones de parámetros, se construye sobre el codificador de audio congelado de google/embeddinggemma-2 (capas 0-11, 303,25 M de parámetros, 25 fotogramas por segundo) y añade una cabeza CTC Transformer de 8 capas con 59,5 M de parámetros y un vocabulario de 552 tokens IPA.

El modelo resuelve el problema de la transcripción fonética independiente del idioma: en lugar de transcribir a ortografía (lo que requiere conocer la lengua de destino), produce secuencias de fonemas IPA válidas para cualquier idioma de entrada. Esto lo hace útil para documentación de lenguas minoritarias, evaluación de pronunciación de aprendices y análisis fonético comparativo. Es relevante ahora porque ofrece inferencia rápida en CPU pura (RTF 0,45 con 2 hilos) sin necesidad de bitsandbytes, y porque supera a modelos rivales en varios idiomas de bajos recursos como telugu, bengalí, maratí, ruso, coreano y árabe.

Forma parte de la familia Haku Onwakari junto al modelo Large (3B podado, Apache-2.0), y se posiciona como la opción de menor huella y mayor cobertura idiomática dentro de la familia, a costa de un rendimiento ligeramente inferior en algunos conjuntos de datos de campo (DoReCo, Tusom) y en FLEURS en inglés e hindi.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de audio causal congelado (EmbeddingGemma 2, capas 0-11) + cabeza CTC Transformer de 8 capas |
| Parámetros totales | 362,8 M (303,25 M tronco de audio + 59,5 M cabeza IPA) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio en trozos de más de 20 s según la model card) |
| Tipos de cuantización | bf16 para el tronco, fp16 para la cabeza; float32 en CPU |
| Idiomas soportados | Multilingüe; etiquetados: en, es, hi, fr, nl, pt, it, pl; evaluado además en telugu, bengalí, maratí, ruso, coreano y árabe |
| Licencia | CC-BY-SA-4.0 (cabeza); el tronco de audio es Apache-2.0 |
| Formato de pesos | safetensors (tronco), .pt (cabeza), PyTorch |

## Arquitectura y entrenamiento

El modelo combina dos componentes. El tronco de audio es el codificador causal de google/embeddinggemma-2 (capas 0-11), idéntico al de google/gemma-4-E2B, congelado durante el entrenamiento y distribuido en bf16 (606,72 MB). Sobre él se aplica una cabeza CTC de 8 capas Transformer con sobremuestreo 2x (de 25 a 50 fotogramas por segundo) y un vocabulario de 552 tokens IPA, entrenada en fp16 (119,03 MB). La decodificación es CTC greedy.

La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, pero sí indica que el modelo se evalúa sobre los conjuntos PRiSM (PR-vox, PR-tsm, PR-arc, PR-saa, PR-drc), L2-ARCTIC, Svarah, DoReCo, Tusom y FLEURS. La innovación principal es el enfoque language-agnostic: al predecir fonemas IPA en lugar de grafemas, el modelo no necesita un identificador de idioma ni un vocabulario ortográfico por lengua. Además, las aplicaciones que ya cargan google/embeddinggemma-2 o google/gemma-4-E2B pueden acoplar la cabeza de 119 MB sin coste adicional de cómputo del codificador de audio.

## Capacidades

- Transcripción fonética a IPA de audio mono a 16 kHz, independiente del idioma de entrada.
- Reconocimiento de fonemas con vocabulario de 552 tokens IPA.
- Inferencia en CPU pura con PyTorch (RTF 0,45 con 2 hilos en float32) y en GPU con bf16.
- Cobertura multilingüe amplia: inglés, español, hindi, francés, neerlandés, portugués, italiano, polaco, además de telugu, bengalí, maratí, ruso, coreano y árabe según las evaluaciones.
- Evaluación de errores de pronunciación en aprendices de L2 (F1 de 0,3155 en L2-ARCTIC).
- Ajuste del sesgo del token blank CTC (b=-0,5) para mejorar la transcripción de habla de campo.
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo puramente acústico-fonético.

## Casos de uso

- Documentación de lenguas minoritarias: el modelo transcribe audio de campo directamente a IPA sin requerir un sistema ortográfico previo, lo que facilita el trabajo lingüístico en lenguas sin escritura estandarizada. Su rendimiento en DoReCo y Tusom lo respalda, aunque con un sesgo blank ajustable.
- Evaluación de pronunciación de aprendices: con F1 de 0,3155 en L2-ARCTIC (segundo tras wav2vec2-phoneme), puede integrarse en herramientas de feedback fonético para estudiantes de segundas lenguas, comparando la secuencia IPA producida con la esperada.
- Análisis fonético comparativo multilingüe: al ser language-agnostic, permite procesar corpus de varios idiomas con un único modelo y comparar inventarios fonéticos sin cambiar de pipeline.
- Investigación en fonética acústica: la salida a nivel de fonema con 50 fotogramas por segundo facilita el alineamiento y el análisis temporal de segmentos.
- Preprocesamiento para síntesis de voz: las secuencias IPA pueden alimentar sistemas TTS fonéticos o servir como etiquetas de entrenamiento para modelos de voz.
- Despliegue en entornos con CPU limitada: con RTF 0,45 en 2 hilos y 726 MB de pesos, es viable en servidores sin GPU o en dispositivos edge para transcripción fonética por lotes.
- Detección de acento y variación dialectal: la salida IPA permite medir diferencias fonéticas entre hablantes y agruparlos por variedad sin necesidad de metadatos de idioma.

## Benchmarks y rendimiento

Resultados de la suite PRiSM (PFER %, menor es mejor; n = 31.454 enunciados):

| Modelo | Licencia | Tamaño | PR-vox | PR-tsm | PR-arc | PR-saa | PR-drc |
|---|---|---:|---:|---:|---:|---:|---:|
| Haku Onwakari Small (b=0) | CC-BY-SA-4.0 | 726 MB | 13,84 | 24,31 | 11,43 | 9,52 | 19,27 |
| Haku Onwakari Small (b=-0,5) | CC-BY-SA-4.0 | 726 MB | — | 23,37 | — | — | 18,15 |
| Haku Onwakari Large (int8) | Apache-2.0 | 1,34 GB | 13,85 | 22,32 | 10,92 | 9,03 | 17,45 |
| W2V2P-XLSR53 | Apache-2.0 | 1,26 GB | 13,89 | 22,93 | 11,38 | 8,98 | 17,60 |
| POWSM-CTC (eng) | CC-BY-4.0 | 1,70 GB | 15,3 | 32,2 | 10,34 | 9,25 | 18,1 |
| ZIPA-Large-CCBY | CC-BY-4.0 | 310 MB int8 | 17,0 | 23,7 | 9,7 | 9,0 | 18,0 |

En L2-ARCTIC, el modelo obtiene un F1 global de 0,3155, por detrás de wav2vec2-phoneme (0,3736) pero por delante de POWSM-CTC (0,3025), ZIPA-Large-CCBY (0,2862) y Onwakari Large (0,2747). Supera a Onwakari Large en telugu (7,98 %), bengalí (8,91 %), maratí (9,18 %), ruso (6,91 %), coreano (10,37 %) y árabe (18,00 %). Pierde frente a Large en Svarah (+2,62 pp), PR-drc DoReCo (+1,65-1,82 pp), PR-tsm Tusom (+1,92-1,99 pp) y FLEURS en/hi (+2,0-2,2 pp).

## Requisitos de hardware

- VRAM estimada: alrededor de 1,5 GB en bf16/fp16 para el bundle completo (726 MB de pesos más activaciones); en float32 en CPU, aproximadamente 1,5 GB de RAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está optimizado para CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 20xx en adelante) y en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo (script onwakari_small), con soporte de device="cpu" o device="cuda"; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,45 en CPU con 2 hilos y float32 (3,95 s para un clip de 8,82 s en hindi); en GPU con bf16 se espera una latencia menor, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Licencia | Comercial | Contexto | PR-drc (PFER) |
|---|---|---:|---|---|---|---:|
| Haku Onwakari Small | 362,8 M | 726 MB | CC-BY-SA-4.0 | Sí (SA) | No disponible | 19,27 |
| Haku Onwakari Large | 3B (podado) | 750 MB (nf4) | Apache-2.0 | Sí | No disponible | 17,45 |
| W2V2P-XLSR53 | No disponible | 1,26 GB | Apache-2.0 | Sí | No disponible | 17,60 |
| ZIPA-Large-CCBY | No disponible | 310 MB int8 | CC-BY-4.0 | Sí | No disponible | 18,0 |

Frente a Onwakari Large, el modelo Small ofrece menor tamaño, inferencia en CPU sin cuantización y mejor cobertura en varios idiomas de bajos recursos, a cambio de peor rendimiento en DoReCo y Tusom. Frente a W2V2P-XLSR53, es más pequeño y ligero, con rendimiento comparable en PR-vox y PR-arc pero peor en PR-drc y PR-saa. Frente a ZIPA-Large-CCBY, tiene mayor tamaño pero mejor PFER en PR-vox y PR-tsm.

## Limitaciones y advertencias

- El rendimiento en habla de campo (DoReCo, Tusom) es inferior al de Onwakari Large; se recomienda ajustar el sesgo del token blank (b=-0,5) para mitigarlo.
- Peor rendimiento que Onwakari Large en FLEURS inglés e hindi (+2,0-2,2 pp) y en Svarah (+2,62 pp).
- La licencia CC-BY-SA-4.0 de la cabeza impone compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para productos comerciales cerrados.
- El tronco de audio es Apache-2.0, pero la combinación completa queda sujeta a la licencia de la cabeza.
- Riesgo de alucinación fonética en audio ruidoso o con solapamiento de hablantes; no se documentan métricas en esas condiciones.
- No soporta tool calling, agentes ni razonamiento multietapa; es exclusivamente un modelo acústico-fonético.
- El audio debe ser mono a 16 kHz y dividirse en trozos de más de 20 s según la model card.
- No se publican datos sobre sesgos por género, edad o variedad dialectal.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, por lo que no hay validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ShahirHF/haku-onwakari-small
- Modelo Large de la familia: https://huggingface.co/ShahirHF/haku-onwakari-large
- Repositorio Haku Kikiwake: https://github.com/shershah1024/haku-kikiwake
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- W2V2P-XLSR53: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
- POWSM-CTC: https://huggingface.co/espnet/powsm_ctc
- POWSM: https://huggingface.co/espnet/powsm
- ZIPA-Large-CCBY: https://huggingface.co/anyspeech/zipa-large-crctc-500k
- ZIPA-Large-NS: https://huggingface.co/anyspeech/zipa-large-crctc-ns-800k
- PhoneticXeus: https://huggingface.co/changelinglab/PhoneticXeus
