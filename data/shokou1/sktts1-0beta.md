# Shokou1/sktts1.0beta

## Resumen

SkTTS 1.0 Beta es un modelo de síntesis de voz (text-to-speech) especializado en la pronunciación reconstruida del chino histórico, tanto en su etapa antigua (old chinese, código `lzh`) como en la medieval (middle chinese, código `zh`). Lo desarrolla Shokou1 (ShokouP) y se publica en Hugging Face como un ajuste fino sobre el modelo acústico Kokoro-82M, que permanece congelado mientras el proyecto entrena capas de control de ataque, coda, timbre y ritmo.

Su propósito es permitir la audición de lecturas históricas propuestas: ofrece un panel cerrado de 300 lecturas con base lingüística (239 caracteres, 9 esquemas de reconstrucción) y tres cuartetos de cinco caracteres (poemas de Wang Zhihuan, Meng Haoran y Liu Zongyuan) con voces masculina y femenina. La salida es audio WAV monofónico a 24 kHz y 16 bits, generado localmente sin servicios en la nube ni claves de API.

La relevancia actual reside en su nicho de lingüística histórica: es un candidato a investigación, no un TTS generalista. No incluye selección automática de lectura para caracteres arbitrarios, segmentación de chino clásico ni lectura de textos largos, y sus propios responsables advierten de que las lecturas son hipótesis docentes y de que no existe un estudio MOS humano completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico base Kokoro-82M congelado más capas de control entrenadas (ataque, coda, timbre y ritmo); arquitectura interna del backbone no detallada en la información disponible |
| Parametros totales | 82M en el backbone acústico (Kokoro-82M); parámetros del ajuste fino no disponibles |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el modelo opera a nivel de lectura de carácter y de verso de cinco caracteres) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino antiguo (`lzh`) y chino medio (`zh`) |
| Licencia | MITNC-1.0 (`LicenseRef-MITNC-1.0`), con restricciones de uso; no cumple la definición de código abierto de la OSI. El backbone Kokoro-82M y otros materiales de terceros conservan sus licencias originales |
| Formato de pesos | safetensors (checkpoints de control); el backbone acústico se obtiene aparte mediante `prepare.py` |
| Tamaño del repositorio | 0.0 GB |
| Pipeline | text-to-speech |
| Formato de audio de salida | WAV monofónico, 24 kHz, 16 bits |

## Arquitectura y entrenamiento

El sistema parte de un backbone acústico congelado, Kokoro-82M, al que se le añaden capas de control entrenadas específicamente para esta aplicación: control de ataque (onset), coda (韵尾), calidad de voz (音质) y ritmo. Según la model card, existe un modelo de lectura por carácter por defecto (R110) y un modelo R116 empleado para el tratamiento de vocales centrales en los poemas. Voces masculina y femenina emplean combinaciones fijas de salida sintética que comparten el mismo backbone.

No se detalla en la información disponible el número de tokens, la composición del dataset ni si hubo entrenamiento con RLHF o DPO. La model card sí indica que se parte de un conjunto de 300 lecturas con base de reconstrucción lingüística (239 caracteres, 9 esquemas), que los tonos léxicos son objetivos didácticos cuando se especifican, y que el habla moderna informa los controles de temporización y acústica. Existen curvas de pérdida de entrenamiento publicadas en CSV, pero no se ofrecen cifras agregadas en el material disponible. La preparación de pesos verifica versiones fijas y sumas SHA-256 de los módulos descargados.

## Capacidades

