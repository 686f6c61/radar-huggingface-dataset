# VoxRT/linnet-en-35m

## Resumen

Linnet `linnet-en-35m` es un modelo de síntesis de voz (text-to-speech) orientado a ejecución en dispositivo, desarrollado por VoxRT. Se trata de un modelo autorregresivo de tipo flow matching que genera latentes continuos de 48 dimensiones a 12,5 Hz, que un decodificador neuronal tipo Vocos convierte en audio mono a 24 kHz. Con 41,4 millones de parámetros totales, está diseñado para funcionar en tiempo real en un solo núcleo de CPU de un teléfono o de un ordenador de escritorio, sin necesidad de GPU.

El modelo habla únicamente inglés y utiliza un prompt de voz (latentes de referencia) para fijar la identidad vocal; incluye dos voces integradas (`linnet-en-f1` y `linnet-en-m1`). No incorpora fonemizador ni normalización de texto: el frontend es un tokenizador SentencePiece unigram de 6000 piezas, por lo que los textos con cifras densas, divisas o fechas deben convertirse a palabras antes de la síntesis.

Su relevancia actual radica en la combinación de tamaño reducido, licencia Apache-2.0 sobre pesos, tokenizador y voces integradas, y un runtime en Rust con bindings para C, Python, Android e iOS. Esto permite integrar TTS de calidad en aplicaciones móviles y sistemas embebidos con requisitos de latencia y privacidad estrictos, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (6 capas, ancho 512, 8 cabezas, RoPE) con cabeza flow matching (6 bloques AdaLN MLP) y decodificador de codec neuronal tipo Vocos |
| Parametros totales | 41,4 M (flow LM 31,5 M, incluida tabla de texto de 3,1 M; decodificador de codec 9,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Prompt de voz (6 s = 76 posiciones del LM para las voces integradas; entrenamiento con prompts de ~5 s) + tokens de texto + pasos generados, limitado por `max_frames` (por defecto 300 pasos = 24 s) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos fp16 para el runtime y fp32 de referencia; no se documentan otras cuantizaciones) |
| Idiomas soportados | Inglés únicamente |
| Licencia | Apache-2.0 (pesos, tokenizador y voces integradas, igual que el código) |
| Formato de pesos | safetensors (`linnet-tts/1`): `linnet-en-35m.fp16.safetensors` (runtime) y `linnet-en-35m.safetensors` (referencia fp32); tokenizador SentencePiece; voces en `.npy` float32 `[T, 48]` |

## Arquitectura y entrenamiento

El tronco del modelo consta de 6 capas transformer pre-LayerNorm de ancho 512 con 8 cabezas de atención y posiciones rotatorias (pares intercalados, periodo máximo 10⁴), con FFN GELU (tanh) de expansión 4× y sin sesgos. La entrada combina un embedding aprendido de "inicio de voz", los latentes proyectados del prompt de voz, los embeddings de los tokens de texto y los latentes previamente generados; mantiene caché KV para streaming. La cabeza de flow matching, con 6 bloques AdaLN MLP de ancho 512 condicionados por el estado del tronco y dos embeddings temporales sinusoidales, se evalúa una sola vez por paso sobre una muestra gaussiana `x0 ~ N(0, temp·I)`, y el latente resultante es `x0 + v`, generado en un espacio normalizado y desnormalizado con media y desviación típica almacenadas. Una cabeza EOS de un único logit sobre el estado del tronco decide cuándo terminar.

Cada paso del LM produce un latente de 48 dimensiones a 12,5 Hz (dos tramas de codec de 24 dimensiones a 25 Hz), y el decodificador de codec tipo Vocos transforma esos latentes en audio a 24 kHz. El muestreo usa temperatura por defecto 0,3 y classifier-free guidance con `cfg` 2,0. No se han publicado en la información disponible detalles sobre el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron etapas de RLHF o DPO; la model card solo indica que los prompts de voz usados en entrenamiento tenían aproximadamente 5 segundos.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con salida mono a 24 kHz.
- Streaming de audio desde el primer paso de generación, apto para reproducción incremental.
- Clonación de voz mediante prompt de latentes: las voces integradas vienen incluidas, y voces personalizadas se generan a través de VoxRT Studio (el codificador de voz no forma parte de esta release).
- Ejecución en tiempo real en un solo núcleo de CPU de clase teléfono o escritorio.
- Control de generación mediante temperatura, classifier-free guidance, semilla y límite de pasos (`max_frames`).
- Detección automática de fin de secuencia mediante cabeza EOS.
- Lectura básica de formas numéricas simples; sin normalización de texto interna para divisas, porcentajes, fechas ISO, barras o números de teléfono.
- Sin soporte de tool calling, agentes, visión ni audio de entrada: es un modelo exclusivamente de texto a voz.

