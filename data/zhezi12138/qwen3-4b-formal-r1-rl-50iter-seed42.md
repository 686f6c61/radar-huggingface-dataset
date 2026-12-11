# zhezi12138/Qwen3-4B-formal-r1-RL-50iter-seed42

## Resumen

Qwen3-4B-formal-r1-RL-50iter-seed42 es un ajuste fino por aprendizaje por refuerzo del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario zhezi12138. El modelo está especializado en demostración automática de teoremas en lenguaje natural controlado (CNL, *controlled natural language*), un formato intermedio que se puede verificar mecánicamente con un comprobador de pruebas interactivo (ITP). Se trata de un checkpoint de investigación, no de un modelo de propósito general.

El entrenamiento emplea GRPO (*Group Relative Policy Optimization*) durante 50 iteraciones sobre el conjunto de datos `real_ok_valid.jsonl`, con semilla de rollout 42. El resultado es un modelo de 4.022 millones de parámetros que parte de la base instructiva de Qwen3 y añade capacidad específica para generar pruebas CNL aceptadas por un verificador. El repositorio contiene únicamente los pesos de inferencia, sin estado del optimizador ni del entrenamiento distribuido.

Su relevancia es acotada pero clara: demuestra que un modelo de 4B puede alcanzar un pass@1 del 40,33 % en miniF2F-valid y del 34,03 % en miniF2F-test (subconjuntos convertidos a CNL) y mejorar hasta el 64,20 % y 59,24 % respectivamente con refinamiento iterativo. Es un artefacto útil para quienes investigan RL aplicado a razonamiento formal y verificación automática, no para despliegues de producto generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con GRPO |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible; pesos en safetensors (se puede cuantizar con herramientas estandar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Metodo de entrenamiento | GRPO, 50 iteraciones (checkpoint `iter_0000049`) |
| Semilla de rollout | 42 |
| Tamano del repositorio | 16,1 GB |
| Fecha de creacion | 2026-09-07 |
| Ultima actualizacion | 2026-10-14 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4.000 millones de parámetros. Sobre esa base, el autor aplica un ciclo de aprendizaje por refuerzo con GRPO, una variante de optimización de política que estima la ventaja relativa dentro de grupos de rollouts en lugar de depender de un modelo crítico separado. El entrenamiento se ejecuta durante 50 iteraciones sobre el fichero `real_ok_valid.jsonl`, con semilla 42 para los rollouts y las revisiones `cnl_rl` (`cd5923be...`) y `cnl_itp` (`651c1f3c...`) fijadas.

La innovación técnica principal no está en la arquitectura, sino en el bucle de entrenamiento: el modelo genera pruebas en lenguaje natural controlado que se validan con un verificador ITP, y la señal de recompensa proviene de la aceptación o rechazo de esas pruebas. Este esquema de RL con verificación formal permite mejorar el pass@1 sin supervisión humana directa sobre las demostraciones. El repositorio solo incluye pesos de inferencia; no contiene estado del optimizador ni del entrenamiento distribuido, por lo que no es posible reanudar el entrenamiento desde este artefacto.

## Capacidades

- Generación de demostraciones de teoremas en lenguaje natural controlado (CNL), orientadas a verificación con un ITP.
- Razonamiento matemático formal y paso a paso, con capacidad de refinar una prueba fallida de forma iterativa (hasta 10 refinamientos por trayectoria según la evaluación).
- Generación de texto general heredada del modelo base Qwen3-4B-Instruct-2507.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno, heredada de la base instructiva.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: parcialmente implícitas en el bucle de refinamiento de pruebas, no documentadas como funcionalidad de agente general.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: modo de refinamiento iterativo de pruebas; no se documentan visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Investigación en RL para razonamiento formal: usar el modelo como punto de partida o referencia para reproducir el entrenamiento GRPO sobre CNL y comparar curvas de pass@1 frente a la base sin ajustar.
- Generación asistida de pruebas CNL: dado un enunciado formalizado en CNL, el modelo produce una demostración candidata que luego se valida con la revisión `cnl_itp` indicada en la model card.
- Refinamiento iterativo de demostraciones: integrar el modelo en un bucle que reenvía las pruebas rechazadas por el verificador y deja que el modelo las corrija, aprovechando la mejora de pass@1 a refine x10@8 (64,20 % en valid, 59,24 % en test).
- Evaluación de verificadores ITP: emplear el modelo como generador de pruebas adversariales o de casos límite para probar la robustez del verificador CNL.
- Docencia e investigación en matemática formal: generar borradores de demostraciones en CNL para su revisión manual en cursos o seminarios de lógica y verificación.
- Baseline en experimentos de scaling: comparar el rendimiento de modelos de 4B frente a alternativas mayores en tareas de demostración formal, usando los subconjuntos CNL de miniF2F como referencia.
- Prototipado de pipelines de verificación automática: conectar el modelo a un servicio de inferencia compatible con la API de Hugging Face (tag `endpoints_compatible`) para construir demos de demostración automática verificada.

## Benchmarks y rendimiento

Resultados publicados en la model card. Muestreo determinista (semilla 42), trayectorias secuenciales, máximo 10 refinamientos por trayectoria y hasta 8 trayectorias. Los subconjuntos CNL contienen 243 problemas de validación y 238 de test, y no son los splits canónicos completos de miniF2F (244/244). Todos los valores son porcentajes de pruebas aceptadas por el verificador.

| Split | pass@1 | refine x10@1 | refine x10@4 | refine x10@8 |
|---|---:|---:|---:|---:|
| miniF2F-valid | 40,33 | 53,09 | 60,91 | 64,20 |
| miniF2F-test | 34,03 | 47,90 | 55,46 | 59,24 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 10 y 12 GB para contextos moderados.
- Cuantización a 8 bits: alrededor de 4-5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB de pesos, con margen adicional para el contexto.
- GPU recomendadas: A100 40 GB u H100 para evaluación por lotes con contexto largo; RTX 4090 (24 GB) para inferencia en FP16 sin problemas; RTX 3090 (24 GB) igualmente viable.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en FP16 con contexto limitado, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles con la API de Hugging Face; vLLM, llama.cpp y Ollama no están documentados explícitamente en la información disponible, aunque al ser un transformer Qwen3 estándar deberían ser compatibles tras conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 miniF2F-test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-formal-r1-RL-50iter-seed42 | 4,02B | No disponible | 34,03 (subconjunto CNL) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| DeepSeek-Prover-V2-7B | ~7B | No disponible | No disponible | No disponible | No disponible |
| Goedel-Prover-V2-8B | ~8B | No disponible | No disponible | No disponible | No disponible |

La comparación directa con otros demostradores formales no es posible con rigor porque los resultados publicados aquí usan subconjuntos CNL convertidos, no los splits canónicos de miniF2F, y las cifras de los modelos alternativos no están disponibles en la información proporcionada. La referencia más fiable es la propia base Qwen3-4B-Instruct-2507, cuyo rendimiento en esta tarea no se documenta en la model card.

## Limitaciones y advertencias

- Modelo de investigación con 6 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni garantías de mantenimiento.
- Los resultados de miniF2F se calculan sobre subconjuntos convertidos a CNL (243 valid, 238 test), no sobre los splits canónicos completos; no son directamente comparables con la literatura estándar de demostración formal.
- Las pruebas generadas deben verificarse con la revisión concreta de `cnl_itp` (`651c1f3c...`); otras versiones del verificador pueden aceptar o rechazar pruebas de forma distinta.
- Riesgo de alucinación en la generación de pruebas: el modelo puede producir demostraciones sintácticamente plausibles pero inválidas, por lo que la verificación mecánica es obligatoria.
- Sesgos conocidos: no documentados; al heredar la base Qwen3, arrastra los sesgos de su corpus de entrenamiento original.
- Limitaciones de idioma y contexto: no documentadas en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo solo se ha evaluado en demostración formal; no hay evidencia de calidad en tareas de producto generalistas.
- El repositorio contiene únicamente pesos de inferencia; no se puede reanudar el entrenamiento ni auditar el proceso completo desde este artefacto.
- No se documentan capacidades de tool calling, agentes ni multilingüismo; asumirlas sería una extrapolación no verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhezi12138/Qwen3-4B-formal-r1-RL-50iter-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio `cnl_rl` (revisión `cd5923be65e0af6f76089e9c99b965367698d488`): no disponible como URL directa en la información proporcionada
- Repositorio `cnl_itp` (revisión `651c1f3cf7236cf8e626a8ed2b8996d33a499656`): no disponible como URL directa en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