- Síntesis de voz para 300 lecturas históricas propuestas, con control individual por carácter y escucha de tonos.
- Síntesis de verso completo de cinco caracteres en tres poemas proporcionados, con dos estilos de ritmo (clásico y alineado) y voces masculina y femenina.
- Entrada de verso de cinco caracteres propio, siempre que siga el formato y haya sido corregido/preparado previamente.
- Panel interactivo HTML con 300 lecturas y página de poemas con audio embebido, reproducible sin conexión en el navegador.
- Comparación por carácter de lecturas de esquemas distintos (R110 frente a versiones anteriores) y visualización de fanqie, reconstrucción y valores de tono docente.
- Dosificación independiente de marcas para chino antiguo y chino medio (cada etapa conserva sus propias reglas de marcado).
- No incluye: selección automática de lectura para caracteres arbitrarios, segmentación de chino clásico, lectura de textos largos, tool calling, razonamiento multi-paso, visión ni audio de entrada.
- No existe punto de entrada en el pipeline de Transformers ni endpoint de voz alojado; la inferencia se ejecuta con los scripts incluidos.

## Casos de uso

- Investigación sobre reconstrucción fonológica: escuchar distintas esquemas de lectura (por ejemplo, el contraste entre la etapa antigua y la medieval) para un mismo carácter y comparar resultados audibles con las transcripciones propuestas.
- Estudio de fonética histórica en el aula: el panel de 300 lecturas permite revisar fanqie, reconstrucción y valores de tono docente de cada carácter con audio sintetizado, útil para explicar la evolución de consonantes como las transiciones de fricativa a aspirada.
- Análisis de métrica de versos de cinco caracteres: comparar el ritmo clásico y el alineado en los poemas de referencia, incluyendo el comportamiento de las codas y de los tonos de entrada en rimas como las de «绝、灭、雪».
- Audición comparativa de variantes de voz: alternar entre voz masculina y femenina manteniendo la misma oración, útil para descartar diferencias atribuibles al timbre y centrarse en los detalles segmentales.
- Verificación de hipótesis docentes de reconciliación de coda: escuchar cómo se cierra el `/p/` en secuencias como «入海» frente al flujo del siguiente ataque.
- Elaboración de material docente offline: empaquetar las páginas HTML con su audio embebido en un ordenador sin autorización para servicios en la nube, para su uso en seminarios de filología china.
- Evaluación de la línea de trabajo por terceros lingüistas: ejecutar `python render.py` con los identificadores indicados y examinar los JSON de fronteras por frase y por carácter, permitiendo reproducir y auditar las salidas.
- Integración en flujos de investigación experimental: usar los checkpoints de control y los scripts Python para generar conjuntos de audio comparables entre sí en pruebas de percepción o de alineación de tonos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos en la información disponible (ni MMLU, ni HumanEval, ni conjunto equivalente de TTS como MOS). La documentación afirma que 170 muestras con tono especificado pasaron una verificación automática de contorno de tono, pero se aclara que esta prueba solo comprueba la trayectoria predefinida y que no se ha completado ningún estudio MOS humano. Las curvas de pérdida de entrenamiento están disponibles como CSV en el repositorio de código, pero no se ofrecen valores resumidos en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; por el tamaño del backbone (82M de parámetros) y la salida de audio a 24 kHz, cabe con holgura en GPU de consumo, aunque el autor no publica cifras de memoria.
- GPU recomendadas: no disponibles; el material menciona que existe un lote «R110 original GPU» de referencia, sin detallar el modelo de GPU empleado.
- GPU de consumo: compatible presumiblemente con RTX 3060, RTX 4090 u equivalentes; no se especifican requisitos mínimos ni cuadro de compatibilidad.
- Soportes de despliegue: no se documentan integraciones con vLLM, TGI, Ollama ni llama.cpp. El soporte es el paquete de Python del proyecto (`requirements.txt`, `prepare.py`, `render.py`, `poetry.py`) sobre Python 3.10, y la descarga mediante `hf download` o el cliente de Hugging Face.
- Requisitos adicionales: conexión a internet en la primera preparación para descargar el backbone acústico bajo licencia separada y las voces; validación por SHA-256 de los ficheros descargados.
- Latencia y throughput: no disponibles.
- Consumo de disco: el repositorio de Hugging Face mide 0.0 GB en pesos propios; el backbone y los módulos adicionales se descargan aparte y su tamaño no se indica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkTTS 1.0 Beta | 82M (backbone) | No disponible | TTS de chino antiguo y medio, panel restringido | MITNC-1.0 con restricciones, no OSI | Hugging Face y releases de GitHub, con backbone aparte |
| Kokoro-82M | 82M | No disponible | TTS multilingüe generalista (modelo base de este proyecto) | Licencia del backbone sin detallar en la información disponible | Hugging Face (hexgrad/Kokoro-82M) |
| Alternativas de TTS multilingüe (por ejemplo, paquetes generalistas tipo Piper, VITS o ChatTTS) | No disponible en la información proporcionada | No disponible | TTS general de chino moderno u otros idiomas | Variables según proyecto | Variable |
| Modelos de lectura histórica comparables en cobertura de chino antiguo y medio | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables en la información disponible |

