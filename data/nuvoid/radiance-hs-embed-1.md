# nuvoid/radiance-hs-embed-1

## Resumen

`nuvoid/radiance-hs-embed-1` es un contenedor en formato Radiance (RAD2) del modelo de embeddings `hindsight-ai/hs-embed-1`, convertido por el usuario nuvoid para su uso con el motor de inferencia Radiance. No se trata de un modelo nuevo, sino de un empaquetado alternativo de pesos originalmente publicados en formato sentence-transformers (f32) y convertidos a bf16 mediante la herramienta `rad-convert` de Radiance 2.9.0.

El modelo subyacente emplea una arquitectura ModernBERT y está orientado a la generación de embeddings de texto, presumiblemente como componente del sistema de memoria "Hindsight". La relevancia de esta ficha radica en que permite ejecutar el modelo fuera del ecosistema Python estándar, a través del motor Radiance, lo que puede interesar a quienes despliegan pipelines de recuperación o memoria vectorial con requisitos específicos de runtime.

El repositorio ocupa 0,2 GB (el archivo `.rad` pesa 223 MiB) y se distribuye bajo licencia MIT, heredada del modelo original. No se dispone de información sobre el pipeline de inferencia, idiomas soportados ni resultados de evaluación en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (conversion desde f32 original) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | RAD2 (contenedor Radiance); origen sentence-transformers |
| Tamano del archivo | 223 MiB (233.988.864 bytes) |
| SHA-256 | `b6d1e7345eecc0332311555c4776f75eea114eafb51cdbe78a65a0aa92e2aa10` |
| Fecha de conversion | 2026-12-09 |
| Herramienta de conversion | rad-convert (Radiance 2.9.0) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos del contenedor es `modernbert`, un transformer encoder con mejoras sobre BERT clásico (atención con RoPE, capas alternas de atención local/global, FlashAttention y padding unificado). Sin embargo, la información proporcionada no detalla el número de capas, dimensión oculta, cabezas de atención ni el corpus de entrenamiento del modelo original `hindsight-ai/hs-embed-1`.

La conversión aplicada consistió en siete reglas `cast dtype=bf16` sobre los pesos originales en f32, lo que reduce el tamaño del archivo a la mitad aproximadamente y acelera la inferencia en hardware con soporte nativo de bf16 (GPU Ampere o superior, CPU con AVX-512 BF16). No se documentan fases de RLHF, DPO ni ajuste fino adicional en la información disponible. El propósito declarado del modelo es servir como codificador de embeddings dentro del sistema de memoria Hindsight, servido a través de la ruta de embeddings ModernBERT de Radiance.

## Capacidades

- Generación de embeddings de texto (representaciones vectoriales densas) para tareas de recuperación semántica, búsqueda y memoria vectorial.
- Integración con el motor Radiance mediante la ruta de embeddings ModernBERT.
- Conversión a bf16 para reducir huella de memoria y aprovechar aceleración hardware.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponibles; el modelo es un encoder de embeddings, no un modelo generativo.

## Casos de uso

- Recuperación aumentada (RAG) en pipelines de memoria: el modelo puede generar embeddings de documentos y consultas para alimentar un índice vectorial, integrándose en el sistema Hindsight o en cualquier base de datos vectorial compatible con vectores densos.
- Búsqueda semántica sobre corpus técnicos: al ser un encoder ModernBERT, es adecuado para indexar documentación, artículos o registros y recuperar los fragmentos más relevantes ante una consulta en lenguaje natural.
- Deduplicación y agrupamiento de textos: los embeddings permiten calcular similitud coseno entre documentos para detectar duplicados o agrupar contenido temáticamente.
- Sistemas de memoria a largo plazo para agentes: el modelo encaja como componente de recuperación en arquitecturas de agentes que necesitan recordar interacciones previas almacenadas como vectores.
- Clasificación zero-shot por similitud: comparando el embedding de un texto con embeddings de etiquetas prototipo se pueden construir clasificadores ligeros sin entrenamiento adicional.
- Despliegue en entornos con runtime Radiance: equipos que ya utilizan el motor Radiance pueden incorporar este modelo sin depender de sentence-transformers ni de PyTorch en producción, reduciendo la superficie de dependencias.
- Filtrado previo en pipelines de moderación o recomendación: los embeddings permiten puntuar similitud entre ítems y perfiles de usuario de forma eficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo en bf16 ocupa 223 MiB, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos 1 GB de VRAM libre, incluyendo GPUs integradas y aceleradores de gama baja.
- GPU recomendadas: cualquier GPU con soporte bf16 (Ampere o superior, como RTX 30xx/40xx, A100, H100) para aprovechar el dtype convertido; también funciona en GPUs más antiguas con conversión a fp16 o fp32.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: motor Radiance (formato nativo RAD2); para el modelo original, sentence-transformers, Transformers y servidores de embeddings compatibles con Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| nuvoid/radiance-hs-embed-1 | ModernBERT | no disponible | no disponible | MIT | RAD2 | Hugging Face |
| hindsight-ai/hs-embed-1 | ModernBERT | no disponible | no disponible | MIT | sentence-transformers (f32) | Hugging Face |
| BGE-M3 (referencia de categoria) | XLM-RoBERTa | ~568M | 8192 | MIT | safetensors | Hugging Face |
| E5-large-v2 (referencia de categoria) | BERT-large | ~335M | 512 | MIT | safetensors | Hugging Face |

La comparativa con BGE-M3 y E5-large-v2 se incluye como referencia de la categoría de modelos de embeddings; no se dispone de datos de rendimiento del modelo evaluado que permitan comparaciones cuantitativas.

## Limitaciones y advertencias

- Al ser una conversión de un modelo de terceros, cualquier sesgo o limitación del modelo original `hindsight-ai/hs-embed-1` se hereda íntegramente; no se documentan sesgos conocidos en la información disponible.
- El riesgo de alucinación no aplica directamente al ser un encoder de embeddings, pero los vectores generados pueden producir recuperaciones irrelevantes si el dominio de uso difiere del corpus de entrenamiento original.
- No se especifican idiomas soportados; no debe asumirse cobertura multilingüe sin verificar el modelo original.
- No se documenta la longitud máxima de contexto del encoder, dato crítico para indexar documentos largos.
- La licencia MIT permite uso comercial, pero conviene conservar la atribución a hindsight-ai y el aviso de licencia en redistribuciones.
- El formato RAD2 solo es utilizable por el motor Radiance; para otros runtimes debe usarse el modelo original en sentence-transformers.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que sugiere un uso muy limitado y ausencia de validación comunitaria.
- La conversión a bf16 puede introducir pequeñas diferencias numéricas frente a los pesos originales en f32; conviene validar la calidad de los embeddings en el caso de uso concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nuvoid/radiance-hs-embed-1
- Modelo original: https://huggingface.co/hindsight-ai/hs-embed-1
- Perfil del autor original: https://huggingface.co/hindsight-ai
