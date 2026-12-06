# w732857315/nncoss-Qwen3-ASR-0.6B

## Resumen

nncoss-Qwen3-ASR-0.6B es un paquete de inferencia del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-0.6B, empaquetado por el desarrollador w732857315 para el motor nncoss, un runtime escrito en Rust que ejecuta el modelo íntegramente en CPU sin dependencias de Python. El paquete contiene el codificador de audio en tensores BF16 originales y el decodificador de texto de 28 capas preconvertido a INT8 con cuantización de bloques Q8_0, todo en un único fichero `.nncoss` de 1.048.001.152 bytes.

El modelo subyacente es un sistema ASR de 0.6 mil millones de parámetros desarrollado por el equipo Qwen (Alibaba), con soporte para chino e inglés. La aportación de este repositorio no es un reentrenamiento ni un fine-tuning de capacidades, sino un artefacto de despliegue optimizado: reduce el tiempo de carga de aproximadamente 6,4 s a 2,5 s y mantiene una salida byte a byte idéntica a la del directorio original de Hugging Face, incluidas las características mel, las salidas del codificador, los logits por paso y los tokens generados.

Su relevancia práctica radica en que permite ejecutar ASR de calidad en hardware de consumo sin GPU, con un consumo de memoria pico de aproximadamente 1,6 GB y una tasa de tiempo real de aproximadamente 0,2 sobre un Intel i7-9750H a 12 hilos. Es un caso de uso claro de despliegue edge y de integración de dictado por voz en aplicaciones de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR: codificador de audio + decodificador de texto transformer de 28 capas) |
| Parametros totales | 0,6 mil millones (aproximado, segun nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | decodificador de texto INT8 (Q8_0 por bloques); codificador de audio BF16 sin cuantizar |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.nncoss` (paquete propietario del motor nncoss); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El repositorio no documenta el proceso de entrenamiento del modelo base, que corresponde a Qwen/Qwen3-ASR-0.6B en la revision `5eb144179a02acc5e5ba31e748d22b0cf3e303b0`. La arquitectura es la de un sistema ASR compuesto por un codificador de audio y un decodificador de texto de 28 capas; el paquete conserva el codificador en BF16 y almacena el decodificador preconvertido a INT8 con cuantización Q8_0 por bloques. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica relevante está en el empaquetado: el fichero `.nncoss` contiene únicamente los tensores y ficheros de configuración y tokenizador que el motor lee realmente durante la carga, lo que elimina el coste de parsear un directorio completo de Hugging Face. El proceso es reproducible de forma determinista: regenerar el paquete desde el mismo directorio del modelo base produce un fichero byte a byte idéntico. El motor nncoss está escrito en Rust y no requiere Python en tiempo de ejecución.

## Capacidades

- Reconocimiento automático del habla en chino e inglés a partir de ficheros de audio.
- Lectura directa de WAV; conversión de MP3, M4A, FLAC y otros formatos mediante ffmpeg o afconvert en macOS.
- Selección explícita de idioma mediante el parámetro `--language` y listado de idiomas disponibles con `--list`.
- Soporte de contexto léxico mediante `--context` para sesgar el reconocimiento hacia términos concretos (por ejemplo, nombres propios).
- Integración en interfaces de chat con entrada por voz mediante `nncoss chat --listen`.
- Salida de texto determinista y equivalente a la del modelo original.
- No implementa marcas de tiempo: el componente ForcedAligner no está incluido.
- No implementa tool calling, function calling, razonamiento multi-paso ni otras capacidades de agente.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: el paquete se integra en el motor nncoss y permite transcribir grabaciones en CPU sin GPU, con 1,7 s para un audio chino de 8,8 s en un i7-9750H, lo que lo hace adecuado para entrada de texto en tiempo casi real.
- Asistentes conversacionales locales: el comando `nncoss chat --listen` usa el modelo como capa de entrada de voz, de modo que un asistente de chat puede recibir preguntas habladas y responder por texto sin depender de servicios en la nube.
- Transcripción de reuniones y notas de voz en equipos sin acelerador: la tasa de tiempo real de aproximadamente 0,2 permite procesar varios minutos de audio en decenas de segundos en portátiles convencionales.
- Procesamiento por lotes en servidores de CPU: al no requerir Python ni GPU, el binario de nncoss puede desplegarse en contenedores ligeros y ejecutar colas de transcripción con un consumo pico de memoria de aproximadamente 1,6 GB por proceso.
- Reconocimiento con vocabulario específico de dominio: el parámetro `--context` permite sesgar la decodificación hacia términos técnicos, marcas o nombres propios, útil en transcripción de dominios especializados en chino o inglés.
- Aplicaciones de accesibilidad: transcripción de voz a texto en tiempo real para usuarios con movilidad reducida, ejecutable en hardware de gama media sin conexión a internet.
- Integración en pipelines de datos: conversión de archivos de audio a texto en flujos ETL, con formatos de entrada variados resueltos mediante ffmpeg antes de la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER, MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento medidos son los siguientes:

| Metrica | Valor medido |
|---|---|
| Tiempo de carga desde el paquete | ~2,5 s (frente a ~6,4 s desde el directorio de Hugging Face) |
| Memoria pico | ~1,6 GB |
| Audio chino de 8,8 s | 1,7 s de inferencia |
| Audio ingles de 5,0 s | 1,1 s de inferencia |
| Tasa de tiempo real | ~0,2 |
| Hardware de medida | Intel i7-9750H, 12 hilos, solo CPU |

## Requisitos de hardware

- VRAM: no aplica; el motor nncoss solo ejecuta en CPU y no implementa backend GPU ni WASM.
- Memoria RAM: aproximadamente 1,6 GB de pico durante la inferencia, según la medición del autor.
- CPU: se ha validado en un Intel i7-9750H con 12 hilos; no se documentan requisitos mínimos ni conjuntos de instrucciones SIMD necesarios.
- GPU: no soportadas en la versión actual del motor.
- Despliegue: exclusivamente mediante el binario `nncoss` (compilado con `cargo build --release -p nncoss-cli`), que requiere una versión del 2026-12-05 o posterior para leer el formato `.nncoss`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de 1,7 s para 8,8 s de audio y de 1,1 s para 5,0 s de audio en el hardware de referencia; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible. La comparación estructural es la siguiente:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| nncoss-Qwen3-ASR-0.6B | ~0,6 B | no disponible | zh, en | Apache 2.0 | `.nncoss` (INT8 + BF16) |
| Qwen/Qwen3-ASR-0.6B | ~0,6 B | no disponible | zh, en | Apache 2.0 | safetensors (directorio HF) |
| Whisper small (referencia) | 0,244 B | 30 s de audio | multilingue | MIT | safetensors, GGUF, etc. |
| Whisper medium (referencia) | 0,769 B | 30 s de audio | multilingue | MIT | safetensors, GGUF, etc. |

La comparación con las variantes de Whisper es orientativa por tamaño y tarea; no se han contrastado cifras de precisión entre ambos sistemas en la información disponible.

## Limitaciones y advertencias

- Solo se ejecuta en CPU; no hay backend GPU ni WASM implementado en el motor nncoss.
- No implementa el componente ForcedAligner, por lo que no genera marcas de tiempo alineadas con el audio.
- Requiere una versión de nncoss del 2026-12-05 o posterior; versiones anteriores no pueden leer el formato `.nncoss`.
- El paquete no incluye ficheros como `README.md` ni otros artefactos del repositorio original, solo lo que el motor lee al cargar.
- Cobertura lingüística limitada a chino e inglés; no se documenta soporte de otros idiomas.
- No se han publicado evaluaciones de sesgo, robustez ante ruido, acentos o audio de baja calidad en la información disponible.
- Riesgo de alucinación y de errores de transcripción inherente a los sistemas ASR; no se proporcionan tasas de error de palabras (WER) que permitan acotarlo.
- La licencia Apache 2.0 del paquete se hereda del modelo base; se debe conservar el aviso de licencia original en redistribuciones.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de los resultados reportados por el autor.

## Enlaces

- Repositorio del paquete: https://huggingface.co/w732857315/nncoss-Qwen3-ASR-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Motor nncoss: https://github.com/732857315/nncoss
- Documentación del formato `.nncoss`: https://github.com/732857315/nncoss/blob/main/docs/format.md
