# Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.1

## Resumen

Kuih TTS 1MB · Yashini v0.1 es un modelo de sintesis de voz (text-to-speech) ultracompacto desarrollado por Suarify. Su peso principal es un unico archivo ONNX de 986.120 bytes (menos de 1 MB) que genera audio mono a 24 kHz, pensado para voces malasias y para texto mezclado en Singlish, Manglish, malayo, mandarin y, de forma experimental, tamil romanizado con reglas de pronunciacion malaya.

El modelo pertenece a la familia Kuih TTS de 1 MB, derivada de la familia de 2 MB: conserva el codificador de texto y el predictor de tiempos de la version mayor y sustituye el decodificador por uno residual de 144 canales entrenado con caracteristicas alineadas del modelo profesor. Incluye calibracion de salida, correccion de sonoridad sensible a la energia y limitacion de picos local.

Su relevancia radica en el despliegue en entornos con recursos muy limitados: el archivo ONNX ocupa menos de un megabyte, aunque el frontend de pronunciacion, el runtime y las dependencias Python (incluido spaCy con `en_core_web_sm`) anaden espacio adicional. Es una version experimental y compacta; la validacion del autor se limita a comprobar salidas finitas y no silenciosas, no inteligibilidad ni naturalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de texto + predictor de tiempos + decodificador residual de 144 canales (familia Kuih TTS 1 MB, derivada de la de 2 MB) |
| Parametros totales | No disponible (peso ONNX de 986.120 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye como ONNX; el tamano del archivo es de 986.120 bytes) |
| Idiomas soportados | Ingles, malayo (ms), mandarin (zh) y tamil (ta, experimental con romanizacion y reglas de pronunciacion malaya). Etiquetas adicionales: singlish, manglish |
| Licencia | Apache-2.0 (con excepciones por licencias upstream declaradas: CC BY-SA 4.0 para Wiktionary y lexicos hokkien, CC BY 4.0 para fuentes cantonés) |
| Formato de pesos | ONNX (`kuih-tts-1mb-yashini-v0.1.onnx`), audio de salida mono a 24 kHz |
| Frecuencia de muestreo de salida | 24 kHz, mono |
| Control de sintesis | Velocidad (`--speed`), tono en semitonos (`--pitch`) y rango de movimiento de tono (`--range`) |
| Libreria | onnx |

## Arquitectura y entrenamiento

La arquitectura de Kuih TTS 1MB · Yashini v0.1 reutiliza el codificador de texto y el predictor temporal de la familia Kuih TTS de 2 MB, y anade un decodificador residual de 144 canales que aprende a partir de caracteristicas alineadas del modelo profesor (2 MB). El pipeline incluye etapas post-entrenamiento de calibracion de salida, una correccion de sonoridad consciente de la energia y limitacion de picos local, lo que permite mantener la salida por debajo del fondo de escala.

El autor no publica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card solo declara que el modelo se ha validado sobre 60 entradas, verificando que todas producen salidas finitas y no silenciosas por debajo del fondo de escala; estas comprobaciones no miden inteligibilidad ni naturalidad. El conjunto de validacion de tiempos no cubre tamil. La pronunciacion se gestiona mediante un frontend que aplica reglas malayas y romanizacion para tamil, con dependencia de spaCy (`en_core_web_sm`) para el procesamiento linguistico en ingles.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles, malayo, mandarin y tamil experimental, con soporte para frases mezcladas entre idiomas.
- Manejo especifico de Singlish y Manglish (marcadores como "lah", "meh", mezclas malayo-ingles).
- Generacion de audio mono a 24 kHz con control de velocidad, tono (semitonos) y rango de inflexion.
- Pronunciacion de tamil mediante romanizacion con reglas de pronunciacion malaya; cobertura de validacion de tiempos no confirmada para tamil.
- Ejecucion local con runtime ONNX y dependencias Python (spaCy `en_core_web_sm`).
- No se documenta soporte de tool calling, agentes, vision, audio de entrada, modo de razonamiento ni capacidades multimodales distintas de TTS.

## Casos de uso

