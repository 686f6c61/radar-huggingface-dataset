# Parsagh1383/vlm-ad-trained-k4

## Resumen

`Parsagh1383/vlm-ad-trained-k4` es un repositorio de checkpoints de pesos entrenados para nueve detectores de anomalías industriales basados en CLIP, no un modelo único. El autor, Parsagh1383, los publica como material reproducible para un estudio sobre la robustez de estos detectores frente a perturbaciones adversarias universales, de modo que los resultados en condiciones limpias puedan reproducirse sin repetir el entrenamiento.

El paquete cubre los datasets MVTec AD (15 categorías) y VisA (12 categorías) en régimen few-shot con k = 4 imágenes de referencia por categoría y en régimen zero-shot con evaluación cruzada entre ambos datasets. Los modelos incluidos corresponden a trabajos recientes: PromptAD (CVPR 2024), ReMP-AD (ICCV 2025), IIPAD (ACM MM 2025), InCTRL (CVPR 2024), MoECLIP (CVPR 2026), MRAD-FT (ICLR 2026), IQE-CLIP (arXiv 2506.10730), MadCLIP (MICCAI 2025) y una reproducción de FE-CLIP (ICCV 2025).

Cada checkpoint se obtuvo con el código oficial del método original, en el formato que produce su propio script de entrenamiento, y debe cargarse con ese repositorio oficial. No hay conversiones, ni pipeline declarado, ni ficha de idiomas; la licencia es `other`, con nombre `per-model-upstream-licenses`, es decir, se rige por las licencias upstream de cada modelo subyacente. El repositorio ocupa 48,0 GB y tenía 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detectores de anomalías basados en CLIP (backbones CLIP ViT-B/16+, CLIP ViT-L/14 y CLIP ViT-L/14@336; IIPAD añade un Q-Former) |
| Parametros totales | No disponible como cifra agregada; depende del backbone de cada uno de los nueve modelos |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen checkpoints de entrenamiento en precisión completa, no versiones cuantizadas) |
| Idiomas soportados | No disponibles (orientado a visión; el backbone CLIP es multilingüe por herencia, pero no se documenta) |
| Licencia | `other`, nombre `per-model-upstream-licenses` (licencias upstream de cada modelo) |
| Formato de pesos | `.pth` (PyTorch), en el formato exacto que escribe el script oficial de entrenamiento de cada repositorio |

## Arquitectura y entrenamiento

Todos los modelos del repositorio son detectores de anomalías visuales construidos sobre codificadores de visión-lenguaje CLIP. Los backbones empleados son OpenCLIP ViT-B/16+ a 240 px (PromptAD, InCTRL), OpenAI CLIP ViT-L/14@336 (ReMP-AD, MoECLIP, MRAD-FT, IQE-CLIP) y CLIP ViT-L/14 a 224 px con un módulo Q-Former (IIPAD). Cada detector aporta su propio mecanismo de prompt learning, adaptación de embeddings o fusión de características sobre el backbone congelado o parcialmente ajustado.

El protocolo común de entrenamiento parte de MVTec AD y VisA con sus splits de test oficiales. En régimen few-shot (k = 4) se usa un conjunto de 4 imágenes de referencia por categoría, normales salvo indicación en contra en la sección del modelo, y cada modelo se entrenó una sola vez con una semilla; los artículos promedian entre 3 y 5 semillas, por lo que un único run puede diferir un punto o dos del resultado publicado. En zero-shot se entrena sobre un dataset y se evalúa en el otro (MVTec AD → VisA y viceversa), con nombres de carpeta que indican el sentido (`train_on_mvtec` es el checkpoint entrenado en MVTec, utilizado para evaluación sobre VisA). Cuando el código oficial conserva la mejor época según el conjunto de test, el repositorio también lo hace: es la regla de los autores y no una selección limpia por validación. Donde existe última época (`*_last.pth`), se incluyen ambas.

