# Sec365/sec365-snn-tracker

## Resumen

Sec365 SNN-Tracker es un sistema de detección, seguimiento, clasificación y conteo de objetos en vídeo basado en una cámara de eventos simulada (DVS) y una red neuronal de impulsos (SNN). Lo desarrolla Sec365 Tecnología em Ciberseguridad Ltda., en colaboración con la Universidade Federal do Pará y la Universidade Federal Rural da Amazônia. No emplea un detector CNN: convierte el vídeo en un flujo de eventos ON/OFF, detecta los objetos como aglomerados densos de eventos y los rastrea con un filtro de Kalman implementado desde cero.

El clasificador es una SNN de 595.412 parámetros con 10 pasos de tiempo que distingue entre persona, coche, bicicleta y camión/autobús, con una precisión del 87,2 % sobre 576 recortes de eventos en un split de test. Es relevante porque propone una alternativa de muy bajo coste computacional a los detectores CNN convencionales en escenarios de cámara fija: solo se procesa lo que se mueve, y la detección no requiere entrenamiento.

El repositorio de Hugging Face tiene un tamaño de 0,0 GB, no registra descargas ni valoraciones (a fecha de actualización, 22 de diciembre de 2026) y la model card presenta una discrepancia de licencia: los metadatos y el encabezado YAML indican `cc-by-nc-4.0`, mientras que el cuerpo del README declara Apache-2.0. El pipeline declarado es `object-detection`, con librería PyTorch e idiomas portugués e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: simulador DVS + detección geométrica por aglomerados + filtro de Kalman + SNN (convoluciones con neuronas LIF y capa densa de 128 neuronas) |
| Parametros totales | 595.412 (solo el clasificador SNN); el resto del pipeline es geométrico, sin red neuronal |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; procesa recortes de 2×48×48 en 10 pasos de tiempo y votación mayoritaria sobre los últimos 15 fotogramas) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante PyTorch, `blob_snn.pt`) |
| Idiomas soportados | Portugués y inglés (según metadatos; el modelo no es lingüístico, las etiquetas de clases están en portugués) |
| Licencia | Contradictoria: `cc-by-nc-4.0` en metadatos y YAML; Apache-2.0 en el cuerpo del README |
| Formato de pesos | PyTorch (`checkpoints/blob_snn.pt`) |

## Arquitectura y entrenamiento

El pipeline convierte el vídeo en eventos ON/OFF mediante un simulador DVS basado en contraste de log-intensidad con referencia adaptativa. Sobre ese flujo de eventos aplica dilatación, componentes conectados y un filtro de densidad para obtener cajas delimitadoras sin entrenamiento. El seguimiento usa un filtro de Kalman con estado [x, y, vx, vy] y asociación voraz por centroide predicho. Cada pista se clasifica con una SNN de dos convoluciones con neuronas LIF, una capa densa de 128 neuronas y salida acumulada durante 10 pasos de tiempo, entrenada con gradiente sustituto en PyTorch puro. La clasificación final se decide por voto mayoritario de los últimos 15 fotogramas.

El entrenamiento del clasificador parte de 2.880 recortes de eventos (720 por clase), extraídos con `harvest_blobs` desde vídeos públicos de YouTube descargados con `yt-dlp` (primeros 40 segundos de cada vídeo). Los rótulos son débiles: cada recorte hereda la clase de la búsqueda que trajo el vídeo, sin anotación manual. El split es aleatorio al 20 % por recorte, no por vídeo, y se guardó la época de mejor precisión sobre ese mismo test, lo que hace el 87,2 % optimista para vídeos nuevos. Se entrenó durante 30 épocas (`train_blob --epochs 30`).

## Capacidades

- Detección de objetos en movimiento sin CNN detector, mediante aglomerados densos de eventos.
- Seguimiento multiobjeto con identificadores persistentes mediante filtro de Kalman y asociación por centroide predicho.
- Clasificación en cuatro clases: persona, coche, bicicleta y camión/autobús.
- Conteo por sentido mediante cruce de línea con margen.
- Procesamiento selectivo: los objetos estáticos no generan eventos ni coste computacional.
- Entrada de cámara de eventos simulada a partir de vídeo convencional (DVS software).
- No dispone de generación de texto, tool calling, agentes, visión sobre imagen RGB directa ni modo de razonamiento.

## Casos de uso

