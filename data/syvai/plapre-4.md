# syvai/plapre-4

## Resumen
Plapre 4 es un modelo de síntesis de voz (text-to-speech) en danés, desarrollado por el usuario syvai como un ajuste fino (fine-tune) del modelo base kyutai/pocket-tts. Su objetivo es generar voz expresiva en danés con control directo sobre la interpretación mediante etiquetas de sonido (risas, suspiros, bostezos) y etiquetas de estilo (emociones como sorpresa, enfado o sueño), además de permitir elegir entre dos voces concretas: Søren y Freja.

El modelo está pensado para aplicaciones que necesitan voz natural y controlable sin un motor TTS convencional con cientos de voces: prioriza una calidad expresiva alta en un idioma concreto, con salida a 24 kHz y soporte de streaming para enviar el audio en fragmentos mientras se genera el resto. Su tamaño moderado (unos 336 millones de parámetros) y licencia CC-BY-4.0 lo hacen atractivo para prototipos de audiolibros, agentes de voz, accesibilidad y contenidos en danés.

Es relevante ahora porque la mayoría de los modelos TTS abiertos con buenas capacidades expresivas se centran en inglés o en decenas de idiomas con calidad media; este modelo apuesta por un único idioma con control fino de estilo y sonido, algo útil para desarrolladores que trabajan en mercados nórdicos y quieren probar TTS expresivo local sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ajustado sobre kyutai/pocket-tts; la arquitectura concreta no se detalla en la información disponible) |
| Parametros totales | 336.068.290 |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible (en TTS no aplica una ventana de contexto en tokens; el texto largo se trocea automáticamente) |
| Tipos de cuantizacion | No se enumeran cuantizaciones; el autor menciona inferencia en int8 opcional (int8=True) con aproximadamente 2,6 veces más velocidad en CPU x86 |
| Idiomas soportados | Danés (da) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (según etiquetas del Hub) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de kyutai/pocket-tts etiquetado como base_model:finetune. La información disponible no detalla la arquitectura interna (tipo de red, mecanismo de síntesis, códec de audio ni diseño del generador), por lo que no es posible describirla con rigor. Sí se conocen detalles operativos: la salida es audio mono a 24 kHz, admite streaming por fragmentos y se ejecuta mediante una librería específica (pocket-tts==4.0.1) con un módulo Python llamado plapre4.py.

No se publican datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. El autor tampoco detalla técnicas de decodificación especulativa ni optimizaciones de atención. La innovación visible es la interfaz de control: el texto de entrada admite etiquetas entre corchetes para sonidos (por ejemplo [laughs], [sighs], [whispers], [yawns], [angry], [sleepy]) y hasta 91 estilos y 22 sonidos distintos, con dos voces fijas. También se indica que los números, fechas y horas se leen como palabras en danés (por ejemplo kl. 14.30 o 249 kroner).

## Capacidades
- Síntesis de voz en danés a 24 kHz con dos voces: soren y freja.
- Control de sonidos no verbales mediante etiquetas en el texto: risa (laughs, chuckles, giggles, laughs hysterically, nervous laugh), respiración (sighs, frustrated sigh) y otros como whispers, yawns, angry, sleepy; en total 22 sonidos.
- Control de estilo y emociones mediante 91 estilos disponibles.
- Streaming de audio: el método stream() emite fragmentos de audio mientras sigue generando, compatible con sounddevice.
- Normalización de números, fechas y horas a palabras en danés.
- División automática de textos largos en partes.
- Reproducibilidad mediante semilla (seed).
- Inferencia más rápida en CPU x86 con int8=True.
- No se indican capacidades de clonación de voz, multilingualidad, tool calling ni razonamiento (no es un modelo de lenguaje, sino un modelo TTS).