## Casos de uso

- Lectura de notificaciones y accesibilidad en aplicaciones móviles: el modelo cabe en el repositorio de 0,3 GB y corre en CPU, por lo que puede empaquetarse en una app Android (AAR) o iOS (Swift package) para leer en voz alta contenido dinámico sin conexión.
- Asistentes de voz locales con privacidad estricta: al ejecutarse íntegramente en el dispositivo, el texto del usuario no sale del terminal, lo que encaja en entornos sanitarios, financieros o industriales con requisitos de confidencialidad.
- Sistemas de navegación y avisos en tiempo real: el streaming desde el primer paso y la latencia de un núcleo de CPU permiten anunciar indicaciones de ruta con poca demora y sin bloquear el hilo principal de la aplicación.
- Audioguías y kioscos interactivos: con dos voces integradas (femenina y masculina) y la posibilidad de generar voces de marca mediante VoxRT Studio, se pueden producir locuciones consistentes para terminales de información al público.
- Integración en pipelines de CI/CD para pruebas de regresión de audio: los pesos fp32 de referencia y el archivo `SHA256SUMS` con el md5 de síntesis de referencia permiten validar que una build del runtime produce exactamente la misma salida esperada.
- Generación de audiolibros o pódcast por lotes en servidores sin GPU: el modelo puede procesar textos largos troceados en segmentos de hasta 24 s (`max_frames` 300) en instancias CPU estándar, con coste energético bajo.
- Prototipado rápido en Python: el wheel `linnet-tts` y el Space de demostración permiten evaluar la calidad de voz antes de comprometerse con un despliegue embebido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para inferencia en CPU. Los pesos fp16 ocupan aproximadamente 0,08 GB (41,4 M de parámetros), y el repositorio completo, 0,3 GB.
- GPU recomendadas: no se documentan; el runtime de referencia es Rust sobre CPU. Cualquier GPU moderna podría ejecutar los pesos vía el paquete PyTorch, pero no es el objetivo del proyecto.
- Cabe en cualquier GPU de consumo, e incluso en dispositivos sin GPU; el requisito declarado es un solo núcleo de CPU de clase teléfono o escritorio para funcionar en tiempo real.
- Opciones de despliegue: runtime Rust con bindings C (Linux), wheel de Python `linnet-tts`, AAR de Android y Swift package de iOS, todos desde el repositorio de GitHub; también el Space de demostración en CPU.
- Latencia y throughput: se declara ejecución en tiempo real en un núcleo de CPU, pero no se publican cifras concretas de latencia por paso ni de factor de tiempo real en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Linnet `linnet-en-35m` | 41,4 M | Prompt de voz ~6 s + texto, hasta 24 s por defecto (`max_frames` 300) | Inglés | Apache-2.0 (pesos y código) | On-device, CPU, streaming, Rust |
| Alternativas de TTS neuronal ligeras | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos verificables sobre modelos comparables de la misma categoría (TTS on-device de tamaño similar), por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe ni cambio de idioma.
- Sin normalización de texto interna: divisas, porcentajes, fechas ISO, barras y números de teléfono deben convertirse a palabras antes de la síntesis para evitar lecturas incorrectas.
- El codificador de voz no forma parte de la release: para usar voces propias hay que pasar por VoxRT Studio, cuyas voces personalizadas se rigen por términos propios distintos de Apache-2.0.
- Duración limitada por `max_frames` (300 pasos = 24 s por defecto); textos más largos requieren troceado manual.
- Riesgo de alucinación acústica y de artefactos en textos atípicos o fuera de distribución; la model card no documenta evaluaciones formales de calidad (MOS) ni de robustez.
- No se documentan sesgos de pronunciación por acento, dialecto o género más allá de las dos voces integradas.
- La licencia Apache-2.0 permite uso comercial y redistribución cerrada, pero exige incluir la licencia, marcar los archivos modificados, conservar los avisos de copyright, patente, marca y atribución, y transmitir las atribuciones de `NOTICE` (sección 4).
- La fecha de creación del repositorio (noviembre de 2026) y la versión v1 indican un proyecto joven; conviene fijar la versión de pesos y verificar los checksums de `SHA256SUMS` en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VoxRT/linnet-en-35m
- Demo Space (CPU): https://huggingface.co/spaces/VoxRT/linnet-tts
- Repositorio de código y bindings: https://github.com/VoxRT/LinnetTTS
- Release de pesos `weights-v1`: https://github.com/VoxRT/LinnetTTS (release `weights-v1`)
- VoxRT Studio (voces personalizadas): https://app.voxrt.com/signup?product=linnet
- Términos de voces personalizadas: https://app.voxrt.com/terms#custom-voices
- Contacto para voces de marca: https://voxrt.com/try
