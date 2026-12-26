# UtkarshMidha/stichtag-app

## Resumen

Stichtag app models es un paquete de artefactos de recuperación aumentada (RAG) orientado a normativa de la Unión Europea en alemán, publicado por UtkarshMidha bajo el identificador `UtkarshMidha/stichtag-app`. No es un modelo generativo único, sino un conjunto de dos modelos convertidos a ONNX de 8 bits (un embedder y un reranker) junto con un fichero de vectores `vectors.npz` que contiene 6.934 fragmentos de texto procedentes de cinco leyes de la UE.

El paquete está pensado para alimentar la aplicación Stichtag, cuyo código está en GitHub: el embedder deriva de `intfloat/multilingual-e5-large` (licencia MIT) y el reranker de `BAAI/bge-reranker-v2-m3` (licencia Apache-2.0). Los textos legales provienen de EUR-Lex (© Unión Europea, CC BY 4.0) y están troceados por párrafos.

Su relevancia radica en que ofrece un pipeline de búsqueda semántica legal ya cuantizado y empaquetado (tamaño de repositorio de 1,2 GB) con métricas publicadas de recuperación de artículos por párrafo, pensado para ejecutarse en local sin depender de modelos de gran tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible a nivel de modelo base; se indica únicamente que son conversiones a ONNX de 8 bits de `intfloat/multilingual-e5-large` (embedder) y `BAAI/bge-reranker-v2-m3` (reranker) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (ONNX) |
| Idiomas soportados | Alemán (`de`) |
| Licencia | `mit-apache-2.0-cc-by-4.0` (combinación de MIT, Apache-2.0 y CC BY 4.0; metadato de la model card: `other` con `license_name: mit-apache-2.0-cc-by-4.0`) |
| Formato de pesos | ONNX (carpetas `embed/` y `rerank/`) más `vectors.npz` con los vectores |
| Tamaño del repositorio | 1,2 GB |
| Fragmentos indexados | 6.934 párrafos de cinco leyes de la UE |
| Descargas / likes | 0 / 0 |
| Pipeline declarado | No disponible |

## Arquitectura y entrenamiento

El autor no proporciona detalles de arquitectura propia: el repositorio empaqueta dos modelos existentes convertidos a ONNX de 8 bits. El componente `embed/` se basa en `intfloat/multilingual-e5-large` (licencia MIT) y el componente `rerank/` en `BAAI/bge-reranker-v2-m3` (licencia Apache-2.0). Adicionalmente se incluye `vectors.npz` con los vectores de 6.934 fragmentos de texto extraídos de cinco leyes de la UE desde EUR-Lex (© Unión Europea, CC BY 4.0), divididos en párrafos.

No hay información sobre el tamaño de los modelos base, el corpus exacto de entrenamiento de los mismos, ni sobre si se aplicó ajuste fino, RLHF o DPO en este paquete. La model card sí describe el procedimiento de evaluación: las preguntas de entrenamiento y de test fueron redactadas por el mismo modelo de IA (Qwen3.8-27B, revisadas por Gemma 4 31B), lo que el propio autor señala como limitación de los resultados.

## Capacidades

- Búsqueda semántica y recuperación de párrafos legales en alemán mediante embeddings.
- Reordenación de candidatos (reranking) para mejorar la precisión de los artículos recuperados.
- Recuperación orientada a "derecho por párrafo primero" sobre cinco leyes de la UE.
- Funcionamiento local con modelos ONNX cuantizados a 8 bits y un almacén vectorial en formato `.npz`.
- Integración directa en la aplicación Stichtag colocando los artefactos en `data/models`.
- Soporte multilingüe potencial derivado del modelo base `multilingual-e5-large`, aunque la evaluación y los datos solo cubren alemán.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio: el paquete es exclusivamente de recuperación.

## Casos de uso

