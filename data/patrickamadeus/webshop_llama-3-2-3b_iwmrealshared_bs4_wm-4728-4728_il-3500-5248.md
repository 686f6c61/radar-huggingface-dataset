# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.3500.5248

## Resumen

webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.3500.5248 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct desarrollado por el usuario patrickamadeus en el contexto del repositorio github.com/patrickamadeus/imagined-experience. El modelo está especializado en la tarea WebShop (compra online), un entorno de referencia para agentes que deben navegar por un catálogo de productos y completar objetivos de compra sintéticos. Se trata de un experimento de investigación sobre modelos de mundo (world models) aplicados a agentes, no de un modelo de propósito general.

El entrenamiento se realizó en dos etapas secuenciales. La primera etapa (WM) consistió en 4.728 pasos sobre 18.911 filas de "modelo de mundo", donde el modelo aprende a predecir la siguiente observación a partir de un estado y una acción, incluyendo transiciones expertas y alternativas generadas por el propio Llama-3.2-3B-Instruct con el resultado real devuelto por el entorno. La segunda etapa (IL) es un ajuste por imitación sobre 15.678 filas expertas del conjunto osunlp/early-experience, con un schedule de 5.248 pasos del que se publica un snapshot en el paso 3.500 (0,89 épocas).

El modelo tiene 3.606.752.256 parámetros totales, un tamaño de repositorio de 7,2 GB y una ventana de contexto de entrenamiento de 4.096 tokens. Su relevancia es acotada: sirve como artefacto reproducible de un experimento de investigación sobre agentes y modelos de mundo, no como modelo listo para producción general. La licencia es llama3.2, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluacion especifica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA) de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.606 millones de parámetros. El entrenamiento se realizó con LlamaFactory SFT, learning rate 1e-5, schedule cosine con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. Un paso equivale a una actualización del optimizador sobre 4 filas (batch efectivo de 4).

El proceso consta de dos etapas. La etapa 1 (WM, world model) se ejecutó durante 4.728 pasos sobre 18.911 filas, lo que corresponde a 1,00 época completa. Estas filas codifican transiciones (estado, acción) -> siguiente observación, mezclando transiciones expertas con la observación real y alternativas propuestas por Llama-3.2-3B-Instruct con el resultado que devolvió el entorno real. La etapa 2 (IL, imitation learning) partió de los pesos de la etapa 1 y se programó para 5.248 pasos sobre 15.678 filas expertas del conjunto osunlp/early-experience (webshop/expert_sft.jsonl); los pesos publicados son un snapshot del paso 3.500, es decir, 0,89 épocas. El estado del optimizador no se publica; el directorio resume/ contiene la configuración exacta, hashes de dataset y commit de git.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en el entorno WebShop: interpretar observaciones de la tienda, seleccionar acciones (búsqueda, clic en producto, compra) y completar objetivos de compra.
- Modelado de mundo: predicción de la siguiente observación a partir de un estado y una acción, gracias a la etapa WM.
- Ajuste por imitación de trayectorias expertas en WebShop.
- Soporte de tool calling / function calling: no documentado específicamente para este ajuste; el modelo base lo soporta, pero no hay evaluación del ajuste en este aspecto.
- Capacidades multilingües: no evaluadas; se asume el comportamiento del modelo base, sin datos.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en agentes web: reproducir el experimento de modelos de mundo aplicados a WebShop y comparar el efecto de la etapa WM frente al ajuste solo por imitación. El nombre del checkpoint y el directorio resume/ permiten reconstruir exactamente la configuración.
- Evaluación de políticas de compra: usar el modelo como política de agente en el entorno WebShop para medir éxito y score con el protocolo de validación de verl-agent (256 episodios, semillas 1000+, 1.000 productos, 15 pasos, temperatura 0,4).
- Estudio de modelado de mundo: aprovechar la etapa WM para predecir transiciones (estado, acción) -> observación en entornos de comercio electrónico sintéticos y analizar la calidad de las predicciones.
- Baseline para ajustes por imitación: servir como punto de partida para nuevos experimentos de SFT sobre trayectorias expertas de WebShop, dado que se publican los pesos intermedios y la configuración completa.
- Reproducibilidad de experimentos: el repositorio incluye hashes de dataset y commit de git, lo que permite auditar y repetir el entrenamiento en máquinas propias.
- Docencia y divulgación: ilustrar el flujo completo de un pipeline de agente (world model + imitation learning) con un modelo de 3B parámetros que cabe en hardware modesto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre WebShop (256 episodios, protocolo de validación de verl-agent, semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4), con los pesos del paso 3.500 de 5.248:

| Metrica | Valor |
|---|---|
| Success rate | 31,2 |
| Score | 54,5 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB (no se publican pesos cuantizados, habría que generarlos).
- GPU recomendadas: A100, H100 o L40S para entrenamiento e inferencia a gran escala; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para inferencia en bf16 con contextos de hasta 4.096 tokens.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en bf16, y en tarjetas con 4-6 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors. Al ser un ajuste de Llama 3.2, es compatible con las herramientas habituales del ecosistema Llama.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMrealshared (este) | 3,6B | 4.096 | Agente WebShop (WM + IL) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| osunlp/early-experience (modelos del benchmark) | no disponible | no disponible | Agentes WebShop | no disponible | Hugging Face |

La comparación directa con otros ajustes específicos de WebShop no está disponible en la información proporcionada. El modelo base Llama-3.2-3B-Instruct tiene una ventana de contexto nominal de 128K tokens, muy superior a los 4.096 tokens usados en el entrenamiento de este ajuste, lo que limita el contexto efectivo del modelo especializado.

## Limitaciones y advertencias

- Modelo de investigación: es un artefacto de un experimento concreto, no un modelo validado para producción general.
- Especialización estrecha: el ajuste está orientado a WebShop; su rendimiento fuera de ese entorno no está evaluado y probablemente degrade las capacidades generales del modelo base.
- Snapshot intermedio: los pesos corresponden al paso 3.500 de un schedule de 5.248 (0,89 épocas), por lo que no es el checkpoint final del entrenamiento.
- Contexto limitado: la longitud máxima de entrenamiento es de 4.096 tokens, muy por debajo de los 128K del modelo base.
- Idiomas: no se han evaluado capacidades multilingües específicas para este ajuste.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros; en tareas de agente puede traducirse en acciones inválidas o compras incorrectas.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de entrenamiento (osunlp/early-experience y transiciones generadas por el propio modelo).
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse el texto completo de la licencia antes de cualquier uso en producción.
- Sin datos de benchmarks generales: no hay evaluación de MMLU, HumanEval ni similares, por lo que no se puede caracterizar su calidad fuera de WebShop.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.3500.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: osunlp/early-experience (webshop/expert_sft.jsonl), disponible en Hugging Face
- Entorno WebShop: referencia del benchmark WebShop (documentación del entorno de compra online)
