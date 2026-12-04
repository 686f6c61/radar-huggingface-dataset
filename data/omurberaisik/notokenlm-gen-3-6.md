# omurberaisik/NoTokenLM-Gen-3.6

## Resumen

NoTokenLM-Gen-3.6 es un modelo de lenguaje de 13,87 millones de parámetros desarrollado por el usuario omurberaisik dentro de la familia NoTokenLM, una serie de modelos pequeños construidos en torno a una pregunta de investigación: cuánto puede hacer un modelo genuinamente pequeño si la arquitectura y el entrenamiento se cuidan, sin apoyarse en la escala. Su rasgo distintivo es que opera a nivel de byte puro: no hay vocabulario de subpalabras ni BPE, sino que recibe bytes UTF-8 en bruto y emite bytes UTF-8 en bruto.

El modelo es un transformer de 12 capas con `d_model=320`, entrenado desde cero sobre una mezcla de texto educativo web, Wikipedia, historias simples y texto de estilo libro de texto en inglés y francés. Se distribuye como un checkpoint de preentrenamiento puro (paso 13.000, pesos EMA), sin ajuste por instrucciones, con licencia Apache 2.0.

Es relevante ahora como pieza de investigación reproducible: permite estudiar el comportamiento de modelos byte-level de escala muy reducida, evaluar alternativas al tokenizador subword y experimentar con arquitecturas personalizadas en hardware de consumo. No está pensado para responder preguntas, resolver matemáticas ni mantener conversaciones, y su propia model card lo advierte explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only byte-level con RoPE, RMSNorm, SwiGLU, convolución de entrada corta, QK-norm, value residual y compuertas de salida por cabeza; 12 capas, d_model=320 |
| Parametros totales | 13.874.556 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa secuencias de 1.024 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código de arquitectura propio, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de 12 capas y dimensión de modelo 320, con atención rotatoria (RoPE), normalización RMSNorm, activación SwiGLU y una convolución de entrada corta sobre la secuencia de bytes. Incorpora además QK-norm, value residual y compuertas de salida por cabeza, innovaciones que buscan estabilizar y mejorar el flujo de información en un modelo de tamaño muy reducido. La entrada y la salida son bytes UTF-8 directos, sin tokenizador de subpalabras; el `AutoTokenizer` incluido es solo un mapeo byte-a-id para que el modelo cargue de la forma estándar de Hugging Face.

El entrenamiento es un preentrenamiento desde cero de 13.000 pasos, con batch 16, acumulación de gradiente 4 y secuencias de 1.024 bytes, lo que equivale a aproximadamente 0,85 GB de texto procesado. La tasa de aprendizaje máxima fue 1e-3, con 500 pasos de calentamiento y weight decay 0,1. No hubo ajuste por instrucciones ni RLHF/DPO. La mejor pérdida de validación registrada fue 0,8915 nats por byte (aproximadamente 1,29 bits por byte) sobre una partición reservada de la mezcla de entrenamiento, y los pesos publicados corresponden a los pesos EMA finales del paso 13.000. Los datos combinan texto educativo web, Wikipedia, historias simples y texto tipo libro de texto en inglés y francés.

## Capacidades

- Generación de texto a nivel de byte: continuación de historias, frases y fragmentos de texto en inglés y francés.
- Continuación coherente de aperturas narrativas cortas: en una evaluación de 1.000 prompts con 35 bytes generados, el 62,7 % de las salidas se etiquetaron como completamente coherentes y el 36,2 % como gramaticalmente coherentes pero con fallos semánticos.
- Modelado de lenguaje byte-level sin vocabulario: capacidad de operar sobre cualquier secuencia UTF-8, incluyendo caracteres fuera del inglés y el francés, aunque sin garantías de calidad.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- Capacidad multilingüe limitada a inglés y francés según la model card.
- No está ajustado por instrucciones: no responde preguntas ni sigue instrucciones de forma fiable.

## Casos de uso

