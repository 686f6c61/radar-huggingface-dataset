# WaveCut/Qwen4-35B-A3B-DMTP-NInfer-all

## Resumen

Qwen4-35B-A3B-DMTP-NInfer-all es un modelo borrador (*draft model*) en BF16 de 684,5 MiB publicado por WaveCut, diseñado para acelerar la inferencia de Qwen4-35B-A3B mediante decodificación especulativa con el motor NInfer-all, un fork de NInfer mantenido por el mismo autor. No es un modelo generativo autónomo: actúa como superposición (*overlay*) que propone hasta siete tokens por ronda de decodificación, que el modelo objetivo verifica antes de incorporarlos al historial.

El artefacto se apoya en el bloque MTP nativo del modelo objetivo, que propone el primer token; a partir de ese token, el estado oculto que lo predijo, el último token emitido y características del objetivo, el borrador predice hasta seis tokens adicionales en paralelo. El objetivo verifica la cadena y solo los tokens aceptados entran en la secuencia comprometida. El modelo base declarado es Piggy12/Qwen4-35B-A3B-dmtp y la licencia es Apache 2.0.

Su relevancia es acotada pero concreta: permite reducir la latencia de generación en continuaciones predecibles (JSON estructurado, traducciones largas) sin cambiar el archivo del modelo objetivo ni la tabla de n-gramas. Requiere una compilación de NInfer-all con soporte DMTP, que no está incluido en la release pública del 13 de diciembre de 2026 (2026-12-13.5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificación especulativa (DMTP) sobre Qwen4-35B-A3B; el objetivo es un transformer de 40 capas con cuatro flujos y bloque MTP nativo |
| Parametros totales | No disponible (pesos en BF16 de 684,5 MiB) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 262.144 posiciones, sujeto a memoria disponible |
| Tipos de cuantizacion | BF16 (único formato publicado para este borrador) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer, versión v3) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa que se acopla al bloque MTP nativo de Qwen4-35B-A3B. El flujo de trabajo es el siguiente: el bloque MTP del objetivo propone el primer token; el borrador consume ese token, el estado oculto que lo produjo, el último token emitido y características extraídas del objetivo para predecir en paralelo hasta seis tokens adicionales. El objetivo verifica la cadena completa y solo los tokens aceptados, junto con la salida propia del objetivo, pasan al historial comprometido.

La configuración soportada exige un objetivo Qwen4-35B-A3B de cuatro flujos, 40 capas, vocabulario de 248.320 tokens, MTP nativo, embeddings en dispositivo y cabeza de salida completa. La entrada es texto en una sola GPU, sin visión, sin adaptadores de bucle y sin *copy drafting*. La longitud de borrador configurable va de `--draft-tokens 2` a `7` (incluido el primer token), con valor por defecto 7. La concurrencia admite hasta 8 ranuras: con dos peticiones activas se pueden obtener hasta 3 borradores cada una; con tres o cuatro solo se obtiene el token MTP; con cinco o más el motor decodifica de forma normal. No se han publicado datos sobre el conjunto de entrenamiento, el número de tokens vistos ni si hubo ajuste fino con RLHF o DPO.

## Capacidades

- Propuesta de hasta siete tokens por ronda de decodificación especulativa (el primero por el bloque MTP del objetivo, hasta seis adicionales por el borrador).
- Verificación de la cadena de tokens por parte del modelo objetivo antes de comprometer el historial.
- Compatibilidad con el archivo del modelo objetivo y la tabla de n-gramas existentes, sin necesidad de reemplazarlos.
- Funcionamiento con cuantización int8 de KV cache (`--kv-dtype int8`) y chunking de prefill (`--prefill-chunk 512`).
- No genera texto de forma autónoma: es un artefacto auxiliar de inferencia.
- Sin soporte de visión, adaptadores de bucle ni *copy drafting* en la configuración soportada.
- Sin capacidades de tool calling, agentes, razonamiento multilingüe ni modo de pensamiento propias; estas dependen del modelo objetivo Qwen4-35B-A3B.

## Casos de uso

