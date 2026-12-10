# rover-stargazer/anime-aes-judge

## Resumen

Anime Aesthetic Judge es un sistema de puntuación estética para ilustraciones de estilo anime, publicado por el usuario rover-stargazer. No es un modelo único entrenado de extremo a extremo, sino un ensemble híbrido de cabezas neuronales y cabezas ridge multi-kernel que opera sobre características visuales extraídas por varios backbones de visión preentrenados (entre ellos SigLIP2 y SwinV2). El sistema predice una puntuación de calidad estética y la clasifica frente a umbrales configurables (6.30, 7.00 y 7.35 según el preset).

El autor declara explícitamente que los pesos se entrenaron para uso personal y reflejan únicamente su gusto subjetivo de curación de ilustraciones anime, sin pretensión de medir calidad artística objetiva. El repositorio de Hugging Face (1.3 GB) contiene los checkpoints del ensemble, una banca de referencia anonimizada de 12.284 filas de embeddings y sumas SHA-256, pero no incluye imágenes, etiquetas humanas crudas ni filas del conjunto de test.

La relevancia del proyecto es acotada pero concreta: ofrece un pipeline offline reproducible para filtrar y ordenar grandes colecciones de ilustraciones anime antes de revisión humana, con métricas publicadas sobre un conjunto de test bloqueado de 4.123 imágenes sin solapamiento de clústeres visuales con el conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble híbrido: cabezas neuronales sobre backbones de visión (SigLIP2, SwinV2, PixAI-1008) + cabezas ridge multi-kernel sobre banco de embeddings |
| Parametros totales | no disponible (se distribuyen pesos de 11 checkpoints, no un modelo único) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors y archivos tar) |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors (banco de referencia) y archivos .tar con checkpoints |

## Arquitectura y entrenamiento

El sistema combina dos familias de cabezas de predicción. Por un lado, cabezas neuronales que se apoyan en backbones de visión preentrenados de terceros (SigLIP2, SwinV2 y un backbone denominado PixAI-1008), cuyos pesos no se incluyen en el repositorio y deben descargarse por separado respetando sus licencias MIT o Apache-2.0. Por otro, cabezas ridge multi-kernel que operan sobre un banco de referencia de 12.284 filas de embeddings visuales puros, almacenado en un único safetensors con 21 tensores e índices contiguos remapeados de 0 a 12283.

El conjunto de entrenamiento se anonimizó por completo: no se publican imágenes, miniaturas, nombres de archivo, rutas locales, hashes de imagen, etiquetas humanas crudas ni la base de datos SQLite. Los archivos tar usan cabeceras normalizadas con propietario, grupo y mtime a cero. El conjunto de test bloqueado (4.123 imágenes) se excluyó explícitamente del banco de referencia, y se reporta que no hay solapamiento de clústeres visuales con el pool de entrenamiento. No se detalla el número de tokens ni la composición exacta del dataset, ni si hubo RLHF o DPO, ya que no es un modelo generativo.

## Capacidades

- Puntuación estética de ilustraciones anime: devuelve una puntuación numérica y una clasificación frente a umbrales configurables.
- Tres modos de operación: `auto` (cascada de dos etapas con `fast5` y escalado a `PixAI-1008` en casos límite), `fast` (ensemble de 5 backbones) y `full` (ensemble de 6 backbones).
- Escalado condicional en `auto` para imágenes en banda límite `[cutoff - 0.50, cutoff + 0.60]`, relación de aspecto extrema (> 1.85) o páginas densas de cómic/manga.
- Presets de umbral: `loose` (6.30), `balanced` (7.00, por defecto) y `strict` (7.35).
- Galería de revisión offline: genera un directorio de revisión a partir del CSV de puntuaciones.
- Soporte de mirrors de Hugging Face mediante `--hf-endpoint` para la descarga de backbones y pesos.
- Idiomas de documentación y etiquetas: chino e inglés. No es un modelo de texto ni multilingüe en sentido generativo.

## Casos de uso

