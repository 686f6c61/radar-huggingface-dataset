# Xylolabs/Pine-1

## Resumen

Pine-1 (publicado en el Hub como Pine-1-Preview) es un modelo multimodal de tipo mixture-of-experts (MoE) híbrido desarrollado por Xylolabs. Se trata de un fine-tuning de Qwen/Qwen4-35B-A3B mediante SFT y RL sobre datos en coreano e inglés, que conserva el vocabulario de 248.320 tokens, el codificador de visión y la ventana de contexto de 1 millón de tokens del modelo base. La nomenclatura 35B-A3B indica aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token, aunque los metadatos del Hub reportan 56.823.261.843 parámetros en los pesos completos.

El modelo incorpora una cabeza MTP (multi-token prediction) nativa de 31 tensores con K=1..3, entrenada sobre los pesos base congelados, con tasas de aceptación declaradas del 82,0 % para K=1, 74,1 % para K=2 y 66,4 % para K=3. Esta cabeza habilita decodificación especulativa nativa, reduciendo el coste de generación sin necesidad de un modelo borrador externo.

Su relevancia radica en combinar razonamiento explícito (modos thinking con `reasoning_effort` low/high/off), visión, contexto de 1M tokens y un rendimiento declarado muy superior al del modelo base en benchmarks de matemáticas, razonamiento científico y código, con licencia Apache-2.0 y compatibilidad con endpoints.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido multimodal (image-text-to-text) con cabeza MTP nativa |
| Parámetros totales | 56.823.261.843 (según metadatos del Hub); el autor lo denomina 35B-A3B |
| Parámetros activos | ~3B (denominación A3B del modelo base; no se detalla el reparto exacto por capa) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | No disponible en la información proporcionada (pesos publicados en safetensors; cuantizaciones GGUF/AWQ/GPTQ no documentadas) |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | Apache-2.0 (Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.) |
| Formato de pesos | safetensors (librería transformers; repo de 113,7 GB) |
| Vocabulario | 248.320 tokens |
| Modelo base | Qwen/Qwen4-35B-A3B (finetune) |
| Pipeline | text-generation (con soporte de visión, image-text-to-text) |

## Arquitectura y entrenamiento

Pine-1 parte de Qwen/Qwen4-35B-A3B, un transformer MoE multimodal con codificador de visión y ventana de contexto de 1M tokens. Xylolabs realiza un fine-tuning con SFT y RL sobre datos en coreano e inglés, manteniendo intactos el vocabulario de 248.320 tokens, el codificador de visión y la longitud de contexto del base.

La innovación técnica más destacable es la cabeza MTP (multi-token prediction) nativa de 31 tensores con K=1..3, entrenada sobre los pesos base congelados. Las tasas de aceptación declaradas (82,0 % en K=1, 74,1 % en K=2 y 66,4 % en K=3) permiten decodificación especulativa nativa, es decir, predecir varios tokens por paso de verificación sin modelo borrador separado. El modelo expone además control de esfuerzo de razonamiento (`reasoning_effort` con valores low/high/off), con ajustes de muestreo recomendados distintos según el modo: temperatura 0,6 y top_p 0,95 en modo thinking, y temperatura 0,7 y top_p 0,80 en modo directo.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó DPO o RLHF adicional más allá de la mención genérica a SFT y RL.

## Capacidades

- Generación de texto en inglés y coreano con modo de razonamiento explícito (thinking) configurable mediante `reasoning_effort` (low, high, off).
- Razonamiento matemático y científico de alto nivel (resultados declarados en AIME 2026, GPQA Diamond, MMLU-Pro).
- Generación y evaluación de código (LiveCodeBench v6, HumanEval+, MBPP+).
- Comprensión multimodal image-text-to-text gracias al codificador de visión heredado del base.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Seguimiento de instrucciones (IFEval) y evaluación en coreano (CLIcK, KMMLU-Pro 2026, KoBALT-700, CSAT 2027).
- Decodificación especulativa nativa mediante cabeza MTP (K=1..3).
- Soporte de tool calling / function calling: no documentado explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el modo thinking y el contexto de 1M lo favorecen.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Atención al cliente en coreano e inglés: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, manteniendo el historial completo de una sesión larga sin truncar, y alternar entre modo directo (baja latencia) y modo thinking (consultas complejas).
- Asistente de razonamiento matemático y científico: con resultados declarados de 83,3 % en AIME 2026 y 86,4 % en GPQA Diamond, es adecuado para tutoría, verificación de demostraciones y resolución de problemas de nivel competición.
- Generación de código asistida: su rendimiento en LiveCodeBench v6 (57,7 %) y HumanEval+/MBPP+ (78,7 % / 80,2 %) lo hace utilizable en asistentes de programación y revisión de código, siempre que se valide con pruebas propias.
- Procesamiento de documentos largos con visión: al conservar el codificador de visión y 1M de contexto, permite extraer información de informes, contratos o manuales extensos que combinan texto e imágenes en una sola pasada.
- Evaluación educativa y preparación de exámenes en coreano: los resultados declarados en CSAT 2027 (283,2 en texto) y KMMLU-Pro 2026 (70,2 %) lo orientan a tareas de evaluación académica en ese idioma.
- Servicio de inferencia con decodificación especulativa: la cabeza MTP nativa permite desplegar en vLLM con `--trust-remote-code` y obtener aceleración de generación sin gestionar un modelo borrador adicional.
- Filtrado y clasificación de contenido multilingüe: con contexto largo y modo directo de baja latencia, puede clasificar lotes de documentos en inglés y coreano.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (comparación con el modelo base Qwen4-35B-A3B):

