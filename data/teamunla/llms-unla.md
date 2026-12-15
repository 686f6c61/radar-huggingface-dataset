# TeamUNLa/LLMs-UNLa

## Resumen

TeamUNLa/LLMs-UNLa es un repositorio índice gestionado por TeamUNLa, una iniciativa de estudiantes de la Licenciatura en Sistemas de la Universidad Nacional de Lanús (UNLa). No contiene pesos de un modelo propio, sino que agrupa y enlaza cuantizaciones en formato EXL3 (ExLlamaV3) de modelos de terceros: la serie Ornith 1.5 35B A3B (MoE de 35B parámetros totales y 3B activos, basada en Qwen 3.5 35B), la serie Qwen 3.8 27B (densa de 27B) y la serie Gemma 4 26B A4B StyleTune V2 (MoE de 26B totales y 4B activos).

El objetivo declarado es facilitar la ejecución local de LLMs en equipos personales y PCs de gama media/alta, con variantes que van desde los 12 GB hasta los 34,7 GB de tamaño en disco y requisitos mínimos de VRAM que oscilan entre 6 GB y 16 GB según la serie. Todas las variantes incluyen cabezas especulativas MTP (multi-token prediction) y algunas series ofrecen además un modelo drafter DFlash para decodificación especulativa.

La relevancia actual de este repositorio radica en su enfoque práctico: cuantizaciones EXL3 optimizadas para ExLlamaV3 con distintos niveles de bits por peso (bpw), lo que permite ajustar el equilibrio entre calidad y huella de memoria en GPUs de consumo. El repositorio está licenciado bajo MIT y soporta español e inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio índice de cuantizaciones EXL3 de modelos MoE (Ornith 1.5 35B A3B, Gemma 4 26B A4B) y densos (Qwen 3.8 27B) |
| Parametros totales | Variable según serie: 35B (Ornith), 27B (Qwen), 26B (Gemma) |
| Parametros activos | 3B (Ornith 35B A3B), 4B (Gemma 26B A4B); no aplica a Qwen 27B (denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3) con niveles de 3,04 bpw a 8,00 bpw según variante |
| Idiomas soportados | Español, inglés |
| Licencia | MIT |
| Formato de pesos | EXL3 (ExLlamaV3) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: publica cuantizaciones EXL3 de modelos base de terceros. Las arquitecturas subyacentes son Mixture-of-Experts en las series Ornith 1.5 35B A3B (35B totales, 3B activos, basada en Qwen 3.5 35B) y Gemma 4 26B A4B StyleTune V2 (26B totales, 4B activos), y densa en la serie Qwen 3.8 27B (27B parámetros). No se proporcionan datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en los modelos originales.

La innovación técnica destacable del repositorio es el uso de cuantizaciones EXL3 con parámetros como hb (head bits), vb (value bits) y mb (matrix bits), que permiten ajustar la precisión por componente. Todas las variantes de Ornith 1.5 35B A3B y Qwen 3.8 27B incluyen cabezas especulativas MTP para acelerar la generación. Además, se ofrece un modelo drafter DFlash (Ornith-1.5-35B-A3B-DFlash-exl3-6bpw, 276 MB, ~1,2 GB de VRAM adicional) para decodificación especulativa opcional. La serie Qwen 3.8 27B aparece marcada como "descensurado" en todas sus variantes.

## Capacidades

- Generación de texto en español e inglés.
- Razonamiento y tareas de programación y estudio, según el propósito declarado del repositorio.
- Decodificación especulativa mediante cabezas MTP y, opcionalmente, modelo drafter DFlash.
- Ejecución local en GPUs de consumo con cuantizaciones EXL3 de bajo bpw.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Programación asistida en local: un estudiante puede ejecutar la variante Ornith 1.5 35B A3B de 3,20 bpw (15 GB) en una GPU de 8 GB con 24/32 GB de RAM total para autocompletado y generación de código sin depender de servicios en la nube.
- Estudio y redacción académica: las variantes de bajo bpw de Gemma 4 26B A4B (desde 12 GB) permiten resumir apuntes y redactar trabajos en español con privacidad de datos.
- Investigación con modelos densos: la serie Qwen 3.8 27B en 3,42 bpw (13,4 GB) se ajusta a GPUs de 16 GB para experimentación con modelos densos descensurados.
- Despliegue en PCs gamer de gama media: la variante Gemma 4 26B A4B de 3,04 bpw (12 GB) con 6 GB mínimos de VRAM permite inferencia local en equipos modestos.
- Aceleración de inferencia: el modelo drafter DFlash (276 MB, ~1,2 GB de VRAM) se combina con las variantes de Ornith para reducir la latencia mediante decodificación especulativa.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece múltiples niveles de bpw (3,04 a 8,00) del mismo modelo base, útil para medir el impacto de la cuantización en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM mínima recomendada: 6 GB para Gemma 4 26B A4B, 8 GB para Ornith 1.5 35B A3B, 16 GB para Qwen 3.8 27B.
- Tamaños en disco por variante: desde 12,0 GB (Gemma 3,04 bpw) hasta 34,7 GB (Ornith 8,00 bpw).
- RAM total recomendada (VRAM + RAM): 24/32 GB a 64 GB según variante de Ornith; 26 GB a 44 GB en Gemma; 16 GB a 24 GB de VRAM en Qwen.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090); el repositorio apunta a GPUs de consumo de gama media/alta.
- Cabe en GPU de consumo: sí, las variantes de menor bpw están diseñadas para GPUs de 6-16 GB.
- Opciones de despliegue: ExLlamaV3 (formato EXL3); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se menciona la decodificación especulativa (MTP y DFlash) como mecanismo de aceleración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| TeamUNLa/LLMs-UNLa (índice) | 26B-35B según serie | No disponible | MIT | EXL3 | Hugging Face |
| Ornith 1.5 35B A3B (base) | 35B totales, 3B activos | No disponible | No disponible | No disponible | Referenciado en el repo |
| Qwen 3.8 27B (base) | 27B densos | No disponible | No disponible | No disponible | Referenciado en el repo |
| Gemma 4 26B A4B StyleTune V2 (base) | 26B totales, 4B activos | No disponible | No disponible | No disponible | Referenciado en el repo |

