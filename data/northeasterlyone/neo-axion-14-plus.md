# northeasterlyone/neo-axion-14-plus

## Resumen

Neo Axion 14 Plus es un modelo de síntesis de voz (text-to-speech) centrado en turco, desarrollado por Northeasterly One. Se presenta como la fase 2 (52k) de la familia Neo Axion y su objetivo es convertir texto turco en audio natural de 24 kHz con control de estilo, énfasis y sonidos paralingüísticos. Es relevante porque cubre una laguna real: la mayoría de los TTS de alta calidad no tratan bien la morfología aglutinante, la armonía vocálica ni las convenciones de lectura de números, horas y moneda del turco, y este modelo incorpora módulos específicos (NeoNorm v2, NeoG2P v6) para resolverlo.

La arquitectura se basa en StyleTTS 2 (arXiv:2306.07691) pero con una implementación propia: no contiene pesos de terceros. El paquete suma 199,8 M de parámetros (según safetensors) repartidos entre el modelo acústico NeoStyle (104,0 M), dos copias de Neo-BERT (46,2 M cada una), un modelo de pausas B2 (1,0 M) y un limpiador de ruido NeoTemiz (2,2 M). El repositorio ocupa 0,8 GB y se distribuye en formato safetensors para PyTorch.

La relevancia actual viene también de su licencia: el modelo se publicó inicialmente con Neo Axion OpenRAIL-M (uso comercial permitido) y el 13 de noviembre de 2026 pasó a la licencia Neo Axion Beta (no comercial) v1.0, con atribución obligatoria, hasta que se aclare la situación de un corpus de texto usado en el entrenamiento. Es, por tanto, un modelo experimental y no apto para producción comercial en su estado actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (implementación propia, NeoStyle): codificador de texto, codificadores de estilo, predictor de prosodia (duración, tono, energía), decodificador AdaIN y generador neuronal tipo HiFi-GAN con fuente NSF |
| Parametros totales | 199.809.301 (199,8 M) según safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; procesa texto por tramos, sin ventana declarada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | turco (tr) |
| Licencia | neo-axion-beta-nc (Neo Axion Beta License, no comercial, con atribución obligatoria) |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El pipeline es explícito y modular: el texto pasa por NeoNorm v2 (normalización de números, horas, fechas, porcentajes, moneda, teléfonos y abreviaturas), después por NeoG2P v6 (conversión grafema-fonema con vocales largas y marcado de énfasis), luego por el modelo B2 de pausas y comas, y a continuación por Neo-BERT, que aporta contexto, énfasis y emoción. La parte acústica, NeoStyle, combina un codificador de texto, codificadores de estilo (timbre y prosodia), un predictor de prosodia (duración, tono, energía) y un decodificador AdaIN seguido de un vocoder tipo HiFi-GAN con fuente NSF, filtro Snake y filtrado en frecuencia; la salida se normaliza a 24 kHz, -18 LUFS y pico real ≤ -1 dBTP.

El entrenamiento se hizo desde cero en un piloto de aproximadamente 10 horas de audio, con alineador, NeoSLM (entendimiento de voz en turco, sustituto propio de WavLM) y vocoder entrenados por separado. En la fase de discriminación se usaron varios jueces que no se incluyen en el paquete (MPD, MRD, MS-SB-CQT, wavelet, STFT complejo, armónico, juez de prosodia y NeoSLM+). La voz única del modelo procede de grabaciones del propio autor con su consentimiento. No se documentan en la información disponible el número total de tokens, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz en turco a 24 kHz con salida float32 y frecuencia de muestreo fija de 24000.
- Control de estilo: `normal`, `neşeli` (alegre), `enerjik` (enérgico) y `oto` (selección automática de emoción a partir del texto).
- Énfasis léxico mediante asteriscos: `*kelime*` resalta la palabra indicada.
- Sonidos paralingüísticos insertables en el texto: `[gülme]`, `[gülerek]`, `[hmm]`, `[iç çekme]`, `[kahkaha]`, `[kıkırdama]`, `[soru-hı]`, `[şaşırma-a]`, `[şaşırma-o]`, `[şaşırma-vay]`.
- Lectura correcta de números, horas, fechas, porcentajes, moneda, teléfonos y abreviaturas mediante NeoNorm v2.
- Manejo de vocales largas del turco ("haa-rika") en la conversión fonética.
- Control de semilla (`tohum`): la misma semilla produce la misma locución; semillas distintas generan variaciones naturales pequeñas.
- Ajuste fino de velocidad de habla, fuerza del énfasis y melodía de párrafo a través de `tts.say(...)`.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es un modelo puramente generativo de audio.
- No soporta visión, audio de entrada ni otros idiomas distintos del turco.

