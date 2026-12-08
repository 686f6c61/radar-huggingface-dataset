# SPK1337/Qwen4-35B-A3B-Uncensored-UD-IQ3_S-NInfer-v3

## Resumen

Qwen4-35B-A3B-Uncensored-UD-IQ3_S-NInfer-v3 es un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de la familia Qwen4, concretamente de la variante Qwen4-35B-A3B. Lo publica el usuario SPK1337 como una compilación cuantizada y "abliterated" (sin censura) orientada a inferencia local en GPU de consumo, específicamente la RTX 4090. El modelo parte del checkpoint synthetic0x/Qwen4-35B-A3B-Heretic y aplica la actualización Heretic V2 (DenseOnly) antes de la cuantización, dando como resultado dos builds en formato propietario `.ninfer`: UD-IQ3_S (19,73 GB) y UD-IQ4_XS (21,96 GB).

El objetivo del modelo es ofrecer inferencia local de contexto largo, generación de código, razonamiento agéntico y capacidades multimodales (visión) en una sola GPU de 24 GB, mediante el runtime NInfer-all para RTX 4090. Incorpora decodificación especulativa nativa (DFlash2 con MTP), una tabla Engram compartida para compresión de vocabulario y soporte de visión integrado. El contexto configurado alcanza las 204.800 posiciones.

Es relevante porque demuestra un flujo de trabajo de cuantización mixta (expertos en host, atención en GPU) que permite ejecutar un MoE de 35B parámetros totales con unos 3B activos en hardware de consumo, con un rendimiento medido de 288,8 tok/s en modo híbrido y 339,1 tok/s en dispositivo sobre una mezcla de ocho peticiones. La licencia es mixta por componentes ("mixed-component-licensing"), lo que exige revisión legal antes de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base Qwen4-35B-A3B, con decodificación especulativa MTP/DFlash2 y visión |
| Parámetros totales | 35B (aproximado, según nombre del modelo; no confirmado en la información) |
| Parámetros activos | 3B (aproximado, según nombre del modelo; no confirmado en la información) |
| Longitud de contexto | 204.800 posiciones configuradas |
| Tipos de cuantización | UD-IQ3_S (19,73 GB) y UD-IQ4_XS (21,96 GB); tabla Engram compartida en IQ4_NL (11,52 GB); KV cache INT8 |
| Idiomas soportados | no disponible |
| Licencia | mixed-component-licensing (licencia "other"; requiere revisión de componentes) |
| Formato de pesos | `.ninfer` nativo (no es GGUF ni checkpoint de Transformers); requiere runtime NInfer |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen4 con 35B parámetros totales y aproximadamente 3B activos por token, según la nomenclatura A3B. Sobre esa base se aplicó la actualización Heretic V2 DenseOnly y un proceso de "abliteration" (eliminación de rechazos) que da lugar a la variante sin censura. La cuantización la realiza Unsloth en formatos UD-IQ3_S y UD-IQ4_XS, y ambas builds incluyen MTP (multi-token prediction) nativo, DFlash2 en Q8_0 y visión, sin necesidad de LoRA separada.

El runtime NInfer introduce varias innovaciones técnicas: decodificación especulativa DFlash2 con 6 tokens de borrador y umbral mínimo de probabilidad 0,6; una tabla Engram compartida en IQ4_NL que se reutiliza entre ambas variantes; gestión de residencia de expertos con offload a memoria host (12-13 GB de caché de expertos); KV cache en INT8 con hasta 32.768 posiciones residentes; y perfilado de dispositivo automático con CUDA graphs. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento de propósito general, con modo de razonamiento configurable (`--default-reasoning-effort xhigh`).
- Generación de código y codificación agéntica (etiquetas del modelo: coding, agentic-coding, qwen-code).
- Capacidades multimodales de visión, con residencia configurable y fusión de hasta 1024 tokens de imagen.
- Soporte de contexto largo: hasta 204.800 posiciones configuradas, con pruebas que alcanzan 200.000 tokens de entrada reales.
- Decodificación especulativa nativa (MTP y DFlash2) para acelerar la generación.
- Salida estructurada (`--structured-output`) para integración con pipelines que requieren JSON u otros formatos.
- Servicio de API compatible con OpenAI en Windows y Linux.
- Modelo "uncensored" / abliterated: no aplica rechazos de contenido por alineación.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información, aunque la orientación agéntica y la API compatible con OpenAI lo sugieren; se indica como no confirmado.

## Casos de uso

- Asistencia de código en local: el modelo puede integrarse en un editor o IDE mediante la API compatible con OpenAI, generando y completando código sin enviar datos a la nube, gracias a sus 204.800 posiciones de contexto para repositorios completos.
- Codificación agéntica multi-paso: con contexto largo y salida estructurada, puede orquestar tareas de varios pasos (leer ficheros, proponer parches, ejecutar comandos) en un bucle agéntico local.
- Análisis de documentos extensos: la ventana de 200.000 tokens permite procesar informes, libros o bases de código completas en una sola pasada, útil para resumen y extracción de información.
- Procesamiento de imágenes y documentos escaneados: la capacidad de visión con hasta 1024 tokens fusionados permite transcribir y razonar sobre capturas, diagramas o páginas escaneadas.
- Prototipado e investigación sin restricciones de contenido: la variante abliterated resulta adecuada para experimentos de seguridad, red-teaming y estudios de alineación donde se necesita un modelo sin rechazos.
- Inferencia local en estación de trabajo con RTX 4090: desarrolladores que quieren un MoE de 35B con rendimiento de 288-339 tok/s en una sola GPU de 24 GB, con offload de expertos a RAM del sistema.
- Generación de código en producción con CI/CD: la API local y la salida estructurada permiten integrar el modelo en pipelines de revisión automática o generación de tests, siempre que la licencia lo permita.