- Investigación sobre tokenización libre: permite estudiar cómo un modelo byte-level de 13,9 M de parámetros modela la distribución de bytes UTF-8 y comparar con enfoques BPE o SentencePiece en tareas controladas de laboratorio.
- Experimentación académica reproducible: su tamaño reducido y su licencia Apache 2.0 facilitan reproducir el entrenamiento y las evaluaciones en una sola GPU de consumo, algo inviable con modelos de miles de millones de parámetros.
- Generación de continuaciones narrativas breves: adecuado para prototipos de escritura asistida muy acotados, donde se espera continuar una frase o un párrafo corto con coherencia gramatical, aceptando fallos semánticos ocasionales.
- Docencia y divulgación: sirve para explicar de forma tangible el funcionamiento interno de un transformer, el papel de RoPE, RMSNorm o SwiGLU, y las diferencias entre modelado a nivel de byte y a nivel de subpalabra.
- Base para ajuste fino experimental: al ser un checkpoint de preentrenamiento pequeño, puede usarse como punto de partida para probar técnicas de ajuste (LoRA, destilación, currículos de datos) con coste computacional mínimo.
- Pruebas de infraestructura y pipelines: útil para validar flujos de carga con `trust_remote_code`, integración con `transformers`, empaquetado de pesos safetensors y despliegue en entornos con recursos limitados antes de escalar a modelos mayores.
- Evaluación de robustez byte-level: permite medir cómo se comporta el modelo ante entradas con caracteres no vistos, errores de codificación o mezclas de idiomas, un caso de interés para quienes investigan la resistencia de los tokenizadores.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar como MMLU, HumanEval o GSM8K. El único dato de rendimiento disponible es una evaluación propia de continuación de historias:

| Metrica | Resultado |
|---|---|
| Perdida de validacion (mejor registrada) | 0,8915 nats/byte (aprox. 1,29 bits/byte) |
| Continuaciones completamente coherentes (1.000 prompts, 35 bytes) | 62,7 % |
| Continuaciones gramaticalmente coherentes con fallo semantico | 36,2 % |
| Continuaciones completamente rotas | 1,1 % |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (13,9 M de parámetros en fp32 ocupan aproximadamente 55 MB, más overhead de activaciones y del código personalizado); en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna, incluida una GTX 1650, RTX 3050, RTX 4090, A100 o H100; el modelo no aprovecha la capacidad de las GPU de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU de consumo actuales e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada; al requerir código de arquitectura propio, no hay soporte confirmado en vLLM, llama.cpp, Ollama o TGI. El repositorio incluye un notebook de Colab/Kaggle con controles de muestreo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera que sean muy bajos en latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoTokenLM-Gen-3.6 | 13,87 M | no disponible (entrenado con 1.024 bytes) | Byte-level sin tokenizador | Apache 2.0 | Hugging Face |
| NoTokenLM Gen-4.5 (misma familia) | no disponible | no disponible | Byte-level, entrenado solo con historias infantiles | no disponible | Hugging Face (referenciado en la model card) |
| Modelos byte-level pequeños tipo ByT5 | no disponible | no disponible | Seq2seq byte-level | no disponible | no disponible |

La model card menciona Gen-4.5 como un modelo de la misma familia entrenado únicamente con texto de historias infantiles, y señala que Gen-3.6, al entrenarse con una mezcla más amplia, es mejor en algunos aspectos y peor en otros. No se dispone de datos suficientes para una comparación cuantitativa con alternativas externas.

## Limitaciones y advertencias

- No es un modelo conversacional: no responde preguntas, no resuelve matemáticas ni mantiene diálogos; su propio autor lo advierte en la model card.
- Riesgo alto de alucinación semántica: el 36,2 % de las continuaciones evaluadas eran gramaticalmente correctas pero con incoherencias de significado (pronombres incorrectos, objetos que cambian de identidad, detalles sin apoyo en el contexto).
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse con texto web educativo y Wikipedia en inglés y francés puede reflejar los sesgos presentes en esas fuentes; no hay evaluación de sesgos publicada.
- Limitaciones de idioma: solo se declaran inglés y francés; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- Limitaciones de contexto: el entrenamiento usa secuencias de 1.024 bytes, por lo que la ventana efectiva es muy corta; no se especifica la longitud de contexto soportada en inferencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar ese código antes de usarlo en producción.
- Caveat para producción: es un checkpoint de preentrenamiento sin ajuste por instrucciones, con 913 descargas y 2 likes en el momento de la consulta; no hay garantías de mantenimiento ni soporte.
- La evaluación de coherencia fue realizada por un modelo de IA (Claude) y el propio autor señala que las etiquetas de distintos evaluadores no son comparables entre sí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omurberaisik/NoTokenLM-Gen-3.6
- Notebook interactivo incluido en el repositorio: https://huggingface.co/omurberaisik/NoTokenLM-Gen-3.6/blob/main/notebook.ipynb
- Datos de evaluación de las 1.000 continuaciones: https://huggingface.co/omurberaisik/NoTokenLM-Gen-3.6/blob/main/gen36_1000_graded.json
- Banner del modelo: https://huggingface.co/omurberaisik/NoTokenLM-Gen-3.6/blob/main/Gen-3_6-Banner.png
