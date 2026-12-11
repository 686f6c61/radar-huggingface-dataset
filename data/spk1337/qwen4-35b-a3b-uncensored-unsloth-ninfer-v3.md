# SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3

## Resumen

Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3 es una distribución cuantizada y "abliterated" del modelo Qwen4-35B-A3B, empaquetada por el usuario SPK1337 para su ejecución local mediante el runtime propietario NInfer v3 sobre GPUs Ada Lovelace (SM89), con especial foco en la RTX 4090. El modelo base declarado es synthetic0x/Qwen4-35B-A3B-Heretic, una variante "Heretic V2 DenseOnly" que elimina los mecanismos de rechazo del modelo original. La arquitectura es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un equilibrio entre capacidad y coste de inferencia.

El paquete incluye cuantizaciones dinámicas de Unsloth (UD-IQ3_S y UD-IQ4_XS), decodificación especulativa nativa mediante MTP (multi-token prediction) y DFlash2 en Q8_0, además de una tabla Engram externa (IQ4_NL o Q8_0) para búsqueda de contexto. Se distribuye en formato `.ninfer`, no en GGUF ni safetensors, por lo que requiere el runtime NInfer para funcionar. Ofrece una API compatible con OpenAI y soporte declarado de contexto largo (hasta 204.800 posiciones probadas) y visión.

Es relevante ahora porque ejemplifica una tendencia creciente: modelos abiertos "sin censura" empaquetados con runtimes especializados para hardware de consumo, con decodificación especulativa y tablas de contexto externas que reducen el coste de ventanas largas en una única RTX 4090. La licencia es Apache 2.0, aunque el formato y el runtime condicionan fuertemente su portabilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), variante Heretic V2 DenseOnly |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | Aproximadamente 3.000 millones por token (3B) |
| Longitud de contexto | 204.800 posiciones probadas (contexto de prueba declarado) |
| Tipos de cuantización | UD-IQ3_S (dinámica), UD-IQ4_XS (dinámica); MTP en Q5_K o Q8_0; DFlash2 en Q8_0; Engram en IQ4_NL o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (runtime NInfer v3); no GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 35B parámetros totales y unos 3B activos por token, sobre el que se ha aplicado la actualización de pesos "Heretic V2 DenseOnly", orientada a eliminar comportamientos de rechazo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada; esos detalles corresponden al modelo base original de Qwen y no se documentan en esta ficha.

La innovación técnica principal está en el empaquetado y la inferencia: cuantización dinámica de Unsloth con precisión mixta por tensor (no un ancho de bits uniforme), decodificación especulativa nativa mediante MTP (multi-token prediction) y DFlash2 en Q8_0, y una tabla Engram externa que actúa como estructura de búsqueda de contexto compartida entre variantes. El runtime NInfer v3 incluye kernels específicos para SM89 (Ada Lovelace) y una API compatible con OpenAI. La model card indica que no se requiere "desbloqueo" de GPU: las GPUs estándar mantienen las rutas de kernel normales.

## Capacidades

- Generación de texto y razonamiento general en un modelo MoE de 35B con 3B activos.
- Programación y "agentic coding": las etiquetas del modelo incluyen coding, agentic-coding y qwen-code.
- Uso de herramientas y function calling a través de la API compatible con OpenAI del runtime NInfer.
- Razonamiento multi-paso y flujos de agente, apoyados por contexto largo y decodificación especulativa.
- Visión: la model card declara "Vision" incluida en las tres variantes de pesos.
- Contexto largo: hasta 204.800 posiciones probadas según la model card.
- Modo "uncensored"/abliterated: pesos modificados para reducir rechazos.
- Capacidades multilingües: no disponible (los idiomas no se especifican).
- Decodificación especulativa nativa (MTP + DFlash2) para acelerar la generación.

## Casos de uso

- Asistencia de programación local: el modelo puede integrarse en un IDE o CLI mediante la API compatible con OpenAI del runtime NInfer, aprovechando sus 3B parámetros activos para mantener latencia baja en una RTX 4090 y su contexto de hasta 204.800 posiciones para repositorios grandes.
- Agentes de código multi-paso: con soporte de tool calling y contexto largo, puede orquestar tareas como leer archivos, ejecutar tests y aplicar parches en pipelines de CI/CD locales, sin depender de la nube.
- Procesamiento de documentos extensos: la tabla Engram y el contexto probado de 204.800 posiciones permiten resumir o consultar contratos, informes o bases de código completas en una sola pasada.
- Análisis de imágenes en flujo local: la inclusión de visión permite describir capturas, diagramas o interfaces y generar texto asociado, útil en herramientas de accesibilidad o documentación técnica.
- Experimentación en investigación sobre alineación y censura: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando respuestas frente al modelo base.
- Despliegue en estación de trabajo con una sola GPU: para equipos con RTX 4090 (24 GB) que necesitan un modelo de 35B MoE con cuantización IQ4_XS (21,96 GB de pesos) y Engram en IQ4_NL (11,52 GB), repartiendo pesos y tabla entre VRAM y RAM.
- Generación de código y texto en entornos sin conectividad: al ejecutarse íntegramente en local con NInfer, encaja en escenarios con requisitos de privacidad o aislamiento de red.

