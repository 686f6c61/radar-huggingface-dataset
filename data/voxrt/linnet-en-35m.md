# VoxRT/linnet-en-35m

## Resumen

Linnet `linnet-en-35m` v2 es un modelo de síntesis de voz (text-to-speech) de tipo on-device desarrollado por VoxRT, diseñado para ejecutarse en tiempo real sobre un único núcleo de CPU de un teléfono o de un ordenador de escritorio. Con 41,4 millones de parámetros totales, es un modelo extremadamente compacto que prioriza la eficiencia y la latencia baja sobre la calidad máxima alcanzable con modelos mucho más grandes. Genera audio mono a 24 kHz en inglés y transmite audio desde el primer paso de generación, lo que lo hace adecuado para aplicaciones interactivas donde la latencia importa.

Arquitectura: un modelo de lenguaje de flujo autorregresivo que emite un latente continuo de 48 dimensiones cada 80 ms (dos tramas de códec de 24 dimensiones a 25 Hz) con una única evaluación de flujo por paso, seguido de un decodificador de códec neural estilo Vocos que convierte los latentes en audio a 24 kHz. El modelo habla inglés con una voz proporcionada como latente de voice-prompt y viene con dos voces integradas.

La relevancia actual del modelo reside en su licencia Apache-2.0 completamente permisiva (pesos, tokenizador y voces integradas incluidos), su capacidad de ejecución en CPU sin GPU y su naturaleza de streaming. La versión 2 incorpora la guía de clasificador libre (classifier-free guidance) destilada en el modelo, lo que reduce a una sola pasada del trunk por paso y simplifica el despliegue. El codificador de voz que produce latentes a partir de grabaciones no forma parte de esta release; las voces personalizadas se generan a través de VoxRT Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo de flujo (flow LM) + decodificador de códec neural estilo Vocos |
| Parametros totales | 41,4 M (flow LM 31,5 M con tabla de texto de 3,1 M; decodificador de códec 9,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Voice prompt (≈5 s en entrenamiento; 6 s → 76 posiciones LM para voces integradas) + tokens de texto + pasos generados, limitado por `max_frames` (por defecto 300 pasos = 24 s) |
| Tipos de cuantizacion | fp16 (runtime) y fp32 (referencia); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés únicamente |
| Licencia | Apache-2.0 (pesos, tokenizador y voces integradas) |
| Formato de pesos | safetensors (`linnet-tts/1`): `linnet-en-35m.fp16.safetensors` y `linnet-en-35m.safetensors` (fp32) |
| Frecuencia de muestreo | 24 kHz, mono |
| Rejilla de latentes | Tramas de códec a 25 Hz (24-dim); paso LM a 12,5 Hz (48-dim) |
| Frontend de texto | SentencePiece unigram, 6000 piezas, sin fonemizador, sin normalización de texto interna |
| Muestreo | 1 paso de flujo por trama; `temp` escala el muestreo gaussiano (por defecto 0,3); `cfg` 1.0 en v2 (guía destilada); cabeza EOS |
| Voces integradas | `linnet-en-f1`, `linnet-en-m1` (float32 `[T, 48]`) |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El trunk del modelo consta de 6 capas transformer con pre-LayerNorm, anchura 512, 8 cabezas de atención, posiciones rotatorias (pares intercalados, periodo máximo 10⁴) y FFN GELU (tanh) con expansión 4× y sin sesgos. Las entradas incluyen un token aprendido de "begin voice", el latente de voice-prompt, los tokens de texto y los pasos generados. El modelo emite un latente continuo de 48 dimensiones por paso mediante una única evaluación de flujo, que se decodifica a audio de 24 kHz mediante un decodificador de códec neural estilo Vocos de 9,9 M de parámetros.

La versión 2 destila la guía de clasificador libre (classifier-free guidance) dentro del modelo, de modo que `default_cfg` es 1.0 y solo se requiere una pasada del trunk por paso, frente a las dos pasadas de la versión 1 (que operaba con `cfg` 2.0). Los pesos declaran sus valores por defecto de muestreo (`default_cfg` 1.0, `default_eos_threshold`) en los metadatos, y requieren el runtime LinnetTTS 0.3.0 o posterior. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de voz en inglés a 24 kHz en mono con streaming de audio desde el primer paso de generación.
- Ejecución en tiempo real sobre un único núcleo de CPU de teléfono o escritorio, sin necesidad de GPU.
- Dos voces integradas (`linnet-en-f1` y `linnet-en-m1`) seleccionables mediante latentes de voice-prompt.
- Soporte de voces personalizadas mediante archivos de voz generados en VoxRT Studio (el codificador de voz no forma parte de esta release).
- Lectura de formas numéricas simples (dígitos) de forma generalmente correcta; el texto denso en bruto (importes con moneda, porcentajes, fechas con barra o ISO, números de teléfono) debe convertirse a palabras antes de la síntesis.
- Control de la generación mediante parámetros de muestreo: `temp` (por defecto 0,3), `cfg` (por defecto 1,0), `seed` y `max_frames` (por defecto 300 pasos = 24 s).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni capacidades multilingües más allá del inglés.

## Casos de uso

- Asistentes de voz en dispositivos móviles: el modelo se ejecuta en un único núcleo de CPU de un teléfono y transmite audio desde el primer paso, lo que permite respuestas habladas con latencia baja sin depender de la nube ni de conectividad.
- Lectura de notificaciones y mensajes en aplicaciones: con 41,4 M de parámetros y pesos fp16, puede integrarse en apps Android (AAR) o iOS (Swift package) para leer en voz alta notificaciones, correos o mensajes con las voces integradas.
- Sistemas de navegación y avisos por voz en tiempo real: la generación en streaming y el límite configurable de `max_frames` permiten emitir instrucciones cortas de forma inmediata mientras se conduce o se opera un dispositivo.
- Audioguías y contenido narrado en local: para frases y párrafos cortos (hasta 24 s por generación por defecto), el modelo puede narrar contenido en aplicaciones de museos, kioscos o terminales de autoservicio que funcionan sin conexión.
- Prototipado e investigación en TTS: al ser Apache-2.0 con pesos, tokenizador y voces integradas, investigadores y desarrolladores pueden hacer fine-tuning, convertir y redistribuir el modelo en productos comerciales y de código cerrado sin pagar cánones a VoxRT.
- Integración en pipelines de CI/CD y pruebas automatizadas: el paquete Python `linnet-tts` y los pesos fp16 permiten generar audio de referencia en tests de regresión (el repositorio incluye `SHA256SUMS` con el md5 de síntesis de referencia) sin infraestructura de GPU.
- Accesibilidad: lectura de texto en voz alta para personas con discapacidad visual en aplicaciones de escritorio o móviles, con ejecución local que preserva la privacidad del contenido leído.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el modelo está diseñado para ejecutarse en CPU; los pesos fp16 ocupan aproximadamente 83 MB (41,4 M de parámetros × 2 bytes) y los fp32 aproximadamente 166 MB.
- GPU recomendadas: no se especifican; el modelo no requiere GPU y está optimizado para CPU.
- Cabe en GPU consumer: sí, cualquier GPU consumer podría alojarlo dada su baja huella de memoria, aunque el diseño objetivo es la ejecución en CPU.
- Opciones de despliegue: runtime Rust de LinnetTTS, wheel de Python `linnet-tts` (versión 0.3.0 o posterior), binding C para Linux, AAR para Android y Swift package para iOS. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el modelo se ejecuta en tiempo real sobre un único núcleo de CPU de teléfono o escritorio y transmite audio desde el primer paso; no se proporcionan cifras concretas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Ejecucion en CPU | Streaming |
|---|---|---|---|---|---|---|
| Linnet `linnet-en-35m` v2 | 41,4 M | Voice prompt + texto + pasos (max 24 s por defecto) | Inglés | Apache-2.0 | Sí, tiempo real en un núcleo | Sí, desde el primer paso |
| Modelos TTS neuronales de gran tamano (p. ej. familia VITS/Tacotron) | Decenas a cientos de M | No disponible | Variable | Variable | Posible pero no en tiempo real en un solo núcleo | Limitado |
| Modelos TTS basados en LLM (p. ej. arquitecturas tipo Tortoise/Bark) | Cientos de M a miles de M | Variable | Variable | Variable | No en tiempo real | Parcial |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa de rendimiento con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- No incluye normalización de texto interna: el texto denso en bruto (importes con moneda, porcentajes, fechas con barra o ISO, números de teléfono) debe convertirse a palabras antes de la síntesis para evitar lecturas incorrectas.
- El codificador de voz no forma parte de esta release; las voces personalizadas requieren pasar por VoxRT Studio y están sujetas a sus términos específicos de voces personalizadas, distintos de la licencia Apache-2.0 del modelo.
- Requiere el runtime LinnetTTS 0.3.0 o posterior; versiones anteriores (0.1.0–0.2.1) aplican un `cfg` constante de 2.0 sobre los pesos v2, lo que produce un comportamiento de muestreo incorrecto.
- La generación está limitada por `max_frames` (300 pasos = 24 s por defecto), por lo que textos largos requieren segmentación en fragmentos.
- No se documentan sesgos conocidos, tasas de alucinación ni métricas de calidad subjetiva (MOS) en la información disponible.
- La licencia Apache-2.0 exige, al redistribuir, incluir la licencia, marcar los archivos modificados, mantener los avisos de copyright, patente, marca y atribución, y transmitir las atribuciones del archivo `NOTICE` (sección 4 de la licencia).
- Al ser un modelo de 41,4 M de parámetros, la calidad de la voz y la naturalidad serán inferiores a las de modelos TTS de mayor tamano; es adecuado para aplicaciones donde priman la latencia y la ejecución local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VoxRT/linnet-en-35m
- Demo Space: https://huggingface.co/spaces/VoxRT/linnet-tts
- Repositorio GitHub (código y bindings): https://github.com/VoxRT/LinnetTTS
- VoxRT Studio (voces personalizadas): https://app.voxrt.com/signup?product=linnet
- Términos de voces personalizadas: https://app.voxrt.com/terms#custom-voices
- Contacto para voces de marca: https://voxrt.com/try
