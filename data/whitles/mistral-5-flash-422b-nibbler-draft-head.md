# Whitles/Mistral-5-Flash-422B-Nibbler-draft-head

## Resumen
Whitles/Mistral-5-Flash-422B-Nibbler-draft-head es un cabezal draft (bloque MTP) entrenado para acelerar la decodificacion especulativa de NemoChonk-Flash-422B-A24B-Preview de Mistral. No es un modelo completo: contiene 15 tensores del bloque draft y requiere los pesos del modelo base para funcionar. Fue publicado el 26 de diciembre de 2026 y pertenece al ecosistema de Mistral 5.

El modelo resuelve un problema concreto de inferencia: mejorar la tasa de aceptacion de tokens propuestos en decodificacion especulativa sin alterar el resultado final. Segun la model card, en una DGX Spark (GB10) con 5 drafts por ronda y temperatura 0.6, pasa de 42.4 a 43.2 tokens/s (+1.8 %, IC 95 %: +0.8 a +2.8) y de 2.57 a 2.63 tokens por ronda (+2.4 %), manteniendo identicos los 31 textos generados.

Es relevante para desarrolladores que despliegan el modelo base en hardware de gama Spark/GB10 con el motor Nibbler-GB10, donde el cuello de botella es la memoria y la velocidad de decodificacion. El modelo base asociado tiene 422B parametros totales y 24B activos (MoE, segun el nombre), aunque no hay datos detallados de contexto o cuantizacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque MTP (multi-token prediction) de decodificacion especulativa; transformer MoE subyacente (base: NemoChonk-Flash-422B-A24B-Preview) |
| Parametros totales | 15 tensores del bloque draft (el modelo base tiene 422B parametros segun su nombre) |
| Parametros activos | 24B activos en el modelo base (segun nombre A24B); no disponible para el draft head |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 para los pesos del draft head; el modelo base se ejecuta con pesos redondeados a NVFP4 en el forward pass |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (otra) |
| Formato de pesos | Formato propietario del motor Nibbler (`NMTP1\0\0\0`, cabecera u32, nombres, dimensiones y valores BF16); no es safetensors ni GGUF |

## Arquitectura y entrenamiento
El artefacto contiene unicamente el bloque MTP (draft) del modelo base, excluyendo sus expertos, router e indexer. El bloque se entreno con cadenas de cinco drafts, redondeando los pesos a NVFP4 en el forward pass para replicar las condiciones reales del motor Nibbler-GB10. Se uso AdamW con learning rate de 3e-6 y promediado de pesos (weight averaging).

Los datos de entrenamiento son salidas generadas por el propio modelo base en tareas de programacion y de agentes, usando sus propios hidden states como entrada. Se reservo uno de cada seis textos como conjunto de validacion. El modelo principal no fue modificado. La innovacion tecnica es la especializacion del cabezal draft para maximizar la aceptacion de tokens en el motor especifico (MTP + decodificacion especulativa), con un protocolo de evaluacion sobre 31 respuestas y 12,225 tokens en sesiones de codigo no vistas durante el entrenamiento.

## Capacidades
- Decodificacion especulativa para el modelo base Mistral NemoChonk-Flash-422B-A24B-Preview: propone tokens que el modelo principal verifica.
- Multi-token prediction (MTP) con cadenas de cinco drafts por ronda.
- Aceleracion de inferencia en una DGX Spark (GB10) con el motor Nibbler-GB10.
- No genera texto de forma autonoma: requiere siempre los pesos del modelo base.
- No soporta tool calling, agentes ni vision por si mismo; esas capacidades residen en el modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso
- Servicio de codigo asistido en produccion sobre DGX Spark: el draft head acelera la decodificacion del modelo base en sesiones de programacion, el escenario exacto donde se midio el +1.8 % de throughput.
- Agentes de programacion multi-paso: al reducir el coste por token generado en cadenas de cinco drafts, se abaratan ciclos largos de razonamiento y edicion de codigo.
- Despliegue en hardware de un solo nodo con memoria limitada: permite ejecutar el modelo de 422B en un DGX Spark con NVFP4 y decodificacion especulativa.
- Evaluacion comparativa de cabezales draft: sirve como referencia para medir tasas de aceptacion y tokens por ronda frente al cabezal original de la release.
- Pipelines internos de CI sobre sesiones de codigo: el modelo mantiene identicas las salidas (31 de 31 textos iguales), por lo que es seguro para tareas donde no se toleran cambios en las respuestas.
- Investigacion en decodificacion especulativa: el artefacto es un caso reproducible de entrenamiento de MTP con redondeo NVFP4 en el forward pass.

