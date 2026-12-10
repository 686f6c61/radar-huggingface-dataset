# RhizomeResearch/dinov2-vits14

## Resumen

DINOv2 ViT-S/14 es un codificador visual (Vision Transformer) entrenado de forma auto-supervisada por Meta AI (Facebook Research) mediante auto-destilación sobre 142 millones de imágenes curadas. No genera texto ni imágenes: produce representaciones vectoriales densas de imágenes que funcionan como features de propósito general y pueden usarse congeladas para clasificación, recuperación (retrieval), segmentación o estimación de profundidad. Esta ficha concreta documenta la conversión publicada por RhizomeResearch para Meristax, una librería de modelos multimodales en JAX/Equinox.

El checkpoint corresponde a la variante `dinov2_vits14`: arquitectura ViT con parches de 14x14 píxeles y aproximadamente 22 millones de parámetros, equivalente al modelo upstream `facebook/dinov2-small`. Los pesos se han convertido al layout de parámetros JAX/Equinox de Meristax y se almacenan en safetensors (88,2 MB), con verificación SHA-256 de cada fichero descargado.

Su relevancia práctica es la de un extractor de features visuales ligero y con licencia Apache 2.0, útil como backbone congelado en pipelines de visión por computador. No es un modelo de lenguaje: no tiene ventana de contexto textual, no soporta tool calling ni generación de texto, y sus capacidades se limitan a la representación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con parches 14x14, auto-supervisado (DINOv2) |
| Parametros totales | 22.056.576 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 (heredada del upstream DINOv2) |
| Formato de pesos | safetensors (layout JAX/Equinox de Meristax) |
| Tamano del repo | 0,2 GB |
| Tamano de pesos | 88,2 MB |
| Modelo base | facebook/dinov2-small |
| Libreria | meristax |
| Modalidad | vision (entrada: imagen; salida: features) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer estándar con parches de 14x14 píxeles y las dimensiones de la variante "small" de DINOv2 (aproximadamente 22 M de parámetros). DINOv2 se entrena de forma auto-supervisada combinando auto-destilación (self-distillation) con pérdidas de imagen a nivel de parche, sobre un dataset curado de 142 millones de imágenes. El resultado son features visuales robustas que generalizan sin fine-tuning específico de tarea.

El checkpoint de este repositorio no ha sido reentrenado: es una conversión de los pesos originales de `facebookresearch/dinov2`, obtenida a partir de un archivo de Equimo 0.2.3 (`poiretclement/equimo`) con SHA-256 documentado, y reempaquetada en el layout de parámetros JAX/Equinox de Meristax. El `config.json` registra los argumentos del constructor y la procedencia del checkpoint. La model card menciona además variantes con tokens de registro (`_reg`), derivadas del trabajo *Vision Transformers Need Registers*, que eliminan artefactos de alta norma en los mapas de features; esta conversión concreta corresponde a la variante sin registro explícito según su denominación `dinov2_vits14`.

## Capacidades

- Extracción de features visuales de propósito general a partir de imágenes.
- Clasificación de imágenes usando el modelo congelado (linear probing sobre las features).
- Recuperación de imágenes por similitud (image retrieval) mediante embeddings.
- Segmentación densa y estimación de profundidad a partir de los mapas de features.
- Base para fine-tuning en tareas visuales downstream.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Sin capacidades multilingües: no procesa ni genera texto.
- Sin modo "thinking", visión generativa, audio ni generación de imágenes.

## Casos de uso

- Búsqueda visual en catálogos de producto: indexar imágenes con las features del modelo y recuperar por similitud vectorial; la naturaleza auto-supervisada permite usar el modelo congelado sin entrenamiento adicional.
- Clasificación de imágenes en producción con bajo coste: entrenar un clasificador lineal sobre las features extraídas, con 22 M de parámetros y 88,2 MB de pesos el despliegue es muy ligero.
- Moderación de contenido visual: usar embeddings para detectar duplicados, near-duplicates o contenido similar a ejemplos etiquetados.
- Segmentación y profundidad como etapa previa: alimentar pipelines de robótica o análisis de escenas usando los mapas de features del ViT.
- Deduplicación de datasets de imágenes: comparar embeddings para eliminar imágenes redundantes antes de entrenar otros modelos.
- Prototipado en JAX: integrar el modelo en flujos de investigación con JAX/Equinox, usando `jax.vmap` para procesar lotes y `dtype=`/`device=` para cargar pesos en otra precisión o acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 22 M de parámetros y pesos de 88,2 MB, la inferencia cabe holgadamente en cualquier GPU consumer (incluso GPUs integradas o CPU para lotes pequeños).
- GPU recomendadas: cualquier GPU moderna; para lotes grandes, A100/H100 o RTX 4090 aportan margen de sobra.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: la librería Meristax sobre JAX/Equinox; el autor no documenta integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv2 ViT-S/14 (esta conversion, Meristax) | 22,1 M | vision | no aplica | Apache 2.0 | Hugging Face (RhizomeResearch) |
| facebook/dinov2-small (upstream) | ~22 M | vision | no aplica | Apache 2.0 | Hugging Face (Meta) |
| CLIP ViT-B/32 | ~88 M | vision + texto | 77 tokens de texto | MIT (segun release original) | Hugging Face (OpenAI) |

La comparación con CLIP es orientativa: CLIP añade alineación imagen-texto, mientras que DINOv2 se centra en features visuales puras. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta instrucciones.
- Los sesgos del dataset de entrenamiento (142 M de imágenes curadas) pueden reflejarse en las features; el autor no documenta análisis de sesgo.
- Riesgo de alucinación no aplica en el sentido textual, pero las features pueden producir recuperaciones erróneas en dominios alejados de la distribución de entrenamiento.
- La licencia Apache 2.0 se hereda del upstream DINOv2 y puede cambiar en origen; conviene verificar la versión vigente antes de uso comercial.
- Esta es una conversión independiente, no una release oficial de los autores originales; no implica endorsement.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.
- La librería Meristax procesa un ejemplo no batcheado por llamada; para lotes hay que usar `jax.vmap`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/dinov2-vits14
- Modelo upstream: https://huggingface.co/facebook/dinov2-small
- Repositorio DINOv2: https://github.com/facebookresearch/dinov2
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper Vision Transformers Need Registers: https://arxiv.org/abs/2309.16588
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Archivo de origen Equimo: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