## Limitaciones y advertencias

- El repositorio es un índice, no un modelo único: las capacidades y licencias reales dependen de cada modelo base enlazado.
- No se documentan sesgos conocidos ni tasas de alucinación.
- La longitud de contexto no está especificada.
- El soporte de idiomas se limita a español e inglés según las etiquetas.
- La licencia MIT del repositorio no garantiza que los modelos base enlazados tengan la misma licencia; debe verificarse en cada repositorio de destino.
- Las variantes Qwen 3.8 27B están marcadas como "descensurado", lo que implica ausencia de filtros de seguridad y mayor riesgo de contenido inapropiado en producción.
- El formato EXL3 requiere ExLlamaV3; no es compatible con otros runners sin conversión.
- Las cuantizaciones de bajo bpw (3,04-3,42 bpw) pueden degradar la calidad respecto a los pesos originales.
- No hay benchmarks publicados que respalden el rendimiento de las variantes cuantizadas.

## Enlaces

- Repositorio principal: https://huggingface.co/TeamUNLa/LLMs-UNLa
- Ornith-1.5-35B-A3B-exl3-3.2bpw-hb8-vb4-mb4: https://huggingface.co/TeamUNLa/Ornith-1.5-35B-A3B-exl3-3.2bpw-hb8-vb4-mb4
- Ornith-1.5-35B-A3B-exl3-3.51bpw-hb8-vb4-mb4: https://huggingface.co/TeamUNLa/Ornith-1.5-35B-A3B-exl3-3.51bpw-hb8-vb4-mb4
- Ornith-1.5-35B-A3B-exl3-4.09bpw-hb8-mb6: https://huggingface.co/TeamUNLa/Ornith-1.5-35B-A3B-exl3-4.09bpw-hb8-mb6
- Ornith-1.5-35B-A3B-exl3-5bpw-hb16-mb6: https://huggingface.co/TeamUNLa/Ornith-1.5-35B-A3B-exl3-5bpw-hb16-mb6
- Ornith-1.5-35B-A3B-exl3-6.2bpw-hb16-mb8: https://huggingface.co/TeamUNLa/Ornith-1.5-35B-A3B-exl3-6.2bpw-hb16-mb8
- Ornith-1.5-35B-A3B-exl3-8bpw-hb16-mb8-hq2: https://huggingface.co/TeamUNLa/Ornith-1.5-35B-A3B-exl3-8bpw-hb16-mb8-hq2
- Ornith-1.5-35B-A3B-DFlash-exl3-6bpw: https://huggingface.co/TeamUNLa/Ornith-1.5-35B-A3B-DFlash-exl3-6bpw
- Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-exl3-3.42bpw-hb4: https://huggingface.co/TeamUNLa/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-exl3-3.42bpw-hb4
- Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-exl3-4bpw-hb8: https://huggingface.co/TeamUNLa/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-exl3-4bpw-hb8
- Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-exl3-4.48bpw-hb8: https://huggingface.co/TeamUNLa/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-exl3-4.48bpw-hb8
- Gemma-4-26B-A4B-StyleTune-V2-exl3-3.04bpw-hb8: https://huggingface.co/TeamUNLa/Gemma-4-26B-A4B-StyleTune-V2-exl3-3.04bpw-hb8
- Gemma-4-26B-A4B-StyleTune-V2-exl3-3.41bpw-hb8: https://huggingface.co/TeamUNLa/Gemma-4-26B-A4B-StyleTune-V2-exl3-3.41bpw-hb8
- Gemma-4-26B-A4B-StyleTune-V2-exl3-4.15bpw-hb8: https://huggingface.co/TeamUNLa/Gemma-4-26B-A4B-StyleTune-V2-exl3-4.15bpw-hb8
- Gemma-4-26B-A4B-StyleTune-V2-exl3-5.08bpw-hb8: https://huggingface.co/TeamUNLa/Gemma-4-26B-A4B-StyleTune-V2-exl3-5.08bpw-hb8
- Gemma-4-26B-A4B-StyleTune-V2-exl3-6.17bpw-hb16: https://huggingface.co/TeamUNLa/Gemma-4-26B-A4B-StyleTune-V2-exl3-6.17bpw-hb16
