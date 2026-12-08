# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.5308.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.5308.5308` es un ajuste fino (fine-tune) completo de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint de investigación procedente de un entrenamiento de 5.308 pasos sobre el entorno ALFWorld, un benchmark de agentes encarnados en texto donde el modelo debe navegar habitaciones, manipular objetos y completar tareas domésticas mediante comandos en lenguaje natural. El nombre codifica la configuración del experimento: brazo `SRreal`, rama `repro/srreal` y ejecución `srralfq38_s1`.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros totales, y se distribuye únicamente en formato safetensors (7,2 GB). No incluye estado del optimizador; el autor indica que este permanece en la máquina de entrenamiento y que el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git.

Su relevancia es acotada: no es un modelo de propósito general ni un lanzamiento de producción, sino un artefacto reproducible de un experimento de investigación sobre aprendizaje por experiencia imaginada (imagined experience) aplicado a agentes. Resulta útil para quienes quieran replicar o auditar el experimento, no como base para despliegues comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 3B Instruct, no confirmada en la model card) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención causal estándar, normalización RMSNorm y activaciones SwiGLU, sin mezcla de expertos. El fine-tune parte del checkpoint instructivo oficial de Meta y se entrena durante 5.308 pasos con un tamaño de batch de 16 (indicado por `bs16` en el nombre), sobre el entorno ALFWorld. El autor no detalla en la model card el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

El elemento técnico diferenciador no está en la arquitectura sino en el protocolo experimental: el identificador `ILSR` y la referencia al repositorio `imagined-experience` sugieren un entrenamiento de imitación o refuerzo con experiencia imaginada (rollouts sintéticos generados por el propio modelo o por un profesor), en la rama `repro/srreal`. La reproducibilidad está explícitamente soportada mediante el directorio `resume/`, que contiene la configuración de entrenamiento, los hashes del dataset y el commit de git exacto.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en entornos textuales tipo ALFWorld: navegación entre habitaciones, localización y manipulación de objetos, y cumplimiento de instrucciones de varios pasos.
- Razonamiento multi-paso orientado a acción, entrenado específicamente para secuencias de comandos en un entorno de texto.
- Capacidad multilingüe: no confirmada para este fine-tune; la del modelo base no se ha verificado en la información disponible.
- Soporte de tool calling y function calling: no confirmado en la model card; el modelo base lo soporta de forma parcial, pero el fine-tune puede haber degradado esta capacidad.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes encarnados de texto: sirve como checkpoint de referencia para comparar estrategias de entrenamiento sobre ALFWorld y medir tasas de éxito en tareas domésticas simuladas.
- Reproducción de experimentos: junto con el directorio `resume/` y el repositorio `imagined-experience`, permite reentrenar o auditar el pipeline completo con la misma configuración y datos.
- Evaluación de aprendizaje por experiencia imaginada: útil para estudiar si los rollouts sintéticos mejoran la generalización en tareas de manipulación de objetos frente al modelo base sin ajustar.
- Baseline en benchmarks de agentes: puede emplearse como punto de comparación en estudios sobre planificación y ejecución de acciones en entornos textuales.
- Análisis de degradación de capacidades: permite medir cuánto pierde un modelo instructivo de 3B en tareas generales (generación libre, código) tras un fine-tune intensivo en un dominio estrecho.
- Docencia y divulgación: ejemplo compacto y reproducible de fine-tune completo sobre un modelo pequeño, adecuado para explicar pipelines de entrenamiento de agentes sin requerir infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de tasa de éxito en ALFWorld, MMLU, HumanEval ni GSM8K, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, en torno a 8-10 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para inferencia en FP16 con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama, siempre que se conviertan los pesos safetensors a GGUF para las dos últimas.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38 (este) | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas | Fine-tune de investigación sobre ALFWorld |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (según model card oficial) | llama3.2 | Hugging Face, ampliamente usado | Modelo base instructivo de propósito general |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K (ampliable) | Apache 2.0 | Hugging Face | Alternativa de propósito general con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | MIT | Hugging Face | Alternativa compacta con buen rendimiento en razonamiento |

La comparación directa con alternativas de propósito general no es del todo justa: este checkpoint está especializado en un entorno concreto y no se han publicado métricas que permitan situarlo frente a ellas en tareas abiertas.

## Limitaciones y advertencias

- Modelo de investigación sin validación externa: cero descargas y cero likes en el momento de la ficha, sin evaluación independiente publicada.
- Especialización estrecha: el fine-tune sobre ALFWorld puede degradar capacidades generales del modelo base, como generación libre, código o matemáticas.
- Riesgo de alucinación: elevado en tareas fuera del dominio de entrenamiento, dado el ajuste intensivo sobre un entorno sintético.
- Idiomas: no confirmados; es probable que el rendimiento fuera del inglés sea inferior al del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- Contexto: la longitud efectiva de contexto tras el fine-tune no está documentada y podría diferir de la del modelo base.
- Reproducibilidad parcial: el estado del optimizador no se distribuye, por lo que reanudar el entrenamiento exactamente requiere reconstruirlo a partir de la configuración en `resume/`.
- Sin garantías de soporte: el autor no ofrece mantenimiento ni actualizaciones del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.5308.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- ALFWorld (benchmark): no disponible en la información proporcionada
- Paper asociado: no disponible en la información proporcionada
