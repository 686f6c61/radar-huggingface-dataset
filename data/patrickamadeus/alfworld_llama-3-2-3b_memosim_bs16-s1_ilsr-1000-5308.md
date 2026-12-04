# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.1000.5308

## Resumen

`alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.1000.5308` es un checkpoint de ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un punto intermedio de entrenamiento: concretamente el paso 1.000 de un calendario de 5.308 pasos, generado dentro de la ejecución identificada como `srralfmemos1`, con la variante (arm) `MemoSim` y la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo ALFWorld (entornos de agente textual con manipulación de objetos y navegación), aunque la model card no lo confirma explícitamente.

El repositorio contiene únicamente los pesos en formato safetensors (7,2 GB) y un directorio `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git. No se publica el estado del optimizador, que permanece en la máquina de entrenamiento. No hay información sobre composición del dataset, hiperparámetros, metodología de RLHF/DPO ni resultados de evaluación.

Por su naturaleza (checkpoint intermedio de un experimento de investigación, con 0 descargas y 0 likes en el momento de la consulta), este modelo debe considerarse material de reproducción experimental más que un artefacto listo para producción. Es relevante para quienes quieran reproducir o inspeccionar la dinámica de entrenamiento del proyecto `imagined-experience`, no como sustituto del Llama-3.2-3B-Instruct original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (la del modelo base Llama-3.2-3B-Instruct es 128.000 tokens, pero no se confirma que se preserve tras el ajuste) |
| Tipos de cuantización | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con 3.606.752.256 parámetros, normalización RMSNorm, activación SwiGLU y atención con RoPE. El checkpoint no introduce cambios arquitectónicos conocidos; es un ajuste fino sobre los pesos del modelo base.

El entrenamiento corresponde al paso 1.000 de un total de 5.308 pasos, con tamaño de batch 16 (según el sufijo `bs16`), dentro de la ejecución `srralfmemos1` y la variante `MemoSim` del repositorio `imagined-experience`. El nombre del artefacto incluye `alfworld`, lo que apunta a un ajuste orientado a tareas del entorno ALFWorld (agente textual que ejecuta comandos en un hogar simulado). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o aprendizaje por imitación. El directorio `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, que son la fuente fiable para reproducir el experimento. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, mezcla de expertos) más allá de la herencia del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de instrucciones y seguimiento de formato conversacional (chat template de Llama 3.2).
- Capacidad potencial para tareas de agente textual en entornos tipo ALFWorld (manipulación de objetos, navegación por habitaciones, cumplimiento de objetivos), dado el nombre del checkpoint; no verificada con evaluaciones publicadas.
- Soporte de tool calling / function calling: no confirmado tras el ajuste fino; el modelo base lo soporta de forma limitada.
- Razonamiento multi-paso y planificación: no confirmado.
- Capacidades multilingües: no disponibles; el modelo base soporta oficialmente 8 idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés), pero no se garantiza que el ajuste fino las preserve.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint y el directorio `resume/` para replicar el entrenamiento en el paso 1.000 y comparar la dinámica de la variante `MemoSim` frente a otras variantes del proyecto `imagined-experience`.
- Estudio de ajuste fino sobre Llama-3.2-3B-Instruct: analizar cómo evoluciona el comportamiento del modelo en un checkpoint intermedio frente al modelo base y frente al checkpoint final (paso 5.308), si se publica.
- Evaluación de agentes en ALFWorld: usar el modelo como política de agente en el entorno ALFWorld para medir tasas de éxito en tareas de manipulación de objetos, siempre que se valide previamente su rendimiento.
- Investigación sobre aprendizaje por experiencia imaginada: el nombre `MemoSim` y el repositorio `imagined-experience` sugieren un marco de simulación de memoria; el checkpoint sirve para inspeccionar cómo afecta ese paradigma a las respuestas del modelo.
- Generación de texto asistida en inglés: al heredar el modelo base, puede usarse para tareas de resumen, redacción y respuesta a preguntas en inglés, con la advertencia de que el ajuste fino puede haber degradado capacidades generales.
- Docencia y divulgación: ejemplo práctico de checkpoint intermedio con configuración de reproducción publicada, útil para explicar el ciclo de vida de un ajuste fino y la importancia de versionar configuraciones y hashes de dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2,5 GB (estimaciones a partir del número de parámetros, no verificadas con este checkpoint).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en fp16 con comodidad; RTX 4080 (16 GB) o RTX 4070 Ti (12 GB) para inferencia en fp16 con contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8 bits, y en tarjetas con 6-8 GB en 4 bits, siempre que se use un runtime compatible con safetensors o se convierta a GGUF.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), transformers con `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (`alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.1000.5308`) | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación, sin benchmarks |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,2 B (3.606.752.256) | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con evaluación publicada |
| `Qwen/Qwen2.5-3B-Instruct` | 3,1 B | 32.768 tokens (extensible a 131.072) | Apache 2.0 | Hugging Face | Alternativa de licencia permisiva y buen rendimiento en código y matemáticas |
| `google/gemma-2-2b-it` | 2,6 B | 8.192 tokens | Gemma Terms of Use | Hugging Face | Alternativa más pequeña, contexto más corto |

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han completado 1.000 de 5.308 pasos; el modelo no ha finalizado su calendario de entrenamiento y su calidad puede ser inferior a la del modelo base o a la de un checkpoint final.
- Ausencia total de evaluación: no hay benchmarks, ni métricas de pérdida, ni comparaciones publicadas; no se puede afirmar que mejore al modelo base en ninguna tarea.
- Sesgos conocidos: hereda los sesgos de Llama-3.2-3B-Instruct, que no se documentan en esta ficha; el ajuste fino puede amplificarlos o introducir otros nuevos según el dataset usado.
- Riesgo de alucinación: presente, como en cualquier modelo generativo de este tamaño; sin evaluaciones específicas no se puede cuantificar.
- Limitaciones de contexto e idioma: no se confirma que se preserve la ventana de 128.000 tokens del modelo base ni el soporte multilingüe oficial; el ajuste fino puede haber degradado ambos.
- Restricciones de licencia: la licencia llama3.2 (Llama 3.2 Community License) impone condiciones para uso comercial, redistribución y mención de "Built with Llama"; debe revisarse antes de cualquier despliegue en producción.
- Estado del optimizador no publicado: el directorio `resume/` contiene configuración, hashes y commit, pero no el estado del optimizador, por lo que la reanudación exacta del entrenamiento no es posible solo con este repositorio.
- Uso en producción no recomendado: 0 descargas y 0 likes, sin pipeline declarado, sin model card detallada y sin garantías de calidad; debe tratarse como material experimental.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.1000.5308
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
