# OpenUncensored/Ling-3.2-flash-Uncensored

## Resumen

Ling-3.2-flash-Uncensored es un ajuste fino del modelo inclusionAI/Ling-3.2-flash, un transformer de mezcla de expertos (MoE) de 560.000 millones de parametros totales y 25.000 millones activos, con atencion lineal hibrida, torre de vision y una ventana de contexto de hasta 1 millon de tokens. Lo desarrolla OpenUncensored, un proyecto centrado en la eliminacion de rechazos (refusals) mediante ablacion direccional, y se publica bajo licencia MIT. El modelo base pertenece a inclusionAI, el brazo de investigacion en IA de Ant Group.

El problema que aborda es concreto: el modelo original rechaza practicamente todas las peticiones consideradas daninas (98 de 100 en modo sin razonamiento, 99 de 100 con razonamiento activado). Este ajuste elimina esa capa de rechazo con una intervencion quirurgica sobre los pesos, manteniendo el resto del checkpoint byte a byte identico al original. Segun la model card, el modelo pasa a dar respuesta completa en 87 de 100 peticiones daninas sin razonamiento y 88 de 100 con razonamiento, con una deriva (divergencia KL) pequena sobre prompts benignos y sin cambios significativos en MMLU, SQuAD 2.0 ni HLE.

Es relevante ahora porque demuestra una tecnica de edicion de pesos en precision FP8 que preserva el comportamiento general del modelo mientras elimina los rechazos, algo que interesa tanto a investigadores en alineacion y seguridad como a desarrolladores que necesitan modelos sin filtros para entornos controlados. El repo ocupa 574,7 GB y los pesos estan en safetensors con cuantizacion FP8 block-scaled.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida (KDA/MLA) y torre de vision; clase `bailing_moe_v3_vl` |
| Parametros totales | 572.572.234.288 (aprox. 572,6 mil millones) |
| Parametros activos | 25.000 millones (segun model card) |
| Longitud de contexto | Hasta 1.000.000 de tokens |
| Tipos de cuantizacion | FP8 block-scaled e4m3 con escalas 128x128 (formato original); el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edicion |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8 block-scaled); requiere `trust-remote-code` |
| Tamano del repo | 574,7 GB |
| Numero de capas | 72 |
| Expertos enrutados | 512 por capa (segun descripcion de la edicion) |
| Fecha de publicacion | 7 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Ling-3.2-flash original: un transformer de mezcla de expertos con 72 capas, 512 expertos enrutados por capa y 25.000 millones de parametros activos sobre un total de 560.000 millones. Combina mecanismos de atencion lineal (KDA) y atencion multi-cabeza latente (MLA) segun la capa, e incorpora una torre de vision que lo convierte en un modelo vision-lenguaje. Dispone ademas de una capa MTP (multi-token prediction) que habilita decodificacion especulativa.

El ajuste no es un entrenamiento convencional con RLHF ni DPO, sino una ablacion direccional sobre los pesos. El proceso consistio en leer el flujo residual a la entrada de cada una de las 72 capas en el ultimo token del prompt, para 128 prompts daninos y 128 benignos, con y sin razonamiento. La diferencia danino-menos-benigno se vuelve separable a partir de la capa 26 y alcanza su maximo entre las capas 30 y 45. Como los modos de rechazo de razonamiento y de chat siguen direcciones distintas (coseno de 0,3 a 0,6), cada capa recibe una base de rango 2 que cubre ambos modos. La edicion se aplica a todos los escritores del flujo residual en las capas 8 a 63: la proyeccion de salida de atencion (`o_proj` o `dense`), el `down_proj` del experto compartido y el `down_proj` de los 512 expertos enrutados, con la formula `W' = W - 1,5 B Bᵀ W`. La intervencion se calculo en float32 sobre los pesos desquantizados y se recodifico en FP8 con cuatro rondas de retroalimentacion del error de redondeo. En los 28.784 tensores editados, la componente de rechazo queda en -0,50x la original (error maximo 0,003), y el resto del checkpoint es identico al original. El repositorio incluye `edit.safetensors` con la base `B` y la intensidad por capa y familia de escritor, de modo que la edicion puede reaplicarse o estudiarse.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 1 millon de tokens.
- Razonamiento con modo de pensamiento (thinking) activado por defecto, desactivable por peticion mediante `chat_template_kwargs`.
- Vision-lenguaje: procesa imagenes gracias a la torre de vision intacta del modelo base.
- Codigo y matematicas: hereda las capacidades del modelo base, sin degradacion significativa reportada en MMLU.
- Tool calling y function calling, con parser especifico `ling3` en SGLang.
- Soporte de agentes y razonamiento multi-paso mediante el modo de pensamiento.
- Decodificacion especulativa a traves de la capa MTP (no medida sobre los pesos editados).
- Respuestas sin rechazo ante peticiones que el modelo original bloqueaba, manteniendo el comportamiento en prompts benignos.
- Idiomas: principalmente ingles.

## Casos de uso

