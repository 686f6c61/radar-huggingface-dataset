# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.500.2287

## Resumen

scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.500.2287 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct desarrollado por el usuario patrickamadeus, orientado a la resolución de tareas de razonamiento agéntico dentro del entorno ScienceWorld, un benchmark de experimentos científicos interactivos. El modelo no es un lanzamiento generalista, sino un checkpoint de investigación publicado como parte de una línea de experimentos sobre entrenamiento con filas de auto-reflexión (self-reflection) y trayectorias expertas del dataset Early Experience (osunlp/early-experience).

El checkpoint corresponde al paso 500 de un schedule de 2.287 pasos, es decir, aproximadamente 0,22 épocas sobre 73.184 filas, por lo que los pesos representan una instantánea intermedia y no un modelo entrenado hasta convergencia. La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer decoder-only denso de 3.606.752.256 parámetros reales (según safetensors), con contexto de entrenamiento limitado a 4.096 tokens.

Su relevancia es acotada y fundamentalmente experimental: sirve como referencia reproducible para estudiar cómo el entrenamiento supervisado con datos de reflexión afecta al rendimiento agéntico en ScienceWorld. No está pensado para uso en producción general ni para tareas fuera del dominio del benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2 3B) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponible (heredados del modelo base, sin documentar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con atención causal estándar, y se somete a un ajuste fino completo (no LoRA) mediante LlamaFactory SFT. La configuración de entrenamiento emplea learning rate 1e-5, scheduler coseno con un 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 32 filas por paso, donde un paso equivale a una actualización del optimizador.

La etapa documentada, etiquetada ILSR, combina dos fuentes de datos mezcladas y barajadas: 38.119 trayectorias expertas liberadas (una muestra por estado, con las respuestas anteriores reducidas a la acción) y 35.065 filas de reflexión liberadas del dataset osunlp/early-experience (también con las respuestas previas reducidas a la acción). En total, 73.184 filas sobre las que se completan 2.287 pasos, equivalentes a 0,22 épocas. El checkpoint publicado es una instantánea del paso 500, no el resultado final del schedule. La etiqueta SR hace referencia al brazo de self-reflection (Early Experience) del experimento.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas agénticas multi-paso en el entorno ScienceWorld: interpretación de observaciones, selección de acciones y encadenamiento de comandos dentro de la simulación.
- Razonamiento científico elemental orientado a experimentos interactivos (manipulación de objetos, medición, aplicación de procedimientos).
- Ajuste específico para reducir las respuestas previas a la acción, lo que favorece la emisión de comandos concisos en entornos agénticos.
- Capacidades multilingües: no documentadas en la model card; se asumen las del modelo base sin verificación.
- Soporte de tool calling / function calling: no documentado para este ajuste.
- Modo thinking explícito, visión o audio: no disponible.

## Casos de uso

- Investigación en aprendizaje agéntico: utilizar el checkpoint como línea base reproducible para comparar el efecto del entrenamiento con filas de reflexión frente a ajustes solo con trayectorias expertas en ScienceWorld.
- Evaluación de checkpoints intermedios: al ser una instantánea del paso 500 de 2.287, permite estudiar la curva de aprendizaje y el rendimiento temprano del SFT con datos mixtos.
- Reproducción de experimentos de self-reflection: sirve para replicar el brazo SR del estudio y contrastar la métrica de éxito reportada (46,0 en 200 partidas de test).
- Generación de agentes para entornos simulados de laboratorio: el modelo puede integrarse en bucles de agente que reciban observaciones textuales y emitan acciones dentro de simuladores científicos.
- Fine-tuning posterior con datos propios: al ser un ajuste completo sobre Llama 3.2 3B, puede reutilizarse como punto de partida para dominios agénticos específicos con presupuesto de cómputo moderado.
- Docencia y experimentación académica: su tamaño de 3,6 mil millones de parámetros permite ejecutarlo en hardware de una sola GPU para prácticas de ajuste fino y evaluación de agentes.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test y 139 no vistas) | 30 rondas, temperatura 0.4, pesos en la actualización 500 de 2.287 | Éxito 46,0 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras pruebas generales para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 10-12 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, en torno a 2 GB, aunque no se han publicado versiones GGUF oficiales.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX A6000 para inferencia en precisión completa.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090), y en tarjetas de 8 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama previa conversión a GGUF; al publicarse solo safetensors, la conversión corre a cargo del usuario.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR (este) | 3,6 B | 4.096 | 46,0 de éxito (checkpoint paso 500) | llama3.2 | Hugging Face, 44 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | no disponible | llama3.2 | Hugging Face, ampliamente distribuido |
| Modelos del estudio Early Experience (osunlp) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación directa con otros ajustes del mismo benchmark no puede completarse porque la información disponible no incluye sus resultados numéricos.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de 2.287, por lo que el modelo no ha completado su schedule de entrenamiento y su rendimiento puede estar por debajo del óptimo previsto.
- Entrenamiento con solo 0,22 épocas sobre 73.184 filas: riesgo de infraajuste y de comportamiento inestable fuera de las distribuciones vistas.
- Especialización estrecha: el ajuste está orientado a ScienceWorld; su rendimiento en tareas generales de conversación, código o matemáticas puede degradarse respecto al modelo base.
- Contexto limitado a 4.096 tokens durante el entrenamiento, muy por debajo de la ventana nativa del modelo base (128.000 tokens).
- Idiomas soportados no documentados; no hay garantía de calidad multilingüe tras el ajuste.
- Riesgo de alucinación inherente a los modelos de 3 B de parámetros, agravado por el ajuste específico de dominio.
- Sesgos: no documentados por el autor; se heredan los del modelo base y los del dataset Early Experience.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Llama 3.2, que impone restricciones y obligaciones de atribución; conviene revisarla antes de cualquier despliegue en producción.
- Trazabilidad limitada: 44 descargas, 0 likes y ausencia de pipeline declarado; no es un modelo validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.500.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Repositorio LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