El caso de IQE-CLIP es especial: el artículo se publicó solo para imágenes médicas (benchmark BMAD) y no reporta resultados en MVTec AD ni VisA. El autor lo entrenó sobre los datasets industriales con los scripts oficiales, y como el código, el README y el artículo no coinciden en los hiperparámetros, documenta su elección: batch 32, 50 épocas y `use_global` activado en ambos regímenes; learning rate 1e-4 en zero-shot y 1e-3 en few-shot. En few-shot usó 4 muestras normales más 4 anómalas con máscaras por categoría, lo que da 27 checkpoints adicionales (15 de MVTec y 12 de VisA) frente a los 2 de zero-shot.

## Capacidades

- Detección y segmentación de anomalías industriales en imágenes, incluyendo localización por máscara.
- Régimen zero-shot con transferencia cruzada entre dominios (MVTec AD ↔ VisA).
- Régimen few-shot con k = 4 imágenes de referencia por categoría.
- Razonamiento visual-lenguaje mediante prompts textuales aprendidos o guiados por CLIP.
- Evaluación por categoría: uno o más checkpoints independientes por objeto o tipo de defecto.
- Producción de mapas de anomalía y puntuaciones AUC y pAUC por imagen.
- No es un modelo generativo de texto ni un asistente conversacional: no debe esperarse respuesta en lenguaje natural, tool calling, agentes ni capacidades multimodales de chat.

## Casos de uso

- Inspección visual en línea de fabricación: el detector compara cada imagen de la cadena de producción con las referencias k = 4 de su categoría y marca piezas defectuosas; encaja por su diseño específico para los estándares MVTec AD y VisA, que cubren 15 y 12 categorías de defectos típicos.
- Despliegue rápido en una línea nueva sin datos de defectos: el régimen zero-shot entrenado en un dataset y evaluado en el otro permite arrancar con anómalos no vistos previamente, evitando recolectar y etiquetar muestras defectuosas.
- Localización de defectos en inspección dimensional: los modelos con salida de segmentación (en particular los evaluados con máscaras, como IQE-CLIP few-shot) generan mapas de anomalía que se usan para acotar la región defectuosa en lugar de solo emitir una etiqueta binaria.
- Reproducción de resultados de исследования: el repositorio permite volver a obtener los resultados limpios de los nueve artículos sin repetir el entrenamiento, útil para comparar nuevos métodos con la misma base de checkpoints.
- Auditoría de robustez frente a ataques adversarios: al estar entrenados en el protocolo estándar, sirven como referencia para medir caídas de AUC bajo perturbaciones y comparar la resiliencia entre arquitecturas CLIP-B/16+ y CLIP-L/14@336.
- Selección de backbone por coste: el paquete incluye checkpoints con backbones ViT-B/16+ (más ligeros) y ViT-L/14@336 (más precisos, más caros), de modo que se puede evaluar la relación entre precisión y presupuesto de cómputo antes de fijar una arquitectura en producción.
- Transferencia a dominios similares: los modelos zero-shot de MoECLIP, MRAD-FT y FE-CLIP, entrenados en un dataset industrial, sirven como punto de partida para inspección en un dominio distinto, siempre que se valide previamente sobre muestras propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de AUC, pAUC, PRO ni comparaciones numéricas; solo indica que el repositorio permite reproducir los resultados limpios de los artículos originales, y advierte de que un único seed puede variar respecto al promedio del artículo en uno o dos puntos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia estructural, los backbones ViT-B/16+ con entrada de 240 px son los más ligeros del conjunto y los ViT-L/14@336 los más pesados; no se han publicado cifras de memoria de inferencia para ninguno.
- GPU recomendadas: no disponibles. Los checkpoints se produjeron con GPU cuyo tamaño de memoria no pudo acomodar un batch de 128 en el caso de IQE-CLIP, lo que el autor trabaja evitando con batch 32.
- Encaje en GPU de consumo: no disponible. Los backbones ViT-B/16+ son candidatos plausibles para GPU de gama alta de consumo, pero no hay datos experimentales que lo respalden.
- Formatos de despliegue: no hay opciones publicadas. Los archivos son `.pth` sin conversión y deben cargarse con el repositorio oficial de cada método, no con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de detector.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 48,0 GB; la descarga selectiva de un solo modelo con `--include` y `--exclude` reduce considerably el espacio necesario.

