# semihbceylan/SBC-Bilge-9B-GGUF

## Resumen

SBC-Bilge-9B-GGUF es una cuantización en formato GGUF del modelo BILGEM-AI/Bilge-9B-base, publicada por el usuario semihbceylan. El modelo base es un transformer denso de aproximadamente 9.030 millones de parámetros (9B) desarrollado por BILGEM-AI, orientado a la generación de texto en turco e inglés. Esta versión GGUF está pensada para su uso con llama.cpp y runtimes compatibles, lo que facilita el despliegue en hardware de consumo y en entornos sin GPUs de datacenter.

La relevancia de esta ficha radica en que se trata de una cuantización comunitaria de un modelo base relativamente reciente, con licencia propia (bilge-community-1.0) y acceso restringido. El repositorio ocupa 15,1 GB, lo que sugiere la presencia de varias cuantizaciones (probablemente desde Q2 hasta Q8) del mismo modelo de 9B. Al tratarse de un modelo base (no instruct), su uso principal es como punto de partida para fine-tuning o para generación de texto sin ajuste conversacional específico.

La información pública disponible es limitada: no se detallan los datos de entrenamiento, la composición del dataset ni resultados de benchmarks. Esta ficha refleja exclusivamente los datos verificables del repositorio y del modelo base referenciado, indicando de forma explícita los campos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles no disponibles) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples variantes; cuantizaciones especificas no detalladas) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | GGUF (llama.cpp); pesos originales del modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base BILGEM-AI/Bilge-9B-base es un transformer denso de aproximadamente 9.030 millones de parámetros. No se dispone de información pública en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste instructivo. El nombre "base" indica que no ha sido sometido a un ajuste conversacional supervisado orientado a instrucciones, por lo que su comportamiento esperado es el de un modelo de continuación de texto.

La versión SBC-Bilge-9B-GGUF es una conversión de los pesos originales al formato GGUF para su uso con llama.cpp. No se documentan innovaciones técnicas adicionales (atención lineal, decodificación especulativa, arquitecturas híbridas SSM) en la información disponible. Cualquier detalle sobre la arquitectura interna (número de capas, dimensiones de atención, tipo de normalización) debe consultarse en la model card del modelo base, no incluida aquí.

## Capacidades

- Generación de texto en turco e inglés, al ser un modelo base orientado a continuación de texto.
- Capacidad multilingüe limitada a los dos idiomas declarados (tr, en); no se documentan otros idiomas.
- Ejecución en llama.cpp y runtimes compatibles con GGUF (Ollama, LM Studio, llm.cpp, entre otros).
- Compatible con endpoints (tag endpoints_compatible), lo que permite su exposición mediante APIs compatibles.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni otras capacidades especiales.
- Al ser un modelo base, no se garantiza un comportamiento instruct ni de seguimiento de instrucciones sin fine-tuning adicional.

## Casos de uso

- Fine-tuning específico de dominio en turco: al ser un modelo base de 9B, puede servir como punto de partida para ajuste supervisado en tareas como clasificación de textos, extracción de información o generación de resúmenes en turco, aprovechando su tamaño manejable en una sola GPU.
- Generación de texto en turco para investigación lingüística: útil para experimentos de continuación de texto, análisis de perplejidad y evaluación de modelos en turco dentro de entornos académicos.
- Despliegue local con llama.cpp: la versión GGUF permite ejecutar el modelo en estaciones de trabajo sin GPU de datacenter, facilitando prototipado rápido y pruebas offline.
- Base para modelos instruct comunitarios: desarrolladores que necesiten un modelo instruct en turco pueden partir de este base y aplicar DPO o SFT con datasets propios.
- Evaluación comparativa de cuantizaciones: el repositorio de 15,1 GB con múltiples variantes GGUF permite estudiar el impacto de la cuantización en la calidad de generación en turco.
- Integración en pipelines de generación aumentada (RAG) para turco: con la cuantización adecuada y un runtime compatible, puede usarse como generador en sistemas de recuperación y respuesta en dicho idioma, siempre que se valide su calidad.
- Experimentación educativa: por su tamaño de 9B y su disponibilidad en GGUF, resulta adecuado para cursos y talleres sobre despliegue de LLM en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de 9B en GGUF, una cuantización Q4_K_M ronda los 5,5-6 GB de VRAM; Q5_K_M alrededor de 6,5-7 GB; Q8_0 en torno a 9,5-10 GB. Estas cifras son estimaciones basadas en el tamaño del modelo y no en datos publicados del repositorio.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100/H100 no son necesarias para inferencia, aunque aceleran el throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para cuantizaciones Q4, y 12-16 GB para cuantizaciones mayores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (llama-cpp-python, entre otros). vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que requerirían los pesos originales en safetensors.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la cuantización y el runtime. Como referencia orientativa, un 9B en Q4 puede generar decenas de tokens por segundo en una RTX 4090, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SBC-Bilge-9B-GGUF | ~9B | no disponible | tr, en | bilge-community-1.0 (gated) | GGUF |
| Llama 3.1 8B | 8B | 128K | multilingue | Llama 3.1 Community | safetensors, GGUF |
| Qwen2.5 7B | 7B | 128K | multilingue (incl. turco) | Apache 2.0 | safetensors, GGUF |
| Mistral 7B | 7B | 32K | multilingue | Apache 2.0 | safetensors, GGUF |

La comparación con Llama 3.1 8B, Qwen2.5 7B y Mistral 7B se ofrece como referencia de categoría (modelos densos de 7-9B); no se dispone de datos de rendimiento del modelo Bilge que permitan una comparación cuantitativa. La licencia bilge-community-1.0 y el acceso restringido son diferencias relevantes frente a las licencias abiertas de los modelos citados.

## Limitaciones y advertencias

- Acceso restringido: el repositorio requiere aceptar condiciones en Hugging Face; no es de descarga libre inmediata.
- Licencia bilge-community-1.0: no es una licencia de código abierto estándar; deben revisarse las condiciones para uso comercial antes de desplegar en producción.
- Modelo base sin ajuste instruct: no se garantiza el seguimiento de instrucciones ni un comportamiento conversacional adecuado sin fine-tuning.
- Idiomas limitados a turco e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Sin datos de benchmarks publicados: no es posible validar su calidad frente a alternativas sin evaluación propia.
- Riesgo de alucinación inherente a los modelos de lenguaje; especialmente relevante en un modelo base sin alineamiento documentado.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento, por lo que no se pueden evaluar sesgos específicos.
- Longitud de contexto no disponible: limita la planificación de casos de uso con documentos largos.
- Repositorio comunitario: la cuantización la publica un usuario individual (semihbceylan), no el equipo de BILGEM-AI; conviene verificar la integridad de los pesos frente al modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/semihbceylan/SBC-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- llama.cpp (runtime compatible): https://github.com/ggerganov/llama.cpp
- Ollama (runtime compatible): https://ollama.com