## Benchmarks y rendimiento

La model card reporta una prueba de perplejidad sobre un corpus rápido: 5,3573 para IQ4_XS frente a 5,4397 para IQ3_S (aproximadamente un 1,5 % menor para IQ4_XS). No se presentan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

| Métrica | Resultado | Contexto |
|---|---|---|
| Perplejidad (corpus rápido) | 5,3573 (IQ4_XS) | Comparado con 5,4397 (IQ3_S) |
| Throughput a 200K (prefill) | 8.669,8 tok/s (mediana) | RTX 4090, Windows CUDA 13.4, NInfer v0.1.20, corpus C++/CUDA de longitud fija con DFlash2 y búsqueda de contexto |
| Throughput a 200K (decode) | 531,3 tok/s (mediana) | Misma prueba; la model card advierte que no garantiza throughput de agente |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: los pesos UD-IQ4_XS ocupan 21,96 GB en disco y la tabla Engram IQ4_NL 11,52 GB; la variante UD-IQ3_S ocupa 19,73 GB. Los tamaños son en GB decimales en disco, no consumo de VRAM.
- GPU recomendada: RTX 4090 (SM89, Ada Lovelace), objetivo explícito del runtime; también se mencionan rutas de kernel estándar para GPUs sin desbloqueo.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB con cuantización IQ4_XS o IQ3_S, aunque la tabla Engram puede requerir reparto con RAM del sistema (la Engram Q8_0 añade 10,24 GB de almacenamiento y una demanda de RAM aproximadamente equivalente cuando está residente).
- Opciones de despliegue: runtime NInfer v3 (Windows y Linux, CUDA), con API compatible con OpenAI. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, dado el formato `.ninfer`.
- Latencia y throughput: 8.669,8 tok/s de prefill y 531,3 tok/s de decode a 200K posiciones en la prueba declarada sobre RTX 4090 con NInfer v0.1.20; no se ofrecen cifras para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3 | 35B totales, ~3B activos | 204.800 posiciones probadas | Apache 2.0 | `.ninfer`, runtime NInfer, RTX 4090 |
| synthetic0x/Qwen4-35B-A3B-Heretic (modelo base) | 35B totales, ~3B activos | no disponible | Apache 2.0 | no disponible en la información |
| Modelos Qwen4-35B-A3B estándar | 35B totales, ~3B activos | no disponible | no disponible | safetensors/GGUF habituales (no confirmado) |

La comparación con alternativas de la misma categoría no está disponible con datos verificables en la información proporcionada; solo se conoce el modelo base declarado. No se inventan cifras de rendimiento comparado.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: los pesos han sido modificados para reducir rechazos, lo que puede producir contenido inapropiado, inseguro o sesgado; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de tasas de alucinación.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe más allá de lo que herede del modelo base.
- Formato propietario: los pesos `.ninfer` solo funcionan con el runtime NInfer v3, lo que limita la portabilidad frente a GGUF o safetensors y ata el despliegue a un proyecto de terceros.
- Dependencia de hardware: el rendimiento declarado se ha medido en RTX 4090 con Windows y CUDA 13.4; no hay datos para otras GPUs ni para Linux.
- Las cifras de throughput corresponden a un corpus sintético de C++/CUDA y la propia model card advierte que no garantizan el rendimiento en cargas de agente reales.
- La sustitución de la tabla Engram puede provocar advertencias de compatibilidad, ya que una geometría y constantes de hash coincidentes no implican valores cuantizados idénticos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del runtime NInfer, que se distribuye por separado.
- Fecha de creación declarada (2026-12-05): verificar la vigencia y el soporte del runtime antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3
- Runtime y código fuente: https://github.com/spk-c/ninfer-all-rtx4090
- Última versión estable: https://github.com/spk-c/ninfer-all-rtx4090/releases/latest
- Sitio web: https://spk-c.github.io/ninfer-all-rtx4090/
- Guía de instalación: https://spk-c.github.io/ninfer-all-rtx4090/qwen4.html
- Benchmarks completos: https://github.com/spk-c/ninfer-all-rtx4090/blob/master/docs/performance/rtx4090-v020-qwen4-q8-device-2026-12-08.md
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Tabla Engram (conversión de WaveCut): https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3/tree/92204f96be61cf515011bebe002f70685f4e0f5c
