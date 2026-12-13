# RhizomeResearch/ast-base-patch16-audioset-10-10-0-4593

## Resumen

AST (Audio Spectrogram Transformer) es el primer clasificador de audio puramente basado en atención, sin convoluciones, propuesto por Yuan Gong, Yu-An Chung y James Glass (MIT) en 2021. El modelo trata un espectrograma log-Mel de 128 bandas como si fuera una imagen: lo divide en parches solapados de 16×16 y los procesa con un Vision Transformer inicializado desde pesos de ImageNet. Esta ficha corresponde a la conversión a JAX/Equinox publicada por RhizomeResearch para la librería Meristax, que reproduce fielmente los pesos del checkpoint original `MIT/ast-finetuned-audioset-10-10-0.4593`.

El checkpoint está afinado sobre AudioSet, con 527 clases de sonido (etiquetas ontológicas de AudioSet), y conserva la licencia BSD 3-Clause del proyecto original. La relevancia actual es doble: por un lado ofrece una alternativa sin convoluciones a los pipelines clásicos de clasificación de audio (CNN sobre espectrogramas); por otro, su disponibilidad en JAX/Equinox permite integrarlo en stacks de investigación que ya usan ese ecosistema (JAX, Optax, Equinox) sin depender de PyTorch.

El modelo es pequeño (86,6 millones de parámetros, ~346 MB de pesos) y está pensado exclusivamente para clasificación de audio por tramos, no para generación de texto ni tareas multimodales generativas. Su uso típico es el etiquetado de eventos sonoros, la detección de palabras clave y la clasificación ambiental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (ViT-Base, patch 16×16, sin convoluciones) |
| Parámetros totales | 86.594.063 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de espectrograma log-Mel 1024×128 (tiempo × frecuencia) |
| Tipos de cuantización | no disponible (safetensors en float32; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de audio, sin cobertura lingüística declarada) |
| Licencia | BSD 3-Clause |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

AST es un transformer encoder tipo ViT-Base: 12 capas, 12 cabezas de atención, dimensión oculta 768 y MLP de 3072, con embeddings posicionales aprendidos y un token CLS para la clasificación. La entrada es un espectrograma log-Mel de 128 bandas y 1024 frames temporales, que se trocea en parches de 16×16 con solapamiento (stride 10×10, de ahí el sufijo `10-10` del nombre). Cada parche se proyecta linealmente y se añade información de posición temporal y frecuencial. La inicialización desde pesos de ImageNet es una de las claves del éxito del modelo: el paper demuestra que el preentrenamiento visual acelera la convergencia y mejora la precisión frente a entrenar desde cero.

El entrenamiento original se realizó sobre AudioSet (527 clases, ~2 millones de clips etiquetados débilmente) y el checkpoint aquí publicado corresponde a la variante afinada sobre AudioSet con esa configuración de parches. No se documenta en la información disponible el número exacto de tokens de audio vistos, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (no aplica a un clasificador). La innovación técnica principal es la eliminación de convoluciones y el uso de atención global sobre el espectrograma, que captura dependencias de largo alcance entre eventos sonoros. La conversión a JAX/Equinox se validó comparando salidas con la implementación original: error absoluto máximo 9,54e-06 y error absoluto medio 1,48e-06.

## Capacidades

- Clasificación de audio en 527 clases de AudioSet (eventos sonoros, sonidos ambientales, música, voz, etc.).
- Detección de palabras clave si se usa el checkpoint hermano afinado sobre Speech Commands V2 (35 keywords), aunque este repositorio concreto es el de AudioSet.
- Procesamiento de espectrogramas log-Mel precalculados o generados con `meristax.audio.preprocess_ast_waveform`.
- Inferencia en JAX con `jax.vmap` para lotes (el modelo acepta un ejemplo sin batch por defecto).
- Carga con verificación de integridad SHA-256 de cada archivo descargado.
- Soporte de precisión y dispositivo alternativos al cargar (`dtype=`, `device=`).
- No soporta tool calling, function calling, agentes, generación de texto, razonamiento multi-paso ni capacidades multilingües: es un clasificador de audio puro.
- No tiene modo thinking, visión, audio generativo ni capacidades multimodales más allá de la entrada de audio.

## Casos de uso

