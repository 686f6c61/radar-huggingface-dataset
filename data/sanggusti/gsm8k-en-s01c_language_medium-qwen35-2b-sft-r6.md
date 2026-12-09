# sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r6

## Resumen
El modelo `sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r6` es un ajuste fino supervisado (SFT) publicado en Hugging Face por el usuario sanggusti, derivado de un modelo base de la familia Qwen 3.5 con aproximadamente 1.880 millones de parámetros. El nombre del repositorio sugiere que se ha entrenado sobre el conjunto de datos GSM8K en inglés, con una configuración de "language medium" y una ejecución de entrenamiento identificada como `r6`, lo que apunta a un experimento de investigación centrado en razonamiento matemático de nivel escolar.

Se trata de un modelo de generación de texto con arquitectura transformer, empaquetado en formato safetensors y compatible con la librería transformers. El repositorio tiene un tamaño de 3,9 GB y, en el momento de la consulta, no registra descargas ni interacciones, lo que indica que es un artefacto de investigación reciente y de nicho.

La relevancia de esta ficha es limitada pero útil como referencia: documenta un caso típico de modelo pequeño ajustado para una tarea concreta, con información pública escasa. La model card es una plantilla automática sin datos sustantivos, por lo que muchas especificaciones deben marcarse como no disponibles. Aun así, el tamaño real de parámetros y el formato permiten estimar requisitos de hardware y escenarios de uso razonables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, tipo `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | no disponible (el nombre sugiere entrenamiento en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 3,9 GB |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-09 |

## Arquitectura y entrenamiento
La arquitectura corresponde a un transformer de la familia Qwen 3.5 en su variante de texto (`qwen3_5_text`), con 1.881.825.088 parámetros reales según los tensores de safetensors. No se dispone de información sobre el número de capas, dimensión oculta, número de cabezas de atención ni sobre si emplea mecanismos como atención lineal o decodificación especulativa.

El entrenamiento se realizó mediante ajuste fino supervisado (SFT) con la librería TRL, según las etiquetas del repositorio. El nombre del modelo indica que el conjunto de datos empleado es GSM8K en inglés, un benchmark de problemas matemáticos de nivel escolar, y que la ejecución corresponde a la variante `r6` con configuración "language medium". No se especifican hiperparámetros, número de tokens de entrenamiento, composición del dataset ni si hubo etapas posteriores de RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional.

## Capacidades
- Generación de texto conversacional, orientada a instrucciones y respuestas multi-turno.
- Razonamiento matemático de nivel escolar, presumiblemente reforzado por el ajuste sobre GSM8K.
- Resolución de problemas aritméticos con pasos intermedios, si el entrenamiento SFT incluyó cadenas de razonamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: no disponibles; el nombre sugiere foco en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso
- Prototipado de asistentes matemáticos educativos: el modelo puede resolver problemas de aritmética de primaria y secundaria, adecuado para demos de tutores automáticos por su tamaño reducido y su ajuste específico en GSM8K.
- Investigación en ajuste fino supervisado: sirve como punto de partida reproducible para estudiar el efecto de SFT sobre un modelo base Qwen 3.5 de 2B en tareas de razonamiento.
- Evaluación comparativa de técnicas de entrenamiento: al estar identificado con una ejecución concreta (`r6`), permite comparar variantes de hiperparámetros o datasets dentro de una misma familia de experimentos.
- Generación de explicaciones paso a paso: útil para generar soluciones razonadas en inglés que luego se validan con un verificador simbólico.
- Despliegue en entornos con recursos limitados: con 1,88 mil millones de parámetros, cabe en GPUs de consumo y puede ejecutarse en local para pruebas de concepto.
- Filtrado o aumento de datos matemáticos: puede emplearse para generar pares pregunta-respuesta sintéticos que alimenten pipelines de datos de entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,8-4,2 GB solo para pesos, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 1,2-1,5 GB para pesos.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en modelos con 6-8 GB o más de VRAM en cuantización de 4-8 bits.
- Opciones de despliegue: transformers con `AutoModelForCausalLM`, vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no confirmados en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r6 | 1,88 B | no disponible | no disponible | Hugging Face |
| Qwen 2.5 1.5B Instruct | 1,54 B | 32.768 tokens (referencia de la familia) | Apache 2.0 (referencia) | Hugging Face |
| Qwen 2.5 3B Instruct | 3,09 B | 32.768 tokens (referencia de la familia) | Apache 2.0 (referencia) | Hugging Face |
| SmolLM2 1.7B Instruct | 1,71 B | 8.192 tokens (referencia) | Apache 2.0 (referencia) | Hugging Face |

Nota: los datos de los modelos comparativos corresponden a especificaciones públicas de sus familias y se incluyen como referencia orientativa; no se dispone de comparación de rendimiento directa con el modelo descrito.

## Limitaciones y advertencias
- La model card es una plantilla automática sin información sustantiva: no hay datos sobre sesgos, datos de entrenamiento ni evaluación.
- Riesgo de alucinación elevado en tareas fuera del dominio matemático para el que fue ajustado.
- Licencia no disponible: no se puede garantizar el uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- Idiomas soportados no documentados; el ajuste parece centrado en inglés, por lo que el rendimiento en castellano es incierto.
- Longitud de contexto no documentada, lo que impide planificar cargas con ventanas largas.
- Modelo de investigación sin descargas ni validación comunitaria: no hay evidencia externa de calidad ni de estabilidad.
- El nombre sugiere sobreajuste a GSM8K; es probable que generalice mal a otros dominios o formatos de problema.
- No se confirma soporte de tool calling ni de modos de razonamiento extendido.

## Enlaces
- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r6
- Paper de referencia sobre estimación de emisiones (citado en la model card): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental ML: https://mlco2.github.io/impact
- Repositorio TRL: https://github.com/huggingface/trl
