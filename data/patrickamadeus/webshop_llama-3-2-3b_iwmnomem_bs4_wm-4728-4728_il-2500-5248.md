# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.2500.5248

## Resumen

webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.2500.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el experimento: se trata de un checkpoint intermedio del paso 2.500 sobre un total de 5.248 pasos de entrenamiento, perteneciente a la ejecución identificada como NR_RUN=srrwsabnomem, brazo IWM, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El prefijo "webshop" sugiere que el entrenamiento se ha realizado sobre el entorno WebShop, un benchmark de agentes para tareas de compra en línea.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original, con 3.606.752.256 parámetros reales según los pesos en safetensors, pero ha sido especializado mediante entrenamiento adicional, presumiblemente orientado a razonamiento multi-paso y toma de decisiones en entornos interactivos. No es un modelo de propósito general: es un artefacto de investigación que solo publica pesos, no el estado del optimizador ni el dataset completo.

Su relevancia es limitada fuera del contexto del experimento concreto. No hay model card descriptiva más allá de la procedencia del checkpoint, no se documentan idiomas, pipeline ni resultados de evaluación, y las descargas son cero en el momento de la consulta. Es útil para quien quiera reproducir o auditar el experimento imagined-experience, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del base, no confirmada) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por cabezas agrupadas (GQA), activación SwiGLU y normalización RMSNorm, tal como se distribuye en el modelo base de Meta. El fine-tune no altera la topología, solo los pesos. El tamaño del repositorio (7,2 GB) es coherente con pesos en precisión de 16 bits para 3.600 millones de parámetros.

El entrenamiento se realizó sobre un schedule de 5.248 pasos con batch size 4 (según la codificación bs4 del nombre), y el checkpoint publicado corresponde al paso 2.500, es decir, aproximadamente el 47,6 % del schedule. La ejecución se identifica como NR_RUN=srrwsabnomem, brazo IWM, en la rama repro/srreal del repositorio imagined-experience. El directorio `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducibilidad. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o alguna variante de aprendizaje por refuerzo. El nombre "IWM" y "imagined-experience" apuntan a un experimento de aprendizaje en entorno simulado o de experiencia imaginada, pero no hay información técnica publicada al respecto.

## Capacidades

- Generación de texto y razonamiento en el dominio del modelo base Llama 3.2 3B Instruct, presumiblemente conservadas aunque no verificadas.
- Especialización probable en tareas de agente dentro del entorno WebShop (selección de productos, navegación de catálogo, cumplimiento de instrucciones de compra), inferida del nombre del repositorio y no confirmada por documentación.
- Soporte de tool calling y function calling: no confirmado en este fine-tune; el modelo base lo soporta, pero el ajuste puede haber alterado este comportamiento.
- Razonamiento multi-paso y agentes: es el eje declarado del experimento, sin métricas publicadas.
- Capacidades multilingües: no disponibles; el modelo base soporta varios idiomas, pero no se documenta el efecto del fine-tune.
- Modo thinking, visión o audio: no disponible; el modelo base 3B de Llama 3.2 es solo texto.

## Casos de uso

- Reproducción de experimentos de agentes en WebShop: cargar el checkpoint en el pipeline de imagined-experience para comparar el paso 2.500 con otros checkpoints del mismo schedule y evaluar la curva de aprendizaje.
- Auditoría de fine-tunes intermedios: analizar cómo evoluciona el comportamiento del modelo a mitad de entrenamiento frente al modelo base y al checkpoint final, útil para estudiar dinámicas de especialización.
- Investigación en aprendizaje por experiencia simulada: usar el modelo como política base en entornos de simulación de compra para estudiar transferencia a tareas reales de recomendación o selección de productos.
- Generación de trayectorias sintéticas: producir secuencias de acciones en un catálogo simulado que sirvan como datos de entrenamiento para modelos de agente más grandes.
- Evaluación de robustez de instrucciones: comprobar si un fine-tune de 3B mantiene la capacidad de seguir instrucciones del base tras 2.500 pasos de entrenamiento específico.
- Baseline en comparativas de eficiencia: medir el coste de inferencia de un modelo de 3.600 millones de parámetros especializado frente a alternativas de mayor tamaño en tareas de agente acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (cuantización no publicada por el autor, pero aplicable con herramientas estándar).
- GPU recomendadas: A100 40 GB o H100 para entrenamiento o evaluación por lotes; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16, y en 4-6 GB con cuantización.
- Opciones de despliegue: transformers con safetensors, vLLM, TGI, llama.cpp y Ollama tras conversión a GGUF. No hay artefactos preconvertidos en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMnomem (este) | 3.606 M | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M | 128 K | llama3.2 | Hugging Face, ampliamente usado | Modelo base, propósito general |
| Qwen2.5-3B-Instruct | 3.085 M | 32 K | Apache 2.0 | Hugging Face | Alternativa permisiva de tamaño similar |
| Phi-3.5-mini-instruct | 3.821 M | 128 K | MIT | Hugging Face | Alternativa permisiva con contexto largo |

La comparación directa con el modelo base es la más relevante: este fine-tune parte de Llama-3.2-3B-Instruct y no documenta mejoras medibles, por lo que en ausencia de benchmarks no puede afirmarse que supere al base en ninguna tarea general.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.500 de 5.248): no representa el resultado final del entrenamiento y puede estar en una fase de especialización incompleta.
- No hay model card descriptiva, ni idiomas declarados, ni pipeline, ni ejemplos de uso; la evaluación independiente es imprescindible antes de cualquier uso.
- Riesgo de olvido catastrófico: el fine-tune sobre un entorno específico puede degradar capacidades generales del base (instrucciones, código, multilingüismo) sin que el autor lo documente.
- Riesgo de alucinación en tareas de agente: sin métricas de éxito en WebShop publicadas, no se puede asumir fiabilidad en la selección de productos o acciones.
- Licencia llama3.2: uso comercial permitido bajo los términos de la Llama 3.2 Community License, con obligaciones de atribución y restricciones de uso (por ejemplo, no entrenar modelos competidores con sus salidas sin cumplir condiciones).
- Solo se publican pesos; el estado del optimizador y el dataset no están en el repositorio, lo que limita la reproducibilidad completa a lo indicado en `resume/`.
- Cero descargas y un solo "like": no hay evidencia de validación por parte de la comunidad.
- No se garantiza compatibilidad con tooling de agentes estándar sin verificación previa del formato de chat y de las etiquetas think del base.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.2500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
