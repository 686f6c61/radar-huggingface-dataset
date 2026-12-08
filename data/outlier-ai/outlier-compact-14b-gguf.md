# Outlier-Ai/Outlier-Compact-14B-GGUF

## Resumen

Outlier-Compact-14B-GGUF es una cuantizacion en formato GGUF del modelo Qwen2.5-14B-Instruct, publicada por Outlier-Ai. Se trata de un artefacto de investigacion que la propia model card describe como obsoleto y sustituido por lineas posteriores del mismo autor; el repositorio se conserva unicamente por motivos de reproducibilidad e historico. El modelo base, Qwen2.5-14B-Instruct, es un transformer denso de 14.770.033.664 parametros desarrollado por Alibaba Qwen, orientado a generacion de texto, conversacion, razonamiento y function calling multilingue.

La relevancia de esta ficha es limitada: el autor no recomienda su descarga para produccion y remite a su web para las versiones vigentes. Aun asi, el artefacto permite ejecutar un modelo de 14B en CPU y hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan, con cuantizaciones de 4, 5 y 8 bits y una ventana de contexto heredada del modelo base.

El interes practico esta en disponer de un modelo instructivo de tamano medio, con licencia Apache 2.0 y soporte declarado para 15 idiomas (incluido el castellano), en un formato ampliamente soportado por el ecosistema local. No obstante, al no haber publicado el autor benchmarks propios de esta cuantizacion, cualquier evaluacion de rendimiento debe remitirse al modelo original Qwen2.5-14B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-14B-Instruct) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | 4 bits, 5 bits y 8 bits en formato GGUF |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen2.5-14B-Instruct, un transformer denso de tipo decoder-only con 14.770.033.664 parametros. La model card del repositorio no aporta detalles sobre la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original de Alibaba Qwen y no se reproduce aqui. Tampoco se documentan innovaciones tecnicas especificas de la cuantizacion mas alla del uso de llama.cpp como motor.

La model card advierte explicitamente que este repositorio es un "research checkpoint" que puede contener adaptadores, overlays o variantes de cuantizacion experimentales que no llegaron al producto comercial. El autor indica que las afirmaciones tecnicas de revisiones anteriores de la tarjeta deben considerarse provisionales. Por tanto, la unica certeza arquitectonica es la herencia del modelo base; el proceso concreto de cuantizacion (metodo, calibracion, version de llama.cpp) no esta detallado.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instructivo.
- Razonamiento general y respuesta a preguntas de conocimiento.
- Soporte declarado de function calling (etiqueta `function-calling` en el repositorio).
- Capacidades multilingues en 15 idiomas: ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco.
- Ejecucion local en CPU y GPU de consumo mediante llama.cpp, Ollama, LM Studio y Jan.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Asistente conversacional local sin conexion: el modelo puede desplegarse con Ollama o LM Studio en un equipo de sobremesa y mantener conversaciones multi-turno sin enviar datos a la nube, lo que encaja con escenarios de privacidad y entornos aislados.
- Prototipado de aplicaciones de chat en espanol: al declarar soporte de castellano, sirve para validar flujos conversacionales antes de migrar a un modelo de mayor tamano o a una version vigente de la linea Outlier.
- Generacion de codigo y asistencia basica en IDE: con cuantizacion de 4 bits puede integrarse en plugins locales que invocan llama.cpp para autocompletado y explicacion de fragmentos, aunque sin garantias de rendimiento de nivel produccion.
- Extraccion de informacion y resumen de documentos: la ventana de contexto heredada del modelo base permite procesar documentos de extension media en tareas de resumen y clasificacion.
- Function calling en automatizaciones locales: la etiqueta `function-calling` sugiere uso en pipelines que necesitan invocar herramientas o APIs desde un agente ejecutado en el propio equipo.
- Reproduccion de experimentos y evaluacion de cuantizaciones: al ser un artefacto de investigacion, es util para comparar calidad entre cuantizaciones de 4, 5 y 8 bits sobre el mismo modelo base.
- Despliegue en hardware modesto: las cuantizaciones de 4 bits permiten ejecutar un modelo de 14B en equipos sin GPU dedicada, util para demos y formacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras mencionadas en revisiones anteriores procedian de experimentos internos y no de pruebas de release, y que deben considerarse provisionales. Para evaluar el rendimiento conviene consultar los resultados publicados del modelo base Qwen2.5-14B-Instruct.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en cuantizacion de 4 bits, 10-11 GB en 5 bits y 15-16 GB en 8 bits (estimacion a partir del numero de parametros; no confirmada por el autor).
- El repositorio completo ocupa 19,5 GB, lo que refleja la presencia de varias cuantizaciones.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) o una A100/H100 permiten ejecutar la variante de 8 bits con holgura; GPUs de 12-16 GB cubren las variantes de 4 y 5 bits.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas para 4 bits; las variantes de 8 bits requieren 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y cualquier runtime compatible con GGUF. No se menciona soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Compact-14B-GGUF | 14,77B | no disponible | Apache 2.0 | GGUF | Hugging Face, obsoleto segun el autor |
| Qwen2.5-14B-Instruct | 14,77B | no disponible en esta ficha | Apache 2.0 | safetensors | Hugging Face, modelo base original |
| Outlier-Core-27B-MLX-4bit | no disponible | no disponible | no disponible | MLX 4 bits | Hugging Face, tier vigente del autor |
| Outlier-Lite-9B-MLX-4bit | no disponible | no disponible | no disponible | MLX 4 bits | Hugging Face, tier vigente del autor |

La comparacion directa con alternativas de la misma categoria (modelos densos de 13-15B en GGUF) no puede completarse con los datos proporcionados; los unicos modelos citados por el autor son sus propias lineas posteriores, orientadas a MLX y no a GGUF.

## Limitaciones y advertencias

- Modelo marcado como obsoleto y sustituido por el propio autor; no se recomienda para produccion.
- Artefacto de investigacion con posibles adaptadores o variantes experimentales no documentadas.
- Sin benchmarks publicados para esta cuantizacion; el rendimiento real puede diferir del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje instructivos; no se documentan mitigaciones especificas.
- Sesgos no evaluados en la informacion disponible.
- La longitud de contexto no se especifica en el repositorio; debe verificarse contra el modelo base antes de usarlo en tareas de contexto largo.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base Qwen2.5-14B-Instruct para uso comercial.
- El soporte de espanol se declara a nivel de etiqueta, sin evaluacion de calidad publicada.
- No se garantiza compatibilidad futura con versiones nuevas de llama.cpp u otros runtimes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Compact-14B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Web del autor: https://outlier.host/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B (Outlier): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B (Outlier): https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