## Casos de uso

- Audiolibros y narración en turco: el control de melodía de párrafo y de énfasis permite dar entonación natural a textos largos, y la normalización de números y fechas evita lecturas erróneas en pasajes con cifras.
- Asistentes de voz para aplicaciones turcas: la latencia de un modelo de 200 M y la posibilidad de fijar semilla permiten respuestas reproducibles en pruebas y demos interactivas.
- Accesibilidad: conversión de artículos, documentos y avisos a audio para usuarios con discapacidad visual, aprovechando la lectura correcta de moneda, horas y abreviaturas.
- Prototipado de interfaces conversacionales: los estilos `neşeli` y `enerjik` y los sonidos `[gülme]` o `[hmm]` permiten construir personajes con expresividad sin grabar un actor de voz.
- Investigación en TTS para lenguas aglutinantes: el código de NeoG2P v6 y NeoNorm v2 sirve como referencia para estudiar el tratamiento de morfología y armonía vocálica en turco.
- Contenido educativo y material de e-learning: generación de locuciones para cursos, con velocidad ajustable y énfasis en términos clave.
- Pruebas de calidad y evaluación de prosodia: el parámetro de semilla y los estilos permiten generar variantes controladas para comparar métricas subjetivas y objetivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 199,8 M de parámetros en safetensors y un repositorio de 0,8 GB, la huella en memoria es del orden de 1-2 GB en FP32, incluyendo buffers del vocoder y del codificador de estilo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el código usa GPU automáticamente si está disponible (`device=None`).
- Cabe en GPU de consumo: sí, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores; también puede ejecutarse en CPU, aunque con mayor latencia.
- Opciones de despliegue: el paquete se usa con PyTorch y el módulo `neo_tts` (`NeoTTS`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo TTS de este tipo. Existe un Space de Hugging Face para probarlo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neo Axion 14 Plus | 199,8 M | no disponible | turco | Neo Axion Beta NC (no comercial, atribución) | Hugging Face, safetensors, Space de demo |
| StyleTTS 2 (referencia académica) | no disponible en la información | no disponible | inglés principalmente | MIT (según el paper original) | Repositorio académico |
| XTTS v2 (Coqui) | no disponible en la información | no disponible | multilingüe | Coqui Public Model License (no comercial) | Hugging Face |
| Piper TTS | no disponible en la información | no disponible | multilingüe, incluye turco | MIT | GitHub, ONNX |

La comparación con alternativas es limitada porque la información proporcionada no incluye sus especificaciones numéricas; los datos de StyleTTS 2, XTTS v2 y Piper son de conocimiento general y deben verificarse en sus fuentes antes de usarse en una decisión técnica.

## Limitaciones y advertencias

- Licencia no comercial: la Neo Axion Beta License v1.0 prohíbe el uso comercial hasta que se aclare la licencia del corpus de texto usado en el entrenamiento; la atribución es obligatoria.
- Cambio de licencia retroactivo: el modelo se publicó con OpenRAIL-M y pasó a no comercial el 13 de noviembre de 2026, lo que afecta a despliegues planificados con la licencia anterior.
- Una sola voz: el timbre está ligado a las grabaciones del autor; no hay clonación de voz ni selección de hablante.
- Solo turco: no se ha entrenado ni evaluado en otros idiomas, y la información no reporta calidad fuera del turco.
- Riesgo de alucinación acústica: como todo TTS generativo, puede producir artefactos, prosodia incorrecta o pronunciaciones erróneas en palabras poco frecuentes, nombres propios y extranjerismos.
- Sesgos: al derivar de un único hablante y de un corpus limitado (unas 10 horas en el piloto), el modelo puede reflejar el registro, acento y estilo del autor, y no está documentada la diversidad dialectal del turco.
- Uso responsable: la licencia prohíbe suplantar a personas reales sin consentimiento, fraudes y presentar el audio como palabras de una persona real; los audios generados deben identificarse como sintéticos.
- Estado beta: no hay benchmarks publicados, ni latencias, ni estudios de robustez, por lo que no es recomendable para producción sin una evaluación propia.
- Sin soporte documentado de cuantización: no se ofrecen variantes GGUF, ONNX ni INT8, lo que limita el despliegue en entornos con requisitos estrictos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/northeasterlyone/neo-axion-14-plus
- Demo (Space): https://huggingface.co/spaces/northeasterlyone/neo-axion-14-plus
- Paper de referencia StyleTTS 2: https://arxiv.org/abs/2306.07691
- Licencia del modelo: https://huggingface.co/northeasterlyone/neo-axion-14-plus/blob/main/LICENSE