- Prototipado de voces malayas/Singlish en aplicaciones moviles o integradas: el archivo ONNX de 986.120 bytes permite empaquetar la voz directamente con la aplicacion sin servicio en la nube, util para demos y pruebas de concepto de TTS en dispositivos con almacenamiento y memoria restringidos.
- Anuncios y avisos de texto a voz en aplicaciones locales de Malasia/Singapur: frases mixtas malayo-ingles-chino (por ejemplo, avisos de comercio o transporte) pueden sintetizarse con entonacion ajustable mediante `--speed`, `--pitch` y `--range`.
- Generacion de audios de prueba para evaluacion de calidad de TTS: el modelo permite generar muestras rapidamente en local para comparar con otras voces (el autor incluye una comparativa A/B entre la voz de 2 MB y la de 1 MB) y validar cambios en el frontend de pronunciacion.
- Locuciones para contenido educativo o de aprendizaje de idiomas: con control de velocidad (`--speed > 1` acorta la lectura) se pueden generar repeticiones de frases en malayo, mandarin o frases Singlish/Manglish para ejercicios de escucha.
- Sintesis de prompts de voz cortos en pipelines de automatizacion local (scripts Python): al ser un runtime ONNX sin dependencia de GPU, puede integrarse en scripts de linea de comandos (`synth.py`) para generar archivos WAV en procesos por lotes.
- Experimentacion con modelos de voz ultracompactos en investigacion: sirve como referencia de destilacion (decodificador residual de 144 canales aprendido de un profesor de 2 MB) para estudiar el compromiso entre tamano y calidad en TTS multilingue del sudeste asiatico.
- Generacion de audio para prototipos de asistentes conversacionales en malayo/ingles: util en fases de diseno de interfaz de voz donde se necesita una voz local sin latencia de red, aunque la calidad no esta garantizada por la validacion del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica validacion declarada es interna: las 60 entradas de validacion produjeron salida finita y no silenciosa por debajo del fondo de escala. No se reportan metricas MOS, inteligibilidad (WER/CER), naturalidad ni tiempos de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con un peso ONNX de 986.120 bytes, la huella de memoria del modelo es muy reducida; el consumo adicional depende del runtime ONNX y de las dependencias Python (spaCy `en_core_web_sm`).
- GPU recomendadas: no disponible. El modelo puede ejecutarse en CPU con el runtime ONNX; no se especifican GPU recomendadas.
- GPU de consumo: no se documenta compatibilidad especifica con RTX 4090 u otras GPU de consumo; al ser un modelo de menos de 1 MB, la ejecucion en CPU es viable y no requiere GPU.
- Opciones de despliegue: runtime ONNX con Python, mediante `synth.py` y `requirements.txt`; requiere `python -m spacy download en_core_web_sm`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS ONNX).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Kuih TTS 1MB · Yashini v0.1 | Peso ONNX de 986.120 bytes | en, ms, zh, ta (experimental) | Apache-2.0 (con excepciones upstream) | Version compacta; frente a la voz de 2 MB de la misma familia, el autor ofrece una comparativa A/B |
| Kuih TTS 2MB (familia, voz de referencia) | ~2 MB segun la model card | en, ms, zh (tamil no detallado) | Apache-2.0 | Modelo profesor de la familia; la version de 1 MB hereda codificador de texto y predictor de tiempos |
| Otras alternativas TTS abiertas (p. ej. Piper, Coqui) | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se han encontrado en la informacion disponible tablas de rendimiento ni comparativas cuantitativas con modelos similares.

## Limitaciones y advertencias

- Version experimental: el autor advierte explicitamente que es una release compacta experimental y que la validacion no establece inteligibilidad ni naturalidad.
- Tamil experimental: el tamil se procesa mediante romanizacion con reglas de pronunciacion malaya, y el conjunto de validacion de tiempos no cubre tamil. Existe riesgo de pronunciacion incorrecta.
- Riesgo de artefactos: el autor recomienda vigilar cambios en consonantes finales, tonos del mandarin y cambios de idioma en frases mezcladas.
- Sesgos conocidos: no se documentan sesgos especificos; no hay informacion sobre la composicion de las voces o datos de entrenamiento.
- Alucinacion: no aplica de forma directa a un modelo TTS, pero no hay garantia de fidelidad fonetica completa ni de cobertura de todos los fonemas.
- Licencia: Apache-2.0 permite uso comercial y no comercial, salvo donde una licencia upstream este declarada (por ejemplo CC BY-SA 4.0 de Wiktionary y lexicos hokkien, o CC BY 4.0 de fuentes cantonés). Es necesario revisar `LICENSE` y `NOTICE` del repositorio GitHub `suarify/kuih-tts` antes de redistribuir.
- Dependencias adicionales: el tamano total despliegue incluye el frontend de pronunciacion, el runtime y las dependencias Python, por lo que el espacio final supera ampliamente el megabyte del archivo ONNX.
- Sin metricas de produccion: no hay datos publicados de latencia, throughput ni calidad perceptiva; no se recomienda su uso en produccion sin evaluacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.1
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Peso ONNX: `kuih-tts-1mb-yashini-v0.1.onnx` (incluido en el repositorio de Hugging Face)
- Muestra de audio de 1 MB: `samples/Yashini_1M.wav` (incluida en el repositorio)
- Comparativa A/B 2 MB frente a 1 MB: `samples/Yashini_AB.wav` (incluida en el repositorio)
- Fichero de validacion y hashes SHA-256: `validation.json` (incluido en el repositorio)