- Etiquetado automático de archivos de audio en bruto: dado un fragmento de audio, se calcula su espectrograma log-Mel y se obtienen las 527 probabilidades de clase de AudioSet, útil para indexar bibliotecas de sonido o archivos de podcast.
- Monitorización acústica urbana: clasificación de eventos (sirenas, obras, tráfico, voces) en flujos continuos de audio, con ventanas de 1024 frames, para sistemas de ciudades inteligentes o estudios de contaminación acústica.
- Detección de eventos anómalos en entornos industriales: el modelo puede etiquetar sonidos de maquinaria y señalar clases compatibles con fallos o alarmas, integrándose en pipelines de mantenimiento predictivo.
- Preprocesado para pipelines de voz: uso del clasificador como filtro previo para separar segmentos con habla de segmentos musicales o ruido antes de pasar a un ASR.
- Investigación en representaciones de audio: al estar en JAX/Equinox, permite extraer embeddings del token CLS o de las activaciones intermedias para entrenar clasificadores lineales o hacer clustering de audio.
- Moderación de contenido en plataformas de audio: detección de clases de AudioSet relacionadas con gritos, llantos, disparos o alarmas para priorizar revisión humana.
- Benchmarking de modelos de audio: servir como línea base reproducible en JAX frente a implementaciones en PyTorch del mismo AST, gracias a la validación numérica documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la validación de la conversión (error absoluto máximo 9,54e-06, error absoluto medio 1,48e-06 frente a la implementación upstream), no métricas de precisión (mAP, accuracy) sobre AudioSet u otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,35 GB en float32 (346,4 MB de pesos) más activaciones; en la práctica cabe en cualquier GPU con al menos 1-2 GB libres.
- GPU recomendadas: cualquier GPU moderna; para lotes grandes, A100 o H100 permiten mayor throughput con `jax.vmap`; en consumer, RTX 3060/4060 en adelante son suficientes.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con soporte CUDA/ROCm y en CPU para inferencia puntual.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía oficial; no se documentan exportaciones a GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AST (este checkpoint) | 86,6 M | espectrograma 1024×128 | no disponible (mAP AudioSet no reportado aquí) | BSD 3-Clause | Hugging Face, JAX/Equinox |
| MIT/ast-finetuned-audioset-10-10-0.4593 (upstream) | 86,6 M | espectrograma 1024×128 | métricas publicadas en el repo original, no incluidas aquí | BSD 3-Clause | Hugging Face, PyTorch |
| PANN (CNN14) | ~81 M | espectrograma log-Mel | no disponible en esta ficha | BSD 3-Clause (repo original) | Hugging Face / Zenodo |
| BEATs | ~90 M | espectrograma | no disponible en esta ficha | MIT (según release) | Hugging Face |

La comparativa se limita a arquitecturas de clasificación de audio de tamaño similar; los datos de rendimiento de los competidores no se han verificado en la información disponible y no se aportan cifras.

## Limitaciones y advertencias

- Es un clasificador, no un modelo generativo: no produce texto, código ni respuestas; cualquier uso conversacional es inadecuado.
- Las etiquetas se limitan a las 527 clases de AudioSet; sonidos fuera de esa ontología se mapearán a la clase más cercana o a "Speech" / "Music" de forma imprecisa.
- Riesgo de sesgo en AudioSet: el dataset original está sesgado hacia grabaciones de YouTube, con sobrerrepresentación de ciertos idiomas, géneros musicales y entornos urbanos occidentales.
- No hay información sobre calibración de probabilidades ni sobre umbrales recomendados; en producción conviene calibrar por clase.
- La licencia BSD 3-Clause permite uso comercial, pero exige conservar el aviso de copyright y la atribución del proyecto AST original; el repositorio incluye LICENSE y NOTICE con esos términos.
- Es una conversión independiente, no una release oficial de los autores de AST; no implica endorsement.
- El modelo acepta un único ejemplo por llamada; el batching debe hacerse con `jax.vmap`, lo que añade complejidad frente a pipelines de PyTorch.
- No se documentan cuantizaciones ni exportaciones a formatos de inferencia de alto rendimiento (ONNX, TensorRT, GGUF), lo que limita su despliegue en stacks no-JAX.
- La fecha de creación del repositorio (2026-12-10) y el número de descargas (45) indican un uso muy incipiente; no hay evidencia de validación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/ast-base-patch16-audioset-10-10-0-4593
- Modelo upstream: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Repositorio original de AST: https://github.com/YuanGongND/ast
- Paper AST (Interspeech 2021): https://arxiv.org/abs/2104.01778
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Licencia upstream: https://github.com/YuanGongND/ast/blob/master/LICENSE
