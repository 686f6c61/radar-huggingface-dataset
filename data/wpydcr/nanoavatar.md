# wpydcr/NanoAvatar

## Resumen

NanoAvatar es un modelo de generación de vídeo de avatar parlante (talking-head) orientado a inferencia en tiempo real y en dispositivo, desarrollado por el usuario wpydcr. Su función es animar una cara a partir de audio de entrada, produciendo una región facial de 256 × 256 píxeles que se compone sobre el vídeo fuente a su resolución original. El objetivo declarado es desplazar la generación de avatares desde GPUs en la nube hacia teléfonos y equipos de escritorio, reduciendo coste por usuario y latencia.

El modelo se distribuye en tres formatos: una versión cuantizada para PyTorch/CUDA (HuBERT en W8A16 y modelo de lip-sync con INT8 mixto), una versión completa en precisión nativa (HuBERT FP16 y modelo de lip-sync FP32) y un export compilado para Android con QNN, dirigido a Snapdragon 8 Gen 3 / HTP v75. El repositorio ocupa 0,4 GB y la model card reporta hasta 80 FPS en móvil de gama alta y 333 FPS en una RTX 4090 con la versión cuantizada.

La relevancia actual reside en su perfil de latencia: primer fotograma en 38 ms en Snapdragon 8 Elite Gen 5 y arranque de habla en torno a 0,3 s cuando se encadena con un LLM y un TTS en streaming. La licencia del modelo de lip-sync es CC BY-NC 4.0, por lo que el uso comercial requiere licencia aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (encoder de audio HuBERT + generador de cara; detalles de la red no publicados) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo audio-a-vídeo, no textual) |
| Tipos de cuantizacion | W8A16 (HuBERT), INT8 mixto (lip-sync), FP16/FP32 en precisión completa, export QNN HTP FP16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | nanoavatar-model-licenses; lip-sync bajo CC BY-NC 4.0; chinese-hubert-large bajo MIT |
| Formato de pesos | Pesos PyTorch/CUDA y binarios compilados para Android QNN (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La información disponible describe un pipeline de dos etapas: un encoder de audio basado en chinese-hubert-large (licencia MIT upstream) que extrae características del audio, y un generador de la región facial que sintetiza 256 × 256 píxeles compuestos sobre el vídeo fuente. El modelo opera de forma audio-driven, sin necesidad de malla facial explícita ni reconstrucción 3D según la descripción del producto. No se detallan el número de parámetros, la profundidad de la red, el mecanismo de atención ni si emplea arquitecturas generativas tipo diffusion, GAN o autoregresivas.

Tampoco se publican el volumen de tokens de audio, la composición del dataset de entrenamiento, ni si hubo etapas de RLHF o ajuste fino preferencial. La model card sí afirma que los ejemplos de demostración no se usaron en entrenamiento ni se ajustó el modelo específicamente para ellos, lo que sugiere capacidad de generalización a identidades no vistas. La innovación técnica destacable es la optimización para inferencia en dispositivo: cuantización agresiva del encoder de audio y del modelo de lip-sync, y un export específico para el NPU Hexagon (HTP v75) de Qualcomm, que permite ejecutar el modelo sin GPU en la nube.

## Capacidades

- Generación de vídeo de avatar parlante a partir de audio, con sincronización labial.
- Síntesis de una región facial de 256 × 256 píxeles compuesta sobre vídeo fuente a resolución original.
- Inferencia en tiempo real: hasta 80 FPS en Snapdragon 8 Elite Gen 5 y 333 FPS en RTX 4090 (cuantizado).
- Generación en streaming: puede empezar a producir vídeo antes de recibir el audio completo.
- Ejecución offline en dispositivo Android mediante la app publicada, con modelos y avatar incluidos.
- Soporte de inglés y chino, coherente con el encoder HuBERT chino subyacente.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni modo thinking: no es un modelo de lenguaje.

## Casos de uso

- Avatares en apps móviles offline: la app Android incluye los modelos compilados y permite animar un avatar grabando la voz, sin conexión ni GPU en la nube, gracias al export QNN para Snapdragon 8 Gen 3.
- Asistentes conversacionales con cara: encadenado con un LLM y un TTS en streaming, el modelo arranca el habla en torno a 0,3 s, lo que permite respuestas visuales fluidas en atención al cliente o asistentes de voz.
- Doblaje y localización de vídeo: dado un vídeo fuente y una pista de audio en inglés o chino, se regenera la región facial sincronizada, útil para doblar contenido sin regrabar al presentador.
- Contenido educativo y formación corporativa: generar vídeos de instructor a partir de guiones de audio reduce la necesidad de grabación y de estudio.
- Telepresencia y videollamadas con avatar: la baja latencia de primer fotograma (38-150 ms según chipset) permite sustituir la cámara por un avatar animado en tiempo real.
- Prototipado rápido de personajes virtuales: el repositorio de 0,4 GB y la versión cuantizada (834 MiB de VRAM en RTX 4090) permiten iterar en un portátil con GPU de consumo.
- Investigación académica en síntesis facial y lip-sync: la licencia CC BY-NC 4.0 habilita uso no comercial con atribución, adecuado para experimentos y publicaciones.

## Benchmarks y rendimiento

| Modelo / dispositivo | FPS | Primer fotograma | VRAM estimada |
|---|---:|---:|---:|
| Cuantizado, RTX 4090 (Windows CUDA) | 333 | 18 ms | 834 MiB |
| Precisión completa, RTX 4090 (Windows CUDA) | 224 | 37 ms | 1119 MiB |
| Android, Snapdragon 8 Gen 1 | 30 | 150 ms | No aplica (móvil) |
| Android, Snapdragon 8 Gen 3 | 50 | 112 ms | No aplica (móvil) |
| Android, Snapdragon 8 Elite Gen 5 | 80 | 38 ms | No aplica (móvil) |

No se han publicado resultados de benchmarks de calidad (por ejemplo, métricas de sincronización labial o fidelidad visual) en la información disponible. Las cifras de la tabla son de rendimiento, no de calidad.

## Requisitos de hardware

- VRAM estimada: 834 MiB con la versión cuantizada y 1119 MiB con precisión completa en RTX 4090.
- GPU recomendadas: RTX 4090 para el máximo throughput en escritorio; cualquier GPU CUDA con al menos 2 GB de VRAM libre debería acomodar el modelo según las cifras publicadas, aunque no se confirma.
- GPU de consumo: sí, cabe holgadamente en tarjetas de consumo modernas; la model card solo documenta cifras para RTX 4090.
- Móvil: Snapdragon 8 Gen 1, 8 Gen 3 y 8 Elite Gen 5; el export QNN está dirigido específicamente a Snapdragon 8 Gen 3 / HTP v75.
- Opciones de despliegue: PyTorch/CUDA para escritorio, binarios QNN para Android y la app Android oficial; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo audio-a-vídeo).
- Latencia y throughput: 18 ms de primer fotograma y 333 FPS en RTX 4090 cuantizado; 38 ms y 80 FPS en Snapdragon 8 Elite Gen 5; arranque de habla en streaming de aproximadamente 0,3 s con LLM y TTS en streaming.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Rendimiento en dispositivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoAvatar | Audio-a-vídeo talking-head | Audio (en, zh) | 80 FPS en móvil, 333 FPS en RTX 4090 | CC BY-NC 4.0 (lip-sync) | Hugging Face + GitHub + app Android |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos sobre modelos comparables (por ejemplo, otros generadores de talking-head en tiempo real) que permitan una comparación rigurosa de parámetros, contexto o calidad.

