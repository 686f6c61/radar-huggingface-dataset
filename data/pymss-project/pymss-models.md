# pymss-project/pymss-models

## Resumen

`pymss-models` es un repositorio de pesos de modelos de separación de fuentes musicales (music source separation) mantenido por el proyecto `pymss-project`. No se trata de un modelo lingüístico ni de un modelo generativo de texto, sino de una biblioteca de checkpoints de distintas arquitecturas especializadas en descomponer una mezcla musical en sus pistas o stems constituyentes (voces, batería, bajo, guitarra, etc.). El repositorio se presenta como espejo del antiguo `baicai1145/pymss`, con metadatos completos de autor y fecha de publicación en el catálogo de pymss.

La relevancia del repositorio radica en que agrupa en un único punto de distribución varias familias de modelos de separación de referencia en la literatura y en la práctica: BS-RoFormer, Mel-Band-RoFormer, SCNet, MDX23C, Apollo, Bandit, Demucs y VR. Estas arquitecturas cubren tanto enfoques basados en transformers con atención sobre bandas de frecuencia (RoFormer) como redes convolucionales y modelos híbridos empleados habitualmente en competiciones tipo Sound Demixing Challenge y en herramientas de producción como Ultimate Vocal Remover.

El tamaño del repositorio (213,6 GB) es coherente con un conjunto de checkpoints de audio de alta capacidad, no con un único modelo. La licencia Apache 2.0 permite uso comercial y modificación. No se dispone de información sobre el pipeline declarado, los idiomas (no aplica en sentido estricto) ni el número de descargas (0 en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Múltiple: BS-RoFormer, Mel-Band-RoFormer, SCNet, MDX23C, Apollo, Bandit, Demucs, VR (familia de modelos de separación de fuentes) |
| Parametros totales | no disponible (varía por checkpoint; el repo agrupa varios modelos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos de audio; ventana expresada en frames/segmentos, no en tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico; opera sobre audio) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible explícitamente; el ecosistema pymss usa checkpoints PyTorch (`.ckpt`/`.pth`) y safetensors en algunos casos |

## Arquitectura y entrenamiento

El repositorio no documenta una arquitectura única, sino que distribuye pesos de varias familias. BS-RoFormer y Mel-Band-RoFormer emplean transformers con atención sobre representaciones tiempo-frecuencia organizadas en bandas (band-split), una formulación introducida para separación musical de alta fidelidad. SCNet y MDX23C son arquitecturas convolucionales/encoder-decoder orientadas a la misma tarea. Apollo es un modelo basado en codecs neuronales de audio con pérdidas perceptuales. Bandit y Demucs son modelos de separación waveform-domain, siendo Demucs la familia híbrida waveform/spectrogram de referencia. VR corresponde a los modelos clásicos de separación vocal.

No se especifican en la model card el número de tokens de entrenamiento, la composición exacta de los datasets, ni si se aplicaron etapas de RLHF/DPO (no aplicables en esta tarea). Tampoco se detallan innovaciones técnicas específicas más allá de las propias de cada arquitectura. La información disponible se limita a la procedencia del espejo y al catálogo de modelos.

## Capacidades

- Separación de fuentes musicales en stems (voces, batería, bajo, otros) a partir de una mezcla de audio.
- Soporte de múltiples arquitecturas con distintos compromisos entre calidad (SDR) y coste computacional.
- Modelos especializados en separación vocal (VR, Apollo) y en separación instrumental completa (Demucs, MDX23C, SCNet).
- Modelos basados en band-split transformers (BS-RoFormer, Mel-Band-RoFormer) orientados a máxima calidad de separación.
- Integración con la librería pymss para orquestar la inferencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües en el sentido textual.
- No dispone de modo thinking, visión ni audio generativo (solo procesamiento de audio de entrada).

## Casos de uso

- Producción musical y remezcla: extraer stems limpios de una mezcla para remezclar, reequilibrar niveles o aplicar procesado independiente a voces y batería, aprovechando los modelos RoFormer de alta fidelidad.
- Karaoke y eliminación de voz: usar modelos VR o Apollo para aislar la voz y generar pistas instrumentales, un flujo habitual en herramientas de consumo.
- Restauración y archivo: separar grabaciones históricas en componentes para limpiar ruido o aislar instrumentos en tareas de preservación sonora.
- Entrenamiento de modelos de audio: generar datasets de stems etiquetados a partir de mezclas para entrenar otros sistemas (reconocimiento de instrumentos, transcripción).
- Postproducción de cine y vídeo: aislar diálogo de música y efectos para doblaje o reedición, usando Demucs o MDX23C según el compromiso calidad/velocidad.
- Investigación en separación de fuentes: comparar arquitecturas (RoFormer frente a Demucs frente a SCNet) sobre un mismo conjunto de datos con los checkpoints del repositorio.
- Aplicaciones de DJ y mashup: separar pistas en tiempo casi real para mezclas creativas, eligiendo el modelo según latencia disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; depende del checkpoint concreto (los modelos RoFormer de alta capacidad suelen requerir entre 4 y 12 GB según segmento y precisión).
- GPU recomendadas: no disponible en la información proporcionada; por la naturaleza de la tarea, se esperan GPUs con al menos 8 GB de VRAM para los modelos grandes.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; presumiblemente sí para checkpoints pequeños, pero no hay datos oficiales.
- Opciones de despliegue: la librería pymss (https://github.com/pymss-project/pymss); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pymss-models | Repositorio de checkpoints de separación musical | no disponible (agregado) | no aplica | Apache 2.0 | Hugging Face |
| Demucs (Meta) | Separación waveform/spectrogram | ~80M (v4 híbrido, referencia pública) | no aplica | MIT | GitHub / pesos públicos |
| BS-RoFormer (referencia) | Band-split transformer | no disponible | no aplica | varía por checkpoint | Repositorios de la comunidad |
| MDX23C (referencia) | Convolucional | no disponible | no aplica | varía por checkpoint | Repositorios de la comunidad |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; cualquier uso en ese sentido es inadecuado.
- La model card no documenta composición de datasets ni sesgos; pueden existir sesgos hacia géneros musicales sobrerrepresentados en los datos de entrenamiento.
- Riesgo de artefactos y alucinaciones acústicas (separaciones imperfectas, ruido residual) inherente a la tarea, especialmente en mezclas densas o grabaciones de baja calidad.
- El repositorio agrupa varios checkpoints; la calidad y los requisitos varían enormemente entre ellos y no se detallan por modelo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia de cada checkpoint individual, ya que algunos pesos de la comunidad pueden tener restricciones adicionales no reflejadas en el README.
- No se especifican limitaciones de idioma ni de contexto porque no aplican; sí pueden existir limitaciones de sample rate y duración de audio no documentadas.
- El repositorio es un espejo de un proyecto previo; la madurez y el mantenimiento futuro no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/pymss-project/pymss-models
- Repositorio pymss: https://github.com/pymss-project/pymss
- Repositorio legacy: https://huggingface.co/baicai1145/pymss