## Limitaciones y advertencias

- Candidato a investigación: la propia documentación avisa de que es una versión beta y de que las lecturas son propuestas hipotéticas, no pronunciaciones históricas demostradas.
- Cobertura restringida: solo existen 300 lecturas (239 caracteres y 9 esquemas) y tres poemas de referencia; no hay selección automática de lectura para caracteres arbitrarios, ni segmentación de chino clásico, ni lectura de textos largos.
- Pares de voz incompletos: las 300 lecturas se reparten en 150 por voz (masculina y femenina), y no todas las escuchas tienen la pareja de voces correspondiente.
- Degradación conocida: `-t`, `-ŋ`, consonantes africadas y algunas vocales centrales pueden presentar distorsión; los tonos son valores docentes y no la entonación real de la época.
- Riesgo de sobreinterpretación: la pérdida de validación y las pruebas automáticas de tono no demuestran la pronunciación real de una época; no hay estudio MOS humano completado.
- Voces sintéticas: las grabaciones no son humanas; no deben emplearse como prueba de autenticidad.
- Licencia restrictiva: el uso comercial de los elementos propios está sujeto a MITNC-1.0, que no cumple la definición de código abierto de la OSI; es necesario conservar el aviso completo y la atribución de los componentes upstream.
- Licencias de terceros: el backbone Kokoro-82M, los datos y otros materiales mantienen sus licencias originales; consúltese `NOTICE.md` y la tabla de fuentes antes de redistribuir.
- Sin soporte de infraestructura estándar: no hay punto de entrada en Transformers ni servicio alojado; la integración exige ejecutar los scripts empaquetados y en un entorno Python 3.10 dedicado.
- Dependencia de verificación criptográfica: la preparación aborta si las sumas SHA-256 no coinciden, lo que puede complicar despliegues en entornos con espejos o proxies que alteren los ficheros.
- Sesgos y errores filológicos: la propia documentación reconoce incertidumbres sobre las elecciones semánticas y fonéticas de determinados caracteres y sobre las prosodias de lectura.

## Enlaces

- Hugging Face: https://huggingface.co/Shokou1/sktts1.0beta
- Repositorio de código (GitHub): https://github.com/ShokouP/ShokouTTSv0.5
- Notas de la versión v1.0.0-beta: https://github.com/ShokouP/ShokouTTSv0.5/releases/tag/v1.0.0-beta
- Página de poemas (HTML): https://github.com/ShokouP/ShokouTTSv0.5/releases/download/v1.0.0-beta/SkTTS-1.0.0-beta-poems.html
- Página de 300 lecturas (HTML): https://github.com/ShokouP/ShokouTTSv0.5/releases/download/v1.0.0-beta/SkTTS-1.0.0-beta-300.html
- Código y checkpoints de control (ZIP): https://github.com/ShokouP/ShokouTTSv0.5/releases/download/v1.0.0-beta/SkTTS-1.0.0-beta.zip
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Licencia MITNC-1.0: https://huggingface.co/Shokou1/sktts1.0beta/blob/main/LICENSE
- Informe de evaluación: `sktts/EVALUATION.md` dentro del repositorio
- Fuentes y atribución: `sktts/SOURCES.md` dentro del repositorio
- Aviso de terceros: `NOTICE.md` en la raíz del repositorio
- Curvas de pérdida de entrenamiento: `sktts/evaluation/loss.csv` en el repositorio