- Aforo peatonal en comercios o transporte: con cámara fija y conteo por línea, el sistema contabiliza personas que cruzan en cada sentido y solo procesa los píxeles que cambian.
- Análisis de tráfico urbano: clasifica vehículos en coche, bicicleta y camión/autobús, y permite estimar flujos por carril con coste mínimo en hardware modesto.
- Seguridad perimetral en zonas restringidas: la detección geométrica y el filtro de Kalman activan alertas cuando una pista cruza una línea definida, sin entrenar un detector específico.
- Vigilancia de aparcamientos y viales con alimentación limitada: el bajo coste de la SNN y el procesamiento por eventos facilitan el despliegue en dispositivos embebidos o edge.
- Investigación en visión neuromórfica: sirve como referencia reproducible de pipeline DVS + SNN con detección geométrica y entrenamiento desde cero.
- Prototipado docente: el repositorio incluye simulador DVS, detector, tracker y entrenamiento, lo que permite experimentar con cada etapa por separado.
- Validación de sensores de eventos reales: la arquitectura sirve de banco de pruebas para adaptar la calibración cuando se sustituye la DVS simulada por una cámara neuromórfica física.

## Benchmarks y rendimiento

Precisión del clasificador sobre un split aleatorio del 20 % de los 2.880 recortes (720 por clase), con la misma semilla del entrenamiento:

| Clase | Acierto |
|---|---|
| Persona | 90,2 % |
| Coche | 93,3 % |
| Bicicleta | 90,9 % |
| Camión/autobús | 75,9 % |
| **General** | **87,2 %** |

No se han publicado resultados de benchmarks en la información disponible sobre comparativas con otros modelos en tareas estándar (MMLU, HumanEval, GSM8K, MOTA, etc.).

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el clasificador tiene 595.412 parámetros, por lo que el peso de los pesos es del orden de pocos megabytes en punto flotante.
- GPU recomendadas: no especificadas; el tamaño del modelo permite inferencia en CPU y en GPU de consumo.
- Cabe en GPU de consumo: sí, por el tamaño reducido del clasificador, aunque no se documentan pruebas concretas.
- Opciones de despliegue: el repositorio usa PyTorch puro (`python -m src.demo`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La carga depende más del simulador DVS y de la detección geométrica sobre el vídeo que de la SNN.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sec365 SNN-Tracker | DVS simulado + detección geométrica + Kalman + SNN | 595.412 (clasificador) | cc-by-nc-4.0 (metadatos) / Apache-2.0 (README) | Hugging Face |
| Detectores CNN tipo YOLO | CNN sobre imagen RGB | Millones a decenas de millones | Varía por versión | Amplia |
| Trackers clásicos (SORT, ByteTrack) | Detección CNN + asociación | Depende del detector | Varía | Repositorios públicos |

No se dispone en la información proporcionada de comparativas cuantitativas frente a estos sistemas; la model card no incluye métricas de tracking estándar (MOTA, IDF1) ni comparación directa con alternativas.

## Limitaciones y advertencias

- Requiere cámara fija: con cámara en movimiento, todo el escenario genera eventos y la detección geométrica deja de funcionar.
- Los objetos parados desaparecen del flujo de eventos; el filtro de Kalman mantiene la pista solo unos fotogramas.
- Objetos adyacentes se fusionan en un único aglomerado.
- Camión/autobús es la clase más débil (75,9 %); el error más frecuente es confundirla con bicicleta (23 de 162 casos de test).
- Rótulos débiles heredados de la búsqueda de vídeos, sin anotación manual.
- Split por recorte y no por vídeo, con selección de la mejor época sobre el mismo test: el 87,2 % es optimista para vídeos nuevos y no debe tomarse como rendimiento en producción.
- La DVS es simulada; con una cámara de eventos real la calibración cambia.
- Contradicción de licencia: `cc-by-nc-4.0` en metadatos y YAML frente a Apache-2.0 en el README. La licencia no comercial impide el uso comercial si se atiende a los metadatos, por lo que debe aclararse antes de desplegar.
- Los vídeos de entrenamiento no se redistribuyen y provienen de YouTube; es necesario revisar los términos de cada vídeo antes de reentrenar.
- Repositorio sin descargas ni valoraciones registradas y de tamaño 0,0 GB, lo que puede indicar pesos no publicados o no verificables en la fecha de consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/sec365-snn-tracker
- DOI: doi:10.57967/hf/12698
- ORCID de autores: https://orcid.org/0000-0002-4542-3926, https://orcid.org/0000-0002-7068-8889, https://orcid.org/0009-0006-6665-536X, https://orcid.org/0009-0002-4479-1337
- Repositorio de código: incluido en el propio repositorio de Hugging Face (`src/`, `checkpoints/`); no se indica URL externa.
