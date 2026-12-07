# SciTools/gemma

## Resumen

SciTools/gemma es un repositorio de redistribución de pesos del modelo Gemma 4 de Google en formato GGUF, publicado por SciTools para su uso dentro de Understand, su herramienta de análisis de código con asistencia de IA local. El repositorio no entrena ni modifica el modelo: copia sin alteraciones ficheros generados por Unsloth (variantes cuantizadas QAT y Q4_K_M) y los sirve mediante ullama, un servidor propio construido sobre llama.cpp. Está pensado para ejecución en local, sin dependencia de APIs en la nube.

El repositorio aloja tres ficheros: una variante Gemma 4 E4B con cuantización QAT UD-Q4_K_XL, una variante Gemma 4 12B en Q4_K_M y una versión anterior de E4B en Q4_K_M que se conserva por compatibilidad con instalaciones existentes. Según los metadatos de safetensors, el modelo asociado tiene 11.907.350.576 parámetros (aproximadamente 11,9 mil millones), lo que encaja con la variante de 12B. El tamaño total del repositorio es de 16,3 GB.

La relevancia de esta ficha es doble. Por un lado, documenta una vía práctica de despliegue local de la familia Gemma 4 en cuantizaciones de 4 bits, apta para equipos de desarrollo. Por otro, ilustra un patrón habitual en el ecosistema: repositorios de terceros que redistribuyen pesos bajo Apache 2.0 sin respaldo oficial del fabricante, algo que conviene verificar antes de integrarlos en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 de Google; no se detalla en la información proporcionada) |
| Parametros totales | 11.907.350.576 (según safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, GGUF QAT UD-Q4_K_XL (variante E4B) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como metadatos del modelo base; el repo distribuye GGUF) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF, DPO u otras) en la información proporcionada. La model card del repositorio es puramente logística: enumera ficheros, indica su procedencia y remite a la documentación de Understand para la selección de modelo. Cualquier detalle arquitectónico debe consultarse en la documentación oficial de Gemma 4 de Google, no en este repositorio.

Lo que sí puede afirmarse con rigor es el proceso de empaquetado. Los ficheros proceden de Unsloth, que aplica cuantización de 4 bits sobre los pesos originales; la variante E4B incluye una cuantización QAT (quantization-aware training), es decir, calibrada durante el entrenamiento para reducir la pérdida de calidad respecto a una cuantización post-hoc. La etiqueta imatrix del repositorio sugiere el uso de matrices de importancia para guiar la cuantización. SciTools copia estos ficheros sin modificarlos y los sirve con ullama sobre llama.cpp, lo que implica decodificación estándar en CPU/GPU sin optimizaciones propietarias adicionales.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como conversational y se integra en un asistente local dentro de Understand.
- Asistencia sobre código: el caso de uso declarado es el análisis y la comprensión de bases de código dentro de la herramienta de SciTools.
- Ejecución totalmente local: inferencia mediante llama.cpp, sin llamadas a servicios externos.
- Cuantización de 4 bits: permite desplegar un modelo de ~12B en hardware de consumo con requisitos de memoria moderados.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible indica integración con interfaces de tipo API compatible.
- Capacidades multimodales, tool calling, agentes, modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia a la comprensión de código en local: un equipo usa Understand con el fichero Gemma4-12B Q4_K_M para consultar y navegar una base de código sin enviar el código fuente a servidores externos, requisito habitual en entornos con propiedad intelectual sensible.
- Revisión de código en estaciones de trabajo sin GPU dedicada: la variante E4B con cuantización QAT reduce la huella de memoria y permite ejecutar el modelo en portátiles de desarrollo, manteniendo una calidad aceptable gracias al calibrado QAT.
- Entornos con requisitos de cumplimiento estricto: al ejecutarse íntegramente en local con llama.cpp, el flujo de datos no sale de la máquina, lo que simplifica el cumplimiento de normativas de protección de datos.
- Prototipado rápido de asistentes conversacionales: el formato GGUF se carga directamente en llama.cpp, Ollama o servidores compatibles, lo que permite montar una demo funcional en minutos sin infraestructura de GPU en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio incluye dos cuantizaciones distintas para E4B (QAT UD-Q4_K_XL y Q4_K_M), lo que permite medir en el mismo hardware la diferencia de calidad y velocidad entre ambas antes de fijar una versión.
- Integración en pipelines de documentación técnica: el modelo puede generar explicaciones de módulos y funciones a partir del código, alimentando documentación interna generada automáticamente.
- Despliegue en equipos con GPU de consumo: la cuantización de 4 bits de un modelo de ~12B encaja en GPUs con 8-12 GB de VRAM, lo que habilita su uso en workstations estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~12B en Q4_K_M, el peso de los ficheros ronda los 7-8 GB; se recomienda prever 10-12 GB de VRAM para margen de contexto y caché KV. La variante E4B en QAT Q4 es más ligera y puede ajustarse a 6-8 GB.
- GPU recomendadas: RTX 4090 (24 GB) para la variante 12B con contexto amplio; RTX 3090, RTX 4080 o RTX 4070 Ti para 12B en Q4; GPUs de 8 GB para E4B.
- Cabe en GPU de consumo: sí, en ambas variantes, con la salvedad de que el contexto largo incrementa el consumo de VRAM.
- Opciones de despliegue: llama.cpp (motor real del servidor ullama de SciTools), Ollama, servidores compatibles con endpoints; vLLM y TGI no están confirmados para este repositorio en la información disponible.
- Latencia y throughput: no disponibles. Dependen del hardware, de la cuantización y de la longitud de contexto; conviene medirlos en el equipo objetivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SciTools/gemma (Gemma 4 12B Q4_K_M) | ~11,9B | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face, redistribución de Unsloth |
| unsloth/gemma-4-12b-it-GGUF | ~11,9B (mismo modelo base) | no disponible | GGUF (varias) | Apache 2.0 | Hugging Face, origen de los ficheros |
| unsloth/gemma-4-E4B-it-qat-GGUF | no disponible | no disponible | GGUF QAT | Apache 2.0 | Hugging Face, origen de la variante E4B |
| SciTools/OnBoard (Gemma4-E2B) | no disponible | no disponible | GGUF | no disponible | Hugging Face, mismo publicador |

