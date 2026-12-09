# patrickamadeus/textcraft_Llama-3.2-3B_IWMreal_bs32-s2_WM.308.308_IL.50.148

## Resumen

El modelo `textcraft_Llama-3.2-3B_IWMreal_bs32-s2_WM.308.308_IL.50.148` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face. Se trata de un experimento de investigación orientado al benchmark TextCraft, un entorno de razonamiento multi-paso basado en texto donde el modelo debe planificar secuencias de acciones para alcanzar objetivos de crafteo. El nombre del repositorio codifica el pipeline de entrenamiento: primero una etapa de modelado de mundo (world-model) sobre 9.855 filas de transiciones estado-acción-observación, y después una etapa de imitación de trayectorias expertas (2.992 trayectorias del dataset `osunlp/early-experience`).

El modelo conserva la arquitectura Transformer decoder-only de Llama 3.2 3B, con 3.606.752.256 parámetros totales y un contexto declarado durante el entrenamiento de 4.096 tokens. Es relevante como artefacto de investigación para quienes estudian el entrenamiento de agentes sobre entornos textuales, ya que publica los pesos intermedios de una etapa de imitación (paso 50 de 148) y reporta un resultado concreto de éxito del 40,0 % en 170 objetivos del benchmark.

No obstante, se trata de un modelo de nicho: pocas descargas (27), sin likes, sin pipeline declarado y con documentación limitada a la model card. No está pensado como modelo de propósito general, sino como un checkpoint experimental dentro de una línea de trabajo sobre modelado de mundo y aprendizaje por imitación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (heredados de Llama 3.2, sin confirmar por el autor) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un Transformer decoder-only denso con atención causal estándar y 3.606 millones de parámetros. El ajuste se realizó con LlamaFactory en modalidad SFT de ajuste completo, con learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. Un paso equivale a una actualización del optimizador sobre 32 filas efectivas (bs32-s2).

El entrenamiento se estructuró en dos etapas. La primera, etiquetada como `WM.308.308`, consistió en modelado de mundo sobre 9.855 filas de tipo (estado, acción) → siguiente observación, incluyendo transiciones expertas; se completó una época completa (paso 308 de 308). La segunda, `IL.50.148`, es la etapa de imitación sobre 2.992 trayectorias expertas del dataset `osunlp/early-experience` (fichero `textcraft/expert_sft.jsonl`), una fila por paso; los pesos publicados corresponden al paso 50 de 148, es decir, 0,53 épocas, por lo que se trata de un snapshot intermedio y no de un modelo convergido. No se incluye el estado del optimizador, solo los pesos.

## Capacidades

- Generación de texto y razonamiento multi-paso en entornos textuales, entrenado específicamente para el benchmark TextCraft.
- Planificación de secuencias de acciones orientadas a objetivos de crafteo dentro de ese entorno.
- Modelado de mundo: predicción de la siguiente observación a partir de un estado y una acción, adquirida en la primera etapa de entrenamiento.
- Imitación de trayectorias expertas: reproducción de planes de resolución del benchmark.
- Herencia potencial de las capacidades de instrucción de Llama 3.2 3B Instruct (conversación, código, matemáticas básicas), aunque no verificadas ni declaradas por el autor.
- Soporte de tool calling y function calling: no disponible como capacidad declarada.
- Capacidades multimodales, de audio o de modo thinking: no disponibles.

## Casos de uso

- Investigación en aprendizaje por imitación para agentes: el checkpoint permite analizar la evolución del rendimiento entre el paso 50 y el paso 148 de la etapa de imitación, útil para estudiar curvas de aprendizaje en entornos textuales.
- Estudio de modelado de mundo en entornos de texto: la primera etapa del pipeline (predicción de transiciones estado-acción-observación) puede reproducirse y compararse con alternativas como MemoSim, mencionada en la model card.
- Reproducción de experimentos del benchmark TextCraft: el resultado reportado (40,0 % de éxito en 170 objetivos sin trayectoria publicada, 20 rondas, temperatura 0,4) sirve como referencia para comparar métodos de planificación.
- Evaluación de ajuste fino completo frente a LoRA/PEFT en modelos de 3B: la configuración (lr 1e-5, bf16, AdamW 8-bit) es un punto de partida documentado para experimentos de bajo coste en una sola GPU.
- Generación de trayectorias sintéticas para aumento de datos: el modelo puede emplearse para producir planes candidatos en TextCraft que después se filtren por éxito, alimentando nuevos ciclos de entrenamiento.
- Docencia y divulgación sobre pipelines de agentes: el esquema de nombres del repositorio documenta de forma explícita cada etapa, pasos y épocas, lo que lo convierte en un ejemplo didáctico de trazabilidad de experimentos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| TextCraft | Tasa de exito | 40,0 | 170 objetivos sin trayectoria publicada, 1 episodio por objetivo, 20 rondas, temperatura 0,4, pesos en la actualizacion 50 de 148 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2,2 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB) y en tarjetas de 6-8 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; al ser un ajuste de Llama 3.2 3B, las herramientas estándar del ecosistema Llama son compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IWMreal (este) | 3,6 B | 4.096 | Agente TextCraft (WM + IL) | llama3.2 | Hugging Face, 27 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K | Instruccion general | llama3.2 | Hugging Face, ampliamente usado |
| osunlp/early-experience (referencia de datos) | no disponible | no disponible | Dataset de trayectorias expertas | no disponible | Hugging Face |

La comparación con el modelo base es la más informativa: este ajuste sacrifica el contexto largo nativo (128 K) al entrenar con 4.096 tokens y especializa el modelo en un único entorno, por lo que no es un sustituto del Instruct original para tareas generales. No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 50 de 148 de la segunda etapa (0,53 épocas), por lo que el modelo no ha completado su schedule de imitación.
- Especialización estrecha: entrenado exclusivamente para TextCraft; su rendimiento fuera de ese entorno no está evaluado y probablemente degrade las capacidades generales del modelo base.
- Contexto reducido: el entrenamiento a 4.096 tokens limita el uso práctico frente a los 128 K del Llama 3.2 3B Instruct original.
- Riesgo de alucinación: sin datos de evaluación fuera del benchmark; el modelado de mundo puede generar transiciones plausibles pero incorrectas.
- Idiomas: no declarados por el autor; no se confirma el multilingüismo heredado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos de la licencia Llama 3.2 antes de cualquier despliegue en producción.
- Sin pipeline declarado, sin likes y con muy pocas descargas: no hay evidencia de validación por parte de la comunidad.
- Sesgos: no documentados por el autor; se heredan los del modelo base y los del dataset de trayectorias expertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMreal_bs32-s2_WM.308.308_IL.50.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