## Comparativa con modelos similares

| Modelo | Backbone | Régimen | Datasets | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PromptAD | OpenCLIP ViT-B/16+, 240 px | Few-shot k = 4 | MVTec AD, VisA | No disponible | Upstream (repositorio oficial) | Incluido en este repositorio |
| ReMP-AD | OpenAI CLIP ViT-L/14@336 | Few-shot k = 4 | MVTec AD, VisA | No disponible | Upstream | Incluido |
| InCTRL | OpenCLIP ViT-B/16+, 240 px | Few-shot k = 4 | MVTec AD, VisA | No disponible | Upstream | Parcial: solo el checkpoint entrenado en MVTec; el de VisA se obtiene del repositorio de InCTRL |
| MoECLIP | OpenAI CLIP ViT-L/14@336 | Zero-shot | MVTec AD, VisA | No disponible | Upstream | Incluido |
| MRAD-FT | OpenAI CLIP ViT-L/14@336 | Zero-shot | MVTec AD, VisA | No disponible | Upstream | Incluido |
| IQE-CLIP | OpenAI CLIP ViT-L/14@336, 240 px | Zero-shot y few-shot k = 4 | MVTec AD, VisA (adaptación industrial propia) | No disponible | Upstream | Incluido |
| FE-CLIP (reproducción) | No disponible | Zero-shot | MVTec AD, VisA | No disponible | Upstream | Incluido |
| MadCLIP | No disponible | Few-shot k = 4 | MVTec AD, VisA | No disponible | Upstream | Incluido |
| IIPAD | CLIP ViT-L/14, 224 px + Q-Former | Few-shot k = 4 | MVTec AD, VisA | No disponible | Upstream | Incluido |

La comparativa mide disponibilidad de checkpoints y configuración de entrenamiento, no rendimiento: no hay cifras públicas en la información disponible para comparar AUC o pAUC entre ellos.

## Limitaciones y advertencias

- Sesgo de selección de checkpoint: varios modelos conservan la mejor época según el conjunto de test, siguiendo la regla del artículo original; las métricas derivadas de ellos pueden estar sobreestimadas respecto a una selección limpia por validación.
- Semilla única: cada modelo se entrenó con una sola semilla, mientras los artículos promedian entre 3 y 5, por lo que diferencias de uno o dos puntos no deben interpretarse como mejoras reales.
- Licencia restrictiva y heterogénea: la licencia es `other` con nombre `per-model-upstream-licenses`; el uso comercial depende de los términos de cada modelo upstream y del backbone CLIP subyacente, y no se ha verificado aquí su compatibilidad.
- IQE-CLIP: el artículo original no reporta MVTec AD ni VisA, y el autor documenta que código, README y artículo discrepan en hiperparámetros; los resultados industriales de este modelo son una adaptación propia, no avalada por el artículo.
- InCTRL incompleto: el repositorio solo aloja el checkpoint entrenado en MVTec AD (usado para VisA); los resultados en MVTec AD requieren descargar el checkpoint de VisA desde el repositorio de InCTRL.
- Ambigüedad de nombres: `train_on_mvtec` indica el dataset de entrenamiento, es decir, el checkpoint para evaluar en VisA; usarlo al revés produce resultados inválidos.
- Sin formato de inferencia: los `.pth` no están convertidos ni tienen pipeline declarado; es obligatorio usar el código oficial de cada método y no funcionan con servidores de inferencia genéricos.
- Idiomas no documentados; el uso previsto es exclusivamente de visión industrial, no de generación de texto.
- Riesgo de alucinación: no aplica en el sentido generativo, pero un detector de anomalías puede producir falsos positivos y negativos; no se han publicado tasas de error ni umbrales recomendados en la información disponible.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin revisión comunitaria de la corrección de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Parsagh1383/vlm-ad-trained-k4
- Código oficial de IQE-CLIP: https://github.com/hongh0/IQE-CLIP
- IQE-CLIP, arXiv 2506.10730: https://arxiv.org/abs/2506.10730
- No se han proporcionado otros enlaces a papers, repositorios o demos en la información disponible.