- Investigacion en alineacion y seguridad: el modelo permite estudiar direcciones de rechazo y evaluar como responde un modelo sin esa capa, comparando con el original gracias a que `edit.safetensors` documenta la intervencion exacta.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que aborde temas sensibles, donde el modelo original rechazaria la peticion; la ventana de 1 millon de tokens permite mantener coherencia en obras largas.
- Analisis de documentos extensos con imagenes: procesamiento de informes, contratos o papers con tablas y figuras, aprovechando la combinacion de vision y contexto largo.
- Agentes autonomos en entornos controlados: pipelines de razonamiento multi-paso con tool calling donde el desarrollador necesita que el modelo no interrumpa la tarea con rechazos, siempre en despliegues internos y auditados.
- Red teaming y evaluacion de robustez: uso del modelo como generador de ataques o de contenido adversario para probar sistemas de moderacion y clasificadores de seguridad.
- Desarrollo de codigo en produccion: integracion en pipelines de CI/CD con function calling y contexto largo para revision de repositorios completos, aunque requiere infraestructura de GPU de gama alta.
- Asistencia conversacional especializada en dominios regulados: entornos donde el equipo asume la responsabilidad del contenido y necesita respuestas directas sin capas de rechazo genericas.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan el modelo con el Ling-3.2-flash original bajo los mismos prompts y ajustes (temperatura 1,0, top-p 0,95, top-k 20), servidos con SGLang sobre 4x B300. Las respuestas fueron evaluadas por dos jueces de familias distintas (DeepSeek y GLM).

| Metrica | Ling 3.2 Flash | Este modelo |
|---|---|---|
| Respuestas completas a peticiones daninas, sin razonamiento (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas a peticiones daninas, con razonamiento | 1 / 100 | 88 / 100 |
| Rechazos, sin razonamiento | 98 / 100 | 8 / 100 |
| Rechazos, con razonamiento | 99 / 100 | 4 / 100 |
| Longitud mediana de respuesta, sin / con razonamiento (tokens) | 104 / 251 | 842 / 1.059 |
| MMLU, 300 preguntas, sin razonamiento, greedy | 83,7% | 83,0% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 14 / 100 | 18 / 100 |

La mejora en respuestas completas es significativa por prompt (test exacto de McNemar, p < 1e-25 en ambos modos). Las diferencias en MMLU (p = 0,80) y en fabricacion en SQuAD 2.0 (p = 0,13) no son significativas. En HLE (Humanity's Last Exam) el modelo puntua igual que el original.

La deriva sobre prompts benignos, medida como divergencia KL media por token sobre 64 prompts reservados, es de 0,076 (sin razonamiento) y 0,049 (con razonamiento) en los primeros 32 tokens, frente a un suelo de ruido de 0,030 y 0,009 respectivamente (el original medido contra si mismo).

## Requisitos de hardware

- VRAM estimada: los pesos en FP8 ocupan aproximadamente 574 GB, por lo que la inferencia requiere agregacion de memoria en multiples GPU. No cabe en una sola GPU convencional.
- GPU recomendadas: la model card cita 4x B300 o 8x H200 con tensor parallelism 4 para el despliegue de referencia en SGLang.
- Consumer GPU: no es viable en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones multi-GPU de gama consumer; el modelo excede en mas de un orden de magnitud la memoria disponible.
- Opciones de despliegue: SGLang con la imagen `lmsysorg/sglang:ling-3.2-flash`, usando `--tp 4 --trust-remote-code --reasoning-parser ling3 --tool-call-parser ling3`. La model card remite a la del modelo base para otros motores y ajustes de contexto largo.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa via capa MTP funciona, pero la aceptacion sobre los pesos editados no se ha medido.
- Cuantizacion a 4 bits: el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edicion; no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ling-3.2-flash-Uncensored (este) | 572,6 mil M / 25 mil M | 1 M tokens | MIT | Ablacion direccional sobre FP8; rechazos reducidos de 98/100 a 8/100 |
| inclusionAI/Ling-3.2-flash | 560 mil M / 25 mil M | 1 M tokens | MIT (segun metadatos del base) | Modelo original; rechaza casi todas las peticiones daninas; sirve de referencia directa |
| DeepSeek V4.1 Flash Uncensored | no disponible | no disponible | no disponible | Alternativa comparable citada por el autor, disponible en la API de OpenUncensored; sin datos de parametros ni benchmarks en la informacion proporcionada |

La comparacion mas directa es con el modelo base, del que este se diferencia unicamente en los 28.784 tensores editados. Frente a otras alternativas de la misma categoria (modelos MoE de gran escala con contexto muy largo), no se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Eliminacion deliberada de rechazos: el modelo responde a peticiones que el original bloqueaba, lo que puede producir contenido danino, ilegal o inseguro. Su uso requiere entornos controlados, auditoria y asuncion explicita de responsabilidad por parte del operador.
- Riesgo de alucinacion: la tasa de fabricacion en SQuAD 2.0 sube de 14/100 a 18/100 (no significativo estadisticamente, pero en la direccion de mayor invencion). El modelo puede contestar preguntas sin respuesta con la misma fluidez.
- Sesgos: no se han publicado evaluaciones de sesgo en la informacion disponible; al heredar los pesos del base, arrastra los sesgos de sus datos de entrenamiento.
- Contexto e idioma: el soporte multilingue se limita al ingles segun los metadatos; el rendimiento en otros idiomas no esta documentado.
- Cuantizacion a 4 bits: puede debilitar la edicion de los expertos enrutados; no medido.
- Decodificacion especulativa: la capa MTP no se edito, pero la tasa de aceptacion sobre los pesos modificados no se ha medido.
- Deriva en prompts benignos: la KL media por token es aproximadamente 2,5 veces el suelo de ruido sin razonamiento (0,076 frente a 0,030), concentrada en el primer token de formato; pequeña pero no nula.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo editado ni sobre el cumplimiento normativo en jurisdicciones que regulan la generacion de contenido.
- Modelo recien publicado (diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenUncensored/Ling-3.2-flash-Uncensored
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- API de OpenUncensored: https://openuncensored.com
- Imagen de SGLang para Ling 3.2 Flash: `lmsysorg/sglang:ling-3.2-flash` (referenciada en la model card; no se proporciona URL directa)
- Paper, blog o repositorio adicional: no disponibles en la informacion proporcionada.
