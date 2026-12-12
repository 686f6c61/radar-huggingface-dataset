# wangchong123321/HARP-Math-Qwen3-8B-DPO-Random

## Resumen

HARP-Math-Qwen3-8B-DPO-Random es un ajuste fino del modelo base Qwen/Qwen3-8B-Base, desarrollado por el autor wangchong123321 en el marco del proyecto HARP-Math. El modelo está especializado en una tarea muy concreta: la generación de problemas de matemáticas de bachillerato chino a partir de cuatro restricciones de entrada (punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH). No es un modelo de resolución de problemas matemáticos, sino de enunciado y planteamiento de ejercicios.

El entrenamiento sigue una cadena de tres etapas: partida desde Qwen3-8B-Base, un ajuste supervisado (SFT) sobre 25.021 ejemplos y, finalmente, un DPO con 1.500 pares de preferencia generados de forma aleatoria. Este último paso es precisamente lo que distingue a esta variante: se trata de un baseline de ablación en el que los pares chosen/rejected se eligen al azar entre cinco candidatos generados bajo la misma condición, sin ningún criterio de calidad. El objetivo declarado es medir la ganancia que aporta el emparejamiento inteligente (revisión agéntica) frente a este emparejamiento aleatorio.

El modelo tiene 8.190.735.360 parámetros, se distribuye en safetensors bf16 (16,4 GB de repositorio), usa licencia Apache 2.0 y está pensado para cargarse directamente con transformers. Su relevancia es fundamentalmente metodológica: sirve como referencia de control para investigaciones sobre alineación y selección de preferencias en dominios especializados, más que como herramienta de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B-Base; no especificada en la model card) |
| Tipos de cuantizacion | pesos publicados en bf16; el entrenamiento DPO uso LoRA r16 con cuantizacion 4bit NF4; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, pesos fusionados) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B-Base, un transformer decoder-only denso de aproximadamente 8.190 millones de parámetros. Sobre esa base se aplica un SFT con 25.021 ejemplos orientados a la generación de problemas matemáticos con formato estructurado (enunciado, resolución y respuesta, cerrado con el marcador `【命题结束】`). Posteriormente se realiza una fase de DPO con 1.500 pares de preferencia, usando LoRA de rango 16, cuantización 4bit NF4, β=0,1 y una única época.

La innovación metodológica no está en la arquitectura, sino en el diseño experimental: los 1.500 pares de esta variante se construyen tomando, para cada condición, dos de los cinco candidatos generados y asignando chosen/rejected de forma aleatoria. Las condiciones son idénticas a las del método principal, de modo que la única variable que cambia es el criterio de emparejamiento. El filtrado de preferencias del método principal se apoya en una evaluación de siete dimensiones realizada con qwen-plus, que el propio autor reconoce que introduce ruido de juicio. Los pesos publicados están fusionados en bf16, listos para inferencia sin adaptadores.

## Capacidades

- Generación de problemas de matemáticas de bachillerato chino condicionados por cuatro ejes: punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH.
- Producción de salida estructurada en tres bloques (enunciado, resolución, respuesta) con terminador explícito.
- Generación de texto conversacional con la plantilla de chat de Qwen.
- Seguimiento de instrucciones de formato y de restricciones múltiples en la petición.
- Capacidad matemática heredada del modelo base, aunque no orientada a la resolución como tarea principal.
- Soporte de tool calling y de razonamiento multi-paso: no documentado en la model card.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no documentado.

## Casos de uso

- Generación automatizada de bancos de ejercicios: el modelo produce problemas de matemáticas de bachillerato a partir de una especificación de conocimiento, dificultad y competencia, lo que permite poblar plataformas educativas con contenido etiquetado de forma consistente.
- Evaluación de metodologías de alineación: al ser un baseline de emparejamiento aleatorio, se usa como control experimental para cuantificar la mejora que aportan técnicas de selección de preferencias más sofisticadas.
- Creación de material docente personalizado: un profesor puede solicitar ejercicios de un tema y nivel concretos y obtener enunciados con resolución y respuesta listos para revisar.
- Investigación en generación condicionada: sirve para estudiar cómo responde un modelo de 8B a restricciones múltiples y simultáneas sobre el contenido generado.
- Construcción de datasets sintéticos etiquetados: la salida estructurada facilita el parseo automático y la integración en pipelines de datos para entrenamiento posterior.
- Pruebas de robustez y calibración en dominios especializados: útil para analizar el efecto del DPO con pares ruidosos frente a pares filtrados, comparando ambas variantes sobre el mismo conjunto de condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16-17 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto corto.
- En GPU de consumo: cabe en RTX 4090 y en RTX 3090 (24 GB) en bf16 con margen ajustado; en tarjetas de 16 GB requeriría cuantización a 8 bits o inferior.
- Opciones de despliegue: transformers (soporte nativo, según la model card), text-generation-inference (el repo incluye la etiqueta endpoints_compatible) y, previsiblemente, vLLM y llama.cpp si se generan cuantizaciones, aunque no se documentan en la model card.
- Latencia y throughput: no disponibles.
- Parámetros de generación sugeridos por el autor: temperature 0,8 y max_new_tokens 4096.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Qwen3-8B-DPO-Random | 8,19 B | no disponible | Generación de problemas de matemáticas (zh) | Apache 2.0 | Hugging Face y ModelScope |
| Qwen3-8B-Base | ~8 B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| HARP-Math-Qwen3-8B (método principal) | 8,19 B | no disponible | Generación de problemas con emparejamiento agéntico | Apache 2.0 | ModelScope (repo del proyecto) |
| Qwen3-8B (instruct) | ~8 B | no disponible | Instrucciones generalistas y razonamiento | Apache 2.0 | Hugging Face |

La comparación directa más relevante es con la variante principal del proyecto HARP-Math, que comparte base, datos de SFT y configuración de DPO, y difiere únicamente en el criterio de construcción de los pares de preferencia. Frente al Qwen3-8B-Base, este modelo pierde generalidad a cambio de un formato de salida muy específico para el dominio educativo chino.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para generar problemas de matemáticas de bachillerato chino; no es un solucionador de matemáticas ni un asistente general.
- El emparejamiento aleatorio de los pares DPO implica que la señal de preferencia es esencialmente ruido; el modelo debe tratarse como baseline de ablación, no como versión optimizada.
- El filtrado del método principal depende de qwen-plus y presenta ruido de juicio reconocido por el autor; esta variante hereda las limitaciones del pipeline de datos.
- Riesgo de alucinación en los enunciados y, especialmente, en las resoluciones y respuestas generadas; requiere verificación humana antes de su uso educativo real.
- Idioma limitado al chino; el rendimiento en castellano u otras lenguas no está documentado y previsiblemente será deficiente.
- La model card no especifica la longitud de contexto efectiva ni datos de evaluación, lo que dificulta planificar su uso en producción.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de garantías de calidad desaconseja su despliegue en producción sin una evaluación propia.
- El número de descargas (74) y la ausencia de likes indican un modelo de nicho con escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Qwen3-8B-DPO-Random
- Dataset del proyecto (1.500 pares de preferencia y puntuaciones de 5 candidatos en siete dimensiones): https://www.modelscope.cn/datasets/tjnu_edu_community/HARP-Math-Dataset_qwen3-8B
- Repositorio ModelScope del modelo: `tjnu_edu_community/harp-math-baseline-random-8B`
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
