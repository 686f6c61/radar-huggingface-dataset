# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.5308.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.5308.5308 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint de investigación derivado de un entrenamiento sobre el entorno ALFWorld, un benchmark de agentes embodied que requiere que el modelo ejecute tareas de manipulación de objetos en un mundo de texto mediante comandos en lenguaje natural. El nombre del repositorio codifica los hiperparámetros y la configuración experimental: batch size 16, step 2 de muestreo, brazo "MemoSim" y un schedule de 5.308 pasos.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros totales (según los pesos en safetensors) y la licencia comunitaria Llama 3.2. No es un modelo de propósito general publicado con una model card descriptiva, sino un artefacto de investigación que documenta un experimento concreto de ajuste sobre tareas de agente. Por ello, la información disponible sobre datos de entrenamiento, capacidades y rendimiento es mínima.

Su relevancia es acotada: resulta útil para investigadores que quieran reproducir o comparar experimentos de aprendizaje de agentes sobre ALFWorld con Llama 3.2 3B, o para estudiar cómo el ajuste fino sobre tareas de manipulación afecta al comportamiento del modelo base. No está pensado como un modelo listo para producción ni como un asistente generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado sobre Llama-3.2-3B-Instruct |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la información) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (heredados del modelo base, no confirmados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamaño del repo | 7,2 GB |
| Paso de entrenamiento | 5.308 de 5.308 |
| Run / brazo | NR_RUN=srralfmemos2, arm MemoSim, branch repro/srreal |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only con 3.606.752.256 parámetros y atención causal estándar. El ajuste fino se realizó sobre el entorno ALFWorld, un benchmark de agentes que simula tareas domésticas de manipulación de objetos mediante texto. El nombre del repositorio indica un entrenamiento con batch size 16 ("bs16"), un schedule de 5.308 pasos completado íntegramente, y un brazo experimental denominado "MemoSim" dentro de un proyecto de investigación alojado en github.com/patrickamadeus/imagined-experience (rama repro/srreal).

La model card es deliberadamente escueta: solo confirma que se publican los pesos (no el estado del optimizador, que queda en la máquina de entrenamiento) y que el directorio `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o alguna innovación técnica adicional. La etiqueta "ILSR" y "MemoSim" sugieren un esquema de aprendizaje por imitación o simulación de memoria, pero no hay documentación pública que lo confirme.

## Capacidades

- Generación de texto y razonamiento general heredados de Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en entornos textuales tipo ALFWorld (manipulación de objetos, navegación, secuencias de acciones).
- Posible soporte de tool calling y function calling heredado del modelo base, aunque no confirmado tras el ajuste.
- Razonamiento multi-paso en entornos de agente, presumiblemente reforzado por el entrenamiento sobre ALFWorld.
- Capacidades multilingües heredadas del modelo base, no verificadas en la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Investigación en agentes embodied: usar el modelo como política de agente en ALFWorld para reproducir o comparar el experimento MemoSim frente a otras variantes de ajuste.
- Estudio de ajuste fino sobre Llama 3.2 3B: analizar cómo un entrenamiento de 5.308 pasos con batch size 16 sobre tareas de manipulación afecta al comportamiento del modelo base en tareas generales.
- Evaluación de transferencia: medir si las habilidades de agente adquiridas en ALFWorld se transfieren a otros entornos textuales de planificación.
- Baseline en experimentos de aprendizaje por imitación: servir como punto de referencia para nuevos brazos experimentales del proyecto imagined-experience.
- Análisis de degradación de capacidades: comparar las respuestas del modelo ajustado frente al Llama-3.2-3B-Instruct original en benchmarks de lenguaje general para detectar olvido catastrófico.
- Docencia y divulgación: ilustrar el ciclo completo de un experimento de ajuste fino de un modelo pequeño sobre un benchmark de agentes, dado que el repositorio incluye configuración, hashes y commit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y KV cache (en torno a 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB; en 4 bits: aproximadamente 2,5-3 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 con throughput alto; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos safetensors a los formatos correspondientes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigación sobre ALFWorld |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (según model card oficial) | llama3.2 | Hugging Face, ampliamente usado | Modelo base, propósito general |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K (ampliable) | Apache 2.0 | Hugging Face | Alternativa generalista con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | MIT | Hugging Face | Alternativa generalista con licencia permisiva |

La comparación con el modelo base es la más relevante: este checkpoint hereda la arquitectura y licencia de Llama-3.2-3B-Instruct pero sustituye su ajuste generalista por uno orientado a agentes en ALFWorld. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y el propósito (investigación de agentes frente a uso generalista). No hay datos de rendimiento publicados para este checkpoint que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de investigación sin model card descriptiva: no hay documentación sobre datos de entrenamiento, composición del dataset ni metodología detallada.
- Riesgo de olvido catastrófico: el ajuste fino intensivo sobre ALFWorld (5.308 pasos) puede degradar capacidades generales del modelo base.
- Sesgos: no documentados; se heredan los del modelo base Llama 3.2 y los del dataset de ALFWorld.
- Riesgo de alucinación: presente, como en cualquier modelo generativo; no evaluado para este checkpoint.
- Limitaciones de contexto e idioma: no confirmadas; se asumen las del modelo base, pero el ajuste puede haber alterado el comportamiento multilingüe.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; no es una licencia de código abierto permisiva.
- Sin garantías de producción: no hay benchmarks, ni evaluaciones de seguridad, ni soporte del autor; no recomendado para despliegues en producción sin una evaluación propia exhaustiva.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.5308.5308
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Benchmark ALFWorld: no disponible en la información proporcionada
- Paper o blog del experimento: no disponible en la información proporcionada
