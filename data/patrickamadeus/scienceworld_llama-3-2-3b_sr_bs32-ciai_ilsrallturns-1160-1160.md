# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.1160.1160

## Resumen

scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.1160.1160 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento de 1.160 pasos con batch size 32, orientado aparentemente a tareas de razonamiento e interacción en entornos de tipo ScienceWorld (simulador textual de experimentos científicos). El nombre del repositorio sugiere un experimento de aprendizaje por refuerzo o imitación sobre turnos completos (ILSRallturns) dentro del proyecto "imagined-experience".

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only de 3.606.752.256 parámetros con una ventana de contexto de 128.000 tokens (según las especificaciones oficiales de la familia Llama 3.2). El ajuste se ha realizado sobre los pesos base sin modificar la arquitectura, por lo que las capacidades fundamentales de generación de texto, razonamiento y código se mantienen, con posibles desviaciones hacia el dominio específico del entrenamiento.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación con 15 descargas, sin model card descriptiva más allá de los metadatos del entrenamiento, y sin datos de evaluación publicados. Es útil para quienes quieran reproducir o inspeccionar el experimento, pero no está pensado como modelo de producción. La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.2 3B Instruct; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar a GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | no disponible (heredado de Llama 3.2: principalmente inglés, con soporte limitado de otros idiomas) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint meta-llama/Llama-3.2-3B-Instruct, que emplea una arquitectura transformer decoder-only con normalización RMSNorm, activación SwiGLU, positional embeddings rotatorios (RoPE) y atención con GQA (grouped-query attention). No se ha modificado la arquitectura base; el repositorio contiene únicamente los pesos resultantes del ajuste.

El entrenamiento consistió en 1.160 pasos con batch size 32, según el nombre del repositorio y la model card. El autor indica que los pesos corresponden al paso 1.160 de un schedule de 1.160 pasos (es decir, el checkpoint final de esa ejecución), con brazo "SR", rama "repro/srreal" del repositorio github.com/patrickamadeus/imagined-experience y run NR_RUN=srrswrel. La carpeta `resume/` del repositorio contiene la configuración exacta de entrenamiento, hashes del dataset y el commit de git. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF/DPO. El nombre "ILSRallturns" sugiere imitación de turnos completos (imitation learning sobre secuencias completas), pero no hay documentación que lo confirme.

## Capacidades

- Generación de texto autoregresiva en inglés (idioma principal de Llama 3.2), con capacidad limitada en otros idiomas.
- Razonamiento multi-paso y resolución de tareas secuenciales, presumiblemente reforzado por el entrenamiento en entornos ScienceWorld.
- Comprensión y generación de código, heredada del modelo base Instruct.
- Soporte de tool calling y function calling, heredado de Llama 3.2 Instruct (no verificado tras el fine-tuning).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Posible especialización en interacciones con entornos textuales de experimentación científica, aunque no hay evaluación publicada que lo confirme.
- No se ha documentado soporte de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Investigación en aprendizaje por imitación o refuerzo sobre entornos textuales: el checkpoint permite reproducir o comparar el experimento "imagined-experience" y analizar la evolución del modelo en el paso 1.160.
- Evaluación de fine-tunings de Llama 3.2 3B en tareas de razonamiento secuencial: útil como línea base para comparar con otros checkpoints del mismo proyecto.
- Generación de texto asistida en dominios científicos acotados: el modelo puede redactar descripciones de procedimientos experimentales, aunque sin garantías de corrección factual.
- Prototipado de agentes conversacionales multi-turno: gracias a la ventana de contexto heredada de Llama 3.2 (hasta 128k tokens), puede mantener historiales largos en pruebas de laboratorio.
- Experimentación académica con modelos pequeños: 3.6B parámetros permiten iterar en una sola GPU consumer, lo que facilita la investigación reproducible.
- Análisis de sesgos y comportamiento de modelos ajustados con datos sintéticos o de simulación: el checkpoint sirve para estudiar cómo el fine-tuning sobre ScienceWorld altera las respuestas del modelo base.
- Docencia y demostraciones de fine-tuning: el repositorio incluye configuración y hashes, lo que facilita explicar el proceso completo de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB (3.606.752.256 parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización 8 bits: ~3,6 GB; en 4 bits: ~1,8-2,2 GB.
- GPU recomendadas: A100 40GB, H100, L40S para inferencia en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16 con contexto moderado; RTX 4060 Ti 16 GB o RTX 4070 para cuantización 8/4 bits.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB (4 bits), RTX 4060 Ti 16 GB (8 bits), RTX 4090 (fp16).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), Transformers con accelerate.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y la cuantización. Para un modelo de 3,6B en una RTX 4090 en fp16, se puede esperar un throughput del orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.1160.1160 | 3,6B | 128k (heredado) | llama3.2 | Hugging Face (15 descargas) | Fine-tuning de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face (oficial) | Modelo base, con benchmarks publicados por Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento multilingüe |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Modelo pequeño con buen rendimiento en razonamiento y código |

## Limitaciones y advertencias

- No hay model card descriptiva ni evaluación de capacidades tras el fine-tuning; el comportamiento real puede desviarse del modelo base de formas no documentadas.
- Riesgo de alucinación inherente a los modelos de 3B, potencialmente agravado por el ajuste sobre un dominio específico (ScienceWorld) si se usa fuera de él.
- Sesgos conocidos del modelo base Llama 3.2 (sesgos de género, raza, idioma y cultura), no evaluados en este checkpoint.
- Idiomas soportados no documentados; se espera un rendimiento mucho menor en castellano que en inglés.
- La licencia llama3.2 permite uso comercial con restricciones (atribución, límite de 700 millones de usuarios mensuales, cumplimiento de la política de uso aceptable de Meta); es necesario revisar los términos completos.
- El checkpoint es un artefacto de investigación con 15 descargas y 0 likes; no hay garantías de mantenimiento ni soporte.
- El estado del optimizador no está incluido, por lo que no se puede reanudar el entrenamiento exactamente desde este repositorio sin la configuración de `resume/`.
- La fecha de creación (2026-12-02) es futura respecto a la fecha habitual de publicación de Llama 3.2; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.1160.1160
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Política de uso aceptable de Llama 3.2: https://www.llama.com/llama3_2/use-policy/
