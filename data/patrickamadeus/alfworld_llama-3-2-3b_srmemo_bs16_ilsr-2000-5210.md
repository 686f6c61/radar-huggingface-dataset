# patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.2000.5210

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.2000.5210` es un checkpoint de ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un artefacto de investigación más que de un modelo listo para producción: corresponde al paso 2.000 de un entrenamiento planificado de 5.210 pasos, dentro de una ejecución experimental identificada como `srralfmemo` (brazo `SRmemo`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`). El nombre sugiere un entrenamiento orientado a tareas de tipo ALFWorld (entornos de agentes basados en texto para manipulación doméstica) con una estrategia de memoria denominada `SRmemo` y un tamaño de batch de 16.

La relevancia de este checkpoint es limitada y muy específica: sirve para reproducir o auditar un experimento concreto de aprendizaje por refuerzo o ajuste supervisado sobre Llama 3.2 3B Instruct en el dominio de agentes textuales. No es un modelo generalista, no está pensado para uso comercial directo y no incluye documentación de rendimiento, idiomas ni benchmarks. Su interés principal reside en el contexto de investigación sobre agentes y memoria en modelos pequeños.

Al estar construido sobre Llama 3.2 3B Instruct, hereda la arquitectura transformer decoder-only del modelo original, con aproximadamente 3.212 millones de parámetros y una ventana de contexto de 128.000 tokens (según las especificaciones públicas de Llama 3.2 3B). No obstante, la model card no confirma explícitamente estos datos para este checkpoint concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.2 3B soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (heredados del modelo base, no documentados para este checkpoint) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, con 3.212 millones de parámetros. Este checkpoint es el resultado de un ajuste fino sobre ese modelo base, ejecutado durante 2.000 pasos de un total de 5.210, con un tamaño de batch de 16. El identificador del experimento (`SRmemo`, `ILSR`) apunta a una línea de investigación sobre memoria y aprendizaje por refuerzo en entornos de agentes textuales, probablemente ALFWorld.

La model card no aporta detalles sobre la composición del dataset de entrenamiento, el número de tokens vistos, ni si se emplearon técnicas de RLHF, DPO o aprendizaje por refuerzo con recompensas. Tampoco se documentan innovaciones técnicas específicas más allá de la estrategia de memoria `SRmemo` que da nombre al experimento. El repositorio incluye únicamente los pesos del paso 2.000; el estado del optimizador permanece en la máquina de entrenamiento, y la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git para reproducibilidad.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Capacidad potencial para tareas de agente textual en entornos tipo ALFWorld (manipulación de objetos, navegación por comandos), dado el contexto de entrenamiento.
- Soporte de tool calling y function calling: no documentado explícitamente para este checkpoint, aunque el modelo base lo soporta.
- Razonamiento multi-paso y planificación: no verificado en este checkpoint; el entrenamiento apunta a memoria en agentes.
- Capacidades multilingües: no documentadas; el modelo base es principalmente inglés con soporte limitado de otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en agentes textuales: el checkpoint puede utilizarse para reproducir o comparar experimentos de memoria en entornos ALFWorld, ya que fue entrenado específicamente para ese dominio.
- Auditoría de reproducibilidad: la carpeta `resume/` permite verificar la configuración, los hashes del dataset y el commit de git asociados al entrenamiento.
- Estudio de dinámicas de entrenamiento: al ser un checkpoint intermedio (paso 2.000 de 5.210), permite analizar la evolución del modelo a lo largo del entrenamiento frente al checkpoint final.
- Experimentos académicos de ajuste fino sobre Llama 3.2 3B: sirve como punto de partida para comparar estrategias de memoria (`SRmemo`) frente a alternativas.
- Evaluación de degradación o sobreajuste: al no estar completado el entrenamiento, puede usarse para estudiar el comportamiento de un modelo parcialmente ajustado en tareas de agente.
- Prototipado interno de pipelines de agentes en investigación: con las debidas cautelas, puede integrarse en entornos de simulación controlados para pruebas de razonamiento multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV (estimación típica de 8-10 GB para contexto moderado).
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,2 GB para pesos; en 4 bits, aproximadamente 1,6 GB (no se publican cuantizaciones oficiales, pero pueden generarse con herramientas estándar).
- GPU recomendadas: A100, H100 o L40S para inferencia en FP16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB o superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers (el formato safetensors es compatible con todas ellas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRmemo (este) | 3.212 M | no disponible (base: 128K) | llama3.2 | Hugging Face, checkpoint de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M | 128.000 tokens | llama3.2 | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 tokens (extensible a 128K) | Apache 2.0 | Hugging Face, modelo oficial |
| Phi-3.5-mini-instruct | 3.820 M | 128.000 tokens | MIT | Hugging Face, modelo oficial |

La comparación directa con alternativas es limitada porque este checkpoint no publica benchmarks ni documentación de rendimiento. Frente a los modelos oficiales de su misma categoría, su interés es exclusivamente de investigación y reproducibilidad, no de rendimiento generalista.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 2.000 de 5.210, por lo que no representa el resultado final del entrenamiento y puede presentar un rendimiento subóptimo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad en tareas generales ni en ALFWorld.
- Sesgos conocidos: hereda los sesgos del modelo base Llama 3.2 3B Instruct, no documentados para este checkpoint.
- Riesgo de alucinación: presente, como en cualquier modelo de lenguaje de su tamaño; no se ha evaluado específicamente.
- Limitaciones de contexto e idioma: no documentadas; el modelo base está orientado principalmente al inglés.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; debe revisarse antes de cualquier despliegue.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.
- Uso en producción no recomendado sin una evaluación exhaustiva previa, dado que se trata de un artefacto de investigación sin documentación de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.2000.5210
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
