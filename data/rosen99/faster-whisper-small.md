# rosen99/faster-whisper-small

## Resumen

`rosen99/faster-whisper-small` es la conversion del modelo `openai/whisper-small` al formato de CTranslate2, publicada por el usuario rosen99. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: toma los pesos originales de Whisper small y los reempaqueta para que puedan ejecutarse con la libreria CTranslate2 y, por extension, con faster-whisper, que es la implementacion de referencia para inferencia de Whisper en produccion.

Whisper es un modelo de reconocimiento automatico del habla (ASR) desarrollado por OpenAI, basado en una arquitectura transformer encoder-decoder entrenada sobre 680.000 horas de audio supervisado y etiquetado de forma debil. La variante small cuenta con 244 millones de parametros y esta disenada para ofrecer un equilibrio entre precision y coste computacional, lo que la convierte en una opcion habitual para transcripcion en tiempo real o en entornos con recursos limitados.

La relevancia de esta ficha radica en que el repositorio facilita el despliegue en produccion: al estar en formato CTranslate2 con cuantizacion FP16 por defecto, permite obtener velocidades de inferencia significativamente mayores que la implementacion original en PyTorch, manteniendo la misma calidad de transcripcion. El modelo soporta mas de 90 idiomas, incluido el castellano, y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 244 millones (heredados de whisper-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana fija de Whisper) |
| Tipos de cuantizacion | FP16 (pesos guardados); CTranslate2 permite float32, int8, int8_float16 y int16 en carga |
| Idiomas soportados | 90+ idiomas, incluidos en, es, ca, gl, eu, zh, de, fr, it, pt, ru, ja, ko, ar, hi, entre otros |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin + tokenizer.json), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper small original: un transformer encoder-decoder con atencion multi-cabeza estandar, entrenado por OpenAI sobre 680.000 horas de audio con etiquetas generadas de forma debil y sin necesidad de datos supervisados manualmente. El modelo procesa audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel, y genera texto de forma autoregresiva, con tokens especiales para deteccion de idioma, marcas de tiempo y transcripcion.

Esta version concreta no introduce cambios arquitectonicos ni reentrenamiento: el autor aplico `ct2-transformers-converter` sobre `openai/whisper-small` con `--quantization float16`, copiando el `tokenizer.json`. El resultado es un artefacto optimizado para inferencia con CTranslate2, que aplica optimizaciones de bajo nivel (fusion de operaciones, uso eficiente de memoria, soporte de CPU y GPU) y permite cambiar el tipo de computo en tiempo de carga mediante la opcion `compute_type`. No hay informacion sobre RLHF, DPO ni ajuste fino adicional en la model card.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en mas de 90 idiomas, incluido castellano, catalan, gallego y euskera.
- Deteccion automatica del idioma del audio.
- Generacion de marcas de tiempo a nivel de segmento.
- Traduccion de audio a texto en ingles (capacidad nativa de Whisper para tareas de traduccion).
- Segmentacion de audio en fragmentos con timestamps de inicio y fin.
- Ejecucion en CPU y GPU mediante CTranslate2, con control del tipo de computo.
- Integracion con faster-whisper para streaming y procesamiento por lotes.
- No soporta tool calling, agentes, vision ni audio generation: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y videollamadas: el modelo procesa audio en ventanas de 30 segundos y genera segmentos con marcas de tiempo, lo que permite construir actas automaticas o subtitulos sincronizados para herramientas de colaboracion.
- Subtitulado automatico de video: gracias a la generacion de timestamps por segmento y al soporte de mas de 90 idiomas, se puede integrar en pipelines de postproduccion para generar subtitulos SRT o VTT de forma automatizada.
- Atencion al cliente basada en voz: transcripcion de llamadas en tiempo real o diferido para alimentar sistemas de analitica, busqueda o resumen de conversaciones, con la ventaja de que el formato CTranslate2 reduce la latencia frente a PyTorch.
- Indexacion y busqueda de archivos de audio: transcripcion por lotes de podcasts, grabaciones o archivos multimedia para construir indices de texto buscables, aprovechando el throughput de CTranslate2 en CPU.
- Accesibilidad: generacion de transcripciones en directo para personas con discapacidad auditiva en eventos, clases o retransmisiones, con despliegue en servidores modestos gracias al tamano reducido del modelo (244 M de parametros).
- Procesamiento en el borde (edge): al caber en CPU y en GPUs de consumo, el modelo puede ejecutarse en dispositivos locales o en contenedores ligeros para asistentes de voz sin dependencia de la nube.
- Investigacion en ASR multilingue: punto de partida reproducible para experimentos de evaluacion o ajuste fino sobre idiomas minoritarios, dado que la licencia MIT permite uso comercial y modificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, latencia ni throughput para esta conversion concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP16 (coincide con el tamano del repo); en int8 puede reducirse a unos 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, A100 o H100. El modelo es muy ligero y no requiere GPUs de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: faster-whisper (recomendado), CTranslate2 directamente, y proyectos que envuelvan faster-whisper como WhisperX o servidores propios. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, CTranslate2 con FP16 suele ser varias veces mas rapido que la implementacion original en PyTorch, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-small (esta conversion) | 244 M | 30 s por ventana | 90+ | MIT | CTranslate2 |
| whisper-base | 74 M | 30 s por ventana | 90+ | MIT | CTranslate2 / PyTorch |
| whisper-medium | 769 M | 30 s por ventana | 90+ | MIT | CTranslate2 / PyTorch |
| whisper-large-v3 | 1550 M | 30 s por ventana | 90+ | MIT | CTranslate2 / PyTorch |

La comparativa se limita a la familia Whisper porque no se dispone de datos de rendimiento de esta conversion frente a alternativas como Wav2Vec2 o Conformer. En terminos de precision, whisper-small se situa por debajo de medium y large-v3 pero por encima de base y tiny, con un coste computacional intermedio.

## Limitaciones y advertencias

- Riesgo de alucinacion: Whisper puede generar texto plausible en segmentos con silencio, ruido o audio musical, especialmente en pasajes ambiguos.
- Sesgos conocidos: el modelo hereda los sesgos del entrenamiento original de OpenAI, con posible peor rendimiento en variedades dialectales, acentos no representados y audio de baja calidad.
- Limitacion de contexto: la ventana de audio es de 30 segundos; audios mas largos requieren segmentacion previa, lo que puede introducir errores en las fronteras.
- Idiomas: aunque se listan mas de 90, la calidad varia notablemente; los idiomas con menos datos de entrenamiento presentan tasas de error mas altas.
- Licencia: MIT, permite uso comercial y modificacion, pero se recomienda revisar las condiciones del modelo original `openai/whisper-small` por si hubiera restricciones adicionales no reflejadas aqui.
- Caveat de produccion: al ser una conversion de terceros (rosen99), no hay garantia de mantenimiento ni de que los pesos coincidan bit a bit con la version oficial; para produccion se recomienda validar contra el modelo original o usar conversiones oficiales.
- No apto para tareas de lenguaje general: no genera texto libre, no razona, no ejecuta codigo ni soporta tool calling.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rosen99/faster-whisper-small
- Modelo original: https://huggingface.co/openai/whisper-small
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/systran/faster-whisper
- Documentacion de cuantizacion de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