- Servido de baja latencia para JSON estructurado: en continuaciones muy predecibles como salidas JSON, el borrador propone hasta siete tokens por ronda y el objetivo los verifica, reduciendo el número de pasos de decodificación necesarios para completar una respuesta.
- Traducción de textos largos: las traducciones presentan alta predecibilidad local, escenario en el que el autor recomienda probar DMTP frente al MTP nativo y medir la tasa de aceptación en los propios prompts.
- Despliegue en una sola GPU con un slot de petición: la configuración de ejemplo usa `--max-concurrency 1` con `--max-context 8192`, adecuada para servicios de un solo usuario o evaluación comparativa.
- Evaluación comparativa de modos de decodificación: permite alternar entre `--spec dmtp`, `--spec mtp --draft-tokens 2` y `--spec none` manteniendo el resto de ajustes, para medir el impacto del borrador en latencia y throughput.
- Generación de código con alta estructura repetitiva: continuaciones de código con patrones predecibles pueden beneficiarse de la propuesta paralela, siempre que el objetivo acepte suficientes tokens para compensar el coste extra de cómputo.
- Integración en pipelines de inferencia con NInfer-all: el artefacto se descarga junto al objetivo cuantizado UD-IQ4_XS y la tabla de n-gramas BF16, y se arranca con `ninfer-serve` en el mismo host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones realizadas en Linux con una GeForce RTX 4090 de 24 GB a 450 W, CUDA 12.9.2 y perfil de dispositivo calibrado, pero el texto de la información proporcionada se interrumpe antes de incluir las cifras.

## Requisitos de hardware

- VRAM estimada: 684,5 MiB para los pesos del borrador, más 80 MiB de KV de borrador por secuencia a 32.768 posiciones, más instantáneas y espacio de trabajo.
- GPU recomendadas: el autor reporta mediciones en GeForce RTX 4090 de 24 GB a 450 W con CUDA 12.9.2; no se especifican otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, el borrador ocupa menos de 1 GiB en BF16, pero el modelo objetivo Qwen4-35B-A3B debe residir en la misma GPU, por lo que el requisito real depende del objetivo cuantizado (el ejemplo usa UD-IQ4_XS en una sola GPU).
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer), disponible en releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. No hay soporte en vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput estimados: no disponibles. La model card indica que un borrador más largo solo compensa si el objetivo acepta suficientes tokens para amortizar el cómputo extra, y recomienda comparar ambos modos en los prompts propios.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Motor | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DMTP-NInfer-all | Borrador DMTP sobre Qwen4-35B-A3B | 684,5 MiB BF16 | Hasta 262.144 posiciones | Apache 2.0 | NInfer-all | Hugging Face, 48 descargas |
| MTP nativo de Qwen4-35B-A3B | Borrador integrado en el objetivo | Incluido en el objetivo | El del objetivo | La del objetivo | NInfer-all (`--spec mtp --draft-tokens 2`) | Incluido en el archivo del objetivo |
| Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all | Modelo objetivo cuantizado | No disponible | Hasta 262.144 posiciones | Apache 2.0 | NInfer-all | Hugging Face |
| Qwen4-35B-A3B-ngram-table-NInfer-all | Tabla de n-gramas BF16 | No disponible | No aplica | Apache 2.0 | NInfer-all | Hugging Face |

No se dispone de datos de rendimiento comparativo entre DMTP y MTP nativo en la información proporcionada.

## Limitaciones y advertencias

- El artefacto no puede generar texto por sí solo; requiere el modelo objetivo Qwen4-35B-A3B y la tabla de n-gramas.
- El soporte DMTP solo está probado en una compilación de desarrollo. La release pública de NInfer-all del 13 de diciembre de 2026 (2026-12-13.5) no lo incluye; hay que comprobar `ninfer-serve --help` y buscar `dmtp` bajo `--spec`. Si no aparece, debe usarse MTP nativo.
- El NInfer upstream no soporta este artefacto; solo funciona con el fork NInfer-all.
- La longitud de borrador por defecto (7) puede degradar el rendimiento si el objetivo no acepta suficientes tokens; el autor recomienda MTP nativo para conversaciones cortas y DMTP para continuaciones predecibles.
- La concurrencia reduce la longitud de borrador: con tres o cuatro peticiones activas solo se obtiene el token MTP, y con cinco o más se decodifica de forma normal.
- La configuración soportada exige texto en una sola GPU, sin visión, sin adaptadores de bucle y sin *copy drafting*.
- El contexto máximo de 262.144 posiciones está sujeto a memoria disponible; el ejemplo de arranque usa `--max-context 8192`.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados porque el borrador delega la generación en el modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero el ecosistema de ejecución (NInfer-all) es un fork mantenido por un único autor que declara buscar patrocinadores para costear las GPU; conviene evaluar el riesgo de mantenimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-DMTP-NInfer-all
- Modelo base: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Modelo objetivo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo cuantizado UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Tabla de n-gramas BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
- Paper referenciado en tags: arXiv:2611.37561