- Curación de grandes colecciones de ilustraciones anime: el sistema puntúa lotes completos y exporta un CSV, permitiendo ordenar o filtrar por umbral antes de la revisión humana. Adecuado por su modo `auto` con cascada que reduce coste en imágenes claramente buenas o malas.
- Filtrado previo en pipelines de generación de imágenes: puntuar salidas de modelos generativos para descartar resultados de baja calidad estética antes de publicarlos, usando el preset `strict` (7.35) para minimizar falsos positivos.
- Detección de páginas de manga densas: el modo `auto` escala automáticamente a `PixAI-1008` las páginas con relación de aspecto extrema o densidad de cómic, lo que permite tratar viñetas y páginas completas en el mismo flujo.
- Organización de bibliotecas personales: generar una galería de revisión offline ordenada por puntuación para decidir qué ilustraciones conservar, archivar o descartar.
- Evaluación comparativa de estilos o artistas: al disponer de un conjunto de test con subconjunto out-of-distribution artist (AUC 0.9477), el sistema puede usarse para comparar distribuciones de puntuación entre fuentes, siempre con cautela por el sesgo subjetivo del autor.
- Control de calidad en flujos de trabajo de comisiones: puntuar borradores o entregas de ilustradores frente a un umbral acordado, usando el preset `balanced` como referencia reproducible.
- Investigación sobre evaluación estética automática: el repositorio publica métricas sobre un test bloqueado con particiones definidas (holdout principal, cross-source no visto, artista OOD y contraste sintético/IA), lo que permite replicar la evaluación.

## Benchmarks y rendimiento

Resultados publicados sobre el conjunto de test bloqueado (n = 4.123, sin solapamiento de clústeres visuales con el entrenamiento, clase positiva >= 7):

| Particion | n | AUC@7 (full6) | F1@7 (full6) | QWK5 (full6) |
|---|---:|---:|---:|---:|
| Test bloqueado completo | 4.123 | 0.9081 | 0.7667 | 0.7770 |
| Holdout principal | 2.474 | 0.9022 | 0.6977 | 0.7366 |
| Cross-source no visto | 623 | 0.8545 | 0.8451 | 0.6804 |
| Artista out-of-distribution | 578 | 0.9477 | 0.7664 | 0.7910 |
| Contraste sintetico / IA | 105 | 0.8490 | 0.4000 | 0.5487 |

En el test bloqueado completo, el modo `fast5` alcanza AUC@7 = 0.9042, F1@7 = 0.7679 y QWK5 = 0.7628. No se publican comparaciones con otros modelos de evaluación estética.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio pesa 1.3 GB, pero los backbones de visión (SigLIP2, SwinV2, PixAI-1008) se descargan aparte y su huella en memoria no se detalla.
- GPU recomendadas: no disponible. Al tratarse de un ensemble de backbones de visión, se recomienda una GPU con al menos 8-16 GB de VRAM para el modo `full`, aunque el autor no lo especifica.
- Cabe en GPU consumer: probablemente sí en el modo `fast`, pero no confirmado por el autor.
- Opciones de despliegue: el paquete `anime-aes-judge` se instala desde GitHub con `pip install .` y se ejecuta mediante CLI (`download`, `score`, `gallery`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de puntuación estética de anime en la documentación proporcionada. El autor no incluye comparativas con alternativas. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgo subjetivo declarado: los pesos reflejan exclusivamente el gusto personal del autor; las puntuaciones no miden calidad artística objetiva.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos/negativos en la clasificación estética, especialmente en el subconjunto de contraste sintético/IA (F1@7 = 0.4000, QWK5 = 0.5487).
- Rendimiento degradado en fuentes no vistas: AUC@7 cae a 0.8545 en cross-source y el F1 en el contraste sintético/IA es bajo.
- Dependencia de backbones de terceros: los pesos de SigLIP2, SwinV2 y PixAI-1008 no se incluyen y deben descargarse respetando sus licencias (MIT o Apache-2.0); un cambio de revisión en esos repositorios puede romper la reproducibilidad.
- Licencia MIT para los pesos y el código, pero las licencias de los backbones upstream pueden imponer condiciones adicionales para uso comercial.
- Idiomas soportados limitados a zh y en en la documentación; no hay soporte declarado para otros idiomas.
- No se publican imágenes, etiquetas crudas ni el conjunto de test, lo que limita la auditoría independiente del sesgo.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/rover-stargazer/anime-aes-judge
- Repositorio GitHub: https://github.com/roverstargazer1-max/anime-aes-judge
- Avisos de terceros: https://github.com/roverstargazer1-max/anime-aes-judge/blob/main/THIRD_PARTY_NOTICES.md
