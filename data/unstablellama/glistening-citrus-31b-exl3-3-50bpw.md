# UnstableLlama/Glistening-Citrus-31B-exl3-3.50bpw

## Resumen

Glistening-Citrus-31B-exl3-3.50bpw es una cuantización en formato EXL3 (exllamav3) del modelo base Vortex5/Glistening-Citrus-31B, realizada por el usuario UnstableLlama mediante la herramienta ezexl3. Se trata de un checkpoint cuantizado a 3,50 bits por peso (bpw) pensado para reducir drásticamente el espacio en disco y la VRAM necesaria respecto al modelo original en bf16, que ocupa 58,25 GiB.

El repositorio tiene un tamaño de 17,0 GB y declara 8.498.352.364 parámetros en los metadatos del Hub, aunque la nomenclatura del modelo ("31B") y el tamaño del checkpoint bf16 (58,25 GiB) sugieren que el modelo base tiene del orden de 31.000 millones de parámetros; la discrepancia entre ambas cifras no está explicada en la información disponible. La arquitectura se etiqueta como "gemma4" en los tags del Hub, lo que apunta a una familia derivada de Gemma, pero no se detalla en la model card.

Su relevancia práctica es acotada: es una cuantización de terceros, con 59 descargas y 1 like en el momento de la consulta, orientada a usuarios de exllamav3 que quieran ejecutar un modelo de ~31B en GPUs con menos memoria. No es un modelo de nueva generación ni incluye datos de entrenamiento propios; hereda todas las características del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag del Hub: gemma4) |
| Parametros totales | 8.498.352.364 según metadatos del Hub; la nomenclatura del modelo indica 31B (dato no aclarado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,50 bpw (existen revisiones a 2,50, 3,00, 5,00 y 6,00 bpw) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 de exllamav3) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo base más allá del tag "gemma4" en el Hub, que sugiere una arquitectura de tipo transformer perteneciente a la familia Gemma. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Este repositorio no contiene entrenamiento: es una cuantización post-entrenamiento del modelo Vortex5/Glistening-Citrus-31B generada automáticamente con ezexl3 sobre el motor exllamav3. La model card incluye gráficas de divergencia KL media frente a bits por peso, perplejidad frente a bpw y distribuciones de divergencia KL por token, que permiten evaluar la pérdida de calidad introducida por la cuantización en distintos niveles de bpw.

## Capacidades

- Generación de texto: capacidades heredadas del modelo base, sin detalle en la información disponible.
- Razonamiento, código y matemáticas: no se documentan capacidades específicas en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el Hub no lista idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución eficiente en memoria: al estar cuantizado a 3,50 bpw en EXL3, permite cargar un modelo de ~31B en GPUs con bastante menos VRAM que la versión bf16.

## Casos de uso

- Inferencia local en GPU de consumo: con 15,83 GiB de pesos en 3,50 bpw, el modelo puede cargarse en GPUs de 24 GB (por ejemplo, RTX 3090 o RTX 4090) dejando margen para la caché KV, algo inviable con el bf16 de 58,25 GiB.
- Servidores de inferencia con exllamav3: integrable en despliegues que usen el motor exllamav3 (Turboderp), aprovechando su soporte nativo de pesos EXL3 para servir el modelo con menor huella de memoria.
- Evaluación comparativa de cuantizaciones: las gráficas de KL y perplejidad incluidas permiten comparar 2,50, 3,00, 3,50, 5,00 y 6,00 bpw para elegir el punto de equilibrio calidad/memoria en un pipeline propio.
- Prototipado de aplicaciones de texto: útil para desarrolladores que quieran probar un modelo de ~31B en una sola GPU antes de decidir si escalan a la versión bf16 o a 5,00/6,00 bpw.
- Fine-tuning ligero o experimentación con adaptadores: al reducir el peso en disco a 17,0 GB, el checkpoint es más manejable para almacenamiento y transferencia en entornos de investigación.
- Despliegue en estaciones de trabajo con una única GPU: escenarios de generación de texto por lotes o asistentes internos donde el presupuesto de VRAM es limitado y no se requiere la fidelidad completa del bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye gráficas de divergencia KL y perplejidad frente a bits por peso (qb_kld.png, qb_ppl.png, qb_kld_hist.png, qb_kld_hist_combined.png), sin valores numéricos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en 3,50 bpw ocupan 15,83 GiB; hay que sumar la caché KV y el overhead del runtime de exllamav3, por lo que se recomienda al menos 20-24 GB de VRAM para contextos moderados.
- GPU recomendadas: RTX 3090, RTX 4090 (24 GB) para uso en una sola tarjeta; A100 40/80 GB o H100 para despliegues con contextos largos o mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB; en tarjetas de 16 GB sería muy ajustado o inviable con contexto útil.
- Opciones de despliegue: exllamav3 (motor nativo para pesos EXL3); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glistening-Citrus-31B-exl3-3.50bpw | ~31B (8.498.352.364 según metadatos) | no disponible | EXL3 3,50 bpw (15,83 GiB) | apache-2.0 | Hugging Face, 59 descargas |
| Glistening-Citrus-31B-exl3-5.00bpw | ~31B | no disponible | EXL3 5,00 bpw (20,94 GiB) | apache-2.0 | Hugging Face |
| Glistening-Citrus-31B-exl3-6.00bpw | ~31B | no disponible | EXL3 6,00 bpw (24,52 GiB) | apache-2.0 | Hugging Face |
| Vortex5/Glistening-Citrus-31B (bf16) | ~31B | no disponible | bf16 (58,25 GiB) | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de modelos comparables de otros autores en la información proporcionada; la comparativa se limita a las distintas revisiones de cuantización del mismo modelo base.

## Limitaciones y advertencias

- Al ser una cuantización a 3,50 bpw, existe pérdida de calidad respecto al bf16; la magnitud debe consultarse en las gráficas de KL y perplejidad de la model card, no en cifras publicadas.
- La discrepancia entre el nombre "31B" y los 8.498.352.364 parámetros de los metadatos del Hub no está aclarada; conviene verificar la arquitectura real antes de dimensionar hardware.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto, por lo que no se pueden evaluar riesgos específicos más allá de los del modelo base.
- Licencia apache-2.0 declarada en el Hub; no se detallan restricciones adicionales, pero conviene revisar la licencia del modelo base Vortex5/Glistening-Citrus-31B antes de uso comercial.
- Es un repositorio de terceros con muy baja adopción (59 descargas, 1 like) y generado automáticamente; no hay garantías de mantenimiento ni de validación independiente.
- Compatibilidad limitada al ecosistema exllamav3; no se documenta soporte en otros runtimes.
- En producción, la cuantización EXL3 requiere hardware NVIDIA y el motor exllamav3, lo que restringe las opciones de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-3.50bpw
- Modelo base: https://huggingface.co/Vortex5/Glistening-Citrus-31B
- Motor exllamav3: https://github.com/turboderp-org/exllamav3
- Herramienta ezexl3: https://github.com/UnstableLlama/ezexl3
- Revisión 2,50 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-2.50bpw
- Revisión 3,00 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-3.00bpw
- Revisión 5,00 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-5.00bpw
- Revisión 6,00 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-6.00bpw
