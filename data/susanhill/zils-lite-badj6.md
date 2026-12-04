# SusanHill/zils-lite-Badj6

## Resumen

zils-lite-Badj6 es un modelo de lenguaje de 0,85 mil millones de parámetros publicado por el usuario SusanHill en Hugging Face. Se trata de un "soup body" (fusión de pesos por mezcla) construido a partir del modelo base Qwen/Qwen3.5-0.8B, al que se le aplica el vector de tarea completo (la diferencia de pesos respecto al modelo base) del modelo de decisión newsbang/adjudex-0.8b-v6, aplicado específicamente sobre las capas de lenguaje. Forma parte de la familia denominada "zils" y de la variante "d3-lite".

El modelo hereda la arquitectura de Qwen3.5-0.8B, un transformer denso de la familia Qwen, y se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio ocupa 1,7 GB y contiene pesos en formato safetensors con código personalizado (custom_code), lo que implica que su carga requiere confiar en el código del repositorio o revisarlo previamente.

La relevancia de este modelo es limitada y muy específica: se trata de un experimento de fusión de pesos orientado a tareas de decisión, con solo 24 descargas y sin resultados de benchmarks publicados. No dispone de model card detallada más allá de una nota sobre su composición, ni de información sobre idiomas, datos de entrenamiento o evaluación. Es un artefacto de investigación más que un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.5-0.8B) |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es el resultado de una fusión de pesos (weight soup). Según la model card, parte del "soup body" público de la familia d3-lite (joamCriff123/zils-lite-l1125a y joamCriff123/zils-lite-l1123q) y le incorpora el vector de tarea completo de newsbang/adjudex-0.8b-v6, calculado como la diferencia entre ese modelo y Qwen/Qwen3.5-0.8B, aplicado sobre las capas de lenguaje. Es decir, se transfiere el comportamiento especializado del modelo de decisión al cuerpo base mediante aritmética de pesos, sin un ciclo de entrenamiento supervisado adicional documentado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el modelo resultante. La arquitectura subyacente es la de Qwen3.5-0.8B, un transformer denso de aproximadamente 0,85 mil millones de parámetros; no se documentan innovaciones técnicas propias más allá de la propia metodología de fusión. El repositorio incluye código personalizado, lo que sugiere que la carga del modelo requiere módulos específicos definidos por el autor.

## Capacidades

- Generación de texto y modelado de lenguaje general, heredados de Qwen3.5-0.8B.
- Especialización orientada a tareas de decisión, derivada del vector de tarea de newsbang/adjudex-0.8b-v6.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Clasificación y toma de decisiones automatizada: el modelo incorpora el vector de tarea de un modelo de decisión (adjudex), por lo que puede emplearse en pipelines donde se requiera emitir una resolución o etiqueta a partir de un texto de entrada, siempre que se valide su comportamiento empíricamente.
- Experimentación en investigación sobre fusión de pesos: sirve como caso de estudio para analizar cómo la transferencia de vectores de tarea afecta al comportamiento de un modelo base pequeño, comparando salidas frente a Qwen3.5-0.8B original.
- Prototipado rápido en entornos con recursos limitados: con 0,85 mil millones de parámetros, cabe en GPU de consumo y permite iterar en local sin infraestructura dedicada.
- Filtrado o enrutamiento de contenido en pipelines de datos: puede usarse como clasificador ligero para decidir si un texto cumple ciertos criterios antes de pasarlo a un modelo mayor.
- Evaluación comparativa de metodologías de model soup: útil para investigadores que quieran reproducir y contrastar técnicas de mezcla de pesos sobre la familia Qwen3.5.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin obligaciones de atribución más allá de las habituales de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en precisión FP16/BF16 (tamaño del repositorio); en cuantización de 8 bits rondaría 0,9 GB y en 4 bits unos 0,5 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16, como RTX 3060, RTX 4060, RTX 4090; para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU modernas con 4 GB o más de VRAM.
- Opciones de despliegue: al requerir custom_code, la carga estándar con vLLM, llama.cpp u Ollama no está garantizada; sería necesario verificar la compatibilidad o convertir los pesos a un formato estándar. Transformers con trust_remote_code es la vía más directa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-Badj6 | 852.985.920 | no disponible | Apache 2.0 | Hugging Face (24 descargas) |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible | no disponible en la información | Hugging Face (modelo base) |
| newsbang/adjudex-0.8b-v6 | ~0,8B | no disponible | Apache 2.0 | Hugging Face (modelo de decisión de origen) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones ni benchmarks: se desconoce si la fusión de pesos preserva o degrada las capacidades del modelo base.
- Riesgo de alucinación inherente a los modelos de 0,8B, agravado por la ausencia de datos de alineación documentados.
- Sesgos conocidos: no documentados; al heredar el comportamiento de Qwen3.5-0.8B y de adjudex, puede reproducir sesgos de sus datos de origen.
- Idiomas soportados no especificados: no hay garantía de calidad multilingüe.
- Longitud de contexto no documentada: no se debe asumir la ventana del modelo base sin verificarla.
- El repositorio incluye custom_code: cargar el modelo implica ejecutar código del autor; conviene auditar `trust_remote_code` antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-0.8B conviene verificar que la licencia del modelo base sea compatible (no confirmada en la información disponible).
- Modelo con muy poca tracción (24 descargas, 0 likes) y sin mantenimiento documentado: riesgo de abandono y falta de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SusanHill/zils-lite-Badj6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo de decisión de origen: https://huggingface.co/newsbang/adjudex-0.8b-v6
- Componente del soup: https://huggingface.co/joamCriff123/zils-lite-l1125a
- Componente del soup: https://huggingface.co/joamCriff123/zils-lite-l1123q
