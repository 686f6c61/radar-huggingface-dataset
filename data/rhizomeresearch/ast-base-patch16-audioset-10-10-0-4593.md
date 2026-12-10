# RhizomeResearch/ast-base-patch16-audioset-10-10-0-4593

## Resumen

AST (Audio Spectrogram Transformer) es el primer clasificador de audio puramente basado en atención, sin convoluciones: divide un espectrograma log-Mel de 128 bins en parches solapados de 16×16 y los procesa con un Vision Transformer inicializado con pesos de ImageNet. Este repositorio, publicado por RhizomeResearch, contiene los pesos de la versión `ast_base_patch16_audioset_10_10_0_4593` de MIT convertidos al formato JAX/Equinox de la librería Meristax, manteniendo la licencia BSD 3-Clause del trabajo original.

El modelo está afinado sobre AudioSet con 527 clases de sonido y constituye un checkpoint de referencia para clasificación de eventos acústicos (audio tagging). Su relevancia radica en ser una conversión independiente y verificable (con comprobación SHA-256 de cada fichero) que permite ejecutar AST en ecosistemas JAX, algo poco habitual en un ecosistema dominado por implementaciones PyTorch.

Con 86,6 millones de parámetros y un peso de 346,4 MB en safetensors, es un modelo compacto orientado a inferencia de clasificación, no a generación. La entrada es un único espectrograma log-Mel de 1024×128 (tiempo × frecuencia) en `float32`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (ViT sin convoluciones, patch 16×16 sobre espectrograma log-Mel) |
| Parametros totales | 86.594.063 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija: espectrograma 1024×128) |
| Tipos de cuantizacion | no disponible (pesos en float32; la librería permite `dtype=` al cargar) |
| Idiomas soportados | no disponible (clasificación de audio, no texto) |
| Licencia | BSD 3-Clause |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

AST aplica la arquitectura Vision Transformer al audio: un espectrograma log-Mel de 128 bins se trocea en parches de 16×16 con solapamiento (stride 10 en ambas dimensiones, de ahí el sufijo `10-10`), se proyectan linealmente y se procesan con auto-atención completa. El modelo parte de pesos preentrenados en ImageNet, lo que acelera la convergencia y mejora el rendimiento frente a entrenar desde cero. Es un transformer encoder puro, sin componentes convolucionales.

El checkpoint está afinado sobre AudioSet (527 clases de eventos sonoros) con la configuración `0.4593` (media average precision reportada por los autores originales). El repositorio de RhizomeResearch no aporta detalles adicionales sobre tokens de entrenamiento, composición del dataset ni uso de RLHF; se limita a convertir los pesos de `MIT/ast-finetuned-audioset-10-10-0.4593` desde un archivo Equimo a safetensors con layout JAX/Equinox, verificando integridad por SHA-256.

## Capacidades

- Clasificación de eventos sonoros en 527 clases de AudioSet (audio tagging multietiqueta).
- Procesamiento de espectrogramas log-Mel precalculados o generados con `meristax.audio.preprocess_ast_waveform`.
- Inferencia en JAX/Equinox con soporte de `jax.vmap` para lotes y selección de `dtype`/`device` al cargar.
- No soporta tool calling, agentes, generación de texto, visión ni razonamiento multi-paso: es exclusivamente un clasificador de audio.
- Capacidades multilingües: no aplica (no procesa texto).

## Casos de uso

- Etiquetado automático de archivos de audio: clasificar grabaciones en las 527 categorías de AudioSet para indexar y buscar en archivos multimedia.
- Moderación de contenido sonoro: detectar eventos como gritos, alarmas o cristales rotos en plataformas de vídeo mediante clasificación multietiqueta.
- Monitorización acústica ambiental: desplegar el modelo en sensores de ciudad o industria para identificar fuentes de ruido y eventos anómalos.
- Análisis de llamadas y centros de contacto: clasificar el entorno acústico o eventos de fondo en grabaciones telefónicas.
- Investigación en audio: servir como baseline reproducible en JAX para experimentos de clasificación de eventos sonoros y comparación de arquitecturas.
- Preprocesado en pipelines multimodales: usar las etiquetas de AudioSet como features para sistemas de recuperación o recomendación de contenido audiovisual.
- Detección de palabras clave (variante Speech Commands): el autor publica también checkpoints afinados en Speech Commands V2 (35 keywords) para comandos de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la configuración `0.4593` de AudioSet, sin tabla de métricas detallada.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32 para los 86,6 M de parámetros (346,4 MB de pesos más activaciones del espectrograma 1024×128).
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- GPU recomendadas: cualquiera con soporte JAX/CUDA; para lotes grandes conviene A100 o H100 por throughput, aunque el modelo es pequeño.
- Despliegue: librería Meristax (JAX/Equinox); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un clasificador de audio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/ast-base-patch16-audioset-10-10-0-4593 | 86,6 M | espectrograma 1024×128 | Clasificación audio (527 clases) | BSD 3-Clause | Hugging Face (JAX/Equinox) |
| MIT/ast-finetuned-audioset-10-10-0.4593 | ~86,6 M | espectrograma 1024×128 | Clasificación audio (527 clases) | BSD 3-Clause | Hugging Face (PyTorch) |
| Facebook wav2vec2 / HuBERT | variable (decenas a cientos de M) | audio crudo | Reconocimiento de voz / representaciones | MIT / CC-BY | Hugging Face |

El modelo de MIT es el equivalente directo en PyTorch; esta conversión añade soporte JAX pero no cambia pesos ni rendimiento. wav2vec2 y HuBERT son alternativas orientadas a habla, no a clasificación general de eventos sonoros.

## Limitaciones y advertencias

- Es un clasificador, no un modelo generativo: no produce texto ni respuestas; solo etiquetas de AudioSet.
- Riesgo de falsos positivos y negativos en clases poco representadas de AudioSet; la precisión depende del dominio acústico.
- Entrada fija de espectrograma 1024×128: requiere preprocesado específico (log-Mel de 128 bins) y no admite audio variable sin adaptación.
- Sesgos heredados del dataset AudioSet (dominio YouTube, desbalance de clases, sesgo cultural y lingüístico en las grabaciones).
- Licencia BSD 3-Clause: permite uso comercial con atribución y conservación del aviso; consultar el LICENSE y NOTICE del repositorio y la versión vigente upstream.
- Es una conversión independiente, no una release oficial de los autores de AST; no implica respaldo.
- Sin datos publicados de benchmarks ni de latencia en este repositorio; validar en el dominio objetivo antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/ast-base-patch16-audioset-10-10-0-4593
- Modelo upstream: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Paper AST: https://arxiv.org/abs/2104.01778
- Repositorio original AST: https://github.com/YuanGongND/ast
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
