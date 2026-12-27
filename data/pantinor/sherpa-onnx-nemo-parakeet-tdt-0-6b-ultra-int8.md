# pantinor/sherpa-onnx-nemo-parakeet-tdt-0.6b-ultra-int8

## Resumen

Este repositorio es un espejo sin modificaciones de cuatro ficheros ONNX cuantizados a int8 del modelo de reconocimiento automático del habla Parakeet Ultra, un post-entrenamiento de NVIDIA parakeet-tdt-0.6b-v3 realizado por Moondream y empaquetado para el motor sherpa-onnx. El modelo original tiene 0,6 mil millones de parámetros y emplea arquitectura NeMo TDT (Token-and-Duration Transducer), un transductor que predice simultáneamente tokens y duraciones, lo que acelera la decodificación frente a los transductores clásicos.

El espejo existe para dar al catálogo comunitario Anti-Vocale una segunda fuente estable de los pesos, con ficheros idénticos byte a byte a la revisión `4b0343cafa24552cee726dedd0c36d7aaf97d87d` (2026-12-24) del repositorio original de csukuangfj. La cuantización int8 reduce el peso del encoder a unos 653 MB, lo que hace viable la transcripción en CPU y en dispositivos de borde.

Es relevante porque cubre 25 idiomas europeos (incluido el español) en un único modelo de tamaño contenido y con licencia CC BY 4.0, sin las restricciones de los modelos ASR propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo TDT (Token-and-Duration Transducer), encoder/decoder/joiner en ONNX |
| Parametros totales | 0,6 B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (única variante en este repositorio) |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (int8) + tokens.txt |

## Arquitectura y entrenamiento

El modelo es un transductor TDT con tres componentes separados: un encoder convolucional/transformer (653.312.951 bytes en int8), un decoder de predicción (11.845.274 bytes) y un joiner (6.355.277 bytes), más el vocabulario de 93.939 bytes. La decodificación TDT predice en cada paso tanto el token siguiente como un tiempo de avance, lo que reduce el número de pasos necesarios respecto a un transductor RNN-T estándar y por tanto la latencia.

Los pesos provienen de Moondream Parakeet Ultra, un post-entrenamiento de NVIDIA parakeet-tdt-0.6b-v3. Este repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF (no aplicables habitualmente en ASR) o fine-tuning supervisado con datos multilingües; tampoco describe la técnica de cuantización más allá de que los ficheros son int8 y no han sido re-cuantizados en el espejo. Para detalles de exportación y entrenamiento hay que consultar la model card del repositorio original de csukuangfj y la de NVIDIA.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos, incluido el español.
- Transducción token a token con predicción de duraciones (TDT), lo que permite streaming y baja latencia en decodificación.
- Transcripción de audio de larga duración mediante segmentación en el runtime sherpa-onnx.
- Inferencia en CPU y en dispositivos de borde gracias a los tres grafos ONNX int8.
- Integración nativa con sherpa-onnx (C++, Python, Android, iOS, Rust, etc.).
- No dispone de capacidades de visión, tool calling, agentes ni generación de texto libre: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en múltiples idiomas europeos: el modelo cubre 25 idiomas con un único binario de 0,7 GB, por lo que una herramienta de dictado puede atender usuarios en español, francés, alemán o polaco sin cambiar de modelo.
- Subtitulado en tiempo real en aplicaciones web o móviles: la decodificación TDT y los grafos int8 permiten ejecutar la inferencia en CPU local con latencia baja, sin depender de la nube.
- Asistentes de voz para centros de atención telefónica: sirve como primer eslabón ASR antes de un modelo de lenguaje y de un sintetizador, con soporte multilingüe automático.
- Accesibilidad y transcripción de audio para personas sordas: se puede integrar en escritorio con sherpa-onnx en Python para transcribir archivos locales sin conexión.
- Indexación de archivos de audio y podcast en aplicaciones de archivo o búsqueda: al ejecutarse en servidores modestos o incluso portátiles, permite generar transcripciones en lote a bajo coste.
- Notas de voz en aplicaciones móviles: los pesos int8 de 0,7 GB son pequeños para distribuir en un APK o descargar bajo demanda y ejecutarse en el dispositivo.
- Investigación sobre ASR multilingüe y reproducción de resultados: el espejo con hashes permite comprobar la integridad de los pesos y reproducir experimentos de forma verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este espejo no incluye métricas de WER ni de latencia; las referencias deben buscarse en el repositorio original de csukuangfj y en la model card de NVIDIA parakeet-tdt-0.6b-v3.

## Requisitos de hardware

- VRAM estimada: los tres grafos int8 suman unos 672 MB, por debajo de 1 GB; en inferencia cabe con holgura en 2 GB de memoria.
- GPU recomendadas: cualquier GPU NVIDIA moderna con más de 2 GB (GTX 1060, RTX 2060, RTX 3060, RTX 4090, A100, H100) puede acelerar la inferencia con el backend CUDA de sherpa-onnx.
- Cabe en GPU de consumo y en CPU: al ser int8 y estar dividido en tres grafos, es viable solo con CPU (por ejemplo en portátiles o Raspberry Pi), donde la latencia dependerá del número de núcleos.
- Opciones de despliegue: sherpa-onnx (C++, Python, Android, iOS, Rust), ONNX Runtime directo. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo ASR y no de un LLM.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet TDT 0.6b Ultra int8 (este repositorio) | 0,6 B | no disponible | 25 | CC BY 4.0 | Hugging Face (espejo) |
| NVIDIA parakeet-tdt-0.6b-v3 | 0,6 B | no disponible | no disponible | no disponible | Hugging Face upstream |
| Moondream parakeet-ultra | 0,6 B | no disponible | no disponible | no disponible | Hugging Face |
| Whisper large-v3 (referencia de la categoría) | 1,55 B | ventana de 30 s de audio | 99 | MIT | Hugging Face, OpenAI |

La comparativa con Whisper large-v3 se incluye solo como referencia de la categoría ASR multilingüe; los datos de parakeet-tdt-0.6b-v3 y parakeet-ultra no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo: no arregla errores ni introduce mejoras, y no debe citarse como fuente canónica; la referencia es csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-ultra-int8.
- Licencia CC BY 4.0: exige atribución a Moondream, NVIDIA y sherpa-onnx al redistribuir o usar comercialmente; conviene revisar también las condiciones del modelo base por si hubiera requisitos adicionales.
- Alucinaciones: como todo modelo ASR, puede generar transcripciones plausibles pero incorrectas, especialmente con audio ruidoso, acentos no presentes en el entrenamiento o idiomas con poca representación.
- Cobertura de idiomas: solo 25 idiomas europeos; no cubre lenguas asiáticas ni africanas, y el español en variedades latinoamericanas puede tener un rendimiento inferior al no documentarse su composición.
- Cuantización int8: frente a los pesos en precisión original puede haber una degradación menor de WER que no se cuantifica en esta model card.
- No es un modelo de lenguaje: no tiene tool calling, razonamiento, visión ni generación de texto; debe combinarse con un LLM si se necesita comprensión semántica.
- El repositorio no incluye código de ejemplo ni configuración de sherpa-onnx; hay que acudir al repositorio original y a la documentación de sherpa-onnx para saber cómo cargar los grafos.

## Enlaces

- Repositorio del espejo: https://huggingface.co/pantinor/sherpa-onnx-nemo-parakeet-tdt-0.6b-ultra-int8
- Repositorio original (upstream): https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-ultra-int8
- Modelo base Moondream Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Catálogo Anti-Vocale: https://github.com/RisorseArtificiali/anti-vocale
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