## Limitaciones y advertencias

- Licencia restrictiva: el modelo de lip-sync usa CC BY-NC 4.0, que prohíbe uso comercial sin licencia adicional; el contacto para licencia comercial es wupingyu@mail.ustc.edu.cn.
- Solo dos idiomas documentados (inglés y chino); el rendimiento en otras lenguas no está validado.
- La región facial generada es de 256 × 256 píxeles, compuesta sobre el vídeo fuente; la fidelidad en primer plano o resoluciones altas puede ser limitada.
- No se publican detalles de entrenamiento, dataset ni evaluaciones de sesgo; existe riesgo de sesgos demográficos en la generación facial no cuantificados.
- Riesgo de alucinación visual y artefactos de sincronización labial en audio ruidoso, voces superpuestas o identidades fuera de distribución; la model card solo afirma generalización cualitativa en sus demos.
- El export Android está atado a Snapdragon 8 Gen 3 / HTP v75; otros chipsets pueden requerir recompilación.
- La carpeta `full-precision/` figura como "come soon" en la model card, por lo que la versión completa puede no estar disponible aún en el repositorio.
- Uso responsable: la generación de avatares realistas conlleva riesgo de suplantación de identidad y deepfakes; se recomienda consentimiento explícito de la persona representada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wpydcr/NanoAvatar
- README en chino: https://huggingface.co/wpydcr/NanoAvatar/blob/main/README.zh-CN.md
- Código y uso: https://github.com/wpydcr/NanoAvatar
- Descarga de la app Android: https://github.com/wpydcr/NanoAvatar/releases
- Guía para Android: https://github.com/wpydcr/NanoAvatar#run-on-android
- Carpeta cuantizada: https://huggingface.co/wpydcr/NanoAvatar/tree/main/quantized
- Carpeta Android QNN: https://huggingface.co/wpydcr/NanoAvatar/tree/main/android-qnn
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Encoder upstream chinese-hubert-large: https://huggingface.co/TencentGameMate/chinese-hubert-large
- Contacto para licencia comercial: wupingyu@mail.ustc.edu.cn