## Benchmarks y rendimiento

| Métrica | Resultado | Contexto |
|---|---|---|
| HumanEval (subconjunto, upstream Heretic V2) | 87,5% | Evaluación del modelo base Heretic V2 |
| Throughput híbrido (IQ4_XS, RTX 4090) | 288,8 tok/s | Mezcla local de ocho peticiones, build V2 |
| Throughput en dispositivo (IQ4_XS, RTX 4090) | 339,1 tok/s | Misma mezcla de ocho peticiones |
| Contexto real probado | 200.000 tokens de entrada | Smoke test local IQ4_XS V2 |

No se han publicado en la información disponible resultados de MMLU, GSM8K u otros benchmarks estándar para esta build cuantizada concreta. Los datos de HumanEval corresponden al modelo upstream Heretic V2, no a una evaluación independiente de esta cuantización.

## Requisitos de hardware

- VRAM estimada: RTX 4090 de 24 GB como hardware objetivo; el modelo IQ3_S ocupa 19,73 GB y el IQ4_XS 21,96 GB, más la tabla Engram compartida de 11,52 GB (con residencia en RAM configurable).
- RAM del sistema: 64 GB recomendados; los pesos de expertos se descargan a memoria host (caché de 12-13 GB).
- Almacenamiento: SSD, dado el tamaño del repositorio (94,9 GB) y las descargas de 31-33 GB por build más la tabla Engram.
- GPU recomendadas: RTX 4090 (SM89, Ada Lovelace) como plataforma validada. Otras GPU no están confirmadas; el runtime está optimizado para sm89.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB con offload de expertos a RAM.
- Opciones de despliegue: runtime NInfer (npm `ninfer-rtx4090` o pip `ninfer-rtx4090`), con servidor `ninfer-serve` y API compatible con OpenAI. No compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` es propietario.
- Latencia y throughput: 288,8 tok/s en modo híbrido y 339,1 tok/s en dispositivo sobre una mezcla de ocho peticiones en RTX 4090 (build IQ4_XS V2).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-UD-IQ3_S-NInfer-v3 (este) | 35B totales / ~3B activos | 204.800 | mixed-component-licensing | `.ninfer` (NInfer) | Abliterated, visión, MTP/DFlash2, RTX 4090 |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | safetensors / Transformers | Modelo original sin cuantizar ni abliterar |
| synthetic0x/Qwen4-35B-A3B-Heretic (base directo) | 35B totales / ~3B activos | no disponible | no disponible | safetensors | Variante Heretic sin la actualización V2 ni cuantización NInfer |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes (por ejemplo, otros MoE de 30-40B) en términos de benchmarks, ya que no se han publicado resultados comparativos en la información disponible.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de rechazos implica que puede generar contenido dañino, ofensivo o inexacto sin filtros; no es adecuado para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación: como todo modelo de lenguaje, puede inventar hechos, especialmente en contextos largos; no se han publicado evaluaciones de factualidad.
- Idiomas soportados: no disponible; no se confirma el rendimiento multilingüe.
- Licencia mixta por componentes ("mixed-component-licensing"): requiere revisión legal de cada componente (base Qwen4, Heretic, Unsloth, runtime NInfer) antes de uso comercial; la etiqueta "other" no aclara los términos.
- Formato propietario `.ninfer`: solo funciona con el runtime NInfer; no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita la integración y crea dependencia de un único proyecto.
- Hardware restringido: validado únicamente en RTX 4090 (sm89); otras GPU pueden requerir ajustes de caché y no están confirmadas.
- Contexto efectivo: aunque se configuran 204.800 posiciones, el rendimiento y la calidad más allá de 32K no están evaluados de forma independiente; se recomienda empezar en 32K en hardware no familiar.
- Sin datos de benchmarks estándar (MMLU, GSM8K) para esta cuantización concreta; el 87,5% de HumanEval corresponde al upstream Heretic V2.
- Fecha de creación futura (2026-12-05) en los metadatos, lo que puede indicar inconsistencias en el registro.

## Enlaces

- Hugging Face: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-UD-IQ3_S-NInfer-v3
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Repositorio GitHub NInfer-all RTX 4090: https://github.com/spk-c/ninfer-all-rtx4090
- Sitio del proyecto: https://spk-c.github.io/ninfer-all-rtx4090/
- Guía de configuración Qwen4: https://spk-c.github.io/ninfer-all-rtx4090/qwen4.html
- Release estable v0.1.15: https://github.com/spk-c/ninfer-all-rtx4090/releases/tag/rtx4090-v0.1.15
- Evidencia de benchmarks V2: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3/blob/main/BENCHMARKS-V2.md
- Checksums SHA256: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3/blob/main/SHA256SUMS
- Paquete npm: https://www.npmjs.com/package/ninfer-rtx4090
- Paquete PyPI: https://pypi.org/project/ninfer-rtx4090/
- Guía de gestores de paquetes: https://github.com/spk-c/ninfer-all-rtx4090/blob/master/docs/package-managers.md
