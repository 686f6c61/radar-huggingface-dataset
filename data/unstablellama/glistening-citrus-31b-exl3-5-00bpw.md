# UnstableLlama/Glistening-Citrus-31B-exl3-5.00bpw

## Resumen

Glistening-Citrus-31B-exl3-5.00bpw es una cuantizacion EXL3 de 5,00 bits por peso (bpw) del modelo base Vortex5/Glistening-Citrus-31B, publicada por el usuario UnstableLlama mediante la herramienta ezexl3 y el motor exllamav3. El objetivo es reducir el peso en disco y en VRAM del modelo original (58,25 GiB en bf16) hasta 20,94 GiB, manteniendo un compromiso controlado de calidad medido con divergencia KL y perplejidad frente al modelo sin cuantizar.

El modelo base pertenece a la familia Gemma 4 segun las etiquetas del repositorio y cuenta con 11.244.155.116 parametros en los metadatos del Hub, pese a la denominacion "31B" del nombre. La cuantizacion esta pensada para inferencia con exllamav3 en GPUs con memoria limitada, y el repositorio incluye graficas de calidad (KL y perplejidad) por nivel de bpw para facilitar la eleccion de la revision.

Su relevancia actual es practica: permite ejecutar un modelo de la familia Gemma 4 de tamano medio en una unica GPU de consumo o de gama profesional con 24 GB de VRAM, algo inviable con los pesos en bf16. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (familia indicada en tags); detalles internos no disponibles |
| Parametros totales | 11.244.155.116 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 5,00 bpw (repositorio); existen revisiones a 2,50, 3,00, 3,50 y 6,00 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, compatible con exllamav3) |
| Tamano del repositorio | 22,5 GB (20,94 GiB en la revision 5,00 bpw) |
| Modelo base | Vortex5/Glistening-Citrus-31B (bf16: 58,25 GiB) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de la etiqueta "gemma4", que lo situa en la familia Gemma 4 de Google. No se dispone de datos sobre el numero de capas, dimensiones de atencion, tipo de atencion (global, local o hibrida), ni sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) o decodificacion especulativa.

Lo que si documenta el repositorio es el proceso de cuantizacion: se ha aplicado EXL3 de exllamav3 mediante ezexl3 sobre el modelo base en bf16, generando revisiones a distintos niveles de bpw. El autor publica graficas de divergencia KL media, perplejidad y distribucion de KL por token frente a bpw, lo que permite evaluar la perdida de calidad de cada nivel de cuantizacion respecto al modelo original.

## Capacidades

- Generacion de texto en el modelo base; las capacidades concretas no estan detalladas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados en el repositorio).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia eficiente en memoria gracias a la cuantizacion EXL3 de 5,00 bpw, con calidad medida frente al bf16 mediante KL y perplejidad.

## Casos de uso

- Despliegue en una unica GPU de 24 GB: con 20,94 GiB de pesos, el modelo cabe en tarjetas como RTX 4090 o RTX 3090 dejando margen para el contexto KV, lo que permite servir un modelo de la familia Gemma 4 en hardware de consumo.
- Evaluacion de calidad de cuantizaciones: las graficas de KL y perplejidad por bpw permiten comparar las revisiones 2,50, 3,00, 3,50, 5,00 y 6,00 bpw y elegir el punto de equilibrio entre memoria y fidelidad al modelo base.
- Servidor de inferencia local con exllamav3: el formato EXL3 esta disenado para el motor exllamav3, adecuado para entornos de investigacion que necesitan baja latencia en GPU unica.
- Prototipado de aplicaciones de texto en estaciones de trabajo: al reducir el peso de 58,25 GiB a 20,94 GiB, se puede iterar sobre prompts y pipelines sin recurrir a hardware de centro de datos.
- Fine-tuning o experimentacion con adaptadores sobre el modelo base: el repositorio enlaza las revisiones cuantizadas y el modelo bf16, de modo que se puede usar el original para entrenar y la cuantizacion para inferir.
- Comparativas de cuantizacion en investigacion: la publicacion de metricas KL por token y perplejidad sirve como referencia metodologica para estudios sobre cuantizacion de modelos de la familia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye graficas de divergencia KL y perplejidad frente a bpw (archivos `qb_kld.png`, `qb_ppl.png`, `qb_kld_hist.png` y `qb_kld_hist_combined.png`), pero no se proporcionan valores numericos en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 20,94 GiB solo para los pesos en la revision 5,00 bpw; hay que sumar la cache KV y el overhead del runtime.
- Revisiones alternativas: 2,50 bpw (12,42 GiB), 3,00 bpw (14,12 GiB), 3,50 bpw (15,83 GiB) y 6,00 bpw (24,52 GiB).
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para la revision 5,00 bpw con contexto moderado; A100 40/80 GB o H100 para contextos largos o mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o superiores con la revision 5,00 bpw; las revisiones de 2,50 a 3,50 bpw amplian el margen para contexto.
- Opciones de despliegue: exllamav3 (formato nativo EXL3); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / bpw | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Glistening-Citrus-31B-exl3-5.00bpw | 11.244.155.116 | EXL3 5,00 bpw | 20,94 GiB | Apache 2.0 | Esta ficha |
| Glistening-Citrus-31B-exl3-3.00bpw | 11.244.155.116 | EXL3 3,00 bpw | 14,12 GiB | Apache 2.0 | Misma familia, menor huella |
| Glistening-Citrus-31B-exl3-6.00bpw | 11.244.155.116 | EXL3 6,00 bpw | 24,52 GiB | Apache 2.0 | Misma familia, mayor fidelidad |
| Vortex5/Glistening-Citrus-31B (bf16) | 11.244.155.116 | bf16 | 58,25 GiB | Apache 2.0 | Modelo base sin cuantizar |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 5,00 bpw introduce perdida de calidad respecto al bf16; el repositorio publica metricas KL y perplejidad, pero no valores numericos en el texto disponible.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en dominios concretos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Vortex5/Glistening-Citrus-31B y de la familia Gemma 4 subyacente.
- El formato EXL3 requiere exllamav3; no se indica compatibilidad con otros runtimes, lo que limita las opciones de despliegue.
- El repositorio tiene muy poca traccion (44 descargas, 1 like) y fue creado en diciembre de 2026; no hay validacion externa de la calidad de la cuantizacion.
- El nombre "31B" no coincide con los 11.244.155.116 parametros de los metadatos del Hub; conviene confirmar el tamano real antes de planificar recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-5.00bpw
- Modelo base: https://huggingface.co/Vortex5/Glistening-Citrus-31B
- Revision 2,50 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-2.50bpw
- Revision 3,00 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-3.00bpw
- Revision 3,50 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-3.50bpw
- Revision 6,00 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-6.00bpw
- exllamav3: https://github.com/turboderp-org/exllamav3
- ezexl3: https://github.com/UnstableLlama/ezexl3
