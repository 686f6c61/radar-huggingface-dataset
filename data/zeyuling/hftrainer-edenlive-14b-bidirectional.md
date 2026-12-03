# ZeyuLing/HFTrainer-EdenLive-14B-Bidirectional

## Resumen

HFTrainer-EdenLive-14B-Bidirectional es un checkpoint de generación de vídeo (video-to-video) derivado de VAST-AI/EdenLive, publicado por el usuario ZeyuLing bajo el paraguas del proyecto HFTrainer. El modelo toma como entrada una grabación proxy (un vídeo de referencia de bajo coste) junto con un primer fotograma estilizado proporcionado por el usuario y un prompt de texto estático, y renderiza un vídeo de salida con la estética indicada. Internamente es un checkpoint Wan2.1 I2V (image-to-video) de 14B parámetros que incorpora el denoiser preentrenado completo en BF16, el VAE de Wan2.1, el codificador de texto y tokenizer, la torre visual CLIP, un codificador proxy DINOv3 y la configuración del scheduler.

El interés de esta variante reside en que es un paquete autónomo ("standalone") listo para inferencia offline: no requiere descargar por separado el denoiser, el VAE o los codificadores, sino que todos los componentes viajan en el repositorio (80 GB en total). Está pensado para el ecosistema HFTrainer, que se instala con el extra `edenlive` y expone una herramienta de línea de comandos (`tools/infer.py`) para generar renders a partir de un proxy y un primer fotograma.

La relevancia es acotada: se trata de un artefacto de investigación y validación de receta de entrenamiento (el autor documenta evidencias de recarga de checkpoint tras un fine-tuning corto sobre CREMA-D), no de un modelo de propósito general. No hay información sobre idiomas soportados ni benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wan2.1 I2V (denoiser de difusión + VAE + text encoder + CLIP visual tower + DINOv3 proxy encoder) |
| Parametros totales | 14B (denoiser) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionado por número de fotogramas y resolución, no por ventana de tokens de texto) |
| Tipos de cuantizacion | BF16 (denoiser); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | other (apache-2.0-dinov3-and-clip; ver NOTICE, DINOv3-LICENSE.md y clip/LICENSE.md) |
| Formato de pesos | safetensors (repo de 80.0 GB) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusión para vídeo basado en Wan2.1 I2V. El denoiser de 14B parámetros se distribuye en BF16, convertido desde el fichero de tensores FP32 de la release upstream fijada (commit `4efc2c4c33af7863f6048e36c2bceb2c30bfae97` de VAST-AI/EdenLive). La condicionalidad combina tres señales: un latente de vídeo enmascarado (masked video latent), tokens CLIP de la penúltima capa y características DINO del proxy. El muestreo de referencia usa UniPC con flow shift 3 y classifier-free guidance 3.

El paquete incluye además el VAE de Wan2.1, el codificador de texto y tokenizer, la torre visual CLIP, el codificador proxy DINOv3 y la configuración del scheduler. La receta de entrenamiento y el protocolo de comparación se describen en la model card de HFTrainer enlazada por el autor. Como evidencia de entrenamiento se documenta un clip de voz CREMA-D a 128 × 128 con proxy en escala de grises y ocho pasos de muestreo, que sirve para verificar la recarga del checkpoint tras un fine-tuning corto; el propio autor advierte que este diagnóstico difiere del perfil de renderizado upstream en resolución, dominio de entrada y presupuesto de muestreo. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de vídeo a partir de vídeo (video-to-video) condicionada por un primer fotograma estilizado y un prompt de texto estático.
- Renderizado de grabaciones proxy con estética transferida desde el primer fotograma de referencia.
- Control de resolución y número de fotogramas en inferencia (ejemplo documentado: 25 fotogramas a 480 × 832).
- Control de muestreo mediante pasos, semilla y scheduler (UniPC, flow shift 3, CFG 3).
- Condicionamiento multimodal: latente de vídeo enmascarado, tokens CLIP y características DINOv3.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se documentan modos de pensamiento (thinking), audio ni visión de propósito general más allá de los codificadores internos.

## Casos de uso

