# zp2130/tinyllama-15M-stories

## Resumen

`zp2130/tinyllama-15M-stories` es una conversión a formato Hugging Face (safetensors) del modelo TinyLlama de 15 millones de parámetros publicado originalmente por Andrej Karpathy en el proyecto `karpathy/tinyllamas`. Se trata de un modelo de arquitectura Llama 2 de escala reducida, entrenado sobre el conjunto de datos TinyStories, un corpus sintético de cuentos infantiles generados para estudiar el aprendizaje de lenguaje en modelos pequeños.

El modelo está pensado como pieza educativa y de experimentación: permite ejecutar y estudiar un transformer tipo Llama completo en hardware muy modesto (incluso CPU), reproducir experimentos de scaling laws y servir como base para fine-tuning o para probar técnicas de cuantización y despliegue. No está orientado a producción ni a tareas generales de razonamiento.

Su relevancia actual es principalmente pedagógica y de investigación: con solo 15,2 millones de parámetros y un repositorio de 0,1 GB, es un caso de estudio accesible para entender la arquitectura Llama 2, el pipeline de conversión de pesos y el comportamiento de modelos por debajo de los mil millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 2 (transformer decoder-only) |
| Parametros totales | 15.191.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible (entrenado sobre TinyStories, corpus en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (también pytorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama 2 (transformer decoder-only con atención causal y normalización RMSNorm), escalada a 15 millones de parámetros. Los pesos son una conversión directa de los publicados por Karpathy en `karpathy/tinyllamas`, que a su vez se entrenaron con el código de `llama2.c` sobre el dataset TinyStories.

TinyStories es un corpus sintético de cuentos infantiles generados por un modelo mayor, diseñado para que modelos pequeños aprendan gramática, coherencia narrativa y vocabulario básico con presupuestos de cómputo reducidos. La información disponible no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; estos datos deben consultarse en la documentación original de `karpathy/tinyllamas` y del paper de TinyStories.

## Capacidades

- Generación de texto narrativo corto en inglés, coherente a nivel de cuento infantil (frases simples, vocabulario reducido).
- Continuación de prompts y generación autoregresiva token a token.
- Aprendizaje de estructuras gramaticales básicas y coherencia local dentro de narrativas sencillas.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles: el corpus de entrenamiento es en inglés.
- No incluye modo de razonamiento explícito ni capacidades de visión o audio.

## Casos de uso

- Docencia y formación en arquitecturas transformer: el modelo permite cargar un Llama 2 completo en un portátil y recorrer el código de atención, embeddings y proyecciones sin necesidad de GPU, gracias a sus 15,2 millones de parámetros.
- Experimentos de scaling laws: sirve como punto de referencia de la escala más baja para comparar curvas de pérdida frente a variantes de 42M, 110M o 1B del mismo proyecto.
- Pruebas de cuantización e inferencia: con un repositorio de 0,1 GB, es adecuado para validar pipelines de conversión a GGUF, cuantización a 4 u 8 bits y medición de latencia en CPU.
- Generación de cuentos sintéticos para aumento de datos: puede producir narrativas simples en inglés que sirvan como material de entrenamiento o evaluación de modelos mayores en tareas de coherencia narrativa.
- Validación de pipelines de despliegue: se puede integrar en servidores de inferencia (llama.cpp, Transformers) como modelo de humo para comprobar que el entorno funciona antes de cargar modelos grandes.
- Investigación sobre memorización y contaminación: al estar entrenado sobre un corpus sintético conocido, permite estudiar cómo modelos pequeños reproducen o generalizan patrones del dataset TinyStories.
- Base para fine-tuning educativo: su licencia MIT y su tamaño permiten experimentar con LoRA o fine-tuning completo en una sola GPU de consumo para tareas de generación de texto muy acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 0,1 GB en fp32 (15,2 M de parámetros × 4 bytes ≈ 61 MB) y aproximadamente 15-30 MB en cuantización de 4 u 8 bits.
- GPU recomendadas: cualquier GPU, incluidas integradas; también funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, GTX 1650, etc.) y en Raspberry Pi.
- Opciones de despliegue: `transformers` (PyTorch/safetensors), `llama.cpp` (tras conversión a GGUF), y el propio `llama2.c` de Karpathy para inferencia en C.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera inferencia en milisegundos por token en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zp2130/tinyllama-15M-stories | 15,2 M | no disponible | TinyStories | MIT | Hugging Face |
| karpathy/tinyllamas (15M) | 15 M | no disponible | TinyStories | MIT | Hugging Face |
| karpathy/tinyllamas (42M) | 42 M | no disponible | TinyStories | MIT | Hugging Face |
| karpathy/tinyllamas (110M) | 110 M | no disponible | TinyStories | MIT | Hugging Face |

La diferencia principal frente a las variantes de 42M y 110M es la escala: mayor capacidad de coherencia narrativa a cambio de más cómputo. Frente al original de Karpathy, esta versión solo cambia el formato de pesos a safetensors para su uso directo con `transformers`.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre TinyStories: su vocabulario y dominio están limitados a cuentos infantiles en inglés; no es fiable para preguntas generales, código, matemáticas ni conocimiento del mundo.
- Riesgo alto de alucinación fuera de dominio: al no haber visto datos generales, produce texto plausible pero sin base factual.
- Sesgos: hereda los sesgos del corpus sintético generado por un modelo mayor; no se documenta ningún análisis de sesgos.
- Limitaciones de idioma: no hay evidencia de capacidades multilingües; se recomienda asumir solo inglés.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo no es adecuado para producción por su calidad y su dominio restringido.
- Caveat de producción: no usar en aplicaciones reales de atención al cliente, generación de código ni tareas que requieran razonamiento; su valor es educativo y de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/zp2130/tinyllama-15M-stories
- Repositorio original de pesos: https://huggingface.co/karpathy/tinyllamas
- Proyecto llama2.c: https://github.com/karpathy/llama2.c
