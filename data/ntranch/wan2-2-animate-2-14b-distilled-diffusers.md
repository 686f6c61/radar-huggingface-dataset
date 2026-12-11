# NTRanch/Wan2.2-Animate-2-14B-Distilled-Diffusers

## Resumen

Wan2.2-Animate-2-14B-Distilled-Diffusers es un modelo de difusion para animacion de personajes (image-to-video con transferencia de movimiento), distribuido en formato diffusers. Esta ficha describe el espejo publicado por el usuario NTRanch bajo la regla de espejado publico de su "estate", que replica byte a byte el arbol original de Wan-AI en el commit `59e4141466bcb1bf9733eca1bc78be6891c9fbdf`. El modelo de record del pipeline es la variante base `Wan2.2-Animate-2-14B`; esta version es la variante "Distilled", pensada para reducir el numero de pasos de inferencia.

El repositorio contiene el arbol completo en formato diffusers: transformer en 4 shards safetensors, text_encoder en 3 shards, image_encoder, VAE, tokenizer, image_processor, scheduler y configuraciones, con un total de 31 archivos y 45,9 GB en disco. Los pesos suman 16.394.878.784 parametros (16,4 B), lo que situa al modelo en la categoria de difusion de video de gran tamano.

La relevancia de esta ficha es doble: por un lado documenta un modelo de animacion de personajes de la familia Wan 2.2 orientado a produccion con destilacion; por otro, advierte de que se trata de un espejo de terceros con informacion tecnica muy limitada en origen, por lo que muchos campos de especificacion quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | difusion (pipeline `WanAnimate2Pipeline` de diffusers); detalles internos del transformer no disponibles |
| Parametros totales | 16.394.878.784 (16,4 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; es un modelo de difusion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato diffusers, 4 shards de transformer, 3 de text_encoder) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del transformer de difusion, el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de destilacion empleado. La model card original de Wan-AI no incluye descripcion tecnica y remite a la pagina de archivos del repositorio para obtener los pesos. Lo unico verificable es que se trata de un pipeline de difusion para animacion de personajes, con text_encoder e image_encoder separados, VAE y scheduler propios, empaquetado para la libreria diffusers.

La etiqueta "Distilled" indica que el modelo ha sido destilado respecto a la variante base, lo que en la practica suele implicar menos pasos de muestreo y menor coste de inferencia. Sin embargo, el numero concreto de pasos, el metodo de destilacion y la perdida de calidad asociada no estan documentados en la informacion disponible.

## Capacidades

- Animacion de personajes a partir de imagen y senal de movimiento (image-to-video con transferencia de pose/movimiento), segun la tarea declarada `text-to-video-synthesis` y el pipeline `WanAnimate2Pipeline`.
- Generacion de video condicionada por texto e imagen de referencia.
- Variante destilada orientada a reducir pasos de inferencia respecto a la base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Animacion de retratos y personajes para produccion audiovisual: el pipeline toma una imagen de referencia y una senal de movimiento para generar un clip animado, util en cortos, videoclips y contenido para redes.
- Previsualizacion de animaciones en pipelines de VFX: generar animaciones preliminares rapidas antes de pasar a render final, aprovechando la variante destilada para iterar con menos pasos.
- Creacion de avatares animados para formacion y e-learning: animar un presentador virtual a partir de una foto y un video de referencia de movimiento.
- Prototipado de personajes en videojuegos: generar animaciones de prueba de personajes a partir de arte conceptual y captura de movimiento.
- Marketing y contenido personalizado: producir clips animados de un embajador de marca a partir de material existente, con coste de inferencia reducido por la destilacion.
- Investigacion en difusion de video: servir como punto de partida para experimentos de destilacion, comparacion con la variante base o ajuste fino sobre el pipeline de diffusers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 16,4 B parametros en safetensors (fp16/bf16), el transformer solo requiere del orden de 32 GB en memoria, a lo que se suman text_encoder, image_encoder y VAE; en la practica se recomienda GPU de 80 GB para ejecucion comoda en precision nativa.
- GPU recomendadas: A100 80 GB, H100 80 GB para inferencia en precision completa; H100/H200 para mayor throughput.
- Cabe en GPU de consumo: no de forma directa en precision nativa; requeriria cuantizacion u offloading, cuyos detalles no estan documentados.
- Opciones de despliegue: diffusers (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan2.2-Animate-2-14B-Distilled (este) | 16,4 B | Difusion video, destilado | apache-2.0 | Hugging Face (espejo) y ModelScope |
| Wan2.2-Animate-2-14B (base) | no disponible | Difusion video, base | apache-2.0 | Hugging Face y ModelScope |
| Otros modelos de animacion de personajes | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre la variante destilada y la base en la informacion proporcionada.

## Limitaciones y advertencias

- Es un espejo de terceros (NTRanch), no el repositorio oficial; para produccion conviene referenciar el repositorio upstream de Wan-AI.
- La model card original no aporta descripcion tecnica, dataset ni evaluacion; la trazabilidad tecnica es minima.
- No hay informacion sobre sesgos, calidad de generacion, artefactos ni limites de resolucion o duracion de video.
- La licencia apache-2.0 permite uso comercial, pero el espejo no anade garantias adicionales sobre los terminos del upstream.
- Al ser un modelo de difusion de video, el riesgo de alucinacion se traduce en artefactos visuales, deformaciones anatomicas e incoherencias temporales, no evaluadas en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento del registro, lo que indica escasa validacion por la comunidad en esta copia concreta.
- Verificar la integridad de los pesos antes de usarlos en produccion, comparando hashes con el commit upstream indicado.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/NTRanch/Wan2.2-Animate-2-14B-Distilled-Diffusers
- Repositorio upstream en Hugging Face: https://huggingface.co/Wan-AI/Wan2.2-Animate-2-14B-Distilled-Diffusers
- Repositorio upstream en ModelScope: https://www.modelscope.cn/models/Wan-AI/Wan2.2-Animate-2-14B-Distilled-Diffusers
- Commit de referencia: 59e4141466bcb1bf9733eca1bc78be6891c9fbdf
