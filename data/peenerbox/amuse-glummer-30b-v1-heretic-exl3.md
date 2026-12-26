# peenerbox/Amuse-Glummer-30B-v1-heretic-exl3

## Resumen

Amuse-Glummer-30B-v1-heretic-exl3 es una cuantización EXL3 de 5.0 bits por peso (esquema `mul1`) realizada por el usuario peenerbox sobre el modelo coder3101/Amuse-Glummer-30B-v1-heretic, una versión "decensored" (abliterada con Heretic v2.2 ARA) del finetune TheDrummer/Amuse-Glummer-30B-v1, orientado a rol y generación creativa. La particularidad de este checkpoint es que mantiene la torre de visión ViT-G/14 de 50 capas en BF16 sin cuantizar, de modo que `xe-serve` (v0.19.0 y posteriores) no desactive las capacidades multimodales al cargar pesos EXL3.

El modelo está pensado para ejecutarse en GPUs Intel Arc Pro B70 (32 GB o 2×64 GB) con ExLlamaV3 y `xe-serve`, e incluye decodificación especulativa mediante un drafter DFlash-2 (Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw) con `--dflash-k 11`. Los metadatos del Hub declaran 11.642.962.816 parámetros y un tamaño de repositorio de 23,3 GB.

Su relevancia es de nicho pero concreta: ofrece un flujo reproducible para inferencia multimodal y de contexto muy largo (hasta 524.288 tokens configurados) en hardware Intel Arc, una combinación poco cubierta por cuantizaciones estándar de GGUF o AWQ. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` (transformer multimodal con torre de visión ViT-G/14 de 50 capas) |
| Parámetros totales | 11.642.962.816 (según metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 524.288 tokens con `--max-seq 524288` y KV en int4 |
| Tipos de cuantización | EXL3 5.0 bpw con esquema `mul1`; visión en BF16 sin cuantizar (`-vb 16`); embeddings BF16 (`-eb 16`); KV cache int4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, `format_version` 1.7.4) |

Datos adicionales del check `xe-serve inspect`: 1019 tensores BF16 (6,0873 GiB) y 417 tensores EXL3 (15,5995 GiB), 21,6867 GiB totales, 6,2561 bits efectivos por peso; tamaño del repositorio 23,3 GB.

## Arquitectura y entrenamiento

La arquitectura base declarada es `muse_glimmer`, con dos componentes diferenciados: los pesos de texto se almacenan en EXL3 de 5.0 bpw (con hiperparámetros de conversión `-b 5.0 -hb 6 -vb 16 -eb 16 -cb mul1 -cr 125 -cc 4096`) y la torre de visión de 50 capas ViT-G/14 se conserva íntegra en BF16. La cuantización se realizó con `exllamav3 v1.7.4` sobre una tarjeta NVIDIA RTX PRO 6000 de 96 GB, y el autor documenta el comando exacto de conversión para reproducibilidad.

El modelo no se entrena en este repositorio: es una conversión de pesos. La cadena de procedencia es TheDrummer/Amuse-Glummer-30B-v1 → ablación con Heretic v2.2 ARA (19/100 rechazos, KL 0,0094) que produce coder3101/Amuse-Glummer-30B-v1-heretic → cuantización EXL3 con visión BF16. El autor indica compatibilidad verificada con `xe_check_hf_quant.py` y propone un drafter DFlash-2 para decodificación especulativa. No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset ni métodos de alineación.

## Capacidades

- Generación de texto conversacional y de rol (roleplay), con estilo de prosa largo y coherente.
- Procesamiento de imagen y texto (`image-text-to-text`) gracias a la torre ViT-G/14 conservada en BF16.
- Contexto largo: el autor verifica una prueba de passkey (NIAH) con 5.472 tokens de prompt que pasa correctamente, con ventana configurada de 524.288 tokens.
- Razonamiento multi-turno orientado a personajes y narrativa, con esfuerzo de decodificación `medium` por defecto.
- Decodificación especulativa opcional (DFlash-2, K=11) para acelerar la generación.
- Filtrado reducido de rechazos (19/100) por la ablación Heretic, que permite mayor libertad en contenido creativo.
- No se documenta soporte de tool calling, function calling ni uso como agente en la información disponible.

## Casos de uso

- Rol y narrativa interactiva de larga duración: la ventana de hasta 524.288 tokens permite mantener memoria completa de sesiones extensas sin resumir el historial, y la ablación Heretic reduce los rechazos en escenas sensibles.
- Descripción y análisis de imágenes en conversación: al conservar la torre de visión en BF16, el modelo puede describir imágenes, extraer texto de capturas o comentar ilustraciones dentro de un chat de rol o de un asistente visual.
- Generación creativa con personajes consistentes: la combinación de contexto largo y ajuste por finetune permite reutilizar fichas de personaje extensas sin degradación del estilo.
- Prototipado de asistentes multimodales en hardware Intel Arc: con `xe-serve` y un único B70 de 32 GB se puede servir el modelo con visión activa, útil para entornos donde no hay GPUs NVIDIA disponibles.
- Investigación sobre cuantización y decodificación especulativa: el repositorio documenta el comando exacto de conversión, los bits por peso efectivos y las tasas de prefill/decode, lo que permite reproducir y comparar configuraciones.
- Evaluación de robustez frente a rechazos: al tratarse de una versión ablacionada con métricas publicadas (19/100 rechazos, KL 0,0094), sirve como referencia en estudios sobre filtrado de contenido en modelos de 30B.
- Generación de guiones o diálogos largos por lotes: el prefill medido de 2.594,7 tok/s en prompts de 5.472 tokens y los 64,68 tok/s de decodificación lo hacen viable para tareas de redacción extensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye mediciones de rendimiento en hardware concreto:

| Prueba | Tokens de prompt | Prefill (tok/s) | TTFT | Decode (tok/s) | Resultado |
|---|---:|---:|---:|---:|---|
| Prosa de rol en alemán (`DFlash-2 K=11`) | 169 | 638,3 | 264,8 ms | 40,87–44,16 | Prosa limpia, 2,55 tok/step |
| Prefill de contexto largo + passkey NIAH (`DFlash-2 K=11`) | 5.472 | 2.594,7 | 2,11 s | 64,68 | `NIAH_PASS = True` |

Entorno de medida: 1× Intel Arc Pro B70 (32 GB, PCIe 4.0 x16), AMD Ryzen 7 3700X, 80 GB DDR4-3200, `xe-serve v0.19.0`, KV en int4, `--max-seq 524288`, ventana de 524.288 tokens, servidor en caliente y sin contención. Uso de VRAM: pesos 19,66 GiB, KV 2,30 GiB, visión 3,58 GiB (aproximadamente 25,5 de 31,25 GiB disponibles).

## Requisitos de hardware

- VRAM estimada: entorno a 25,5 GiB en el caso medido (pesos EXL3 19,66 GiB, KV int4 2,30 GiB, visión BF16 3,58 GiB) para una ventana de 524.288 tokens.
- GPU recomendadas: Intel Arc Pro B70 de 32 GB con una tarjeta, o 2×64 GB; el autor menciona como alternativa hardware NVIDIA con 96 GB para la fase de conversión.
- Compatibilidad con GPU de consumo: no se documenta; con 25 GiB de uso no encaja en GPUs de 24 GB a la ventana máxima configurada.
- Opciones de despliegue: `xe-serve v0.19.0+` con ExLlamaV3; descarga mediante `hf download`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI al ser un formato EXL3.
- Decodificación especulativa: requiere el drafter `SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw` con `--dflash-k 11`.
- Latencia y throughput medidos: 638,3 tok/s de prefill y 40,87–44,16 tok/s de decode con prompt corto; 2.594,7 tok/s de prefill y 64,68 tok/s de decode con prompt de 5.472 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| peenerbox/Amuse-Glummer-30B-v1-heretic-exl3 | 11,64 B (según metadatos) | hasta 524.288 tokens (configurado) | EXL3 5.0 bpw, visión BF16 | Apache 2.0 | Versión ablacionada, 19/100 rechazos |
| peenerbox/Amuse-Glummer-30B-v1-exl3 | no disponible | no disponible | EXL3 5.0 bpw, visión BF16 | Apache 2.0 | Finetune original de TheDrummer sin ablación; conserva el rechazo en personaje |
| coder3101/Amuse-Glummer-30B-v1-heretic | no disponible | no disponible | no especificado (modelo base) | Apache 2.0 | Base de esta cuantización, versión Heretic v2.2 ARA |
| TheDrummer/Amuse-Glummer-30B-v1 | no disponible | no disponible | no especificado (modelo base) | no disponible | Finetune original de rol |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al tratarse de un finetune de rol entrenado predominantemente en un registro conversacional, es esperable un sesgo hacia ese estilo.
- Riesgo de alucinación: no hay evaluación cuantitativa publicada de fidelidad factual; el uso previsto es creativo, no de recuperación de hechos.
- Limitación de idioma: los idiomas soportados no están declarados; la única prueba documentada es en alemán.
- La ablación reduce los rechazos (19/100), lo que implica que el modelo puede producir contenido sensible: no es adecuado para aplicaciones de cara al público sin moderación externa.
- Restricciones de licencia: el repositorio declara Apache 2.0, pero la cadena de modelos base debe verificarse individualmente antes de un uso comercial.
- Requiere `xe-serve v0.19.0` o superior y ExLlamaV3; no es portable a otros runners sin reconversión.
- El checkpoint depende de un modelo drafter externo para la decodificación especulativa; sin él, las cifras de throughput pueden ser distintas.
- Las mediciones de rendimiento proceden de un único equipo y no se han replicado de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/peenerbox/Amuse-Glummer-30B-v1-heretic-exl3
- Modelo base (versión ablacionada): https://huggingface.co/coder3101/Amuse-Glummer-30B-v1-heretic
- Finetune original de TheDrummer: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Variante no ablacionada de la cuantización: https://huggingface.co/peenerbox/Amuse-Glummer-30B-v1-exl3
- Drafter DFlash-2 recomendado: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw
- Guía de conversión EXL3 de xe-serve: https://github.com/SergiioB/xe-serve/blob/main/docs/EXL3-CONVERSION-GUIDE.md
- Repositorio xe-serve: https://github.com/SergiioB/xe-serve
