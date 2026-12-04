# zealerx/BS-RoFormer-ep317-mlx

## Resumen

BS-RoFormer-ep317-mlx es una conversión al framework MLX de Apple Silicon del checkpoint de separación de voces BS-RoFormer, identificado como `model_bs_roformer_ep_317_sdr_12.9755`, obra de viperx y distribuido habitualmente con la herramienta python-audio-separator. El modelo original es una red RoFormer (transformer con atención rotatoria) entrenada para separación de fuentes musicales, concretamente para aislar la pista vocal de una mezcla estéreo. Esta versión, publicada por zealerx, reimplementa la inferencia completa en MLX sin dependencia de PyTorch, incluyendo el cálculo STFT y el procesado por chunks con overlap-add en numpy.

La relevancia de esta ficha es acotada pero específica: permite ejecutar un separador de voces de calidad de producción en hardware Apple Silicon de forma nativa, sin necesidad de instalar PyTorch ni CUDA, lo que simplifica el despliegue en portátiles y equipos de sobremesa con chip M-series. El repositorio ocupa 0,6 GB y las descargas registradas son muy bajas (14 en el momento de la consulta), lo que indica un proyecto de nicho y reciente.

No se dispone de información sobre arquitectura detallada más allá de la referencia a RoFormer, ni sobre el número de parámetros, la composición del dataset de entrenamiento o los idiomas soportados. La licencia del checkpoint original no está declarada por su autor, lo que constituye una limitación importante para uso comercial o redistribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RoFormer (transformer con atención rotatoria) para separación de fuentes |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesado por chunks con overlap-add) |
| Tipos de cuantización | no disponible (pesos en formato MLX) |
| Idiomas soportados | no disponible (tarea de audio, no de texto) |
| Licencia | unknown (el autor del checkpoint original no la ha declarado) |
| Formato de pesos | MLX (repositorio de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo se basa en RoFormer, una arquitectura transformer que incorpora atención rotatoria (rotary position embeddings) para modelar secuencias de forma eficaz. En el contexto de separación de fuentes, la red procesa representaciones tiempo-frecuencia del audio estéreo y estima máscaras para aislar la componente vocal. El checkpoint original, `model_bs_roformer_ep_317_sdr_12.9755`, corresponde a la época 317 de entrenamiento y alcanza un SDR de 12,9755 dB según la nomenclatura del propio nombre del fichero, dato que no se ha podido verificar de forma independiente en la información disponible.

La conversión a MLX reimplementa la inferencia sin PyTorch: el cálculo STFT y el procesado por chunks con overlap-add se realizan en numpy, y el grafo de la red se ejecuta en MLX. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO (poco habituales en tareas de separación de audio). La innovación técnica destacable de esta ficha es precisamente la portabilidad: inferencia nativa en Apple Silicon con paridad numérica respecto a la implementación de referencia.

## Capacidades

- Separación de voces: aísla la pista vocal de una mezcla musical estéreo, devolviendo una señal de forma `[2, n]`.
- Procesado de audio estéreo a 44,1 kHz (según el ejemplo de la model card, `stereo_44k`).
- Inferencia sin PyTorch: toda la cadena (STFT, red y overlap-add) se ejecuta en MLX y numpy.
- Ejecución en Apple Silicon de forma nativa, sin CUDA ni dependencias de GPU NVIDIA.
- Procesado por chunks con overlap-add, lo que permite manejar audio de duración arbitraria.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo puramente audio-a-audio.
- No dispone de capacidades multilingües ni de generación de texto.

## Casos de uso

- Karaoke y pistas instrumentales: el modelo aísla la voz para generar versiones sin vocalista de canciones, usando la señal separada como base para producir la pista de acompañamiento.
- Producción musical y remezclas: permite extraer la pista vocal limpia de una mezcla para reutilizarla en remixes, sampling o edición multipista, con la ventaja de ejecutarse en un portátil Apple Silicon sin GPU dedicada.
- Limpieza de grabaciones: separar voces de grabaciones con acompañamiento para posteriores tareas de transcripción, diarización o análisis de contenido hablado.
- Preprocesado para pipelines de ASR: aislar la voz antes de pasarla a un sistema de reconocimiento automático del habla reduce ruido musical y mejora la precisión en entornos con música de fondo.
- Herramientas de edición de audio para consumidor: integrar la separación en aplicaciones de escritorio para macOS aprovechando MLX, sin empaquetar PyTorch ni CUDA.
- Investigación en separación de fuentes: servir como referencia portátil para comparar implementaciones MLX frente a PyTorch en términos de paridad numérica y velocidad.
- Procesado por lotes en equipos de sobremesa Mac: separar voces de catálogos de audio completos aprovechando el rendimiento de 3,86x tiempo real en M3 Max.

## Benchmarks y rendimiento

La model card proporciona dos métricas de rendimiento, no de calidad objetiva sobre un benchmark estándar:

| Métrica | Valor | Contexto |
|---|---|---|
| Paridad numérica vs audio-separator (PyTorch) | 98,8 dB por debajo de la señal | Sobre 20 s de audio |
| Velocidad de inferencia | 3,86x tiempo real | M3 Max, frente a 2,82x de la referencia PyTorch |

No se han publicado resultados de benchmarks estándar (SDR, SIR, SAR sobre datasets como MUSDB18) en la información disponible. El valor de SDR 12,9755 dB que aparece en el nombre del checkpoint no se ha podido verificar de forma independiente.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; al ejecutarse en MLX sobre memoria unificada, el consumo se reparte entre CPU y GPU del chip Apple Silicon. El repositorio de pesos ocupa 0,6 GB, por lo que la huella de memoria es moderada.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se soportan GPUs NVIDIA ni CUDA en esta implementación.
- Cabe en consumer GPU: sí, en cualquier Mac con chip Apple Silicon; no está pensado para GPUs de consumo NVIDIA.
- Opciones de despliegue: MLX a través del paquete `speech-mlx` (instalación vía pip desde el repositorio Git de GitHub). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 3,86x tiempo real en M3 Max según la model card; el rendimiento en otros chips no está documentado.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| BS-RoFormer-ep317-mlx (este) | RoFormer en MLX | Separación de voces | unknown | Hugging Face, 0,6 GB |
| BS-RoFormer ep317 original (viperx) | RoFormer en PyTorch | Separación de voces | unknown | Distribuido con python-audio-separator |
| Demucs (Meta) | Híbrido transformer/convolucional | Separación de fuentes (4 pistas) | MIT (según versión) | Repositorio oficial de Meta |
| Spleeter (Deezer) | U-Net | Separación de fuentes (2-5 pistas) | MIT | Repositorio oficial de Deezer |

La comparativa con Demucs y Spleeter es orientativa: no se dispone de datos de rendimiento comparativo en la información proporcionada. La ventaja diferencial de este modelo es la ejecución nativa en Apple Silicon sin PyTorch; su desventaja es la licencia no declarada y la ausencia de benchmarks públicos verificables.

## Limitaciones y advertencias

- Licencia desconocida: el autor del checkpoint original no ha declarado licencia, por lo que la redistribución y el uso comercial requieren consulta previa con dicho autor.
- Sin benchmarks estándar publicados: no hay resultados verificables de SDR, SIR o SAR sobre datasets de referencia en la información disponible.
- Ámbito muy restringido: solo separa voces; no genera texto, no razona, no soporta tool calling ni agentes.
- Dependencia de Apple Silicon: la implementación MLX no funciona en GPUs NVIDIA ni en CPU convencional de forma práctica.
- Proyecto de nicho con muy pocas descargas (14) y sin likes, lo que implica escasa validación por parte de la comunidad.
- Riesgo de artefactos en la separación: como todo modelo de separación de fuentes, puede introducir artefactos o sangrado entre pistas en mezclas complejas, aunque no se dispone de datos concretos al respecto.
- Idiomas no aplicables: la ficha de Hugging Face no declara idiomas porque la tarea es de audio, no de texto.
- Fecha de creación futura en los metadatos (2026-11-29), lo que puede indicar un error de registro o una fecha programada; conviene verificar la integridad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zealerx/BS-RoFormer-ep317-mlx
- Repositorio speech-mlx: https://github.com/xiaozealer/speech-mlx
- Documentación de paridad: https://github.com/xiaozealer/speech-mlx/blob/main/docs/PARITY.md