- Previsualización estilizada de animáticas: a partir de un proxy de bajo coste (por ejemplo, un previz en 3D o un boceto animado) y un primer fotograma de concepto, el modelo genera un render con la estética objetivo para revisión de dirección de arte antes de producir el render final.
- Transferencia de estilo en postproducción temprana: usar una grabación proxy de un plano real y un fotograma estilizado para explorar variantes visuales de un plano sin rehacer el rodaje.
- Prototipado de secuencias para videojuegos o cinemáticas: renderizar 25 fotogramas a 480 × 832 con una semilla fija permite iterar sobre el look de una escena antes de comprometer recursos de producción.
- Validación de pipelines de difusión vídeo-a-vídeo: al ser un paquete autónomo con todos los componentes, sirve para probar integraciones de HFTrainer, schedulers y codificadores en un entorno controlado.
- Investigación sobre condicionamiento multimodal: la combinación de latente enmascarado, CLIP y DINOv3 permite estudiar la contribución de cada señal de condicionamiento en la fidelidad del render.
- Reproducción de experimentos de fine-tuning: el autor documenta la recarga del checkpoint tras un entrenamiento corto sobre CREMA-D, lo que facilita reproducir y auditar recetas de ajuste fino sobre el modelo base.
- Generación de material de demostración con semilla fija: el ejemplo "Cryo Crossing" con semilla 42 permite comparar de forma reproducible la implementación HFTrainer frente a la referencia de VAST.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el denoiser de 14B en BF16 ocupa aproximadamente 28 GB solo en pesos, a lo que hay que sumar VAE, text encoder, CLIP y DINOv3, por lo que se requiere una GPU de clase profesional con al menos 40-80 GB para el pipeline completo sin cuantización.
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia completa en BF16; no se documenta soporte para GPUs de consumo.
- ¿Cabe en GPU de consumo? No hay información que lo confirme; con 14B en BF16 y los codificadores adicionales, una RTX 4090 de 24 GB no sería suficiente sin cuantización, y no se documentan cuantizaciones alternativas.
- Opciones de despliegue: HFTrainer con el extra `edenlive` (`python -m pip install -e '.[edenlive]'`) y la herramienta `tools/infer.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles; el ejemplo de referencia usa 40 pasos de muestreo para 25 fotogramas a 480 × 832.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| HFTrainer-EdenLive-14B-Bidirectional | 14B (denoiser) | Video proxy + primer fotograma + prompt; 25 fotogramas a 480 × 832 en el ejemplo | other (apache-2.0-dinov3-and-clip) | Hugging Face, 41 descargas |
| VAST-AI/EdenLive (upstream) | no disponible en la información | Video proxy + primer fotograma + prompt | no disponible en la información | Hugging Face (modelo base) |
| Wan2.1 I2V | 14B (según checkpoint) | Imagen + texto | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la única comparación documentada es cualitativa, mediante los clips de demostración "Cryo Crossing" con semilla 42.

## Limitaciones y advertencias

- Modelo de nicho: es un checkpoint de investigación para validar una receta de entrenamiento, no un modelo de producción con garantías de calidad.
- El prompt de texto es estático y la condicionalidad principal es el vídeo proxy y el primer fotograma; no se documenta un control fino por prompt.
- El diagnóstico de entrenamiento documentado (CREMA-D a 128 × 128, ocho pasos) no representa el perfil de renderizado upstream; no debe usarse como medida de calidad final.
- Licencia compuesta: el modelo se distribuye como "other" con licencia apache-2.0-dinov3-and-clip, e incluye componentes con licencias propias (DINOv3 y CLIP) que deben revisarse antes de cualquier uso comercial.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser un modelo de vídeo, el riesgo principal es la deriva temporal y la inconsistencia entre fotogramas, no documentada cuantitativamente.
- Tamaño del repositorio de 80 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para descarga y despliegue.
- Sin benchmarks publicados ni métricas objetivas de fidelidad, lo que impide una evaluación rigurosa frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeyuLing/HFTrainer-EdenLive-14B-Bidirectional
- Modelo base: https://huggingface.co/VAST-AI/EdenLive
- Release upstream fijada: https://huggingface.co/VAST-AI/EdenLive/tree/4efc2c4c33af7863f6048e36c2bceb2c30bfae97
- Model card de HFTrainer (receta y protocolo): https://github.com/ZeyuLing/HFTrainer/blob/main/docs/en/models/edenlive_14b.md
- Evidencia de entrenamiento y clips de diagnóstico: https://github.com/ZeyuLing/HFTrainer/blob/29600908f7d12281d2f409a234e1e996b3287590/docs/en/models/edenlive_14b.md#evidence-and-loss
- Aviso de licencia principal: https://huggingface.co/ZeyuLing/HFTrainer-EdenLive-14B-Bidirectional/blob/main/NOTICE
- Licencia DINOv3: https://huggingface.co/ZeyuLing/HFTrainer-EdenLive-14B-Bidirectional/blob/main/DINOv3-LICENSE.md
- Licencia CLIP: https://huggingface.co/ZeyuLing/HFTrainer-EdenLive-14B-Bidirectional/blob/main/clip/LICENSE.md
- Checkpoint base fijado: https://huggingface.co/ZeyuLing/HFTrainer-EdenLive-14B-Bidirectional/tree/625a0647ae4649adc9824db0bcc105eb2019a9af
- Model card del checkpoint fine-tuned: https://huggingface.co/ZeyuLing/HFTrainer-EdenLive-14B-Bidirectional/blob/crema-d-step20/README.md
- Demo "Cryo Crossing" (HFTrainer): https://huggingface.co/ZeyuLing/HFTrainer-EdenLive-14B-Bidirectional/resolve/main/demo/cryo-crossing-hftrainer.mp4
- Demo "Cryo Crossing" (referencia VAST): https://huggingface.co/ZeyuLing/HFTrainer-EdenLive-14B-Bidirectional/resolve/main/demo/cryo-crossing-upstream.mp4
