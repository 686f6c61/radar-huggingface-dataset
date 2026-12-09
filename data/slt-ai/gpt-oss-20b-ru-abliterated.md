# SLT-AI/gpt-oss-20b-ru-abliterated

## Resumen

gpt-oss-20b-ru-abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo de razonamiento en ruso NotEvilAI/gpt-oss-20b-ru-reasoner, publicada por SLT-AI. Se trata de un ajuste sobre la familia gpt-oss de OpenAI, una arquitectura Mixture of Experts (MoE) de aproximadamente 20.900 millones de parametros totales, distribuida bajo licencia Apache 2.0. El modelo conserva el router MoE y los pesos de los expertos intactos, y solo se han ortogonalizado las direcciones de rechazo en las proyecciones de salida de atencion (`o_proj`).

La intervencion se realizo con calibracion bilingue (ruso e ingles) para eliminar las respuestas de negativa sin degradar las capacidades de codigo, matematicas y cadena de pensamiento nativa en ruso. El resultado es un modelo orientado a investigacion, red-teaming y experimentacion educativa, no a despliegues de produccion con requisitos de seguridad.

Su relevancia actual radica en que combina tres elementos poco habituales: un modelo base de razonamiento en ruso, una arquitectura MoE eficiente en inferencia y una modificacion de pesos que elimina las negativas. El repositorio incluye pesos completos en BF16 (safetensors) y una cuantizacion GGUF Q4_K_M de aproximadamente 13,5 GB para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (gpt_oss) |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa `max_model_len=8192`) |
| Tipos de cuantizacion | BF16 (safetensors) y GGUF Q4_K_M (~13,5 GB) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de la familia gpt-oss, una arquitectura de tipo Mixture of Experts con enrutamiento por token hacia subconjuntos de expertos. El repositorio confirma la etiqueta `moe` y el identificador de arquitectura `gpt_oss`, pero no detalla el numero de expertos, el numero de parametros activos por token ni la dimension de las capas. El modelo base, NotEvilAI/gpt-oss-20b-ru-reasoner, es un ajuste orientado a razonamiento en ruso; no se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica principal de esta variante es el proceso de abliteration: se calcularon direcciones de rechazo y se ortogonalizaron contra las proyecciones de salida de atencion (`o_proj`), usando un conjunto de calibracion bilingue ruso-ingles. El autor afirma que el router MoE y los pesos de los expertos permanecen intactos, de modo que se preservan las capacidades de codigo, matematicas y la cadena de pensamiento nativa en ruso, que el modelo expone mediante etiquetas think en el canal `analysis`. No se han publicado detalles sobre la decodificacion especulativa ni sobre optimizaciones de atencion adicionales.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso en ruso e ingles.
- Cadena de pensamiento nativa en ruso, expuesta mediante etiquetas think y el canal `analysis`; el chat template admite el parametro `reasoning_effort` (por ejemplo, `medium`).
- Razonamiento matematico y resolucion de problemas paso a paso (el autor cita ejemplos de teoria de probabilidades).
- Generacion y explicacion de codigo (el autor menciona Python y el bucle de eventos asincrono).
- Arquitectura MoE con enrutamiento por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano.
- Eliminacion de rechazos: el modelo no activa negativas ante peticiones que el modelo base rechazaria.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que el modelo base rechazaria, lo que facilita construir conjuntos de pruebas adversarios y medir la robustez de filtros y clasificadores de seguridad en pipelines propios.
- Investigacion sobre abliteration: al conservar el router MoE y los expertos, sirve para estudiar como afecta la ortogonalizacion de `o_proj` a las capacidades de razonamiento, codigo y matematicas frente al modelo base.
- Razonamiento tecnico en ruso: explicacion paso a paso de conceptos de programacion, como el bucle de eventos asincrono en Python, con cadena de pensamiento en ruso y contexto de hasta 8192 tokens en el ejemplo de despliegue con vLLM.
- Generacion de codigo asistida en entornos controlados: el modelo puede producir y explicar fragmentos de codigo en ruso o ingles, integrable en herramientas internas de desarrollo sin las negativas del modelo original.
- Tutoria y resolucion de problemas matematicos: descomposicion de ejercicios de probabilidad y estadistica en pasos intermedios, util en plataformas educativas que necesiten explicaciones detalladas en ruso.
- Experimentacion local con llama.cpp, LM Studio u Ollama: la cuantizacion Q4_K_M (~13,5 GB) permite ejecutar el modelo en estaciones de trabajo con GPU de consumo para prototipos y pruebas de concepto.
- Analisis de datos y redaccion tecnica bilingue: generacion de documentacion y resumenes en ruso e ingles en flujos internos donde no se requiere moderacion automatica de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB solo para pesos (20,9 mil millones de parametros a 2 bytes), mas overhead de KV cache y activaciones; en la practica requiere GPU de 80 GB o multi-GPU.
- VRAM estimada con GGUF Q4_K_M: aproximadamente 13,5 GB para los pesos, mas KV cache; viable en GPU de 16-24 GB.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU con tensor parallelism.
- GPU de consumo: la cuantizacion Q4_K_M cabe en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB); en GPUs de 12 GB o menos puede requerir descarga parcial a CPU.
- Opciones de despliegue: vLLM y transformers para los pesos safetensors; llama.cpp, LM Studio y Ollama para el GGUF; el ejemplo de llama.cpp usa `--jinja` para el chat template.
- Latencia y throughput: no disponibles. Al ser un modelo MoE, el coste por token es inferior al de un denso equivalente, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SLT-AI/gpt-oss-20b-ru-abliterated | ~20,9 mil millones (MoE) | no disponible (ejemplo con 8192) | Apache 2.0 | Variante sin rechazos, ruso/ingles, BF16 y GGUF Q4_K_M |
| NotEvilAI/gpt-oss-20b-ru-reasoner | ~20,9 mil millones (MoE) | no disponible | no disponible | Modelo base con rechazos, razonamiento en ruso |
| gpt-oss-20b original | ~20,9 mil millones (MoE) | no disponible | Apache 2.0 | Modelo base de OpenAI; rendimiento multilingue general, sin especializacion en ruso |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico entre estas variantes.

## Limitaciones y advertencias

- La eliminacion de rechazos es intencionada: el modelo puede generar contenido danino, ilegal o inseguro. No es apto para produccion sin capas externas de moderacion.
- El autor lo declara para investigacion, red-teaming y fines educativos; el usuario es responsable del cumplimiento legal.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Idiomas limitados a ruso e ingles; el rendimiento en castellano no esta documentado.
- No se detalla la longitud de contexto real del modelo base; el ejemplo de vLLM limita a 8192 tokens, lo que puede ser inferior a la ventana nativa.
- La abliteration puede degradar sutilmente capacidades de razonamiento o coherencia; no se han publicado evaluaciones que lo cuantifiquen.
- El repositorio ocupa 57,7 GB, lo que exige espacio de almacenamiento considerable para los pesos BF16 y el GGUF.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada toda la responsabilidad al desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLT-AI/gpt-oss-20b-ru-abliterated
- Modelo base: https://huggingface.co/NotEvilAI/gpt-oss-20b-ru-reasoner
