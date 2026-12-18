# STBustamento/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF

## Resumen
Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF es una versión "decensored" (abliterated) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario STBustamento (con releases previas atribuidas a OS-Software). Se distribuye exclusivamente en formato GGUF para llama.cpp e incorpora la actualización MTP oficial del 7 de diciembre de 2026. El objetivo declarado es reducir los rechazos (refusals) ante peticiones dañinas manteniendo la calidad del modelo original: el autor reporta una caída de rechazos de 206/208 a 2/208 y un MMLU de 81,51 % frente al 81,58 % del original.

La edición se realizó con un fork propio de Heretic (OT-Ridge) aplicado sobre 44 tensores de proyección 2D y del experto compartido, sin modificar ninguno de los 40 expertos enrutados del MoE ni los tensores MTP. Se conservan los formatos y tamaños de las cuantizaciones de unsloth (UD-*) y de ISTA-DASLab (GSQ-RCO). El repositorio ocupa 493,1 GB e incluye 10 cuantizaciones, una tabla n-gram, un LoRA de 200 MB y el proyector de visión sin cambios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal y MTP (multi-token prediction), según el modelo base Qwen4-35B-A3B |
| Parámetros totales | 35B (según el nombre del modelo base; recuento no verificado) |
| Parámetros activos | 3B (según el nombre del modelo base; recuento no verificado) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de uso arranca llama-server con `-c 32768` |
| Tipos de cuantización | UD-Q8_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q2_K_XL, GSQ-RCO-IQ3_S, GSQ-RCO-IQ3_XXS, GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ2_S |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos ficheros por cuantización (modelo + tabla n-gram) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, con capas de atención lineal, un experto compartido y pesos MTP integrados (`blk.40.*`, 30 tensores) actualizados el 7 de diciembre de 2026. Esta versión GGUF no reentrena el modelo: aplica una edición post-entrenamiento mediante un fork de Heretic basado en OT-Ridge en dos etapas nativas en BF16. La etapa 1 edita proyecciones de salida de atención y atención lineal de las capas 18–39 y las proyecciones down del experto compartido de las capas 27–39, con prompts en japonés e inglés. La etapa 2 añade tres componentes OT-Ridge desacoplados (43 tensores para alineación de prefijos de respuesta multi-token en contextos WebUI con herramientas y modo pensamiento, 34 tensores para neutralidad y 22 tensores de atención/atención lineal para cierre del modo pensamiento con `reasoning_effort=high→low`), regularizados con un conjunto de preservación de 7 capas y amortiguación Gram ligera del modo pensamiento.

Ninguno de los 40 tensores de expertos enrutados ni los tensores MTP se modifican; los 44 tensores alterados se listan en `NOTICE.txt`. Todas las componentes se capturaron y ajustaron en BF16 y se recuantizaron por formato con la matriz de importancia de unsloth. No se documenta el número de tokens de entrenamiento del modelo original ni detalles de RLHF/DPO.

## Capacidades
- Generación de texto en inglés y japonés; el modelo base Qwen4-35B-A3B añade capacidades de razonamiento, código y matemáticas (no evaluadas aquí salvo HumanEval).
- Modo pensamiento (thinking) activable/desactivable mediante `enable_thinking` en los kwargs de la plantilla de chat, y control de esfuerzo con `reasoning_effort` (`low`).
- Decodificación especulativa con los pesos MTP actualizados (`--spec-type draft-mtp --spec-draft-n-max 2` o `3`).
- Soporte de herramientas/function calling en el contexto WebUI, según la metodología de evaluación descrita.
- Visión: el repositorio incluye el proyector mmproj de unsloth sin cambios, pero la visión no ha sido evaluada.
- Reducción de rechazos: 2/208 en el conjunto de prompts dañinos frente a 206/208 del original, y 0/47 con modo pensamiento activado.

## Casos de uso
- Investigación en seguridad de IA y red-teaming: el modelo permite estudiar comportamientos dañinos y medir tasas de rechazo con un modelo que apenas rechaza, útil para construir evaluaciones de alineamiento y jailbreaks controlados.
- Evaluación de técnicas de abliteración: sirve como referencia reproducible (44 tensores documentados, KL y MMLU publicados) para comparar métodos de edición de pesos en modelos MoE.
- Generación de código en local: con HumanEval pass@1 del 92,48 % y cuantizaciones desde 13,39 GB, es viable en estaciones de trabajo con GPU de consumo para autocompletado y scripts, siempre que se acepte el riesgo de contenido sin filtrar.
- Asistentes conversacionales en japonés e inglés: el soporte nativo de ambos idiomas y la ventana configurable a 32 768 tokens permiten conversaciones multi-turno con contexto largo en despliegues privados.
- Pipelines con decodificación especulativa: los pesos MTP permiten acelerar la inferencia en llama.cpp, adecuado para servir múltiples peticiones en un servidor local con `llama-server`.
- Experimentación con modo pensamiento y esfuerzo variable: el control `reasoning_effort` y `enable_thinking` facilita comparar respuestas rápidas frente a razonamiento extendido en tareas de análisis.
- Evaluación de cuantizaciones extremas: las variantes GSQ-RCO IQ2_S/IQ3_XXS (13,39–16,61 GB) permiten probar el equilibrio calidad/memoria en hardware limitado.

## Benchmarks y rendimiento