## Benchmarks y rendimiento
Resultados publicados en la model card, medidos en una DGX Spark (GB10), cinco drafts por ronda, temperatura 0.6, sobre 31 respuestas y 12,225 tokens en sesiones de codigo no vistas:

| Cabezal draft | Tokens/s | Tokens por ronda |
|---|---:|---:|
| Cabezal de la release | 42.4 | 2.57 |
| Este cabezal | 43.2 (+1.8 %, IC 95 %: +0.8 a +2.8) | 2.63 (+2.4 %, IC 95 %: +1.3 a +3.4) |

La model card indica que los 31 textos son identicos con ambos cabezales. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware
- VRAM para inferencia: no disponible de forma especifica para el draft head; el modelo base de 422B con 24B activos requiere cuantizacion NVFP4 y se ejecuta en una DGX Spark (GB10).
- GPU recomendadas: DGX Spark con GPU GB10 es el hardware de referencia; no hay datos para A100, H100 o RTX 4090.
- GPU consumer: no se especifica compatibilidad; el diseno apunta a DGX Spark.
- Opciones de despliegue: motor Nibbler-GB10 (rama `mistral-5-flash`), cargando el cabezal con `NIBBLER_NANO_MTP_WEIGHTS=/path/to/mtp-head.bin`. El formato de pesos es propio del motor, por lo que no es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion.
- Latencia y throughput: 43.2 tokens/s con la configuracion descrita en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Draft head de la release (Mistral) | 15 tensores | no disponible | 42.4 tokens/s, 2.57 tokens/ronda | mistral-5-ecosystem-open-weight-license | incluido con el modelo base |
| Este draft head (Whitles) | 15 tensores | no disponible | 43.2 tokens/s, 2.63 tokens/ronda | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | modelo base, no comparable como draft | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se han identificado otros cabezales draft comparables en la informacion proporcionada.

## Limitaciones y advertencias
- No es un modelo completo: sin los pesos de Mistral NemoChonk-Flash-422B-A24B-Preview no puede ejecutarse.
- La mejora medida es pequena (+1.8 % en tokens/s, +2.4 % en tokens por ronda) y se obtuvo solo en tareas de codigo; la model card advierte que la ganancia es limitada y no garantiza extrapolacion a otros dominios.
- Formato de pesos propietario del motor Nibbler (`NMTP1`): no sirve con vLLM, llama.cpp, Ollama ni TGI sin conversion.
- Depende de una revision concreta del motor (rama `mistral-5-flash` de Nibbler-GB10); cambios en el motor pueden invalidar la integracion.
- Licencia `mistral-5-ecosystem-open-weight-license`: hay que revisar `LICENSE.md` para restricciones de uso comercial antes de produccion.
- Idiomas, sesgos y riesgo de alucinacion no disponibles en la informacion proporcionada; heredados del modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la publicacion, por lo que no cuenta con validacion comunitaria.
- No se pudo verificar la integridad SHA-256 por parte del editor; la model card proporciona el hash `15909612fa9e0e1e5211fbed01601dc74ebadd12f1264ea821c5985ee1e38fb0`.

## Enlaces
- Hugging Face: https://huggingface.co/Whitles/Mistral-5-Flash-422B-Nibbler-draft-head
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Motor Nibbler-GB10: https://github.com/WhiteWh/Nibbler-GB10
- Licencia: LICENSE.md en el repositorio de Hugging Face
