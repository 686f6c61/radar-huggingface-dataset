# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.3500.5248

## Resumen

webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.3500.5248 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus. El nombre del checkpoint codifica el experimento: un entrenamiento sobre el entorno WebShop con la variante IWM (imagined world model) y memoria simulada, batch size 4, ventana de mundo (WM) de 4728 pasos y ventana de imitación (IL) de 3500-5248 pasos. Se trata, por tanto, de un artefacto de investigación en el ámbito del aprendizaje por refuerzo e imitación para agentes que operan en entornos web de compra.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original (3.606.752.256 parámetros), por lo que hereda sus capacidades lingüísticas generales, pero el ajuste está orientado a tareas de agente en WebShop: navegación por catálogos, selección de productos y ejecución de acciones en un entorno simulado. El checkpoint corresponde al paso 3.500 de un schedule de 5.248 pasos, lo que indica que no es un modelo final sino una instantánea intermedia del entrenamiento.

Su relevancia es acotada: no es un modelo de propósito general ni un lanzamiento de producción, sino una pieza reproducible de un pipeline de investigación (repositorio imagined-experience). Para desarrolladores e investigadores resulta útil como referencia para estudiar cómo se comporta un Llama-3.2-3B ajustado con señal de mundo imaginado y memoria, y como punto de partida para reproducir o comparar experimentos de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino del instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del Llama-3.2-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 3.500 de 5.248 |
| Tamano del repo | 7,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.600 millones de parámetros con atención causal estándar y tokenizador de Llama 3. El ajuste no modifica la arquitectura: se publican únicamente los pesos resultantes del entrenamiento, sin cambios estructurales documentados en la model card.

El entrenamiento se realizó sobre el entorno WebShop con una configuración identificada como arm IWM (imagined world model), branch repro/srreal del repositorio github.com/patrickamadeus/imagined-experience, con batch size 4 y un schedule de 5.248 pasos. El nombre del checkpoint indica dos ventanas: WM.4728.4728 (world model) e IL.3500.5248 (imitation learning). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron RLHF o DPO adicionales. El checkpoint publicado es intermedio (paso 3.500), y la model card indica que el estado del optimizador permanece en la máquina de entrenamiento, mientras que el directorio resume/ contiene la configuración exacta, hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento general heredados del Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en el entorno WebShop: navegación por catálogo, búsqueda de productos y selección de acciones.
- Entrenamiento con señal de mundo imaginado (world model) y memoria simulada, orientado a planificación multi-paso en entornos de compra.
- Soporte de tool calling y function calling: no confirmado en la model card; se hereda potencialmente del instruct base, pero no está verificado para este checkpoint.
- Capacidades multilingües: no disponibles; dependen del modelo base y no se documentan para el ajuste.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de compra: el modelo sirve para reproducir y comparar el experimento IWM sobre WebShop, evaluando cómo la memoria simulada y el world model afectan a la tasa de éxito en tareas de selección de producto.
- Baseline para ablaciones: al ser un checkpoint intermedio con configuración documentada en resume/, permite comparar el paso 3.500 frente a otros pasos del mismo schedule para estudiar la curva de aprendizaje.
- Estudio de imitación con world model: útil para analizar si la señal de mundo imaginado mejora la política del agente frente a imitación pura, usando el entorno WebShop como banco de pruebas controlado.
- Prototipado de agentes web: puede integrarse en pipelines de investigación que simulan interacción con catálogos y formularios, siempre dentro de un entorno de laboratorio y no en producción.
- Evaluación de generalización: permite medir si un ajuste específico de dominio degrada las capacidades lingüísticas generales del Llama-3.2-3B-Instruct, comparando respuestas antes y después del fine-tuning.
- Reproducibilidad de experimentos: el repositorio imagined-experience y el directorio resume/ permiten reentrenar o extender el schedule, usando este checkpoint como punto de reanudación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 10-12 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para experimentos con batch grande; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16 con batch pequeño.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en FP16 y en GPUs de 8 GB si se cuantiza a 8 o 4 bits (requiere conversión propia, no publicada).
- Opciones de despliegue: transformers, vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF; no se proporcionan artefactos preconvertidos.
- Latencia y throughput: no disponibles; dependen del hardware y del backend, sin mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMmemosim (este) | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k (según model card oficial) | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32k (según model card oficial) | Apache 2.0 | Hugging Face, ampliamente usado |

La comparación de rendimiento con estos modelos no está disponible para este checkpoint, ya que no se publican benchmarks propios. La diferencia principal frente al Llama-3.2-3B-Instruct es el ajuste específico sobre WebShop, que puede mejorar el comportamiento en ese entorno a costa de generalidad; frente a Qwen2.5-3B-Instruct, la licencia es más restrictiva (llama3.2 frente a Apache 2.0).

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 3.500 de 5.248, por lo que no representa el modelo final del experimento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base en WebShop ni en tareas generales.
- Riesgo de alucinación: heredado del Llama-3.2-3B-Instruct y potencialmente acentuado por el ajuste de dominio; no se documenta mitigación.
- Sesgos conocidos: no documentados para este checkpoint; se heredan los del modelo base.
- Idiomas: no se especifican; el ajuste puede degradar el multilingüismo del instruct original.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; revisar los términos antes de cualquier despliegue en producción.
- Uso previsto de investigación: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por terceros.
- Reproducibilidad dependiente del repositorio: la configuración exacta, hashes y commit están en resume/, pero el estado del optimizador no se publica, lo que limita la reanudación exacta del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.3500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Entorno WebShop: no disponible en la información proporcionada
