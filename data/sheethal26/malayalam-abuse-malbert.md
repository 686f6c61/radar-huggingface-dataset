# Sheethal26/malayalam-abuse-malbert

## Resumen

`Sheethal26/malayalam-abuse-malbert` es un modelo de clasificación de texto basado en la arquitectura BERT y publicado en Hugging Face por el usuario Sheethal26. Por su nombre y su pipeline (`text-classification`), está orientado a la detección de abuso o lenguaje ofensivo en malabar (malayalam), una lengua dravídica hablada principalmente en el estado indio de Kerala.

El repositorio contiene pesos en formato `safetensors` con 237.557.762 parámetros totales, lo que sitúa al modelo en la categoría de BERT-base o BERT-large según la configuración exacta (el dato de parámetros es compatible con un encoder de tamaño grande). El modelo se distribuye bajo la librería `transformers` y es compatible con `text-embeddings-inference` y endpoints de inferencia.

La relevancia de este modelo radica en la escasez de recursos abiertos para moderación de contenido en lenguas de bajos recursos como el malabar. Sin embargo, la model card está generada automáticamente y no aporta información sobre datos de entrenamiento, licencia, idiomas o evaluación, por lo que su uso en producción requiere validación adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, según tag `bert`) |
| Parametros totales | 237.557.762 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el nombre sugiere malabar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer encoder de la familia BERT, tal como indica el tag `bert` del repositorio. El número de parámetros (237,5 millones) es consistente con un BERT de tamaño grande, aunque la model card no especifica la configuración exacta (número de capas, dimensión oculta, cabezas de atención) ni la tarea de preentrenamiento concreta.

No hay información disponible sobre el conjunto de datos de entrenamiento, el número de tokens procesados, la composición del corpus, ni si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO. La model card es una plantilla automática de Hugging Face sin contenido sustantivo. Tampoco se documenta ninguna innovación técnica destacable (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Clasificación de texto (pipeline `text-classification`), presumiblemente para detección de abuso o lenguaje ofensivo en malabar.
- Generación de embeddings de texto mediante el encoder subyacente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el nombre del modelo sugiere uso exclusivo en malabar.
- No se documentan capacidades especiales (modo thinking, visión, audio, etc.).

## Casos de uso

- Moderación de comentarios en plataformas sociales en malabar: el modelo puede clasificar publicaciones o comentarios como abusivos o no abusivos, integrándose en un pipeline de moderación automática previa a la revisión humana.
- Filtrado de contenido en foros y comunidades en línea: permite priorizar la revisión de mensajes potencialmente ofensivos en un idioma con pocos recursos de moderación disponibles.
- Análisis de toxicidad en redes sociales para investigación: útil para estudios sobre discurso de odio o abuso en línea en comunidades malabarófonas.
- Detección de spam o lenguaje ofensivo en atención al cliente: puede filtrar mensajes entrantes antes de que lleguen a un agente humano.
- Etiquetado asistido de datos para entrenamiento: el modelo puede pre-etiquetar grandes volúmenes de texto en malabar para acelerar la creación de conjuntos de datos anotados.
- Monitorización de reputación de marca: clasificación automática de menciones públicas en malabar para detectar contenido negativo o abusivo.
- Integración en APIs de inferencia: al ser compatible con `text-embeddings-inference` y endpoints, puede desplegarse como servicio de clasificación en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,95 GB solo para pesos (237,5 M × 4 bytes), más overhead de activaciones y tokenizador; en fp16/bf16, aproximadamente 0,48 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; GPUs consumer como RTX 3060, RTX 4090 o superiores son suficientes.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer modernas (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: `transformers` (Pipeline), `text-embeddings-inference`, endpoints de Hugging Face, y potencialmente `ONNX Runtime` o `TorchScript` tras conversión.
- Latencia y throughput estimados: no disponibles; para un encoder de este tamaño en GPU consumer se espera latencia de milisegundos por secuencia corta, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sheethal26/malayalam-abuse-malbert | 237,5 M | no disponible | Clasificación de texto (abuso, malabar) | no disponible | Hugging Face |
| bert-base-multilingual-cased | 178 M | 512 tokens | Clasificación/embeddings multilingüe | Apache 2.0 | Hugging Face |
| indic-bert | ~178 M | 512 tokens | Clasificación/embeddings en lenguas índicas | Apache 2.0 | Hugging Face |
| MuRIL | ~237 M | 512 tokens | Clasificación/embeddings multilingüe (incluye malabar) | Apache 2.0 | Hugging Face |

Los modelos comparables son encoders BERT multilingües o específicos para lenguas índicas. La ventaja de `malayalam-abuse-malbert` sería su especialización en la tarea de detección de abuso en malabar, pero al no haber benchmarks ni documentación de entrenamiento, no es posible verificar si supera a los modelos generalistas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al no documentarse los datos de entrenamiento, no se puede evaluar el sesgo del modelo.
- Riesgo de alucinación: al ser un modelo de clasificación (encoder), no genera texto libre, por lo que el riesgo de alucinación es bajo; sin embargo, puede producir falsos positivos y falsos negativos en la clasificación.
- Limitaciones de contexto o idioma: no se documenta la longitud máxima de contexto ni los idiomas soportados; el nombre sugiere uso exclusivo en malabar, pero no está confirmado.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no se puede asumir permiso de uso comercial; es imprescindible contactar con el autor antes de usarlo en producción.
- Caveats para producción: la model card está generada automáticamente y no contiene información sobre entrenamiento, evaluación ni uso previsto; el modelo tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad. Se recomienda evaluar su rendimiento en un conjunto de datos propio antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Sheethal26/malayalam-abuse-malbert
- Paper de referencia citado en los tags (BERT): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
