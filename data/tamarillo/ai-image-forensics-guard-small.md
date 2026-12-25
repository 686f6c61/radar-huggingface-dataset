# Tamarillo/ai-image-forensics-guard-small

## Resumen

Tamarillo/ai-image-forensics-guard-small es un clasificador de imágenes basado en SigLIP2 que detecta si una imagen ha sido generada por IA o manipulada mediante deepfake. Lo desarrolla Tamarillo y se distribuye bajo licencia Apache 2.0, con pesos en safetensors y ONNX. Su modelo base es google/siglip2-base-patch16-224 y cuenta con 92.885.762 parámetros a una resolución de entrada de 224 píxeles.

El modelo resuelve un problema operativo concreto de seguridad de contenidos: filtrar imágenes sintéticas en plataformas, pipelines de moderación o entornos forenses sin depender de GPU. Según la model card, alcanza 97,3 ms de latencia en CPU a 224 píxeles en FP32 y ofrece una variante ONNX FP16 de 171,8 MB, lo que lo hace desplegable en servidores sin acelerador y en navegador mediante la demo WASM del autor.

Su relevancia actual reside en el equilibrio entre coste computacional y generalización fuera de dominio: declara un EER medio del 18,69 % en una evaluación externa de cuatro suites (OpenFake Core, OpenFake Reddit, Synthbuster y Social-Recompressed), con un ROC-AUC medio de 0,88485, y un EER del 16,5 % en CommFor-Eval con más de 86 generadores no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer SigLIP2 (google/siglip2-base-patch16-224), parche 16 px, entrada 224 px |
| Parametros totales | 92.885.762 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen; entrada fija de 224 px) |
| Tipos de cuantizacion | FP32 (ONNX por defecto y PyTorch) y FP16 (ONNX de 171,8 MB); no se documentan otras |
| Idiomas soportados | no disponible (clasificacion de imagen, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (model.onnx y model_fp16.onnx) |

## Arquitectura y entrenamiento

Se trata de un clasificador de imagen derivado de SigLIP2-base con parches de 16 píxeles y resolución de 224 píxeles, con 92,9 millones de parámetros. La cabecera es de clasificación binaria con etiquetas `artificial` y `human`, según los ejemplos de la model card. La misma documentación menciona la etiqueta `effort-svd`, aunque no detalla en qué consiste ese componente ni cómo se aplica al backbone.

Los datos de entrenamiento declarados en los metadatos son cuatro conjuntos: Tamarillo/ai-image-forensics-bfree-2026, Tamarillo/dit-image-forensics-2026, OwensLab/CommunityForensics y finedet/openimages. No se especifica el número de imágenes, la composición exacta ni si hubo ajuste con RLHF o DPO, algo que no aplica a un clasificador de este tipo. La model card sí indica que utiliza calibración de temperatura con un valor T = 1,1704 documentado en calibration.json, aplicable al escalado de logits en la inferencia ONNX. Tampoco se documenta el procedimiento de congelado o descongelado de capas del backbone durante el ajuste.

## Capacidades

- Clasificación binaria de imágenes en dos etiquetas: `artificial` (generada por IA) y `human`.
- Detección de deepfakes y de imágenes sintéticas, según las etiquetas del repositorio.
- Generalización fuera de dominio declarada frente a generadores no vistos (evaluaciones 4Z y CommFor-Eval).
- Robustez ante recompresión social, medida en la suite Social-Recompressed OOD.
- Inferencia sin `trust_remote_code`: la model card destaca que el uso con transformers no requiere código remoto.
- Ejecución en CPU con la variante ONNX, y en navegador mediante la demo WASM del autor.
- Compatibilidad con la librería tamarillo-guardrails (extra `onnx,vision`) mediante la clase AIImageForensicsGuard.
- Integración directa con el pipeline `image-classification` de transformers (>= 4.49.0).
- No dispone de capacidades de generación de texto, razonamiento, tool calling, agentes, visión multimodal descriptiva ni procesamiento de audio.

## Casos de uso

- Moderación de contenidos en plataformas: clasificar imágenes subidas por usuarios y marcar como `artificial` las que superen un umbral configurable (el ejemplo de la model card usa threshold = 0,50) antes de la publicación.
- Verificación en medios y fact-checking: comprobar de forma automatizada si una fotografía que circula en redes sociales es sintética o real, con especial interés en el caso Social-Recompressed, donde el modelo declara un EER del 20,464 %.
- Filtrado previo en pipelines de curación de datasets: descartar imágenes generadas por IA al construir conjuntos de datos de entrenamiento, usando el modelo como etapa rápida de CPU antes de revisiones más costosas.
- Detección de imágenes sintéticas en catálogos y comercio electrónico: validar fotos de producto para evitar listados con imágenes generadas, con latencia de 97,3 ms en CPU a 224 px, suficiente para procesar lotes en servidor sin GPU.
- Forense digital y auditoría pericial: obtener una puntuación de probabilidad sintética como indicio inicial en una cadena de análisis, documentando la temperatura de calibración T = 1,1704 para reproducir los logits.
- Protección en navegador: usar la demo WASM del autor como referencia para integraciones cliente, aunque la model card aclara que la demo emplea el tier `tiny` de 21,8 M y 384 px, no este checkpoint de 92,9 M.
- Filtro de seguridad en aplicaciones con requisitos de privacidad: ejecutar el ONNX FP16 de 171,8 MB en local o en CPU sin depender de APIs externas, con pesos bajo Apache 2.0.
- Detección de deepfakes en flujos de verificación de identidad: usar la probabilidad sintética como señal auxiliar entre otras comprobaciones, no como decisión única.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (todos marcados como no verificados por un tercero).

Detección de imágenes generadas por IA, evaluación externa cero-shot fuera de dominio (4 suites: OpenFake Core, OpenFake Reddit, Synthbuster y Social-Recompressed):

| Metrica | Valor |
|---|---|
| EER medio 4-Z | 0,18691 |
| ROC-AUC medio 4-Z | 0,88485 |
| EER OpenFake Core (OOD) | 0,224 |
| EER OpenFake Reddit (OOD) | 0,23 |
| EER Synthbuster (OOD) | 0,089 |
| EER Social-Recompressed (OOD) | 0,20464 |

Detección de imágenes generadas por IA, familia no vista (CommFor-Eval con más de 86 generadores):

| Metrica | Valor |
|---|---|
| EER CommFor-Eval (held-out) | 0,165 |

La model card compara el modelo con haywoodsloan-195m (2,1 veces más grande según el autor) y la propia tabla de la familia indica que ai-image-forensics-guard-tiny tiene 21,8 M de parámetros, 384 px, 43,9 MB en ONNX FP16, 88,4 ms en CPU y un EER 4-Z del 24,53 % (AUC 0,811). El resto de la tabla comparativa y cualquier dato de latencia en GPU no están disponibles en la información recogida.

## Requisitos de hardware

- Inferencia en CPU viable: 97,3 ms por imagen a 224 px en FP32 con cuatro hilos, según la model card.
- VRAM en GPU: no disponible de forma explícita; con 92,9 M de parámetros, el peso en FP32 ocupa unos 371 MB y en FP16 unos 186 MB, aparte de activaciones.
- Tamaño de artefactos: 171,8 MB para el ONNX FP16; 2,0 GB es el tamaño total del repositorio, que incluye más ficheros que los pesos finales.
- GPUs recomendadas: no disponibles; no se documenta ninguna GPU concreta (A100, H100, RTX 4090 u otras).
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los pesos, aunque no hay confirmación del autor ni medidas de latencia en ese hardware.
- Opciones de despliegue: transformers >= 4.49.0 con pipeline `image-classification`, ONNX Runtime con la sesión CPUExecutionProvider, PyPI tamarillo-guardrails con extra `onnx,vision`, y navegador mediante la demo WASM del autor (que usa el tier `tiny`).
- Latencia medida: 97,3 ms en CPU a 224 px en FP32; en GPU y throughput para batched no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | ONNX FP16 | Latencia CPU | EER 4-Z (AUC) | Licencia |
|---|---|---|---|---|---|---|
| ai-image-forensics-guard-small (este) | 92,9 M | 224 px | 171,8 MB | 97,3 ms (4 hilos, FP32) | 18,69 % (0,885) | Apache 2.0 |
| ai-image-forensics-guard-tiny (v3) | 21,8 M | 384 px | 43,9 MB | 88,4 ms | 24,53 % (0,811) | Apache 2.0 |
| haywoodsloan-195m | 2,1 veces mayor segun el autor, valor exacto no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de haywoodsloan-195m proceden solo de la afirmación de la model card de que el guard-small "supera 2,1 veces" al modelo más grande en EER; no se dispone de su tabla de métricas completa. No hay otras comparativas verificadas en la información disponible.

## Limitaciones y advertencias

- Todos los resultados de benchmarks del model-index están marcados por el autor como no verificados (verified: false); no existe una evaluación independiente publicada.
- El EER fuera de dominio varía notablemente por suite (del 8,9 % en Synthbuster al 23,0 % en OpenFake Reddit), lo que implica un rendimiento peor en imágenes muy recompresadas o con estilos de generador distintos a los vistos.
- Riesgo de falsos positivos y negativos: al ser una decisión binaria de moderación, se recomienda umbral ajustado y revisión humana en casos límite, no una decisión automática única.
- Sesgos de los datasets de entrenamiento: la composición y el tamaño no se documentan, por lo que no es posible evaluar el sesgo demográfico o por estilo de imagen.
- Limitación de entrada: 224 px fijos; detalles finos o artefactos a resolución nativa no se observan.
- Los idiomas y cualquier capacidad textual son no aplicables; el modelo solo consume imagen.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar avisos y atribuciones de la licencia.
- El autor distingue explícitamente la demo en navegador (tier `tiny`) de este checkpoint `small`; no debe asumirse que el rendimiento de la demo corresponda a este modelo.
- Uso forense: la salida es una probabilidad calibrada y no una prueba pericial; los logits requieren división por T = 1,1704 para la calibración documentada.
- No se documenta comportamiento frente a ataques adversariales, recompresión agresiva o edición parcial de imágenes reales.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Modelo hermano tiny: https://huggingface.co/Tamarillo/ai-image-forensics-guard-tiny
- Demo WASM: https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- SDK en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/dit-image-forensics-2026
- Dataset de entrenamiento: https://huggingface.co/datasets/OwensLab/CommunityForensics
- Dataset de entrenamiento: https://huggingface.co/datasets/finedet/openimages
- Los resultados de búsqueda web devuelven únicamente páginas sobre la fruta tamarillo (Wikipedia FR, Wikipedia EN y webs de jardinería), sin relación con el modelo; no se han encontrado enlaces técnicos adicionales por esa vía.
