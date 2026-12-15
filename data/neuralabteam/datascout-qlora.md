# NeuraLabTeam/datascout-qlora

## Resumen

DataScout-QLoRA es un adaptador LoRA entrenado con QLoRA sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por NeuraLabTeam para una tarea muy concreta: recomendar conjuntos de datos y responder preguntas sobre ellos. Se trata de un ajuste fino con parámetros eficientes (PEFT) que no modifica los pesos del modelo base, sino que añade un adaptador de rango bajo entrenado con cuantización de 4 bits NF4 y cómputo en FP16.

El adaptador se entrenó con un conjunto muy reducido de 270 ejemplos de entrenamiento y 30 de validación, durante 3 épocas, con un tamaño de secuencia máximo de 512 tokens y pérdida calculada únicamente sobre las respuestas del asistente. El resultado es un adaptador de 17,4 millones de parámetros entrenables y 77,45 MiB en disco, pensado para asistencia académica y recomendación de datasets.

Su relevancia es limitada y acotada: no es un modelo de propósito general, sino una prueba de concepto de ajuste fino eficiente sobre un modelo pequeño (1.700 millones de parámetros) ejecutable en una GPU de gama media como una Tesla T4. La evaluación de precisión y de tasa de rechazo está pendiente de calificación manual, por lo que no hay métricas de calidad cerradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B) con adaptador LoRA (PEFT) |
| Parametros totales | 1.700 millones (modelo base Qwen/Qwen3-1.7B); adaptador: 17.432.576 parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens durante el entrenamiento (contexto nativo del modelo base no disponible en la información proporcionada) |
| Tipos de cuantizacion | 4-bit NF4 con cómputo FP16, sin doble cuantización (durante el entrenamiento) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); librería peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, con dropout de 0,05, aplicado a todos los módulos lineales (`all-linear`) del modelo base Qwen3-1.7B. El entrenamiento se realizó con QLoRA: el modelo base se cuantizó a 4 bits NF4 con cómputo en FP16 y sin doble cuantización, lo que permitió ejecutar el ajuste en una única Tesla T4 con un pico de memoria de 3,769 GiB.

La configuración de entrenamiento fue: 270 ejemplos de entrenamiento, 30 de validación, semilla 42, 3 épocas, tasa de aprendizaje 2e-4, tamaño de micro-lote 2, acumulación de gradiente 8 (lote efectivo 16), longitud máxima de secuencia 512 y pérdida restringida a las respuestas del asistente (assistant-only loss). Se realizaron 51 intentos de actualización del optimizador, de los cuales 48 tuvieron éxito y 3 se omitieron durante el entrenamiento en FP16. La mejor pérdida de validación fue 2,2525 en el paso 51, con un tiempo total de entrenamiento de 231,91 segundos. El modo de razonamiento (thinking mode) quedó desactivado.

## Capacidades

- Generación de texto conversacional orientada a recomendación de conjuntos de datos y respuesta a preguntas sobre datasets.
- Respuesta a preguntas (QA) sobre información de datasets, con rechazo previsto ante consultas no soportadas (tasa de rechazo pendiente de evaluación).
- Formato conversacional de un solo turno o multi-turno limitado por el contexto de entrenamiento de 512 tokens.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- Modo de razonamiento desactivado durante el entrenamiento.

## Casos de uso

- Asistencia académica en selección de datasets: el modelo responde preguntas sobre características, dominios y utilidad de conjuntos de datos, orientado a investigadores que necesitan una primera recomendación antes de verificar la fuente original.
- Recomendación de datasets en flujos de trabajo de ciencia de datos: dado un problema descrito en inglés, el adaptador sugiere posibles conjuntos de datos candidatos dentro del dominio cubierto por sus 270 ejemplos de entrenamiento.
- Prototipado de asistentes de documentación de datos: sirve como base para integrar un asistente conversacional en un catálogo interno de datasets, siempre que las respuestas se validen contra las fuentes.
- Prueba de concepto de ajuste fino eficiente: el adaptador y su configuración (QLoRA 4-bit NF4, LoRA rango 16, T4) sirven como referencia reproducible para entrenar adaptadores sobre modelos de 1,7B en hardware de gama media.
- Evaluación de pipelines PEFT: el repositorio y sus métricas de entrenamiento (pérdida de validación, actualizaciones omitidas, memoria pico) son útiles para comparar configuraciones de QLoRA en entornos con restricciones de VRAM.
- Filtrado y rechazo de consultas fuera de dominio: el modelo está diseñado para rechazar preguntas no relacionadas con datasets, aunque la precisión de rechazo está pendiente de calificación manual y no debe asumirse en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la precisión y la precisión de rechazo están pendientes de calificación manual. Los únicos datos de evaluación disponibles son de inferencia:

| Metrica | Valor |
|---|---|
| Preguntas de prueba | 30 |
| Decodificacion | greedy |
| Maximos tokens nuevos | 100 |
| Latencia media | 4,7284 segundos |
| Tokens por segundo medios | 10,4393 |
| Precision | pendiente de calificacion manual |
| Precision de rechazo | pendiente de calificacion manual |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 77,45 MiB; el modelo base Qwen3-1.7B en FP16 requiere aproximadamente 3,4 GB de VRAM, y en cuantización de 4 bits alrededor de 1 GB (estimación basada en el tamaño del modelo, no publicada por el autor).
- GPU recomendadas: Tesla T4 (usada en el entrenamiento, con pico de 3,769 GiB); cualquier GPU con al menos 4 GB de VRAM para el modelo base en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060) usando el modelo base en cuantización de 4 u 8 bits.
- Opciones de despliegue: la librería declarada es peft, por lo que el adaptador se carga sobre Qwen/Qwen3-1.7B con la API de PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 4,7284 segundos de latencia media y 10,4393 tokens por segundo con decodificación greedy y un máximo de 100 tokens nuevos, medidos en la GPU de entrenamiento (Tesla T4).

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento de benchmarks ni de modelos comparables en la información disponible.

## Limitaciones y advertencias

- El modelo puede producir información incorrecta sobre datasets, recomendaciones no soportadas o rechazos inapropiados, según advierte el propio autor.
- La precisión y la precisión de rechazo están pendientes de calificación manual, por lo que no hay garantía cuantificada de calidad.
- Se omitieron tres actualizaciones del optimizador durante el entrenamiento en FP16, lo que puede afectar a la estabilidad del ajuste.
- Existe un posible solapamiento semántico entre las preguntas de entrenamiento y de prueba que requiere revisión adicional, lo que podría inflar los resultados si se evaluara sin depurar.
- El conjunto de entrenamiento es muy pequeño (270 ejemplos), lo que limita la generalización fuera del dominio cubierto.
- El contexto de entrenamiento es de 512 tokens, insuficiente para conversaciones largas o documentos extensos.
- Solo soporta inglés.
- La licencia no está disponible, por lo que no puede asumirse su uso comercial sin consultar al autor.
- Uso previsto: investigación académica y asistencia en recomendación de datasets; la información de los datasets debe verificarse contra las fuentes originales.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento (desactivado en el entrenamiento).

## Enlaces

- Hugging Face: https://huggingface.co/NeuraLabTeam/datascout-qlora
- Repositorio GitHub: https://github.com/waalkhatatbeh/DataScout-AI
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
