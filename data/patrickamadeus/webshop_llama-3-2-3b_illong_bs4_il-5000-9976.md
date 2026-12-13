# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.5000.9976

## Resumen

`webshop_Llama-3.2-3B_ILlong_bs4_IL.5000.9976` es un checkpoint de ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un modelo derivado de un experimento de investigación centrado en el entorno WebShop (un benchmark de agentes que navegan una tienda online simulada), entrenado con una configuración concreta de batch size 4 y una programación de 9.976 pasos, de los cuales se publican los pesos correspondientes al paso 5.000.

El nombre del repositorio y los metadatos apuntan a un trabajo de investigación sobre "imagined experience" (experiencia imaginada) y aprendizaje por refuerzo o imitación en agentes, alojado en el repositorio `github.com/patrickamadeus/imagined-experience`, rama `repro/srreal`. El checkpoint se publica como material reproducible de un experimento, no como un modelo de propósito general listo para producción.

La relevancia es por tanto acotada: sirve para reproducir y auditar un experimento concreto de entrenamiento de agentes sobre WebShop, y para estudiar el efecto del ajuste fino sobre un modelo base pequeño (3B parámetros) en tareas de navegación e interacción. No dispone de model card descriptiva, benchmarks publicados ni documentación de uso, y cuenta con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 (3,6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Paso de entrenamiento publicado | 5.000 de 9.976 |
| Fecha de creacion | 2026-12-13 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct de Meta: un transformer decoder-only denso con 3,6 mil millones de parámetros, atención con RoPE y las innovaciones del modelo base (por ejemplo, atención con GQA en las variantes de mayor tamaño, aunque en la variante 3B la configuración concreta no se detalla en la información disponible). El checkpoint publicado es el resultado de un ajuste fino sobre ese modelo base, no de un entrenamiento desde cero.

Según la información del autor, el entrenamiento corresponde a la ejecución `NR_RUN=srrwsillong`, brazo `IL`, rama `repro/srreal` del repositorio `imagined-experience`, con una programación de 9.976 pasos y batch size 4. Se publican únicamente los pesos del paso 5.000; el estado del optimizador permanece en la máquina de entrenamiento. El directorio `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir el experimento. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o aprendizaje por imitación (el sufijo `IL` podría sugerir imitation learning, pero no se confirma).

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct.
- Ajuste específico orientado a tareas de agente en el entorno WebShop (navegación de una tienda online simulada, selección de productos, interacción multi-turno).
- Soporte de instrucciones y formato de chat del modelo base (no verificado tras el ajuste fino).
- Capacidades multilingües: no disponibles de forma explícita; dependen del modelo base y no se han evaluado tras el ajuste.
- Tool calling / function calling: no documentado para este checkpoint.
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Reproducción de experimentos de agentes en WebShop: el checkpoint permite reanudar o comparar el estado del entrenamiento en el paso 5.000 frente a otras configuraciones del mismo estudio.
- Investigación en aprendizaje por imitación o refuerzo para agentes: sirve como punto de partida para analizar cómo el ajuste fino sobre un modelo de 3B afecta al comportamiento de navegación en un entorno simulado.
- Evaluación de la degradación o especialización del modelo base: comparar las respuestas del checkpoint frente a `Llama-3.2-3B-Instruct` en tareas generales permite medir el coste del ajuste específico.
- Docencia y experimentación con fine-tuning de LLM pequeños: el tamaño de 3,6B y los pesos en safetensors facilitan su carga en entornos de laboratorio con GPUs de gama media.
- Auditoría de reproducibilidad: el directorio `resume/` con configuración, hashes y commit permite verificar la trazabilidad del entrenamiento.
- Base para nuevos ajustes en dominios de comercio electrónico simulado: el checkpoint puede servir como inicialización para experimentos posteriores en entornos de compra o recomendación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y KV cache (aproximadamente 9-10 GB en la práctica para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB; en 4 bits: aproximadamente 2,5-3 GB (estimaciones a partir del tamaño de parámetros; no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en precisión completa con contextos largos; RTX 4090, RTX 3090 o RTX 4080 para FP16 con contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8 bits, y en tarjetas con 6 GB o más en 4 bits (estimación).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se genere una cuantización GGUF a partir de los safetensors, ya que el repositorio no incluye versiones cuantizadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_ILlong_bs4_IL.5000.9976 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (según model card de Meta) | llama3.2 | Hugging Face, ampliamente usado | Modelo base, con benchmarks publicados por Meta |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128K (según model card de Meta) | llama3.2 | Hugging Face | Alternativa más ligera para entornos con poca VRAM |
| Qwen2.5-3B-Instruct | 3,1B | 32K (según model card) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y benchmarks publicados |

La comparación con el modelo base es la más directa: este checkpoint es una especialización del mismo, por lo que sus diferencias se limitan al ajuste fino y no a la arquitectura. Frente a alternativas como Qwen2.5-3B-Instruct, la licencia Llama 3.2 es más restrictiva para uso comercial a gran escala.

## Limitaciones y advertencias

- Modelo de investigación: no dispone de model card descriptiva, benchmarks ni documentación de uso; no se recomienda su uso en producción sin una evaluación previa.
- Sesgos: hereda los sesgos del modelo base Llama 3.2 3B Instruct, no evaluados tras el ajuste fino.
- Riesgo de alucinación: presente, como en cualquier LLM de 3B; el ajuste específico en WebShop puede incrementarlo fuera de ese dominio.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base y no se han verificado tras el ajuste.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial (incluida la obligación de atribución y restricciones para entidades con más de 700 millones de usuarios mensuales), además de las condiciones de la política de uso aceptable de Meta.
- Checkpoint parcial: solo se publican los pesos del paso 5.000 de 9.976; no es el modelo final del entrenamiento.
- Sin cuantizaciones oficiales: el repositorio solo contiene safetensors, por lo que el despliegue en llama.cpp u Ollama requiere conversión manual.
- Repositorio con cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.5000.9976
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`, según la model card)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