## Casos de uso
- Audiolibros y narración en danés: el modelo lee textos largos (con troceado automático) y permite insertar [whispers], [sighs] o cambios de estilo para dar carácter a diálogos y narración, con dos voces asignables a personajes.
- Agentes de voz y asistentes conversacionales en danés: el streaming reduce la latencia percibida al emitir audio antes de terminar la generación; las etiquetas de emoción permiten adaptar el tono a la respuesta.
- Atención al cliente automatizada: frases informativas, avisos de trenes o número de teléfono se leen con normalización numérica y de fechas en danés, y una voz consistente (Freja o Søren) mantiene la identidad de marca.
- Accesibilidad y lectura de pantalla: cualquier texto en danés puede convertirse en audio en streaming, útil en aplicaciones de lectura asistida y dispositivos con CPU.
- Publicidad y contenidos para redes sociales: inserción de [laughs], [giggles] o [excited] permite generar locuciones expresivas sin contratar una voz humana, ajustando el estilo por etiqueta.
- Prototipado de interfaces de voz o videojuegos: la API en Python en una sola llamada (tts.save) y el streaming permiten integrar diálogos dinámicos con dos voces y emociones controladas por guion.
- Generación de avisos de transporte, entrenamiento o información pública: la lectura correcta de horas y precios (por ejemplo, kl. 14.30, 249 kroner) y la ejecución local son adecuadas para paneles o megafonía con texto fijo variable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor menciona una mejora de aproximadamente 2,6 veces en velocidad en CPU x86 con int8=True y un resultado determinista mediante seed, pero no se aportan cifras de latencia, throughput ni métricas de calidad (MOS u otras) en los datos disponibles.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con 336 millones de parámetros en safetensors, el peso en memoria ronda aproximadamente 1,3 GB en precisión de 32 bits y cerca de 0,7 GB en 16 bits (estimación por tamaño, no publicada por el autor).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con al menos unos pocos GB de memoria debería poder cargar el modelo, aunque no hay confirmación del autor.
- Cabida en GPU consumer: previsiblemente sí dado el tamaño, pero no está verificado ni listado en la información.
- Despliegue: el autor proporciona la librería pocket-tts==4.0.1 con API Python (Plapre4), línea de comandos (plapre4.py) y streaming con sounddevice. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: el autor indica que int8=True fue aproximadamente 2,6 veces más rápido en su CPU de escritorio; no se dan números absolutos ni resultados en GPU. La calidad de int8 solo se ha comprobado en unas pocas frases según el autor.

## Comparativa con modelos similares
No se proporcionan comparativas con otros modelos TTS en la información disponible. Para situar el modelo, la referencia más directa es su base kyutai/pocket-tts: Plapre 4 es un fine-tune orientado al danés con dos voces, etiquetas de sonido y estilo; no hay datos de rendimiento del base en este material para comparar parámetros, contexto ni calidad. Otros TTS multilingües populares no aparecen mencionados en la ficha del autor, por lo que no se puede establecer una tabla comparativa fiable.

## Limitaciones y advertencias
- Solo soporta danés: no es un modelo multilingüe iendo a la etiqueta del Hub (idiomas: da), y las etiquetas y números se procesan en danés.
- Voces limitadas: solo dos voces fijas (Søren y Freja); no se describe clonación de voz ni voces adicionales.
- Calidad de la cuantización int8: el autor advierte que solo ha comprobado su calidad en unas pocas frases, por lo que conviene validar en producción.
- Riesgo de alucinación o artefactos en TTS: como en cualquier modelo de síntesis, las etiquetas pueden producir sonidos atípicos o pronunciación errónea de términos fuera de dominio; no hay datos de tasas de error publicados.
- Sesgos: no se documentan sesgos de género, acento o prosodia; las voces son personajes concretos y no se ha evaluado su cobertura.
- Licencia CC-BY-4.0: permite uso comercial y modificación con atribución; es necesario citar al autor y la licencia en redistribuciones.
- Sin garantías de rendimiento: no hay benchmarks, ni MOS, ni latencia publicada; las decisiones de despliegue deben basarse en pruebas propias.
- Dependencia de una librería concreta (pocket-tts==4.0.1) y de los módulos plapre4.py, danish_numbers.py y style_tags.json descargados del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo recién publicado sin validación comunitaria amplia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/syvai/plapre-4
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Banner del modelo: https://huggingface.co/syvai/plapre-4/resolve/main/banner.png
- Muestras de audio (demo y sonidos): https://huggingface.co/syvai/plapre-4/resolve/main/samples/demo/ y https://huggingface.co/syvai/plapre-4/resolve/main/samples/sounds/
- Módulos de inferencia: https://huggingface.co/syvai/plapre-4/resolve/main/plapre4.py, https://huggingface.co/syvai/plapre-4/resolve/main/danish_numbers.py, https://huggingface.co/syvai/plapre-4/resolve/main/style_tags.json