- Búsqueda de artículos concretos en normativa de la UE en alemán: indexar los 6.934 párrafos y recuperar el fragmento relevante ante una consulta, usando el embedder y el reranker.
- Asistente de consulta legal interna en alemán para equipos de cumplimiento: responder con citas exactas de párrafo de EUR-Lex en lugar de resúmenes generados.
- Integración en una aplicación de escritorio o móvil local: al ser ONNX de 8 bits y repositorio de 1,2 GB, el pipeline puede ejecutarse sin conexión y sin API externa.
- Detección de cambios normativos en un conjunto de leyes: los vectores permiten comparar y localizar reglas modificadas o artículos nuevos sobre las leyes ya indexadas, escenario evaluado por el autor.
- Preprocesado para un RAG jurídico: usar este paquete como capa de recuperación previa a un LLM generador que redacte la explicación final en alemán.
- Construcción de evaluaciones de recuperación: el fichero de vectores y los modelos permiten reproducir las métricas por párrafo y comparar configuraciones (10 frente a 50 candidatos).
- Indexación de un corpus adicional en alemán: sustituir los vectores por los propios párrafos legalmente accesibles y reutilizar los dos modelos ONNX.

## Benchmarks y rendimiento

Tabla publicada en la model card, con porcentaje de acierto en recuperación de párrafo de derecho (mayor es mejor):

| Configuración | Artículos nuevos (702) | Leyes no vistas (1.413) | Reglas cambiadas, artículos nuevos (104) | Reglas cambiadas, leyes no vistas (64) |
|---|---|---|---|---|
| Modelos a tamaño completo, 50 candidatos | 91% | 90% | 87% | 88% |
| App: modelos de 8 bits, 10 candidatos | 92% | 89% | 84% | 91% |

No se publican benchmarks de MMLU, HumanEval, GSM8K ni similares, ya que el paquete no es un modelo generativo.

## Requisitos de hardware

- No hay datos de VRAM estimada en la información disponible más allá del tamaño del repositorio (1,2 GB) y de la cuantización a 8 bits de los dos modelos ONNX.
- Al ser conversiones ONNX de 8 bits, el paquete está diseñado para ejecución local y cabe previsiblemente en tarjetas de consumo, aunque el autor no especifica GPU concretas (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: runtime ONNX (ONNX Runtime) sobre CPU o GPU; la aplicación de referencia carga los artefactos desde `data/models`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Stichtag app models (`UtkarshMidha/stichtag-app`) | Embedder + reranker ONNX 8 bits | No disponible | No disponible | Alemán (evaluado) | MIT + Apache-2.0 + CC BY 4.0 | Hugging Face, 0 descargas |
| `intfloat/multilingual-e5-large` | Embedder base | No disponible en la información | No disponible | Multilingüe | MIT | Hugging Face |
| `BAAI/bge-reranker-v2-m3` | Reranker base | No disponible en la información | No disponible | Multilingüe | Apache-2.0 | Hugging Face |

No se dispone de más datos comparativos (rendimiento, tamaño de corpus o disponibilidad de terceros) en la información proporcionada.

## Limitaciones y advertencias

- Las preguntas de entrenamiento y de test fueron generadas por el mismo modelo de IA (Qwen3.8-27B, revisadas por Gemma 4 31B); el autor advierte de que los resultados con preguntas reales serán probablemente inferiores.
- Solo se ha evaluado sobre cinco leyes de la UE en alemán; no hay validación en otros idiomas ni en otros ordenamientos.
- No constituye asesoramiento legal: la model card lo indica explícitamente.
- Corpus limitado a 6.934 párrafos; cualquier consulta fuera de ese conjunto no podrá recuperarse correctamente.
- Licencia combinada MIT + Apache-2.0 + CC BY 4.0, sujeta también a la atribución de EUR-Lex (© Unión Europea) para los textos legales; conviene verificar las condiciones de cada componente antes de uso comercial.
- No hay datos de contexto máximo ni de parámetros; no es posible estimar costes de memoria ni límites de entrada a partir de la ficha.
- Repositorio recién publicado (creado el 2026-12-23) con 0 descargas y 0 likes: sin señales de uso en producción ni mantenimiento contrastado.
- Es un paquete de recuperación, no un asistente: requiere un LLM u otra capa para redactar respuestas finales.

## Enlaces

- Hugging Face: https://huggingface.co/UtkarshMidha/stichtag-app
- Código y aplicación en GitHub: https://github.com/UtkarshMidha/stichtag
- Vídeo de demostración: https://huggingface.co/UtkarshMidha/stichtag-app/resolve/main/demo.mp4
- Modelo base del embedder: `intfloat/multilingual-e5-large` (MIT)
- Modelo base del reranker: `BAAI/bge-reranker-v2-m3` (Apache-2.0)
- Origen de los textos legales: EUR-Lex, © Unión Europea, CC BY 4.0
