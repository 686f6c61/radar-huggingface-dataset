# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1592.2287

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1592.2287 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en el entorno ScienceWorld, un benchmark de tareas científicas interactivas en el que un agente debe ejecutar acciones de texto para resolver experimentos. El entrenamiento se ha realizado mediante aprendizaje por imitación (imitation learning) sobre trayectorias de experto, es decir, pares estado-acción extraídos de trayectorias resueltas.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer decoder-only denso, 3.606.752.256 parámetros reales según los pesos en safetensors) y se distribuye bajo la licencia llama3.2. El checkpoint publicado corresponde al paso 1.592 de un schedule de 2.287 pasos, por lo que es una instantánea intermedia del entrenamiento (1,34 épocas sobre 38.119 filas de experto). Su relevancia es acotada: es un artefacto de investigación orientado a agentes en entornos simulados, no un modelo de propósito general.

El resultado reportado por el autor es una tasa de éxito de 70,5 en ScienceWorld sobre los 200 juegos de test de AgentGym (y los 139 no vistos), con 30 rondas y temperatura 0,4. No se han publicado resultados en benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Llama 3.2 3B: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (hereda los del modelo base, sin verificación publicada) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con atención por causalidad estándar y 3.606.752.256 parámetros. El ajuste es un full fine-tune (no LoRA ni adaptadores) realizado con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento son 38.119 trayectorias de experto del benchmark ScienceWorld, con una muestra por estado y las respuestas anteriores reducidas a la acción. El batch efectivo es de 32 filas por paso de optimizador, y el schedule completo consta de 2.287 pasos (1,34 épocas sobre las 38.119 filas). El checkpoint publicado es una instantánea en el paso 1.592, no el modelo final del schedule. No se reporta uso de RLHF, DPO ni decodificación especulativa; la innovación es la especialización por imitación en un entorno agéntico concreto.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama 3.2 3B Instruct, aunque el ajuste está orientado a la tarea ScienceWorld.
- Ejecución de acciones de agente en entornos de texto: dado un estado del entorno, produce la siguiente acción (formato estado -> acción).
- Razonamiento multi-paso dentro de episodios de hasta 30 rondas en ScienceWorld.
- Comprensión de instrucciones en formato de diálogo (modelo base Instruct).
- Capacidades multilingües: no verificadas; dependen del modelo base y no se documentan en la model card.
- Tool calling / function calling: no documentado para este ajuste.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes para entornos científicos simulados: el modelo actúa como política de imitación en ScienceWorld, generando la siguiente acción a partir del estado observado; es adecuado porque se ha entrenado exactamente sobre pares estado-acción de ese benchmark.
- Evaluación de métodos de imitation learning: sirve como referencia reproducible (seed 0, hiperparámetros documentados) para comparar variantes de SFT y schedules en tareas agénticas.
- Baseline para experimentos de RL sobre agentes: al ser un checkpoint intermedio, puede usarse como inicialización para etapas posteriores de refinamiento con recompensa en entornos de texto.
- Estudio de generalización a juegos no vistos: el autor reporta resultados sobre los 139 juegos no vistos de AgentGym, lo que permite analizar la transferencia dentro del mismo dominio.
- Prototipado de pipelines de agentes con LlamaFactory: el modelo se integra en flujos SFT existentes y sirve para validar infraestructura de entrenamiento e inferencia con Llama 3.2 3B.
- Docencia y reproducción de experimentos: al ser un modelo pequeño (3,6B parámetros) y con receta detallada, es viable reproducir el ajuste en hardware modesto para fines formativos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ScienceWorld (AgentGym, 200 juegos de test y 139 no vistos) | Tasa de éxito, 30 rondas, temperatura 0,4 | 70,5 (checkpoint paso 1.592 de 2.287) |

No se han publicado resultados de benchmarks de lenguaje general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB según longitud de contexto.
- En cuantización de 8 bits: alrededor de 3,6 GB de pesos; en 4 bits, alrededor de 1,8 GB (estimaciones a partir del número de parámetros; no se publican cuantizaciones oficiales).
- GPU recomendadas: A100, H100 o L40S para despliegue en bf16 con contexto completo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 o cuantizada.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8/4 bits, y en 12-16 GB en bf16.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con LlamaFactory; al ser un Llama 3.2 estándar, es compatible con el ecosistema habitual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1592.2287 | 3,6B | 4.096 (entrenamiento) | Agente ScienceWorld (imitation learning) | llama3.2 | Hugging Face, 40 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (nativo del base) | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente para ScienceWorld de AgentGym | no disponible | no disponible | Agentes en entornos de texto | no disponible | no disponible |

La comparación cuantitativa con alternativas de la misma categoría (políticas de agente para ScienceWorld) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.592 de 2.287): no representa el modelo final del schedule y su rendimiento puede diferir del de un entrenamiento completado.
- Especialización estrecha: el ajuste está orientado a ScienceWorld y puede degradar el rendimiento en tareas generales de lenguaje respecto al modelo base.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar acciones no válidas o inventar observaciones; en entornos agénticos esto se traduce en fallos de ejecución.
- Contexto limitado a 4.096 tokens en entrenamiento; no se documenta soporte de ventanas mayores en este ajuste.
- Idiomas no documentados: no hay verificación de capacidades multilingües específicas.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, incluidos requisitos de atribución y restricciones de uso aceptable.
- Sesgos: no se documentan evaluaciones de sesgo; al heredar el modelo base, arrastra sus sesgos conocidos.
- Reproducibilidad: el autor documenta hiperparámetros y semilla, pero no se publican curvas de entrenamiento ni resultados por juego.
- Trazabilidad: el repositorio tiene 40 descargas y 0 likes, sin pipeline declarado; conviene verificar la integridad de los pesos antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1592.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ScienceWorld (benchmark): no disponible en la informacion proporcionada
- AgentGym (entorno de evaluación): no disponible en la informacion proporcionada
- LlamaFactory (framework de entrenamiento): no disponible en la informacion proporcionada