La comparativa relevante aquí no es frente a modelos de otros fabricantes, sino frente a los repositorios de origen: SciTools/gemma no aporta pesos nuevos, sino una selección curada y verificada de ficheros de Unsloth para un caso de uso concreto. Para comparaciones de rendimiento frente a otros modelos de tamaño similar, deben consultarse los benchmarks oficiales de Gemma 4, no disponibles en esta información.

## Limitaciones y advertencias

- Repositorio no oficial: SciTools redistribuye los pesos sin modificar y declara explícitamente que no está respaldado por Google. Para producción conviene valorar los repositorios oficiales o los de Unsloth.
- Sin datos de evaluación: no hay benchmarks, ni información sobre idiomas, contexto o arquitectura en la información proporcionada; no es posible validar la calidad del modelo a partir de este repositorio.
- Riesgo de alucinación: inherente a los modelos generativos; en asistencia sobre código puede producir explicaciones plausibles pero incorrectas, por lo que requiere verificación humana.
- Licencia Apache 2.0: permite uso comercial, pero se aplica al modelo base según la documentación de Google; conviene revisar los términos de Gemma 4 antes de redistribuir o integrar.
- Idiomas: no confirmados. No asumir un buen rendimiento en castellano sin evaluarlo previamente.
- Cuantización de 4 bits: introduce degradación de calidad respecto a los pesos originales, especialmente en tareas de razonamiento y en contextos largos.
- Sin mantenimiento garantizado: el repositorio conserva ficheros antiguos por compatibilidad; la selección recomendada puede cambiar y está documentada fuera de la model card.
- Fecha de creación futura en los metadatos (2026): conviene verificar la vigencia y procedencia de los ficheros antes de confiar en ellos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SciTools/gemma
- Origen de la variante 12B: https://huggingface.co/unsloth/gemma-4-12b-it-GGUF
- Origen de la variante E4B QAT: https://huggingface.co/unsloth/gemma-4-E4B-it-qat-GGUF
- Origen de la variante E4B Q4_K_M: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Repositorio Gemma4-E2B de SciTools: https://huggingface.co/SciTools/OnBoard
- Guía de selección de modelo de Understand: https://docs.scitools.com/help/ai/choose-a-local-llm.html
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
