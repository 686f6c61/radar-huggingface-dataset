# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.1000.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.1000.5308` es un checkpoint de ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un artefacto de investigación procedente de una ejecución de entrenamiento concreta (identificada como `srralfq38_s2`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`) sobre el entorno ALFWorld, un benchmark de agentes que resuelve tareas de manipulación de objetos en mundos textuales simulados.

El checkpoint corresponde al paso 1.000 de un calendario de entrenamiento de 5.308 pasos. El autor publica únicamente los pesos, manteniendo el estado del optimizador en la máquina de entrenamiento; la carpeta `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes de los datasets y el commit de git, lo que facilita la reproducibilidad del experimento. Por tanto, no es un modelo de propósito general ni un lanzamiento de producto, sino una instantánea intermedia de un experimento de investigación en aprendizaje por refuerzo o ajuste supervisado orientado a agentes.

La relevancia de esta ficha es limitada para uso en producción: se trata de un modelo derivado con licencia Llama 3.2, sin descargas ni likes en el momento de la consulta, sin pipeline declarado y sin resultados de benchmarks publicados. Su interés principal radica en la trazabilidad del experimento y en servir como referencia para quienes reproduzcan el trabajo de `imagined-experience` sobre ALFWorld con Llama 3.2 3B Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el checkpoint no lo declara) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento publicado | 1.000 de 5.308 |
| Entorno de entrenamiento | ALFWorld (run `srralfq38_s2`, rama `repro/srreal`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE de Llama 3, con aproximadamente 3.600 millones de parámetros. El checkpoint no modifica la arquitectura; únicamente ajusta los pesos mediante un proceso de entrenamiento posterior sobre el entorno ALFWorld. El nombre del repositorio codifica la configuración: `SRq38` (probablemente la variante de la señal de recompensa o del brazo experimental), `bs16` (batch size 16), `s2` (semilla o escenario 2) e `ILSR.1000.5308` (paso 1.000 de un total de 5.308).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO o aprendizaje por refuerzo con recompensas basadas en tareas. El autor indica que la configuración exacta, los hashes de los datasets y el commit de git están en la carpeta `resume/` del repositorio de entrenamiento, pero esa información no se incluye en la model card. Tampoco se documentan innovaciones técnicas específicas más allá del propio procedimiento experimental del proyecto `imagined-experience`.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados del modelo base Llama 3.2 3B Instruct (no se documenta una lista explícita de idiomas para este checkpoint).
- Razonamiento multi-paso orientado a tareas de agente, dado el ajuste sobre ALFWorld.
- Ejecución de acciones en entornos textuales simulados (manipulación de objetos, navegación entre habitaciones, cumplimiento de instrucciones compuestas).
- Capacidad de seguir instrucciones y mantener formato de conversación chat, heredada del modelo Instruct base.
- Soporte de tool calling y function calling: no documentado para este checkpoint concreto.
- Modo de razonamiento explícito (thinking mode): no documentado.
- Capacidades de visión o audio: no disponibles (el modelo base es solo texto).
- Capacidades multilingües: no documentadas específicamente para este checkpoint.

## Casos de uso

- Investigación en agentes sobre ALFWorld: el checkpoint sirve para reproducir y comparar los resultados del run `srralfq38_s2` frente a otras variantes del proyecto `imagined-experience`, evaluando la tasa de éxito en tareas de manipulación de objetos.
- Reproducibilidad de experimentos: al publicarse los pesos junto con la configuración y los hashes en `resume/`, permite a otros investigadores reanudar el entrenamiento desde el paso 1.000 o auditar el estado intermedio del modelo.
- Análisis de dinámica de entrenamiento: al ser un checkpoint intermedio, es útil para estudiar cómo evolucionan las capacidades agénticas entre el paso 1.000 y el 5.308, comparando ambos extremos del calendario.
- Evaluación de técnicas de ajuste sobre modelos pequeños: Llama 3.2 3B es un tamaño manejable para experimentar con métodos de RL o supervisión en entornos simulados sin requerir clústeres grandes.
- Generación de trayectorias sintéticas para data augmentation: las salidas del modelo en ALFWorld pueden emplearse como datos de entrenamiento para modelos mayores o para filtrar trayectorias exitosas.
- Docencia y demostraciones: sirve como ejemplo práctico de fine-tuning de un modelo Instruct sobre un benchmark de agentes, con trazabilidad completa del experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos, con 6-8 GB totales recomendados.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): alrededor de 2,2-2,5 GB de pesos, con 4-6 GB totales recomendados.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción o evaluación por lotes; RTX 4090, RTX 3090, RTX 4080 para uso individual.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en 4 bits incluso en GPUs con 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con `AutoModelForCausalLM`. Al ser un checkpoint de investigación sin pipeline declarado, conviene validar la carga con `transformers` antes de integrarlo en servidores de inferencia.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entorno de ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.1000.5308 | 3.606.752.256 | no disponible | ALFWorld (paso 1.000/5.308) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones (aprox.) | 128.000 tokens | Instrucción general | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3.090 millones (aprox.) | 32.768 tokens | Instrucción general | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820 millones (aprox.) | 128.000 tokens | Instrucción general | MIT | Hugging Face |

La comparación es orientativa: el checkpoint de `patrickamadeus` es un artefacto de investigación especializado en ALFWorld, mientras que los otros tres son modelos Instruct de propósito general. No se dispone de métricas comparables de rendimiento para el checkpoint analizado.

## Limitaciones y advertencias

- Modelo de investigación sin validación externa: cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni evaluación publicada.
- Checkpoint intermedio: corresponde al paso 1.000 de 5.308, por lo que no representa el estado final del entrenamiento y puede tener un rendimiento inferior al del modelo completamente entrenado.
- Sesgos: no documentados para este checkpoint; hereda los sesgos del modelo base Llama 3.2 3B Instruct, que no se detallan en la model card.
- Riesgo de alucinación: no evaluado; el ajuste sobre un entorno simulado como ALFWorld no garantiza un comportamiento fiable fuera de ese dominio.
- Limitaciones de contexto e idioma: no se declaran longitudes de contexto ni idiomas soportados para este checkpoint; conviene asumir las del modelo base y verificar empíricamente.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la Licencia Comunitaria de Llama 3.2, que incluye restricciones (por ejemplo, límites de usuarios mensuales para ciertos usos y obligaciones de atribución). Es necesario revisar el texto completo antes de cualquier despliegue comercial.
- Al ser un derivado de Llama, se deben cumplir las políticas de uso aceptable de Meta y conservar los avisos de atribución ("Built with Llama").
- No apto para producción sin evaluación previa: la ausencia de benchmarks, de documentación de datos de entrenamiento y de pruebas de robustez desaconseja su uso directo en sistemas críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.1000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento (referenciado en la model card): https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Benchmark ALFWorld: https://alfworld.github.io/
