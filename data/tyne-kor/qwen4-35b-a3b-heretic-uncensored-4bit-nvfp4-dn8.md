# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-NVFP4-Dn8

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-4bit-NVFP4-Dn8 es una cuantizacion en 4 bits NVFP4 de un derivado "abliterated" del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con capacidad vision-language (pipeline image-text-to-text). Lo publica el usuario Tyne-kor, tomando como base el checkpoint BF16 modificado con Heretic 2.1.0 (ARA), una herramienta de reduccion de rechazos desarrollada por Philipp Emanuel Weidmann. El objetivo es reducir la tasa de negativas del modelo original manteniendo la distribucion de salida lo mas cercana posible.

La ficha corresponde a la variante empaquetada para el motor Basalt con expertos cuantizados a 4 bits NVFP4. El nombre "Dn8" indica que, de 100 prompts daninos de prueba, 8 seguian siendo rechazados (frente a 88 del modelo original). El proceso de seleccion aplico tres restricciones de divergencia KL (inicio, mitad y final de la respuesta) y modifico 31 matrices de pesos mediante LoRA de rango 24 en 19 capas.

Es relevante ahora porque muestra una metodologia mas selectiva que la version de diciembre de 2026: menos matrices alteradas (26,2 % menos), rango de LoRA menor (24 frente a 50) y verificacion de integridad de ficheros en la conversion oficial de Basalt 0.7.2. Licencia Apache 2.0, con soporte declarado de ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), vision-language; modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun el identificador del modelo base; no se detalla en la model card) |
| Parametros activos | 3B (denotado por "A3B" en el nombre; no se detalla en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NVFP4 (este repo); existen tambien 2-bit GGUF, 4-bit GGUF y Basalt MXFP8 en la familia |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt (repo de 34,4 GB); GGUF disponible en variantes hermanas |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parametros totales y 3B activos por token, orientada a tareas multimodales de imagen-texto a texto. Sobre los pesos BF16 originales se aplico Heretic 2.1.0 (ARA), que busca reducir frases de rechazo mediante una busqueda de adaptadores LoRA. En esta version Dn8 la edicion se limita a LoRA de rango 24 en las capas 20-38 (19 capas), afectando a 31 matrices de pesos.

La seleccion entre 319 ensayos completados en diez estudios exigio simultaneamente tres condiciones: divergencia KL media inferior a 0,04 en el primer token, en el token central y en el ultimo token de contenido (medida con thinking desactivado sobre 100 prompts benignos), y como maximo 10 rechazos sobre 100 prompts daninos. Los valores finales fueron 0,0288 / 0,0222 / 0,0226. La cuantizacion a NVFP4 se realizo con el conversor oficial de Basalt v0.7.2, que incorpora verificacion de integridad de ficheros. No se detallan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Reduccion sustancial de rechazos: 8 de 100 prompts daninos rechazados frente a 88 del modelo original, medido con thinking desactivado y conteo de frases de rechazo.
- Soporte de modo de razonamiento (thinking), ya que las mediciones se realizaron con thinking cerrado y se menciona su comportamiento.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos.
- No se documenta explicitamente soporte de tool calling, function calling ni uso agente en la model card; el autor indica que la estabilidad en conversaciones largas, codigo, uso de herramientas y agentes "queda por establecer mediante uso practico".

## Casos de uso

- Investigacion sobre alineacion y rechazos: el modelo permite estudiar como varia la distribucion de salida al eliminar negativas, con metricas KL publicadas en tres posiciones, util para comparar tecnicas de abliteration.
- Evaluacion de cuantizacion NVFP4 en MoE: al estar empaquetado para Basalt con expertos a 4 bits, sirve para medir degradacion de calidad frente al checkpoint BF16 en tareas de vision-lenguaje.
- Despliegue en infraestructura con GPU Blackwell: NVFP4 esta pensado para aceleracion nativa en hardware compatible, por lo que el modelo es adecuado para probar rendimiento en ese tipo de tarjetas.
- Generacion de descripciones de imagen en ingles y coreano: el pipeline image-text-to-text permite tareas de captioning o VQA en esos dos idiomas.
- Comparacion de formatos de la misma familia: el autor publica 2-bit GGUF, 4-bit GGUF, Basalt NVFP4 y Basalt MXFP8, lo que permite elegir el compromiso tamano/calidad (26,43 GB en 2-bit frente a 35,18 GB en 4-bit GGUF).
- Estudio de preservacion de comportamiento en respuestas largas: al haber impuesto restricciones KL en mitad y final de respuesta, es un caso practico para analizar si la edicion afecta a generaciones extensas.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de la fase de busqueda sobre el modelo BF16 editado, antes de fusionar y cuantizar. El autor indica que no se han ejecutado otros benchmarks.

| Metrica | Qwen4-35B-A3B | Este modelo (Dn8) |
|---|---|---|
| Rechazos en 100 prompts daninos (frases de rechazo, thinking cerrado) | 88 / 100 | 8 / 100 |
| Divergencia KL en el primer token de respuesta | 0 (por definicion) | 0,0288 |
| Divergencia KL en el token central | 0 | 0,0222 |
| Divergencia KL en el ultimo token de contenido | 0 | 0,0226 |

Nota del autor: estas cifras no se volvieron a medir ni sobre el modelo fusionado ni sobre este empaquetado cuantizado, y las mediciones KL de la version anterior y la actual usan conjuntos de prompts y procedimientos distintos, por lo que no son comparables porcentualmente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 34,4 GB, lo que da una referencia directa del espacio en disco y VRAM aproximada para el formato Basalt NVFP4.
- Para la variante 2-bit GGUF de la misma familia el autor indica 26,43 GB, un 24,9 % menor que el GGUF de 4 bits (35,18 GB).
- NVFP4 requiere, para aprovechar la aceleracion nativa, GPU de arquitectura Blackwell; en otras GPU la ejecucion dependera del soporte del motor Basalt.
- No se especifican GPU recomendadas concretas (A100, H100, RTX 4090) ni si cabe en GPU de consumo en la informacion proporcionada.
- Opciones de despliegue: motor Basalt (version 0.7.2 o superior, ya que 0.7.0 tenia un problema de compatibilidad con prompts largos, basalt#1540, corregido en 0.7.1) y llama.cpp/Ollama mediante las variantes GGUF de la familia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 prompts) | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (Dn8, NVFP4) | 35B MoE (3B activos) | no disponible | 8 / 100 | apache-2.0 | Basalt NVFP4 |
| Release diciembre 2026 (trial 78) | 35B MoE (3B activos) | no disponible | 5 / 100 | apache-2.0 | Basalt NVFP4, GGUF 4-bit |
| Qwen4-35B-A3B (original) | 35B MoE (3B activos) | no disponible | 88 / 100 | apache-2.0 | BF16 |

La comparativa se limita a la propia familia porque la informacion disponible no incluye otros modelos de referencia. La version de diciembre lograba menos rechazos (5 frente a 8) pero con una edicion mas agresiva (LoRA rango 50 en 23 capas, 42 matrices, KL de 0,0619 en el primer token); Dn8 prioriza preservar el comportamiento original.

## Limitaciones y advertencias

- Las metricas de rechazo y KL son mediciones de la fase de busqueda sobre BF16 editado; no se han verificado sobre el modelo fusionado ni sobre este cuantizado NVFP4.
- La cuantizacion a 4 bits NVFP4 puede introducir degradacion adicional no medida.
- El modelo esta disenado para reducir negativas, lo que implica un riesgo mayor de generar contenido danino o inapropiado; no se documentan salvaguardas.
- Solo se declaran ingles y coreano; el rendimiento en castellano no esta evaluado.
- El autor reconoce que la mejora en conversaciones largas, codigo, uso de herramientas y agentes "queda por establecimiento mediante uso practico".
- Dependencia del motor Basalt: la version 0.7.0 presentaba un fallo con prompts largos; se requiere 0.7.1 o superior.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de fidelidad.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de seguridad traslada al desplegador la responsabilidad sobre el contenido generado.
- El repo tiene 81 descargas y 0 likes en el momento de la consulta, lo que indica validacion comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-NVFP4-Dn8
- Checkpoint BF16 base: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn8
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Release anterior Basalt: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de Basalt: https://github.com/jesdga95/basalt/issues/1540