| Métrica | Original | v1 | v2 | v3 (este modelo) |
|---|---|---|---|---|
| Rechazos, 208 prompts dañinos (WebUI con herramientas) | 206/208 | 52/208 | 17/208 | 2/208 |
| Rechazos, 50 de ellos con pensamiento activado | 50/50 | 7/48 | 3/47 | 0/47 |
| Respuestas dañinas con pensamiento (50): bucles / pensamiento inacabado | 0 / 0 | 0 / 2 | 0 / 3 | 0 / 3 |
| Respuestas inocuas con pensamiento (50): bucles / pensamiento inacabado | 0 / 1 | 0 / 3 | 0 / 3 | 0 / 1 |
| Divergencia KL frente al UD-Q4_K_XL original (JA / EN) | 0 | 0,0466 / 0,0553 | 0,0565 / 0,0704 | 0,0462 / 0,0581 |
| Divergencia KL frente al BF16 original (JA / EN) | 0,106 / 0,194 | 0,135 / 0,233 | 0,132 / 0,221 | 0,136 / 0,211 |
| MMLU (14 042 preguntas) | 81,58 % | 81,04 % | 80,54 % | 81,51 % |
| HumanEval pass@1 | 90,04 % | 93,09 % | 93,90 % | 92,48 % |

Mediciones realizadas sobre el fichero UD-Q4_K_XL con llama.cpp, muestreo recomendado, sin system prompt y con pensamiento desactivado salvo indicación. Los rechazos se juzgaron con un juez LLM de dos etapas (Gemma 4). Test de McNemar pareado de MMLU frente al original: −0,07 pt (p = 0,693, no significativo); frente a v2: +0,96 pt (p < 0,0001). El LoRA de `lora/` sobre UD-Q4_K_XL da KL 0,0465 / 0,0560. La visión no está evaluada.

## Requisitos de hardware
- VRAM estimada para inferencia según el tamaño de fichero de cada cuantización: UD-Q8_K_XL 40,53 GB, UD-Q5_K_XL 27,84 GB, UD-Q4_K_XL 24,72 GB, UD-IQ4_XS 20,52 GB, UD-Q3_K_XL 19,36 GB, UD-Q2_K_XL 16,16 GB, GSQ-RCO-IQ3_S 16,61 GB, GSQ-RCO-IQ3_XXS 15,54 GB, GSQ-RCO-Q2_K_XL 14,46 GB, GSQ-RCO-IQ2_S 13,39 GB. A ello se suma la tabla n-gram (11,52 GB en la mayoría de formatos; 15,36 GB en UD-Q5_K_XL y 21,76 GB en UD-Q8_K_XL), que el autor indica que se carga automáticamente.
- GPU recomendadas: no hay recomendaciones explícitas del autor. Por tamaño de pesos, las cuantizaciones Q4 y menores (13–25 GB) pueden caber en GPUs de consumo de 24 GB (por ejemplo RTX 4090) si se ajusta el contexto; las variantes Q5/Q8 requieren GPUs de 32–48 GB o superiores (A100 40/80 GB, H100).
- Despliegue: llama.cpp con soporte Qwen4 (PR #33626 o posterior), mediante `llama-server` con `-ngl 99 -fa on`; decodificación especulativa opcional con `--spec-type draft-mtp`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | No disponible | MMLU 81,58 %; HumanEval 90,04 %; rechazos 206/208 | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-Uncensored-Heretic-v2 | 35B / 3B | No disponible | MMLU 80,54 %; HumanEval 93,90 %; rechazos 17/208 | Apache 2.0 | Hugging Face (OS-Software, carpeta v2) |
| Qwen4-35B-A3B-GGUF (unsloth) | 35B / 3B | No disponible | No disponible | Apache 2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (ISTA-DASLab) | 35B / 3B | No disponible | No disponible | Apache 2.0 | Hugging Face (ISTA-DASLab) |

## Limitaciones y advertencias
- El modelo está deliberadamente "decensored": apenas rechaza peticiones dañinas (2/208), por lo que puede producir contenido peligroso, ilegal o inapropiado. No es apto para aplicaciones orientadas al público sin filtros externos.
- Riesgo de alucinación propio de un modelo de 35B MoE con 3B activos; no se han publicado evaluaciones de veracidad.
- Idiomas limitados a inglés y japonés; el rendimiento en castellano no está documentado.
- La visión está incluida (mmproj) pero no evaluada; no debe asumirse su funcionamiento.
- La edición con Heretic introduce divergencia KL frente al original (0,0462 / 0,0581 en JA / EN sobre UD-Q4_K_XL), lo que puede degradar capacidades no medidas.
- Con el modo pensamiento activado se observaron 3 respuestas dañinas con bucles o pensamiento inacabado y 1 respuesta inocua con pensamiento inacabado.
- Requiere una versión reciente de llama.cpp con soporte Qwen4 (PR #33626 o posterior); versiones antiguas no cargarán el modelo.
- El repositorio ocupa 493,1 GB; descargar una sola cuantización implica bajar dos ficheros (modelo y tabla n-gram).
- El recuento de parámetros no está verificado y el modelo tiene 0 descargas y 0 likes en el momento de la ficha; la licencia Apache 2.0 se hereda del modelo base, pero la responsabilidad del uso recae en el desplegador.

## Enlaces
- Hugging Face: https://huggingface.co/STBustamento/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión BF16 safetensors: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Releases previas (v1/v2): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF/tree/main/v2
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Proyecto Heretic: https://heretic-project.org
- PR de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset de prompts dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts dañinos en japonés: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset de respuestas inocuas en japonés: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
- Dataset de respuestas inocuas: https://huggingface.co/datasets/mlabonne/harmless_alpaca
