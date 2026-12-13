# thelamapi/Next-Match

## Resumen

Next Match es un modelo multimodal de recuperación de imágenes compuestas (composed image retrieval, CIR) desarrollado por thelamapi (Next Lab). Resuelve una tarea concreta: dado un producto de referencia en forma de imagen y una edición breve en lenguaje natural (por ejemplo, "bunun kırmızı olanı" o "same but a hat"), devolver el elemento del catálogo que corresponde a esa combinación de imagen más texto. La particularidad del diseño es que ni la imagen sola ni el texto solo bastan para acertar: la imagen encuentra parecidos en el color equivocado y el texto encuentra objetos del color pedido pero de cualquier categoría, de modo que solo la fusión de ambas señales resuelve la consulta.

El modelo combina un codificador de imagen convolucional ligero (cuatro bloques conv y una proyección lineal a 64 dimensiones) con un codificador de texto específico para turco (minúsculas conscientes del idioma y stemming por prefijo más largo sobre un vocabulario cerrado de 61 palabras) y una cabeza de fusión que predice una edición residual sobre la característica de imagen. Está pensado para un dominio sintético: iconos de producto dibujados proceduralmente en 8 categorías, 8 colores y 3 patrones.

Es relevante como referencia metodológica y como demostración reproducible de CIR bilingüe turco-inglés con un catálogo controlado, no como modelo de producción. El repositorio es de tamaño 0.0 GB, tiene 0 descargas y 1 like en el momento de la consulta, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagen CNN (4 bloques conv: 16/32/64/64 canales) + proyección lineal a 64-d; codificador de texto (embedding medio de palabras + MLP) sobre vocabulario cerrado de 61 palabras; fusión q = normalise(f_img + MLP([f_img, f_text])) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (vocabulario cerrado de 61 palabras; no es un modelo generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos exportados para ejecución con `nlrt.js`; el repositorio usa la librería PyTorch (tamaño del repo 0.0 GB) |

## Arquitectura y entrenamiento

La arquitectura es un sistema de recuperación de dos torres con fusión tardía. La torre de imagen es una CNN pequeña de cuatro bloques convolucionales (16/32/64/64 canales) seguida de una capa lineal que proyecta a 64 dimensiones; las claves del catálogo son características de imagen normalizadas en L2. La torre de texto aplica minúsculas conscientes del turco y stemming por prefijo más largo sobre un vocabulario cerrado de 61 palabras (de modo que formas como "kırmızısı" u "olanını" siguen casando), calcula la media de embeddings de palabra y la pasa por un MLP. La fusión combina ambas señales como q = normalise(f_img + MLP([f_img, f_text])), donde el texto predice una edición residual sobre la característica de imagen.

El entrenamiento se realizó con 6000 pasos, tamaño de lote 128 y pérdida InfoNCE con temperatura τ = 0.1, sobre un catálogo sintético de iconos de producto generados proceduralmente (8 categorías × 8 colores × 3 patrones). Se entrenaron también dos baselines con el mismo presupuesto de arquitectura: uno solo de imagen (codificador de imagen más cabeza MLP) y otro solo de texto (codificador de texto frente a sus propias claves de imagen). El entrenamiento se ejecutó en una NVIDIA L4 con perfil completo. La inferencia del Space se realiza con `nlrt.js` sobre los pesos exportados, con una diferencia máxima absoluta de paridad en Node de 1.6653345369377348e-16.

## Capacidades

- Recuperación de imágenes compuestas: combina una imagen de referencia y una edición textual para localizar el elemento correcto del catálogo.
- Ediciones de color: consultas del tipo "bunun kırmızı olanı" o "the red one" con Recall@1 de 0.994 en el grupo edit=color.
- Ediciones de patrón: consultas del tipo "çizgili olanı" con Recall@1 de 0.836 en el grupo edit=pattern.
- Ediciones de categoría: consultas del tipo "same but a hat" con Recall@1 de 1.000 en el grupo edit=category.
- Ediciones combinadas de color y patrón: Recall@1 de 0.834 en el grupo edit=color+pattern.
- Bilingüe turco-inglés: Recall@1 de 0.995 en consultas en turco y 0.878 en inglés.
- Generalización a plantillas no vistas: Recall@1 de 0.782 en template=held-out (formulaciones nunca usadas en entrenamiento, como "show me the red one" o "kırmızı olanını göster").
- Generalización a combinaciones de atributos no vistas: Recall@1 de 0.931 en combo=held-out (referencia u objetivo con una de las 24 combinaciones de atributos nunca renderizadas durante el entrenamiento).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo de recuperación, no un LLM.

## Casos de uso

- Búsqueda en catálogos de producto con edición visual: un usuario sube o selecciona un producto y escribe "el mismo pero en azul" o "bunun mavi olanı"; el modelo devuelve el artículo del catálogo que cumple la edición. Adecuado porque la fusión imagen-texto resuelve precisamente los casos en que una sola modalidad falla.
- Demostración educativa de composed image retrieval: sirve para ilustrar en un curso o artículo cómo se diseña un benchmark donde imagen sola y texto solo fallan y la fusión acierta, con métricas de Recall@K desglosadas por grupo de consulta.
- Prototipado de interfaces de búsqueda multimodal bilingües: el Space permite comparar en vivo los tres rankings (imagen+texto, solo imagen, solo texto) y validar la interacción antes de invertir en un codificador visual preentrenado.
- Evaluación de estrategias de fusión residual: la formulación q = normalise(f_img + MLP([f_img, f_text])) puede replicarse y compararse con alternativas de fusión en experimentos controlados con el mismo presupuesto de arquitectura y pasos.
- Investigación sobre robustez a plantillas lingüísticas: los grupos template=held-out y combo=held-out permiten medir la degradación al cambiar la formulación de la consulta, útil para estudiar generalización en modelos de recuperación de talla pequeña.
- Pruebas de paridad de inferencia en JavaScript: los pesos exportados y la implementación con `nlrt.js` (paridad en Node con diferencia máxima de 1.6653345369377348e-16) sirven como caso de prueba para portar modelos de recuperación a entornos web.

## Benchmarks y rendimiento

Resultados sobre 1600 consultas de test, catálogo de 192 elementos y renderizaciones no vistas. Recall@1 / Recall@5:

| Grupo de consulta | n | Imagen + texto (Next Match) | Solo imagen | Solo texto |
|---|---:|---:|---:|---:|
| all | 1600 | 0.932 / 0.966 | 0.000 / 0.316 | 0.054 / 0.263 |
| edit=color | 648 | 0.994 / 1.000 | 0.000 / 0.358 | 0.051 / 0.218 |
| edit=pattern | 311 | 0.836 / 0.897 | 0.000 / 0.878 | 0.016 / 0.074 |
| edit=category | 322 | 1.000 / 1.000 | 0.000 / 0.000 | 0.031 / 0.183 |
| edit=color+pattern | 319 | 0.834 / 0.931 | 0.000 / 0.000 | 0.122 / 0.621 |
| lang=tr | 747 | 0.995 / 1.000 | 0.000 / 0.317 | 0.051 / 0.258 |
| lang=en | 853 | 0.878 / 0.937 | 0.000 / 0.314 | 0.057 / 0.267 |
| template=seen | 1104 | 1.000 / 1.000 | 0.000 / 0.323 | 0.057 / 0.251 |
| template=held-out | 496 | 0.782 / 0.891 | 0.000 / 0.298 | 0.048 / 0.290 |
| combo=seen | 1192 | 0.933 / 0.966 | 0.000 / 0.348 | 0.057 / 0.296 |
| combo=held-out | 408 | 0.931 / 0.966 | 0.000 / 0.221 | 0.047 / 0.167 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por la arquitectura (CNN de cuatro bloques y MLP sobre vocabulario de 61 palabras) el consumo es muy reducido y cabe sobradamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA consumer o integrada es suficiente; el entrenamiento se realizó en una NVIDIA L4.
- Cabe en GPU consumer: sí, en cualquier modelo actual; también es viable en CPU y en navegador mediante `nlrt.js`.
- Opciones de despliegue: PyTorch (carga con `load()` del módulo `inference` del repositorio), exportación a `nlrt.js` para ejecución en JavaScript, y el Space de Hugging Face como demo desplegada.
- Latencia y throughput estimados: no disponibles; el tamaño del repositorio (0.0 GB) sugiere una huella mínima.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia interna, el propio autor incluye dos baselines con el mismo presupuesto de arquitectura (6000 pasos, lote 128, InfoNCE con τ = 0.1), cuyos resultados se recogen en la tabla de benchmarks:

| Modelo | Modalidad | Recall@1 (all) | Recall@5 (all) | Licencia |
|---|---|---:|---:|---|
| Next Match | Imagen + texto | 0.932 | 0.966 | Apache 2.0 |
| Baseline solo imagen | Imagen | 0.000 | 0.316 | Apache 2.0 |
| Baseline solo texto | Texto | 0.054 | 0.263 | Apache 2.0 |

Comparativa con modelos de CIR de propósito general (por ejemplo, CLIP4Cir o variantes basadas en CLIP): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Dominio de juguete: iconos planos sobre fondos lisos. Las fotos de producto reales requieren un codificador visual preentrenado y datos de catálogo reales.
- Vocabulario cerrado de 61 palabras: las palabras fuera de él se ignoran, por lo que la cobertura léxica es muy limitada; el Space muestra qué palabras se han entendido.
- Las fotos subidas por el usuario quedan muy fuera de la distribución de entrenamiento y son una curiosidad, no un uso soportado.
- El catálogo de test es sintético (8 categorías × 8 colores × 3 patrones) y de 192 elementos; los resultados no son extrapolables a catálogos reales de mayor escala.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de recuperación errónea cuando la consulta combina atributos no vistos (Recall@1 baja a 0.782 en template=held-out).
- Idiomas limitados a turco e inglés; no hay soporte de castellano ni de otras lenguas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está validado para producción y el autor no ofrece garantías de rendimiento fuera del dominio sintético.
- Los ejemplos de fallo están documentados en `evaluation.json` del repositorio, lo que conviene revisar antes de reutilizar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelamapi/Next-Match
- Space de demostración: https://huggingface.co/spaces/thelamapi/Next-Match
- Imagen de cabecera de la model card: https://cdn-uploads.huggingface.co/production/uploads/67d46bc5fe6ad6f6511d6f44/sctl9MPjfHFBq8MD3zVAj.png
- Vista previa de consultas y Recall@K: preview.png (referenciado en la model card del repositorio)
- Ejemplos de fallo: evaluation.json (referenciado en la model card del repositorio)
- Paper, blog o repositorio adicional: no disponible
