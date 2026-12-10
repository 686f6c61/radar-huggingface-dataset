# Parrv/drishti-fight-detector

## Resumen

Drishti Fight Detector es un modelo de clasificación de vídeo publicado en Hugging Face por el usuario Parrv bajo licencia MIT. Está construido sobre la arquitectura VideoMAE, un transformer de visión diseñado específicamente para tareas de reconocimiento de acciones en secuencias de vídeo, y su propósito declarado es la detección de peleas o confrontaciones físicas en grabaciones.

El modelo se distribuye como un repositorio de aproximadamente 0,3 GB, lo que resulta coherente con una variante compacta de VideoMAE (del orden de decenas de millones de parámetros) más que con las versiones grandes de la familia. Se trata de un modelo de nicho, con un volumen de descargas muy reducido y sin métricas de rendimiento publicadas, por lo que debe evaluarse como un componente experimental o como base para ajuste fino antes que como solución lista para producción.

La relevancia de este tipo de modelos radica en su aplicación a sistemas de videovigilancia y moderación de contenido, donde la detección automática de violencia permite priorizar revisiones humanas. No obstante, la ausencia de documentación técnica, de datos sobre el conjunto de entrenamiento y de resultados de benchmarks en la información disponible limita seriamente cualquier afirmación sobre su fiabilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VideoMAE (transformer de visión para vídeo) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana temporal de fotogramas no especificada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (tarea de clasificación visual, no lingüística) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 0,3 GB; presumiblemente safetensors o PyTorch, sin confirmar) |

## Arquitectura y entrenamiento

La etiqueta `videomae` indica que el modelo se basa en VideoMAE (Video Masked Autoencoders), una familia de transformers que procesa secuencias de parches espacio-temporales extraídos de fotogramas de vídeo. En el preentrenamiento original, VideoMAE enmascara una proporción muy alta de estos parches (típicamente en torno al 90 %) y entrena al modelo para reconstruirlos, lo que fuerza el aprendizaje de representaciones temporales y espaciales robustas con relativamente pocos datos etiquetados. Posteriormente, el encoder se adapta a tareas de clasificación de acciones añadiendo una cabeza de clasificación.

En el caso de este modelo concreto no se dispone de información sobre el número de tokens de vídeo utilizados, la composición del dataset de entrenamiento, el número de clases de salida, la resolución o tasa de fotogramas de entrada, ni si se aplicaron técnicas de aumento de datos o ajuste fino supervisado. Tampoco se documenta si el entrenamiento partió de un checkpoint preentrenado de VideoMAE publicado por sus autores originales o de una inicialización distinta. Todos estos datos figuran como no disponibles en la model card, que se limita a declarar la licencia MIT.

## Capacidades

- Clasificación de secuencias de vídeo para detectar confrontaciones físicas o peleas.
- Procesamiento de información espacio-temporal gracias al encoder de tipo VideoMAE.
- Inferencia sobre clips de vídeo; no se especifica la longitud de clip esperada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de razonamiento multi-paso ni comportamiento de agente.
- No se documenta capacidad multilingüe (la tarea es puramente visual).
- No se documentan modos especiales como thinking, visión estática, audio o generación de texto.

## Casos de uso

- Moderación de contenido en plataformas de vídeo: el modelo puede emplearse como primer filtro para marcar clips con posible violencia y enviarlos a revisión humana, reduciendo la carga de los moderadores.
- Videovigilancia en entornos controlados: integrado en un pipeline que extrae clips de cámaras de seguridad, permitiría generar alertas tempranas ante peleas en recintos como estadios, transporte público o aparcamientos.
- Análisis forense de grabaciones: como herramienta de apoyo para localizar segmentos relevantes en material audiovisual aportado como evidencia, siempre con validación posterior por un analista.
- Monitorización de seguridad laboral: detección de altercados en entornos industriales o de atención al público donde una confrontación física supone un riesgo.
- Investigación en visión por computador: servir como punto de partida para ajuste fino sobre datasets propios de detección de violencia, dado su tamaño reducido y licencia permisiva.
- Prototipado rápido de sistemas de alerta: su peso ligero (0,3 GB) permite desplegarlo en entornos con recursos limitados para validar la viabilidad de un producto antes de invertir en modelos mayores.
- Filtrado previo en pipelines de curación de datasets: descartar o etiquetar automáticamente clips violentos al construir corpus de vídeo para otros fines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,3 GB) es plausible que quepa en GPUs de consumo con 4-8 GB de VRAM, pero se trata de una estimación indirecta, no confirmada.
- GPU recomendadas: no disponibles. Para un modelo de este tamaño bastaría probablemente una RTX 3060 o superior, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: probable, sin confirmar.
- Opciones de despliegue: no documentadas. Al ser un modelo de visión, no es compatible con llama.cpp, Ollama ni vLLM en su acepción habitual; el despliegue requeriría un framework de inferencia de visión como PyTorch, TorchServe o similar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parrv/drishti-fight-detector | VideoMAE | no disponible | no disponible | MIT | Hugging Face |
| VideoMAE (checkpoints oficiales, MCG-NJU) | VideoMAE | variantes de ~87 M a ~630 M | clips de 16 fotogramas típicamente | CC BY-NC 4.0 en varias variantes | Hugging Face |
| Alternativas de detección de violencia | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con los checkpoints oficiales de VideoMAE es pertinente por compartir familia arquitectónica, pero conviene señalar que la licencia MIT de este modelo es más permisiva que la CC BY-NC de algunas variantes oficiales, lo que puede resultar relevante para uso comercial. No se dispone de información sobre otros modelos específicos de detección de peleas con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, lo que impide evaluar sesgos demográficos, culturales o de contexto.
- Riesgo elevado de falsos positivos y falsos negativos: la detección de violencia es una tarea ambigua y el modelo no reporta métricas de precisión, recall ni F1.
- No se especifica la resolución, tasa de fotogramas ni duración de clip esperadas, por lo que la integración requiere experimentación previa.
- El número de descargas (26) y la ausencia de likes sugieren que el modelo no ha sido validado por la comunidad.
- No hay garantía de que el modelo distinga entre violencia real, deportes de contacto, escenas de ficción o gestos bruscos no violentos.
- La licencia MIT permite uso comercial, pero el autor no ofrece ninguna garantía sobre el rendimiento ni sobre el cumplimiento normativo en aplicaciones de vigilancia, donde pueden aplicarse restricciones legales adicionales (RGPD, normativa local sobre videovigilancia).
- No debe emplearse como único mecanismo de decisión en contextos con consecuencias legales o de seguridad sin supervisión humana.
- El repositorio no incluye información sobre el preprocesamiento requerido ni sobre el formato exacto de las etiquetas de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Parrv/drishti-fight-detector
- Repositorio oficial de VideoMAE (referencia arquitectónica): https://github.com/MCG-NJU/VideoMAE
- Paper de VideoMAE: https://arxiv.org/abs/2203.12602
