# patrickamadeus/textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.100.176

## Resumen

`textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.100.176` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus. No se trata de un modelo de propósito general, sino de un checkpoint intermedio de un experimento de investigación centrado en el benchmark TextCraft, un entorno de texto donde un agente debe fabricar objetos combinando materiales mediante planificación multi-paso. El modelo forma parte del repositorio `patrickamadeus/imagined-experience`, que estudia la "experiencia imaginada" (MemoSim) como mecanismo de aprendizaje.

El checkpoint corresponde al paso 100 de un calendario de 176 actualizaciones del optimizador, es decir, un snapshot tomado a mitad del entrenamiento (0,57 épocas sobre 5.623 filas). El entrenamiento combina 2.992 trayectorias expertas publicadas con 2.631 filas de reflexión generadas por Qwen3.8-27B-FP8, cuyos resultados fueron predichos por MemoSim a partir de memoria sin retroceso temporal. El resultado reportado es una tasa de éxito del 46,5 % en los 170 objetivos de TextCraft sin trayectoria publicada.

Por su naturaleza, es un artefacto de investigación con 25 descargas y sin likes, orientado a reproducir un experimento concreto, no a un uso general en producción. Su relevancia es académica: documenta una metodología de entrenamiento con datos sintéticos de reflexión para tareas de planificación agéntica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, fine-tune completo) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Llama 3.2 3B: 128K |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas estándar) |
| Idiomas soportados | no disponible (heredados del modelo base, sin verificación) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapa | paso 100 de 176 (snapshot intermedio) |
| Tamano del repo | 7,2 GB |
| Descargas | 25 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de Llama-3.2-3B-Instruct, un transformer decoder-only de 3.606 millones de parámetros con atención agrupada (GQA) y RoPE, la arquitectura estándar de la familia Llama 3.2. No hay modificaciones arquitectónicas: se conservan todos los componentes del modelo base, incluida su ventana de contexto nativa de 128K tokens, aunque el entrenamiento se realizó con una longitud máxima de 4.096 tokens.

El entrenamiento se llevó a cabo con LlamaFactory en modo SFT, con learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, semilla 0 y batch efectivo de 32 filas por paso. La etapa 1 (ILSR) mezcla y baraja 2.992 trayectorias expertas liberadas (osunlp/early-experience, textcraft/expert_sft.jsonl) con 2.631 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base, cuyos resultados fueron predichos por MemoSim desde memoria sin rewind y filtrados con el modelo base. El checkpoint publicado corresponde al paso 100 de 176, es decir, 0,57 épocas sobre las 5.623 filas. El estado del optimizador no se publica; el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados de Llama-3.2-3B-Instruct.
- Planificación multi-paso en entornos de texto: el objetivo del ajuste es resolver episodios del benchmark TextCraft (combinar materiales para fabricar objetos).
- Seguimiento de instrucciones en formato conversacional (chat), al partir de un modelo Instruct.
- Capacidad de reflexión sobre alternativas propias, fomentada por las filas de reflexión del dataset de entrenamiento.
- Soporte de tool calling: no verificado específicamente en este checkpoint; el modelo base lo soporta, pero el ajuste no lo evalúa.
- Capacidades multilingües: no verificadas; se heredan del modelo base sin evaluación específica.
- Capacidades de visión o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Investigación en aprendizaje por refuerzo y planificación agéntica: el checkpoint sirve para reproducir el experimento `imagined-experience` y comparar el efecto de MemoSim frente a otros brazos del estudio, usando el paso 100 como referencia intermedia.
- Evaluación de benchmarks de agentes en entornos de texto: permite medir la tasa de éxito en TextCraft (46,5 % reportado en los 170 objetivos sin trayectoria) y contrastarla con el modelo base y con checkpoints posteriores.
- Estudio de datos sintéticos de reflexión: al haberse entrenado con 2.631 filas generadas por un modelo mayor (Qwen3.8-27B-FP8), es útil para analizar cómo afecta la destilación de reflexiones al rendimiento en planificación.
- Experimentos de ajuste fino con LlamaFactory: la configuración publicada (lr 1e-5, bf16, AdamW 8-bit paginado, schedule coseno) sirve como receta reproducible para fine-tunes de modelos de 3B en una sola GPU.
- Análisis de checkpoints intermedios: al ser un snapshot a mitad de entrenamiento, permite estudiar la curva de aprendizaje y el olvido catastrófico respecto al modelo base.
- Prototipado de agentes de texto en entornos controlados: útil para probar políticas de planificación en tareas de fabricación simbólica antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| TextCraft | Tasa de exito | 46,5 | 170 objetivos sin trayectoria publicada, un episodio cada uno, 20 rondas, temperatura 0,4 (D-86); pesos en la actualización 100 de 176 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar, ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 9-10 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,6-4 GB de pesos; en 4 bits, aproximadamente 1,8-2,5 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 para bf16 sin cuantizar; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior con cuantización de 8 o 4 bits; en bf16 requiere al menos 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (tras conversión), Transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_MemoSim (este) | 3,6B | 4.096 en entrenamiento (128K nativo) | 46,5 % en TextCraft | llama3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | No evaluado en TextCraft en la información disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1B | 32K | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación numérica con alternativas no está disponible: el autor solo reporta el resultado en TextCraft de este checkpoint, sin línea base del modelo original ni de otros modelos en el mismo benchmark dentro de la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 100 de 176), no un modelo final; su rendimiento puede no representar el del entrenamiento completo.
- El ajuste está especializado en el benchmark TextCraft; el rendimiento en tareas generales de texto puede haberse degradado respecto al modelo base (riesgo de olvido catastrófico).
- No se han publicado evaluaciones de sesgos, toxicidad o alucinación para este checkpoint.
- El modelo base Llama 3.2 tiene sesgos conocidos heredados de sus datos de preentrenamiento; este ajuste no los corrige.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos de la Llama 3.2 Community License antes de cualquier despliegue.
- El contexto de entrenamiento es de 4.096 tokens; aunque la arquitectura soporte 128K, el comportamiento más allá de esa longitud no está validado.
- Los idiomas soportados no están verificados; el entrenamiento parece centrado en inglés (dataset TextCraft).
- El estado del optimizador no se publica, lo que limita la reanudación exacta del entrenamiento desde este checkpoint.
- El modelo no incluye pipeline declarado ni evaluación de tool calling; no debe asumirse su fiabilidad en agentes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.100.176
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience (referenciado en la model card como `textcraft/expert_sft.jsonl`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