| Benchmark | Pine-1-Preview | Qwen4-35B-A3B |
|---|---:|---:|
| AIME 2026 | 83,3 % | 50,0 % |
| GPQA Diamond | 86,4 % | 70,7 % |
| MMLU-Pro | 83,6 % | 64,7 % |
| LiveCodeBench v6 | 57,7 % | 36,6 % |
| HumanEval+ / MBPP+ | 78,7 % / 80,2 % | 76,2 % / 76,2 % |
| IFEval (EN Inst / Prompt) | 90,4 % / 85,6 % | 74,3 % / 69,0 % |
| CLIcK / KMMLU-Pro 2026 | 79,8 % / 70,2 % | 78,4 % / 65,9 % |
| KoBALT-700 (CJK leak) | 55,1 % (8,7 %) | 50,7 % (29,1 %) |
| 2027 CSAT (Text 358Q / Std) | 283,2 / 383,3 | 247,3 / 395,0 |

La model card menciona tablas adicionales (27 benchmarks, comparación con modelos coreanos, CSAT 2027, pureza CJK y arquitectura) en un archivo BENCHMARKS.md del repositorio, no incluido en la información proporcionada. Las cifras son autoinformadas por el autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 56,8B parámetros totales en bfloat16, los pesos ocupan aproximadamente 113,7 GB (coincide con el tamaño del repo), por lo que la inferencia en precisión completa requiere del orden de 120-140 GB de VRAM considerando caché KV y overhead. Al ser MoE con ~3B activos, el coste computacional por token es mucho menor que el de un modelo denso de 56B, pero la memoria de pesos sigue siendo el cuello de botella.
- GPU recomendadas: no documentadas por el autor. Por tamaño de pesos, un despliegue en bfloat16 requiere múltiples GPU de 80 GB (A100/H100) o GPUs con mayor memoria; no cabe en una única RTX 4090 (24 GB) sin cuantización agresiva.
- Cabe en consumer GPU: no en bfloat16. No se documentan cuantizaciones GGUF/AWQ/GPTQ que permitan reducir a 24 GB o menos.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Pine-1-Preview --trust-remote-code --dtype bfloat16`) y transformers (`AutoModelForCausalLM` con `trust_remote_code=True`). No se documentan soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La cabeza MTP con tasas de aceptación de 82,0 % (K=1), 74,1 % (K=2) y 66,4 % (K=3) sugiere aceleración significativa en decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pine-1-Preview | ~56,8B totales (denominado 35B-A3B) | 1M tokens | Apache-2.0 | Hugging Face (149 descargas) | Fine-tune de Qwen4-35B-A3B; multimodal; MTP nativa |
| Qwen4-35B-A3B (modelo base) | 35B-A3B | 1M tokens | No disponible en la información | Hugging Face | Base del fine-tune; rendimiento inferior en los benchmarks declarados por Pine-1 |
| Otros MoE multimodales de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos de alternativas concretas en la información recibida |

La única comparativa con datos numéricos disponible es frente al modelo base Qwen4-35B-A3B, recogida en la sección de benchmarks. No se dispone de información sobre modelos coreanos comparables mencionados en la model card (la tabla completa está en BENCHMARKS.md, no incluido).

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; deben tratarse con cautela hasta disponer de evaluaciones externas.
- El modelo es un fine-tune con SFT y RL sobre datos en inglés y coreano; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- El identificador del Hub es `Xylolabs/Pine-1`, pero la model card se refiere al modelo como Pine-1-Preview; conviene verificar que la versión descargada coincide con la documentada.
- La cabeza MTP requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; revisar el código antes de desplegar en producción.
- El tamaño de pesos (113,7 GB en safetensors) exige infraestructura multi-GPU; no hay cuantizaciones publicadas para entornos con menos memoria.
- Riesgo de alucinación: no se documentan tasas de alucinación ni mecanismos de mitigación; en tareas de razonamiento y código conviene validar las salidas.
- Sesgos conocidos: no documentados en la información disponible; al entrenar sobre datos en inglés y coreano, pueden aparecer sesgos culturales y lingüísticos propios de esas fuentes.
- La licencia Apache-2.0 permite uso comercial con atribución y sin restricciones de copyleft, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales no reflejadas en la información proporcionada; verificar la licencia del base antes de uso comercial.
- El modelo es reciente (creado en diciembre de 2026) y con muy pocas descargas (149) y 0 likes; el ecosistema de herramientas y cuantizaciones de terceros es limitado.
- La evaluación en coreano incluye una métrica de fuga CJK (KoBALT-700 con 8,7 % de fuga), lo que sugiere que parte del rendimiento en coreano puede estar influido por contaminación de datos; el autor la reporta explícitamente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página del autor en Hugging Face: https://huggingface.co/Xylolabs
- Homepage de Xylolabs: https://xylolabs.com/en/
- GitHub de Xylolabs: https://github.com/XylolabsInc
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Tablas completas de benchmarks (referenciadas en la model card, no incluidas en la información proporcionada): BENCHMARKS.md en el repositorio del modelo
