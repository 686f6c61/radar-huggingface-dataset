# SusanHill/zils-lite-Bvalen

## Resumen

zils-lite-Bvalen es un modelo de lenguaje de 852.985.920 parámetros derivado de Qwen/Qwen3.5-0.8B mediante una fusión de pesos (model soup) con el vector de tarea del modelo de decisión Valen-Team/Valen-Decision-1.5-0.8B. Lo publica el usuario SusanHill en Hugging Face bajo licencia Apache-2.0. El modelo se presenta como un "d3-lite soup body": parte del soup público d3-lite (referencias joamCriff123/zils-lite-l1125a y joamCriff123/zils-lite-l1123q) y le incorpora el delta de cambio respecto a Qwen3.5-0.8B que aporta Valen-Decision-1.5-0.8B, aplicado exclusivamente sobre las capas de lenguaje.

La propuesta es relevante para quien experimenta con técnicas de merging de pesos y vectores de tarea sobre modelos pequeños, ya que combina dos linajes (un soup iterativo y un fine-tune orientado a decisión) en un único checkpoint de menos de mil millones de parámetros, desplegable en hardware de consumo. El repositorio ocupa 1,7 GB y contiene pesos en safetensors con código personalizado (tag custom_code), lo que implica que la carga requiere confiar en implementaciones del autor y no solo en transformers estándar.

La información pública es muy escasa: no hay pipeline declarado, no se listan idiomas soportados, no hay benchmarks ni model card detallada más allá de la nota de fusión y el aviso NOTICE. Todo lo que sigue se limita a lo verificable en los metadatos y en el README; los datos ausentes se marcan explícitamente como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B; detalles no disponibles) |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-0.8B; no confirmada en la información) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es el resultado de una fusión de pesos. Según el README, se toma el soup público d3-lite vigente (joamCriff123/zils-lite-l1125a y joamCriff123/zils-lite-l1123q) y se le suma el vector de tarea completo —el delta de cambio respecto a Qwen/Qwen3.5-0.8B— del modelo Valen-Team/Valen-Decision-1.5-0.8B, restringido a las capas de lenguaje. La arquitectura subyacente es, por tanto, la de Qwen3.5-0.8B, un transformer decoder-only de ~0,85 mil millones de parámetros; no se documentan en la información disponible innovaciones como atención lineal, decodificación especulativa o capas híbridas SSM.

No hay datos sobre volumen de tokens de entrenamiento, composición del dataset, ni sobre si hubo RLHF, DPO o ajuste por preferencias en cualquiera de los modelos de origen. El tag custom_code indica que el checkpoint depende de código de modelado propio, presumiblemente para materializar la fusión o para la cabecera de decisión heredada de Valen-Decision; conviene revisar el NOTICE y los archivos del repositorio antes de cargarlo en producción.

## Capacidades

- Generación de texto autoregresiva, heredada de la base Qwen3.5-0.8B.
- Orientación a tareas de decisión (etiquetado, clasificación o elección entre opciones), por el vector de tarea de Valen-Decision-1.5-0.8B; el formato exacto de salida no está documentado.
- Razonamiento y código: presumibles por la base, pero sin confirmación ni evaluación publicada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se listan idiomas).
- Capacidades especiales (modo thinking con etiquetas think, visión, audio): no disponibles.

## Casos de uso

- Experimentación con merging de pesos: sirve como caso práctico para estudiar cómo un vector de tarea de un fine-tune de decisión modifica el comportamiento de un soup iterativo sobre una base pequeña, comparando salidas antes y después de la fusión.
- Clasificación y enrutamiento ligero: si la cabecera de decisión de Valen-Decision se conserva, puede emplearse para elegir entre opciones discretas (categorías, rutas de un pipeline) en entornos con poca VRAM.
- Prototipado rápido en local: con ~0,85 mil millones de parámetros, cabe en GPUs de consumo y permite iterar en cuadernos sin infraestructura dedicada.
- Evaluación de robustez de soups: útil para medir cómo afecta la mezcla de linajes a la perplejidad y a la coherencia en dominios concretos antes de escalar la receta a modelos mayores.
- Filtrado y preetiquetado de datos: generación de etiquetas preliminares o decisiones binarias sobre grandes lotes de texto, con revisión humana posterior.
- Base para fine-tuning posterior: al ser Apache-2.0 y pequeño, puede servir de punto de partida para ajustes específicos de dominio con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, unos 1,7 GB de pesos más overhead de activaciones y KV cache (aproximadamente 2-3 GB en total con contexto moderado); en cuantización de 8 bits, alrededor de 1 GB; en 4 bits, en torno a 0,5-0,7 GB. Son estimaciones por tamaño, no medidas publicadas.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradas para el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas con al menos 4 GB, e incluso en CPU con llama.cpp si se generan cuantizaciones.
- Opciones de despliegue: transformers con `trust_remote_code=True` por el tag custom_code; vLLM, TGI, llama.cpp u Ollama solo si se convierten los pesos a los formatos correspondientes, lo cual no está publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-Bvalen | 852.985.920 | no disponible | Apache-2.0 | Hugging Face, 23 descargas |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Valen-Team/Valen-Decision-1.5-0.8B | ~0,8B | no disponible | Apache-2.0 | Hugging Face |

No hay datos de rendimiento comparado (benchmarks) en la información disponible para establecer diferencias cuantitativas entre estos modelos.

## Limitaciones y advertencias

- Ausencia total de evaluación publicada: no hay benchmarks, ni métricas de perplejidad, ni comparaciones que permitan estimar su calidad frente a la base.
- Riesgo de alucinación y de degradación por merging: las fusiones de pesos pueden producir comportamientos impredecibles, especialmente si los linajes tienen distribuciones de entrenamiento distintas.
- Idiomas y contexto no documentados: no se puede asumir un soporte multilingüe ni una ventana de contexto concreta sin verificarlo empíricamente.
- Dependencia de custom_code: la carga requiere ejecutar código del autor; auditar el repositorio y el NOTICE antes de usarlo en producción.
- Licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribución y las condiciones de los modelos de origen (Qwen3.5-0.8B y Valen-Decision) deben comprobarse por separado.
- Madurez y mantenimiento: 23 descargas, 0 likes y publicación el mismo día de creación y actualización; no hay evidencia de mantenimiento ni de comunidad.
- El nombre y la receta ("soup body") sugieren un experimento de investigación más que un modelo listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SusanHill/zils-lite-Bvalen
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo de decisión de origen: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Soup referenciado: https://huggingface.co/joamCriff123/zils-lite-l1125a
- Soup referenciado: https://huggingface.co/joamCriff123/zils-lite-l1123q
