# unsloth/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba, perteneciente a la nueva serie Qwen4. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y solo 3.000 millones activos por token, lo que lo hace especialmente adecuado para inferencia eficiente en entornos locales y autoalojados. A esto se suman 20.000 millones de parametros de embedding de n-gramas y 2.000 millones de parametros de decodificacion especulativa multitoken (MTP), lo que eleva el total real del checkpoint a unos 56.400 millones de parametros.

La arquitectura combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) en un diseno hibrido de 40 capas, lo que reduce drasticamente la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. El modelo esta disenado para tareas agenticas de largo horizonte, generacion de codigo en entornos profesionales (frontend, modelado 3D, desarrollo de videojuegos) y flujos de trabajo de conocimiento que requieren multiples rondas de interaccion.

Esta ficha corresponde a la cuantizacion GGUF publicada por Unsloth (Dynamic v3.1), que facilita la ejecucion local en hardware de consumo. Segun la model card, el modelo base Qwen4-35B-A3B esta en proceso de publicacion y los resultados de benchmarks aun se estan finalizando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con encoder de vision |
| Parametros totales | 35B en el LM (3B activos) + 20B de embedding n-gram + 2B de MTP; total del checkpoint ~56,4B |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | GGUF Dynamic v3.1 de Unsloth (incluye variante de 3 bits); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea un diseno hibrido poco convencional: 40 capas organizadas en 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguidos de 1 x (Qwen Sparse Attention -> MoE). La Gated DeltaNet aporta 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128, mientras que la Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor con dimension 256 y un presupuesto de 512 bloques (2048 tokens). La capa MoE contiene 256 expertos con dimension intermedia 512 y activa 8 enrutados mas 1 compartido. La dimension oculta es 2048 y el embedding de tokens es de 248.320 entradas (con padding).

La innovacion clave es la incorporacion de un embedding de n-gramas de 10 millones de entradas (bigramas y trigramas) en la capa 2, que mejora la calidad sin coste adicional de computo ni memoria de acelerador. El modelo incluye ademas una capa MTP entrenada con multiples pasos, que habilita decodificacion especulativa para acelerar la inferencia. El entrenamiento consta de fases de preentrenamiento y postentrenamiento; no se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multirround con niveles de esfuerzo de pensamiento claramente diferenciados.
- Comprension de imagenes (pipeline image-text-to-text con encoder de vision).
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas con multiples pasos e interacciones.
- Soporte de tool calling y function calling (etiqueta endpoints_compatible en el repo).
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso por ronda.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa MTP integrada en cada cuantizacion para acelerar la inferencia.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes de interfaz a partir de descripciones o capturas de pantalla, gracias a su encoder de vision y a su entrenamiento especifico en entregables visuales y creativos.
- Agentes de automatizacion de flujos de trabajo: con 1M de tokens de contexto y soporte de tool calling, puede mantener el estado de tareas largas (investigacion, gestion documental, pipelines) sin perder el hilo entre rondas.
- Asistente de programacion en IDE o CI/CD: integrado mediante endpoints compatibles OpenAI, puede revisar diffs, sugerir parches y ejecutar llamadas a herramientas en pipelines automatizados.
- Analisis de documentos extensos con imagenes: informes, contratos o manuales tecnicos de cientos de miles de tokens combinados con diagramas y capturas, procesables en una sola ventana de contexto.
- Modelado 3D y prototipado de videojuegos: generacion de scripts, shaders y logica de juego en herramientas profesionales, aprovechando el entrenamiento en codigo creativo.
- Despliegue local en estaciones de trabajo: la cuantizacion de 3 bits de Unsloth con offload del Engram a SSD permite ejecutar el modelo con 18 GB de RAM, habilitando asistentes privados sin conexion a la nube.
- Atencion al cliente multirround: conversaciones largas con contexto persistente y coste de inferencia reducido gracias a los 3B de parametros activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de Qwen4-35B-A3B se estan finalizando y se actualizaran en esa seccion.

## Requisitos de hardware

- VRAM/RAM estimada: la variante de 3 bits de Unsloth Dynamic v3.1 puede ejecutarse con 18 GB de RAM gracias al offload del Engram a SSD; cuantizaciones mayores requieren mas memoria (el repo completo ocupa 734,9 GB, pero cada fichero GGUF es independiente).
- GPU recomendadas: no disponibles en la informacion proporcionada; por el perfil de 3B activos y el offload a SSD, se orienta a estaciones de trabajo con GPU de consumo y RAM de sistema abundante.
- Cabe en GPU de consumo: si, segun la model card, mediante Unsloth Desktop con la cuantizacion de 3 bits; no se especifican modelos concretos de GPU.
- Opciones de despliegue: llama.cpp, Unsloth Desktop (con gestion automatica del offload del Engram) y endpoints compatibles OpenAI.
- Latencia y throughput: no disponibles; la model card menciona que la MTP integrada acelera la inferencia, pero sin cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de la misma categoria (MoE con vision y contexto de 1M) que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Los resultados de benchmarks no estan publicados, por lo que no es posible validar el rendimiento real frente a la competencia.
- No se detalla la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Idiomas soportados no documentados; el rendimiento fuera del ingles y el chino podria ser inferior.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen/Qwen4-35B-A3B por si anaden restricciones adicionales.
- El uso del offload del Engram a SSD depende de Unsloth Desktop; en otros entornos (llama.cpp puro) el consumo de memoria puede ser considerablemente mayor.
- La cuantizacion GGUF introduce perdida de precision; para produccion con requisitos estrictos de calidad conviene evaluar la variante adecuada.
- El modelo base aun figura en proceso de publicacion, por lo que pueden aparecer actualizaciones o cambios en las especificaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guia de ejecucion de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Guia de GGUF Dynamic v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guia del Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guia de MTP (decodificacion especulativa): https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio GitHub de Unsloth: https://github.com/unslothai/unsloth
- Discord de Unsloth: https://discord.gg/unsloth
