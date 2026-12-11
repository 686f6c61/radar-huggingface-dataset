# pymaster/VocalRender

## Resumen

VocalRender es un modelo de síntesis de voz cantada (singing voice synthesis, SVS) desarrollado por el usuario pymaster, construido como un ajuste fino del modelo base openbmb/VoxCPM2. Su particularidad es que es "score-native": sintetiza canto a 48 kHz directamente a partir de letra, alturas MIDI, valores de nota simbólicos y tempo, sin necesidad de predictor de duraciones ni de referencia acústica alineada temporalmente. Emplea una representación intercalada de letra y notas, latentes acústicos continuos y un modelo de difusión autorregresivo.

El modelo resuelve el problema de convertir una partitura simbólica (ABC notation o MusicXML) en una interpretación cantada realista, con control fino sobre melodía, ritmo y timbre vocal. Es relevante para el ámbito de la composición asistida y la producción musical porque elimina pasos intermedios habituales en pipelines SVS clásicos y permite flujos de trabajo directos desde software de notación como MuseScore.

El repositorio incluye dos variantes con la misma arquitectura e inicialización: VocalRender (entrenada sobre CrawlSinger-OS, más de 2.300 horas) y VocalRender-Pro (entrenada sobre CrawlSinger, más de 5.600 horas de canto real interno). El checkpoint liberado funciona mejor con mandarín y melodía vocal monofónica. La licencia es CC BY-NC-SA 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Representación intercalada letra-nota + Audio VAE + difusión autorregresiva |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (mandarín) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

VocalRender combina tres componentes. Primero, una representación score-native que serializa el BPM seguido de cada sílaba de la letra y sus pares asociados (pitch, valor de nota), preservando la alineación letra-nota y permitiendo melismas. Segundo, un Audio VAE que representa el canto como latentes acústicos continuos compactos. Tercero, un modelo de difusión autorregresivo que genera la secuencia de latentes parche a parche y decide cuándo detenerse; el decodificador del VAE renderiza la onda final a 48 kHz.

El entrenamiento parte de una inicialización sobre un modelo base preentrenado en habla (openbmb/VoxCPM2). La variante VocalRender usa el corpus CrawlSinger-OS (más de 2.300 horas) con un preentrenamiento sintético de 40.000 pasos seguido de un ajuste fino con datos reales de 20.000 pasos. La variante VocalRender-Pro emplea CrawlSinger (más de 5.600 horas de canto real interno) durante 160.000 pasos. El modelo no requiere predictor explícito de duraciones ni referencia acústica alineada en el tiempo, lo que constituye su principal innovación frente a pipelines SVS convencionales.

## Capacidades

- Síntesis de voz cantada a 48 kHz condicionada por partitura simbólica.
- Entrada desde ABC notation y MusicXML, además de edición manual de notas.
- Control de letra, altura MIDI, duración de nota, tempo y rango de compases.
- Soporte de melisma mediante notas adicionales asociadas a una misma sílaba.
- Referencia de voz de 2 a 8 segundos para transferir color vocal.
- Gestión de silencios y respiraciones mediante el token `SP`.
- Interpretación de acordes en ABC como etiquetas de acompañamiento ignoradas.
- Detección y notificación de pasajes no soportados en lugar de adivinar.
- Capacidad multilingüe limitada al chino mandarín en el checkpoint liberado.

## Casos de uso

- Composición asistida en software de notación: el músico exporta MusicXML desde MuseScore y obtiene una maqueta cantada sin salir del flujo de trabajo, gracias a la importación directa de letra y notas alineadas.
- Previsualización rápida de melodías vocales: un compositor introduce ABC notation y escucha cómo suena la línea vocal con una referencia de timbre, acelerando la iteración creativa.
- Producción de demos para pitch a intérpretes: se genera una guía vocal con la letra y melodía exactas para que un cantante humano la aprenda antes de la grabación definitiva.
- Prototipado de arreglos corales monofónicos: seleccionando una parte vocal monofónica de una partitura de conjunto, se renderiza cada línea por separado para evaluar el equilibrio.
- Investigación en síntesis de voz cantada: el modelo sirve como referencia reproducible al incluir dataset abierto (CrawlSinger-OS), código y pesos, permitiendo comparaciones controladas.
- Educación musical y análisis: se puede escuchar una partitura escrita para verificar intervalos, ritmo y prosodia de la letra cantada en mandarín.
- Generación de material para doblaje cantado: con una referencia de voz de 2 a 8 segundos se puede aproximar el timbre de un intérprete concreto, siempre que se cuente con permiso de uso.

