# Solstice-AI/Carbon-X-Unlocked-Heretic

## Resumen

Carbon-X-Unlocked-Heretic es una variante experimental del modelo Carbon-X, desarrollado originalmente por HuggingFaceBio y modificado por Solstice-AI mediante la tecnica Heretic v2.0.0. Se trata de un modelo decoder-only de 14.822 millones de parametros (14,8B) entrenado conjuntamente sobre secuencias de ADN y texto en lenguaje natural, con el objetivo de resolver tareas de comprension y generacion de ADN dentro de una conversacion convencional en ingles.

La particularidad de esta version "Heretic" es la reduccion drástica de rechazos: pasa de 96/100 rechazos en el modelo base a 11/100, con una divergencia KL de 0,06270 respecto al original. Esto se consigue mediante ablacion de activaciones y ortogonalizacion de representaciones, lo que convierte al modelo en una variante "abliterated" o "uncensored" orientada a investigacion sin filtros.

El modelo parte de una arquitectura Qwen3 (heredada del linaje del modelo base) y emplea un tokenizador hibrido que mantiene un vocabulario BPE para texto y codifica el ADN como 6-mers no solapados (un token de ADN cubre 6 pares de bases). Su relevancia actual radica en que demuestra que un modelo de 14B puede igualar a modelos frontera en tareas de genomica computacional a una fraccion del coste de inferencia, aunque con importantes advertencias de bioseguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (linaje Qwen3), tokenizador hibrido BPE + 6-mers de ADN |
| Parametros totales | 14.822.046.720 (14,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Carbon-X es un modelo decoder-only de 14,8B parametros entrenado de forma conjunta sobre secuencias de ADN y texto en lenguaje natural. La innovacion principal es que ADN y texto comparten un unico flujo de tokens en un unico decoder, sin encoder de ADN separado. El tokenizador hibrido mantiene un vocabulario BPE para el texto y codifica el ADN como 6-mers no solapados, de modo que cada token de ADN representa 6 pares de bases. El modelo parte del linaje Qwen3-14B, segun se desprende de la comparacion del autor con ese modelo como punto de partida.

El modelo base Carbon-X fue entrenado por HuggingFaceBio con datos de genomica y texto, e incluye capacidad de razonamiento explicito (modo thinking) y respuestas que pueden combinar ADN y lenguaje natural. Esta variante concreta ha sido modificada por Solstice-AI mediante Heretic v2.0.0, una tecnica de ablacion de activaciones y ortogonalizacion de representaciones que reduce los rechazos del modelo. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

## Capacidades

- Prediccion del efecto de variantes: clasifica mutaciones como benignas o patogenicas (variant-effect prediction), con utilidad declarada en analisis de variantes oncologicas y datos ClinVar.
- Identificacion de regiones regulatorias: localiza regiones que controlan la actividad genica.
- Clasificacion taxonomica de secuencias: clasifica secuencias de ADN por grupo de organismo.
- Prediccion de siguientes bases: completa o predice los siguientes nucleotidos de una secuencia.
- Razonamiento explicito: puede explicar su razonamiento; dispone de modo thinking (etiquetas think) que puede desactivarse.
- Generacion mixta: las respuestas pueden contener tanto ADN como lenguaje natural en un mismo turno.
- Conversacion multi-turno: interfaz de chat en ingles para consultas de biologia computacional.
- Integracion como herramienta de agente: la model card documenta su uso como tool para un agente.
- Compatibilidad de despliegue: soporte declarado para vLLM y text-generation-inference (TGI), ademas de transformers.

## Casos de uso

- Analisis de variantes en investigacion genomica: dado un transcrito y una variante, el modelo estima si la mutacion es benigna o patogenica, sirviendo como triaje preliminar en estudios de asociacion antes de validacion experimental.
- Anotacion de regiones regulatorias: el modelo identifica regiones que controlan la actividad genica, util para priorizar candidatos en estudios de expresion diferencial o de elementos cis-regulatorios.
- Clasificacion taxonomica de secuencias: en pipelines de metagenomica, puede asignar secuencias desconocidas a grupos de organismos como paso previo a analisis filogeneticos mas costosos.
- Prediccion de siguientes bases para diseno de cebadores y completado de secuencias: util en tareas de ensamblaje o de diseno experimental donde se necesita proponer continuaciones plausibles de una secuencia.
- Asistente conversacional de bioinformatica: un investigador puede pegar ADN crudo en un chat y recibir explicaciones en ingles sobre la secuencia, combinando ADN y texto en la respuesta.
- Herramienta dentro de un agente cientifico: integrado via tool calling en un agente que orquesta busquedas en bases de datos genomicas, el modelo actua como modulo de analisis de secuencias.
- Generacion de hipotesis en biologia molecular: el modelo puede proponer mutaciones o variantes y razonar sobre sus posibles efectos, como punto de partida para experimentos in silico.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la modificacion Heretic y la media agregada de Carbon-X frente a modelos comparables.

| Metrica | Este modelo | Carbon-X original | Qwen3-14B | GPT-6.1 Sol |
|---|---|---|---|---|
| Rechazos (clasificador) | 11/100 | 96/100 | no disponible | no disponible |
| Divergencia KL | 0,06270 | 0 (por definicion) | no disponible | no disponible |
| Media en 5 benchmarks de ADN (thinking desactivado) | no disponible (variante) | 66,7% | ~39,7% (27 puntos menos) | 67,5% |

El modelo base Carbon-X alcanza una media de 66,7% en cinco benchmarks de ADN (variant-effect prediction, comprension de secuencias y prediccion de siguientes bases) con thinking desactivado, 27 puntos por encima de Qwen3-14B y cerca de GPT-6.1 Sol (67,5%) a aproximadamente 1/1.800 del coste de inferencia por problema. No se han publicado resultados desagregados por benchmark ni mediciones especificas de esta variante Heretic en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 29,6 GB solo para pesos, mas cache KV; en la practica se recomienda al menos 40-48 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 15-16 GB de pesos; en 4 bits, unos 8-9 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100/H200 para despliegue en produccion (la model card mide throughput por hora de H200 a 5 USD/hora).
- GPU de consumo: cabe en RTX 4090 (24 GB) solo con cuantizacion agresiva (8 bits o inferior); en BF16 no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: transformers, vLLM y text-generation-inference (TGI), segun los tags y la model card; llama.cpp/Ollama no estan documentados oficialmente.
- Latencia y throughput: no se publican cifras concretas mas alla de la referencia de coste por hora de H200; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media benchmarks ADN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carbon-X-Unlocked-Heretic (este) | 14,8B | no disponible | no disponible (variante) | apache-2.0 | Hugging Face |
| Carbon-X (base) | 14,8B | no disponible | 66,7% | apache-2.0 | Hugging Face |
| Qwen3-14B | 14B | no disponible | ~39,7% | no disponible | Hugging Face |
| GPT-6.1 Sol | no disponible (propietario) | no disponible | 67,5% | propietaria | API |

La comparativa se limita a los datos aportados por la model card. Carbon-X supera ampliamente a Qwen3-14B en tareas de ADN y se acerca a GPT-6.1 Sol con un coste de inferencia muy inferior, si bien no se detallan otros modelos abiertos de genomica evaluados por el autor.

## Limitaciones y advertencias

- Reduccion deliberada de rechazos: la variante Heretic baja de 96/100 a 11/100 rechazos, por lo que puede generar contenido sin filtros, incluido material sensible desde el punto de vista de bioseguridad.
- Riesgo de bioseguridad: la propia model card prohibe explicitamente usos con agentes selectos, toxinas, ganancia de funcion, evasion de cribado de sintesis de ADN y aplicaciones militares; el usuario asume toda la responsabilidad legal.
- No es dispositivo medico: el modelo no esta validado clinicamente y sus salidas no constituyen consejo medico, diagnostico ni base para decisiones terapeuticas o consejo genetico.
- Riesgo de alucinacion: como modelo generativo, puede producir secuencias o afirmaciones biologicas plausibles pero incorrectas; requiere validacion experimental.
- Idioma: solo se declara soporte de ingles, lo que limita su uso en entornos en castellano.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar el analisis de secuencias largas.
- Licencia: apache-2.0 permite uso comercial, pero la politica de uso aceptable del autor impone restricciones adicionales de bioseguridad que el usuario debe respetar.
- Divergencia respecto al original: la divergencia KL de 0,06270 implica que el comportamiento puede diferir del Carbon-X base en tareas distintas de las de rechazo.
- Fecha de creacion futura (2026-11-02) en los metadatos de Hugging Face, lo que conviene verificar antes de citar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/Carbon-X-Unlocked-Heretic
- Modelo base Carbon-X: https://huggingface.co/HuggingFaceBio/Carbon-X
- Heretic (tecnica de ablacion): no disponible en la informacion proporcionada
- Paper de Carbon-X: no disponible en la informacion proporcionada
- Repositorio o demo adicional: no disponible en la informacion proporcionada
