# Suarify/kuih-tts-yazir-rojak-1mb-v0.1

## Resumen

Kuih TTS 1MB · Yazir v0.1 es un modelo de sintetizacion de voz (text-to-speech) en formato ONNX desarrollado por Suarify, orientado a un unico hablante de voz malasia que cubre singlish, manglish, malayo, mandarin y frases mezcladas entre idiomas. El componente principal de pesos ocupa 986.248 bytes (aproximadamente 1 MB) y genera audio mono a 24 kHz.

El modelo se presenta como una version experimental y compacta de la familia Kuih TTS: conserva el codificador de texto y el predictor de tiempos de la familia de 2 MB y sustituye el decodificador por uno residual de 144 canales entrenado con caracteristicas alineadas de un professor (teacher). El objetivo es ofrecer una huella de almacenamiento minima para despliegues locales, con un frontend de pronunciacion y dependencias Python que anaden espacio por encima de los propios pesos.

Su relevancia actual es acotada: es un lanzamiento muy reciente (diciembre de 2026) con 0 descargas y 0 likes, sin resultados de benchmarks publicados y sin verificacion de inteligibilidad o naturalidad por parte del autor. Resulta interesante como pieza de un pipeline TTS ligero y abierto bajo licencia Apache-2.0, pero debe tratarse como prototipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de texto y predictor de tiempos de la familia Kuih TTS de 2 MB con decodificador residual de 144 canales (red neuronal, detalle interno no disponible) |
| Parametros totales | no disponible (pesos ONNX de 986.248 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS, no hay ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible (unico artefacto ONNX de ~1 MB) |
| Idiomas soportados | en, ms, zh (con enfasis en singlish y manglish) |
| Licencia | Apache-2.0 (con excepciones declaradas por licencias upstream: CC BY-SA 4.0 para Wiktionary y lexicones Hokkien, CC BY 4.0 para fuentes cantonessas) |
| Formato de pesos | ONNX (kuih-tts-1mb-yazir-v0.1.onnx) |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Voz / hablantes | Voz unica "Yazir" |
| Control de prosodia | speed, pitch (semitonos), range |
| Libreria | onnx |
| Region declarada | us |

## Arquitectura y entrenamiento

La arquitectura es un sistema TTS en dos etapas mas decodificador. La model card indica que la version de 1 MB "retiene el codificador de texto y el predictor de tiempos de la familia de 2 MB", y que un decodificador residual de 144 canales "aprende a partir de caracteristicas de un teacher alineadas". Segun el texto, se incluyen calibracion de salida, una correccion de sonoridad (voicing) sensible a la energia y limitacion de picos local. No se especifica el tipo exacto de arquitectura (transformer, convolucional, etc.), ni el numero de capas, ni si existe un vocoder neuronal separado.

No hay datos disponibles sobre el volumen de datos de entrenamiento, la composicion del corpus, ni sobre si se aplicaron tecnicas de RLHF o DPO. El autor declara que se realizaron 60 validaciones de entrada y que todas produjeron salida finita y no silenciosa por debajo de la escala completa, pero advierte explicitamente que esas comprobaciones no establecen inteligibilidad ni naturalidad. Se recomienda escuchar cambios en consonantes finales, tonos de mandarin y transiciones entre idiomas. El modelo se autodefine como "experimental compact release".

## Capacidades

- Sintesis de voz (text-to-speech) de un solo hablante, salida mono a 24 kHz.
- Soporte de registro coloquial de Malasia: singlish y manglish, con mezcla de malayo, ingles y mandarin en una misma frase.
- Sintesis de texto en malayo (ms), ingles (en) y mandarin (zh).
- Control prosodico basico via parametros: speed (velocidad, valores mayores que 1 acortan la lectura), pitch en semitonos y range para el rango de movimiento tonal.
- Frontend de pronunciacion en Python con dependencias adicionales (spaCy, `en_core_web_sm`).
- Ejecucion local en ONNX sin token de Hugging Face ni login.
- No se declaran capacidades de generacion de texto, razonamiento, tool calling, agentes, vision, audio de entrada (ASR) ni clonacion de voz.

## Casos de uso

- Avisos de voz y notificaciones para aplicaciones de productos destinados a usuarios de Malasia y Singapur: el modelo cubre frases mezcladas en ingles, malayo y mandarin, lo que permite anuncios como "Already close meh? Can wait lah." sin traducir a un unico idioma.
- Asistentes de voz para atencion al cliente en comercios locales: al ser un TTS offline de ~1 MB de pesos, se puede embarcar en kioscos, cajas o aplicaciones moviles con conectividad limitada, gestionando respuestas cortas predefinidas.
- Interfaces de voz para transporte publico o avisos de megafonia: la generacion a 24 kHz mono y el control de velocidad permiten ajustar la cadencia de anuncios repetitivos.
- Locuciones para contenidos de educacion linguistica: util para demostrar variantes coloquiales (singlish, manglish) en materiales de aprendizaje, con control de pitch y rango tonal para enfatizar la entonacion.
- Desarrollo de prototipos y pruebas de integracion en pipelines TTS: el tamano reducido facilita tests automatizados rapidos en CI/CD con el script `synth.py` y la verificacion SHA-256 incluida en `validation.json`.
- Demos y sandbox sin dependencia de servicios en la nube: al no requerir login ni token, es adecuado para entornos de evaluacion, notebooks con conexion restringida o despliegues air-gapped.
- Accesibilidad en aplicaciones individuales: lectura en voz alta de fichas de producto, correos o mensajes breves con mezcla de idiomas para usuarios que consumen contenido multilingue en la peninsula de Malaya y Singapur.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo reporta una validacion interna de 60 entradas de prueba en la que todas produjeron salida finita, no silenciosa y por debajo de la escala completa (ver `validation.json`). No hay metricas de MOS, WER de reinteligibilidad, ni comparaciones numericas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada: no disponible; los pesos ONNX ocupan 986.248 bytes, por lo que el consumo dominante sera el propio runtime ONNX y el frontend spaCy.
- GPU recomendadas: no disponible; no se especifica soporte de CUDA ni de aceleracion GPU.
- Cabe en CPU de portatil y en minusculas embedded/ARM; la ejecucion de referencia es via `python synth.py` con entorno Python estandar.
- Opciones de despliegue: ONNX Runtime desde Python (flujo documentado: `pip install -r requirements.txt` y `python -m spacy download en_core_web_sm`); no se documentan sidecars vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. El tiempo vendra determinado por el frontend de pronunciacion (spaCy) y el coste de inferencia del decodificador residual de 144 canales; no hay mediciones publicadas.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables en la documentacion del autor. La familia de 2 MB del mismo proyecto (mencionada en los audios de muestra) se cita como referencia interna, pero no hay especificaciones publicas en las fuentes disponibles.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kuih TTS 1MB · Yazir v0.1 | no disponible (~1 MB ONNX) | no aplica (TTS) | en, ms, zh | Apache-2.0 (con excepciones upstream) | Experimental, 0 descargas a la fecha consultada |
| Kuih TTS 2 MB (familia del mismo autor) | no disponible | no aplica | no disponible | Apache-2.0 (presumible por el proyecto) | Solo referenciado como comparacion A/B en muestras de audio |
| Alternativas TTS multilingues | no disponible | no aplica | no disponible | no disponible | No hay informacion en las fuentes para comparar numericamente |

## Limitaciones y advertencias

- Es un lanzamiento experimental: el propio autor advierte que las 60 validaciones solo comprueban que la salida no es silenciosa, no que sea inteligible o natural.
- Posibles defectos en consonantes finales, tonos de mandarin y cambios de idioma; el autor pide escuchar explicitamente estas areas.
- Un unico hablante (voz "Yazir"); no hay soporte de clonacion ni de seleccion de voces.
- La licencia Apache-2.0 tiene excepciones por componentes derivados de fuentes externas (Wiktionary y lexicones Hokkien bajo CC BY-SA 4.0, fuentes cantonessas bajo CC BY 4.0). En uso comercial hay que revisar `LICENSE` y `NOTICE` del repositorio `suarify/kuih-tts` antes de redistribuir o embeber en productos.
- One-shot, sin ventana de contexto: no se recomienda para dialogos complejos por partes, sino para frases cortas o niveles de interfaz.
- No hay garantia de cobertura fonetica completa para mandarin ni de precision prosodica fuera del registro malasio.
- Riesgo de sesgo: es un modelo de una unica voz de un hablante malasio, por lo que no es representativo de otras variedades del malayo, del ingles ni del chino.
- Proyecto de cero descargas y cero likes a fecha de la consulta (2026-12-26); la comunidad de soporte y la documentacion de terceros es practicamente inexistente.
- No se especifica el soporte de GPU ni el coste computacional; no se debe asumir aceleracion por hardware.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-v0.1
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Muestra de audio (1 MB): `samples/Yazir_1M.wav` (en el repositorio de Hugging Face)
- Comparativa A/B 2 MB vs 1 MB: `samples/Yazir_AB.wav` (en el repositorio de Hugging Face)
- Validacion y SHA-256: `validation.json` (en el repositorio de Hugging Face)
- Pesos ONNX: `kuih-tts-1mb-yazir-v0.1.onnx` (en el repositorio de Hugging Face)
