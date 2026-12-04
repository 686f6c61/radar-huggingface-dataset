# strangelab/clap-htsat-unfused-fp16-storage

## Resumen

CLAP HTSAT Unfused FP16 Storage es una versión compacta del modelo CLAP (Contrastive Language-Audio Pretraining) original de LAION, publicada por el usuario strangelab. CLAP es un modelo de representación multimodal audio-texto que aprende un espacio latente compartido entre grabaciones de audio y descripciones textuales, lo que permite tareas de recuperación cruzada (búsqueda de audio mediante texto y viceversa) y extracción de embeddings de audio. Esta variante mantiene la arquitectura completa del modelo base pero almacena la mayoría de las matrices de pesos en FP16, reduciendo el tamaño de descarga de 614,5 MB a 311,3 MB.

El modelo conserva los dos codificadores del original: un codificador de audio basado en HTSAT (Hierarchical Token-Semantic Audio Transformer) y un codificador de texto basado en RoBERTa. Con 153,5 millones de parámetros totales, está pensado para entornos con recursos limitados, incluyendo ejecución en CPU. La model card indica que las posiciones, proyecciones y tensores de escala mantienen la precisión original, y que el cargador probado en CPU computa en float32.

Es relevante ahora porque permite desplegar búsqueda semántica de audio en infraestructura modesta sin renunciar a la calidad de recuperación del modelo original, según la comparación reportada por el autor sobre el conjunto de evaluación Clotho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLAP: codificador de audio HTSAT (Hierarchical Token-Semantic Audio Transformer) + codificador de texto RoBERTa, con proyección a espacio latente compartido |
| Parametros totales | 153.543.196 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona ventanas de audio de 10 segundos a 48 kHz en la aplicación de prueba) |
| Tipos de cuantizacion | Almacenamiento FP16 en la mayoría de matrices; posiciones, proyecciones y tensores de escala en precisión original; cómputo en float32 en el cargador de CPU probado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una conversión de precisión del CLAP HTSAT Unfused de LAION, no un reentrenamiento. La arquitectura combina un codificador de audio HTSAT, que procesa espectrogramas mediante atención jerárquica con tokens semánticos, y un codificador de texto basado en RoBERTa. Ambos se proyectan a un espacio latente común entrenado con un objetivo contrastivo, de forma análoga a CLIP pero en el dominio audio-texto. La variante "unfused" del modelo base se refiere a la configuración de las capas de atención del codificador de audio.

La modificación introducida por strangelab es exclusivamente de almacenamiento: la mayoría de las matrices de pesos se guardan en FP16, mientras que las posiciones, proyecciones y tensores de escala conservan la precisión del modelo fuente. El autor indica que el cargador probado en CPU realiza el cómputo en float32. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni si hubo etapas de RLHF o DPO, ya que la model card de esta conversión no los detalla.

## Capacidades

- Extracción de embeddings de audio: genera representaciones vectoriales de grabaciones de audio para tareas de similitud y agrupamiento.
- Extracción de embeddings de texto: codifica descripciones textuales en el mismo espacio latente que el audio.
- Recuperación audio-texto: búsqueda de grabaciones a partir de consultas en lenguaje natural.
- Recuperación texto-audio: dada una grabación, recuperar las descripciones textuales más probables.
- Recuperación audio-audio: búsqueda de grabaciones similares mediante similitud de coseno sobre vectores normalizados.
- Ejecución en CPU: el autor reporta un cargador funcional en CPU con cómputo en float32.
- Integración con Transformers: compatible con `ClapModel` y `ClapProcessor` de la librería transformers.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni modo de razonamiento, ya que es un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica de archivos de audio: indexar una fonoteca con embeddings del codificador de audio y permitir consultas en lenguaje natural que se codifican con el codificador de texto; la similitud de coseno sobre vectores normalizados devuelve las grabaciones más relevantes.
- Etiquetado automático de archivos de sonido: comparar cada grabación con un vocabulario de descripciones candidatas y asignar las etiquetas con mayor similitud, útil para catalogar efectos de sonido o muestras musicales.
- Detección de duplicados y near-duplicates: agrupar grabaciones por similitud de embeddings para deduplicar librerías de audio o detectar reutilizaciones.
- Moderación y clasificación de contenido sonoro: proyectar clips contra un conjunto de descripciones de referencia para filtrar categorías concretas en pipelines de revisión.
- Sistemas de recomendación musical o de podcasts: construir un índice vectorial de episodios o pistas y recuperar contenido afín a una descripción o a otra grabación de referencia.
- Prototipado en entornos sin GPU: al reducir el peso a 311,3 MB y soportar cómputo en CPU, permite montar demos de búsqueda semántica de audio en portátiles o contenedores sin acelerador.
- Integración en la aplicación Semantic Audio Search: la model card confirma que la aplicación acepta este ID de modelo en su configuración existente mediante la variable `CLAP_MODEL`.

## Benchmarks y rendimiento

La model card reporta una comparación de recuperación sobre 128 grabaciones de evaluación de Clotho con 640 descripciones humanas:

| Metrica | Resultado reportado |
|---|---|
| Consultas de texto con primer resultado conservado | 640/640 |
| Pérdida de recall top-1 (combinaciones stock/compacto en ambas direcciones) | ninguna |
| Pérdida de recall top-5 (combinaciones stock/compacto en ambas direcciones) | ninguna |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de extracción de características audio-texto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para los pesos (311,3 MB de descarga); el cómputo en float32 puede requerir aproximadamente 600 MB adicionales para los pesos en memoria.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; no requiere A100 ni H100 para inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo (RTX 3060, RTX 4090, etc.), e incluso en iGPU y CPU.
- Opciones de despliegue: transformers con `ClapModel` y `ClapProcessor` (probado con Transformers 4.44.2 y Torch 2.3.1); también puede servirse mediante pipelines de extracción de características de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| strangelab/clap-htsat-unfused-fp16-storage | 153,5 M | no disponible | Apache 2.0 | Almacenamiento FP16, 311,3 MB, orientado a CPU |
| laion/clap-htsat-unfused (modelo base) | 153,5 M | no disponible | Apache 2.0 | Pesos en precisión original, 614,5 MB |
| Otros modelos CLAP de LAION (variantes fused) | no disponible | no disponible | Apache 2.0 | Configuración de atención fusionada en el codificador de audio |

No se dispone de datos de benchmarks comparativos con otros modelos de la categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo reentrenado: hereda los sesgos y limitaciones del CLAP original de LAION, que no se detallan en la model card.
- El almacenamiento en FP16 puede introducir pequeñas diferencias numéricas respecto al modelo base; el autor reporta que no se perdió recall top-1 ni top-5 en su evaluación, pero no se han publicado métricas de error de embeddings.
- La evaluación de recuperación se limita a 128 grabaciones de Clotho con 640 descripciones; no hay validación sobre otros dominios (música, habla, efectos de sonido).
- No se documentan los idiomas soportados por el codificador de texto.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la recuperación puede devolver resultados poco relevantes en dominios alejados de los datos de entrenamiento originales.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de LAION.
- El modelo está pensado para extracción de características; no debe usarse para generación de texto ni para tareas que requieran un decodificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/clap-htsat-unfused-fp16-storage
- Modelo base: https://huggingface.co/laion/clap-htsat-unfused
- Revisión concreta del modelo base citada: https://huggingface.co/laion/clap-htsat-unfused/tree/8fa0f1c6d0433df6e97c127f64b2a1d6c0dcda8a
- Aplicación Semantic Audio Search: https://github.com/TaaroBravo/semantic-audio-search
- Datos de evaluación Clotho: https://zenodo.org/records/4783391