## Benchmarks y rendimiento

| Metrica | VocalRender | VocalRender-Pro |
|---|---|---|
| MS-MOS | 2,96 | 2,71 |
| WER en Opencpop | 4,44 | 3,88 |
| Similitud de hablante en Opencpop | 0,922 | 0,929 |
| WER en CrawlSinger-Eval | 4,52 | 4,45 |
| Similitud de hablante en CrawlSinger-Eval | 0,919 | 0,926 |

Los datos proceden de la model card y del paper asociado. VocalRender obtiene mejor puntuación subjetiva de seguimiento de partitura (MS-MOS 2,96 frente a 2,71), mientras que VocalRender-Pro mejora inteligibilidad, similitud de hablante, naturalidad y robustez fuera de dominio, atribuido al mayor volumen de canto real y a la mayor cobertura de cantantes.

## Requisitos de hardware

- Tamaño del checkpoint: aproximadamente 9,5 GB por variante, lo que implica al menos 10-12 GB de VRAM para cargar los pesos en precisión nativa.
- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del checkpoint, se requiere una GPU con 12 GB o superior.
- GPU recomendadas: no disponibles de forma oficial; por tamaño, encajan A100, H100, RTX 4090 y RTX 3090.
- ¿Cabe en GPU de consumo? Probablemente en RTX 4090 (24 GB) y RTX 3090 (24 GB); en GPUs de 12 GB puede requerir cuantización, no documentada.
- Opciones de despliegue: el repositorio oficial usa `uv sync` y scripts de inferencia propios; también existe una demo en Hugging Face Spaces. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VocalRender | SVS score-native (difusión autorregresiva + VAE) | no disponible | no disponible | CC BY-NC-SA 4.0 | Hugging Face, GitHub, demo |
| openbmb/VoxCPM2 | TTS (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas SVS open source (p. ej. DiffSinger, NNSVS) | SVS con predictor de duraciones | variable | no aplica | variable | Repositorios públicos |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada. VocalRender se diferencia por prescindir de predictor de duraciones y de referencia acústica alineada, y por operar a 48 kHz.

## Limitaciones y advertencias

- Solo soporta chino mandarín en el checkpoint liberado; otros idiomas no están cubiertos.
- Diseñado para melodía vocal monofónica; no admite notas simultáneas ni arreglos polifónicos.
- Los acordes en ABC se ignoran como etiquetas de acompañamiento; no se sintetiza acompañamiento.
- No compone melodía ni arregla acompañamiento: es un renderizador de partitura, no un compositor automático.
- La licencia CC BY-NC-SA 4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Riesgo de alucinación acústica en pasajes ambiguos o con letra mal alineada; el modelo notifica pasajes no soportados, pero no garantiza corrección musical.
- La variante Pro mejora inteligibilidad y similitud, pero reduce la puntuación subjetiva de seguimiento de partitura.
- Sesgos de timbre y pronunciación derivados del corpus de entrenamiento (cantantes y estilos concretos), no cuantificados en la información disponible.
- Uso de referencias de voz requiere permiso explícito del intérprete original; riesgo de suplantación vocal.
- No se documentan cuantizaciones oficiales ni soporte para servidores de inferencia estándar, lo que complica el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/pymaster/VocalRender
- Paper: https://arxiv.org/abs/2607.27768
- Código y documentación: https://github.com/pymaster17/VocalRender
- Demo de inferencia: https://huggingface.co/spaces/pymaster/VocalRender-demo
- Dataset de entrenamiento: https://huggingface.co/datasets/pymaster/CrawlSinger-OS
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
