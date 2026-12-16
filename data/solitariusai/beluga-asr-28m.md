# solitariusai/beluga-asr-28m

## Resumen

Beluga ASR 28M es un modelo de reconocimiento automático del habla (ASR) en tailandés desarrollado por solitariusai, diseñado específicamente para transcripción en streaming sobre CPU. El modelo emplea una arquitectura Conformer causal de 28,36 millones de parámetros con cabeza CTC, y se distribuye como un archivo Python ejecutable (`.pyz`) que empaqueta el frontend de audio, los pesos acústicos en Safetensors, el tokenizador, un modelo de lenguaje de caracteres en tailandés y el decodificador de streaming.

Su relevancia radica en que ofrece transcripción offline de voz en tailandés sin necesidad de GPU, con soporte nativo de audio por bloques (streaming) y un decodificador que combina búsqueda por haz CTC con un modelo de lenguaje de caracteres de orden 6. El modelo está orientado exclusivamente al idioma tailandés (`th`) y su licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer causal con cabeza CTC |
| Parametros totales | 28,36 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming por bloques) |
| Tipos de cuantizacion | no disponible (pesos acusticos en Safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | Tailandes (`th`) |
| Licencia | no disponible |
| Formato de pesos | Safetensors (empaquetados dentro de un archivo `.pyz`) |

## Arquitectura y entrenamiento

El modelo es un Conformer causal de 28,36 millones de parámetros con cabeza de Connectionist Temporal Classification (CTC). La naturaleza causal del Conformer permite la inferencia en streaming, procesando el audio por bloques y emitiendo texto parcial conforme llegan las muestras. El pipeline incluye un frontend de audio que decodifica WAV y FLAC, mezcla a mono y remuestrea a 16 kHz automáticamente.

El decodificador por defecto combina búsqueda por haz CTC con un modelo de lenguaje de caracteres de orden 6 (6-gram). El modelo acústico se entrenó con voz en tailandés procedente de GigaSpeech 2. El modelo de lenguaje de caracteres se construyó a partir de recuentos normalizados, filtrados y podados derivados de Thai Wikipedia (vía PyThaiNLP, CC BY-SA 3.0) y de Google FLEURS (CC BY 4.0). Los recuentos de caracteres derivados se distribuyen bajo CC BY-SA 3.0. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en tailandés, con transcripción offline.
- Inferencia en streaming: procesa audio por bloques (por ejemplo, bloques de 320 muestras a 16 kHz) y devuelve texto parcial conforme llega el audio.
- Decodificación CTC con búsqueda por haz y modelo de lenguaje de caracteres 6-gram; opción de decodificación greedy (`--greedy` o `use_lm=False`).
- Entrada de audio flexible: archivos WAV y FLAC (mezcla a mono y remuestreo a 16 kHz automáticos) o arrays NumPy / tensores PyTorch en coma flotante mono a 16 kHz con valores en el rango −1 a 1.
- API Python propia (`beluga_asr.pipeline`) y ejecución directa del archivo `.pyz` desde línea de comandos.
- Salida en texto plano o JSON (`--json`).
- Control del número de hilos de CPU (`--threads`).
- No se mencionan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción offline en dispositivos sin GPU: el modelo está diseñado para ejecutarse en CPU, lo que permite desplegarlo en portátiles, servidores sin acelerador o entornos embebidos para transcribir grabaciones en tailandés sin depender de servicios en la nube.
- Subtitulado y transcripción de reuniones en tailandés: el modo streaming permite emitir texto parcial mientras se captura el audio, adecuado para actas o subtítulos en directo con latencia controlada por el tamaño de bloque.
- Procesamiento por lotes de archivos de audio: la CLI acepta WAV y FLAC, mezcla a mono y remuestrea a 16 kHz, lo que simplifica pipelines de transcripción masiva de grabaciones con `--json` para integrar la salida en bases de datos.
- Integración en aplicaciones Python: la API `beluga_asr.pipeline` permite invocar la transcripción desde código con arrays NumPy o tensores PyTorch, facilitando su inclusión en servicios de atención al cliente o herramientas internas que ya manejan audio en memoria.
- Transcripción en entornos con requisitos de privacidad: al ejecutarse completamente offline tras descargar el archivo `.pyz`, el audio no sale del equipo, lo que encaja en escenarios con datos sensibles que no pueden enviarse a APIs externas.
- Prototipado rápido de ASR en tailandés: el empaquetado único (frontend, pesos, tokenizador, LM y decodificador) reduce la fricción de despliegue, útil para evaluar la calidad de transcripción antes de invertir en infraestructura mayor.
- Investigación en ASR de bajo consumo: con 28,36 M de parámetros y decodificación CTC, sirve como base para experimentos de ajuste fino o comparación de decodificadores (haz con LM frente a greedy) en tailandés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma directa; el modelo está orientado a CPU. Con 28,36 M de parámetros, el peso en memoria es del orden de decenas de megabytes en coma flotante de 32 bits, aunque el autor no especifica el consumo exacto.
- GPU recomendadas: no se indican; el diseño objetivo es CPU. No obstante, al usar PyTorch (`torch>=2.3`), podría ejecutarse en GPU si el entorno lo permite, aunque no está documentado.
- Cabe en consumer GPU: sí, por tamaño (28,36 M de parámetros), aunque el caso de uso declarado es CPU.
- Opciones de despliegue: ejecución directa del archivo `beluga-asr-28m.pyz` con Python 3.10 o superior, o importación de `beluga_asr.pipeline` desde Python. Dependencias: `torch>=2.3`, `numpy`, `scipy`, `soundfile`, `safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor permite ajustar el número de hilos de CPU con `--threads`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, se trata de un modelo ASR específico de tailandés, de tamaño pequeño (28,36 M de parámetros), orientado a CPU y streaming, con licencia no especificada; cualquier comparación con otros sistemas ASR en tailandés requeriría datos que no están disponibles.

## Limitaciones y advertencias

- El modelo está orientado exclusivamente al tailandés; no se documenta soporte para otros idiomas.
- El autor advierte explícitamente de revisar nombres, números, palabras extranjeras y frases con cambio de código (code-switching) antes de confiar en la transcripción.
- La licencia no está disponible en la información proporcionada, lo que impide confirmar si se permite el uso comercial; debe verificarse antes de desplegarlo en producción.
- El modelo de lenguaje de caracteres deriva de Thai Wikipedia (CC BY-SA 3.0) y Google FLEURS (CC BY 4.0); los recuentos derivados se distribuyen bajo CC BY-SA 3.0, lo que puede imponer obligaciones de atribución y compartir-al-igual.
- No se han publicado benchmarks, por lo que no hay métricas objetivas de precisión (WER/CER) que respalden el rendimiento.
- Riesgo de alucinación en nombres propios, cifras y términos extranjeros, según la advertencia del propio autor.
- El modelo se distribuye como un archivo `.pyz` ejecutable; conviene verificar su integridad con el SHA-256 publicado (`ed78ec3c695fdc4ecb1d12bef2f036eba751c9b82b03fed1cae037df46482ae2`) antes de ejecutarlo.
- No se documentan sesgos específicos más allá de los inherentes a los datos de entrenamiento (GigaSpeech 2, Wikipedia y FLEURS).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/solitariusai/beluga-asr-28m
- Archivo ejecutable: https://huggingface.co/solitariusai/beluga-asr-28m/resolve/main/beluga-asr-28m.pyz
- Dataset GigaSpeech 2: https://huggingface.co/datasets/speechcolab/gigaspeech2
- Dataset Thai Wikipedia (PyThaiNLP): https://huggingface.co/datasets/pythainlp/thai-wiki-dataset-v3
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
