# siddarthan007/TinyASR-ne-en-cs-v2

## Resumen

TinyASR-ne-en-cs-v2 es un modelo de reconocimiento automático del habla (ASR) para la alternancia de idiomas nepalí-inglés (code-switching), desarrollado por el usuario siddarthan007 sobre el runtime unmodified tinyasr v10 (TZF7, commit `c2e03f2`). Emplea una arquitectura Zapformer v10 con 64,4 millones de parámetros, entrenada con auto-destilación en QAT INT4-g64, y cubre 2.080 tokens entre escritura devanagari y latina. El paquete incluye además un detector de actividad vocal (Silero VAD ONNX) y un modelo de lenguaje de respaldo 4-grama bilingüe con ponderación diaria de code-switching.

El modelo resuelve un problema práctico: transcribir audio realista de hablantes nepalíes que alternan entre nepalí e inglés, donde los ASR monolingües o bilingües mal ponderados degradan tanto el WER como la tasa de cambio de script. Según los benchmarks nativos en Rust publicados por el autor, con decodificación beam=4 alcanza 28,72 % WER en el conjunto `sailesh_cs_test`, 21,5x RT sobre 4 hilos y un tamaño de fichero comprimido de solo 35,06 MiB, lo que lo hace viable en dispositivos con recursos limitados.

La relevancia actual reside en combinar un modelo minúsculo (64,4M) pensado para ejecución local en Rust u ONNX con una licencia Apache-2.0 permisiva, y con una batería de evaluaciones detalladas de code-switching, nepalí limpio, inglés y lectura de podcast. No obstante, el repositorio registra cero descargas y cero likes en el momento de la consulta, lo que sugiere un uso todavía exploratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer v10 (familia tinyasr TZF7, commit `c2e03f2`) |
| Parametros totales | 64,4M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de ASR por tramos con VAD previo) |
| Tipos de cuantizacion | INT4-g64 (QAT con auto-destilacion); paquete `.tzf` y respaldo ONNX |
| Idiomas soportados | nepalí (ne) e inglés (en), con code-switching; salida en devanagari y latino (2.080 tokens) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tzf.gz` (debe descomprimirse a `.tzf` antes de cargar), Silero VAD `.onnx`, LM 4-grama en `.pkl.gz` |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Zapformer v10 del proyecto tinyasr. Se trata de un ASR compacto con 64,4M parámetros entrenado con QAT (quantization-aware training) en formatos INT4 con grupo de 64 y técnica de auto-destilación, lo que permite ejecutar inferencia sobre pesos cuantizados sin degradar en exceso el WER. La salida del tokenizador cubre 2.080 símbolos combinando devanagari y latino, con idioma forzado mediante el prefijo `lang.0=ne` y marcas de fin de enunciado basadas en los signos `। . ? !`.

El paquete de inferencia incluye un detector de voz (`silero_vad.onnx`, 2,10 MiB) que segmenta el audio antes de pasar a Zapformer, y un LM bilingüe 4-grama con backoff (`v2_bilingual_4gram.pkl.gz`, 22 MiB) que incorpora un sobrepeso ×3 hacia secuencias de code-switching. La entrada de audio esperada es 16 kHz mono en `f32` normalizado en `[-1,0, 1,0]`. No se describe en la documentación disponible el número de tokens de entrenamiento, la composición del corpus ni si hubo etapas de RLHF o DPO; no se dispone tampoco de información sobre mecanismos auxiliares como decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla para nepalí, inglés y tramos con alternancia de código.
- Salida multiescritura: tokens devanagari y latinos.
- Segmentación previa con Silero VAD para audio de campo con silencios y ruido.
- Decodificación con LM 4-grama bilingüe activado como postprocesado.
- Configuración: `lang.0=ne` como idioma base; signos de puntuación `। . ? !` como delimitadores de final de turno.
- Ejecución nativa en Rust con beam=4; velocidad medida de 21,5x RT sobre 4 hilos.
- Distribución en formato cuantizado INT4-g64 y respaldo ONNX para despliegue heterogéneo.

## Casos de uso

- Transcripción de podcast y entrevistas con code-switching: el modelo cubre tramos continuos de inglés y nepalí mediante el tokenizador 2.080-tokens y el LM bilingüe, lo que lo hace adecuado para contenido hablado mixto como `samafiroz_val` o `samafiroz_test`.
- Subtitulado de videos locales: con 21,5x RT sobre 4 hilos y 35 MiB de fichero, se puede integrar en un pipeline de generación de subtítulos en máquinas modestas sin necesidad de GPU dedicada.
- Atención al cliente telefónica en nepalí/inglés: la combinación de VAD y ASR permite segmentar llamadas y transcribir válvulas de servicio o derivaciones entre operadores.
- Anotación asistida de corpus de code-switching: útil para proyectos de investigación que necesitan preetiquetar audios con mezcla de devanagari y latino antes de revisión humana.
- Kioscos o aplicaciones de borde sin conexión: los pesos INT4-g64 y el paquete ONNX permiten ejecución local en un Raspberry Pi o equivalente, sin depender de internet.
- Pipeline de accesibilidad para contenidos educativos: transcripción de clases o tutoriales en nepalí con préstamos técnicos en inglés.
- Transcripción de encuestas de campo: el modelo se ha evaluado en `vaani_benchmark` (nepalí de campo), un escenario realista para estudios sociales y sanitarios con audio ruidoso.

## Benchmarks y rendimiento

Resultados publicados por el autor (nativo Rust, `ne_en_cs_v2_qat_soup.tzf`, beam=4, 4 hilos):

| Corpus | WER | CER | MER | SPER | SCR_en | EN WER | NE WER |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `sailesh_cs_test` (NE-EN CS) | 28,72 % | 17,29 % | 28,62 % | 20,96 % | 5,10 % | 31,62 % | 16,41 % |
| `samafiroz_val` (podcasts CS) | 32,97 % | 18,07 % | 33,02 % | 29,38 % | 8,31 % | 32,04 % | 26,93 % |
| `samafiroz_test` (podcasts CS) | 36,20 % | 20,96 % | 36,22 % | 33,28 % | 9,36 % | 35,81 % | 30,35 % |
| `doai_ku_eval` (NE-EN CS) | 29,42 % | 13,96 % | 24,55 % | 26,19 % | 7,34 % | 28,30 % | 16,66 % |
| `fleurs_ne` (lectura nepalí) | 31,80 % | 13,99 % | 31,79 % | no disponible | no disponible | no disponible | 27,87 % |
| `pvspeech` (nepalí limpio) | 23,40 % | 7,89 % | 23,40 % | no disponible | no disponible | no disponible | no disponible |
| `vaani_benchmark` (nepalí de campo) | 29,94 % | 12,30 % | 29,96 % | no disponible | no disponible | no disponible | 28,31 % |
| `svarah_dev` (inglés indio zero-shot) | 35,58 % | 23,83 % | 35,63 % | no disponible | 10,45 % | 30,81 % | no disponible |
| `librispeech_test` (inglés limpio) | 23,77 % | 10,11 % | 23,79 % | no disponible | 0,01 % | 21,14 % | no disponible |

## Requisitos de hardware

- VRAM estimada: el modelo INT4-g64 ocupa 35,06 MiB comprimido en `.tzf.gz` y ~39,28 MiB descomprimido; el LM 4-grama añade 22 MiB y el VAD 2,10 MiB, de modo que el conjunto cabe en menos de 200 MiB de memoria, incluyendo estado de decodificación beam=4.
- GPU recomendadas: no se documentan requisitos de GPU; con este tamaño funciona en CPU y en cualquier GPU consumer (RTX 3050, RTX 4060, RTX 4090), así como en Apple Silicon o Raspberry Pi.
- Compatibilidad consumer: sí, ampliamente; el cuello de botella probable será memoria del LM 4-grama (22 MiB comprimido) más que los pesos del propio ASR.
- Opciones de despliegue: runtime nativo Rust de tinyasr; exportación ONNX (el paquete incluye `silero_vad.onnx`); no se referencia soporte de vLLM, llama.cpp, Ollama ni TGI en la documentación disponible.
- Latencia y throughput: 21,5x RT sobre 4 hilos estimados por el autor con beam=4; no se aportan cifras de latencia por tramo.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible entre TinyASR-ne-en-cs-v2 y otros ASR nepalí-inglés de código abierto (por ejemplo, Whisper-small, MMS-ASR nepalí o modelos IndicWav2Vec). Los benchmarks propios del autor son la única referencia publicada.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| TinyASR-ne-en-cs-v2 | 64,4M | no disponible | Apache-2.0 | `.tzf.gz`, ONNX, LM 4-grama |
| Alternativas nepalí-inglés | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo requiere descomprimir `.tzf.gz` a `.tzf` antes de cargarlo; la documentación remarca este paso como obligatorio.
- Las solicitudes deben declarar explícitamente `lang.0=ne` y audio 16 kHz mono en `f32` normalizado; otros formatos pueden provocar fallos silenciosos.
- El WER en tramos puramente ingleses es elevado (30-35 % en `samafiroz_test` y `svarah_dev`), por lo que no sustituye a un ASR inglés dedicado.
- El WER en nepalí de campo o podcasts sube hasta el 30-36 %, y la tasa de code-switching correcta cae a 5-9 % en inglés según el corpus.
- El LM 4-grama bilingüe está sobreponderado ×3 hacia code-switching; puede sesgar transcripciones hacia alternancias que no estaban presentes.
- No se documenta sesgo de género, etnia o dialecto ni evaluación demográfica.
- Licencia Apache-2.0 permite uso comercial y modificación; se recomienda conservar la atribución y el aviso de cambios.
- Al ser un modelo con 0 descargas y 0 likes en el repositorio, no hay evidencia comunitaria de estabilidad en producción; se recomienda validación propia antes de desplegar.
- No se dispone de información sobre comportamiento ante audio largo, musical o con SNR muy bajo más allá del `vaani_benchmark`.

## Enlaces

- Hugging Face: https://huggingface.co/siddarthan007/TinyASR-ne-en-cs-v2
- Repositorio tinyasr: https://github.com/dkaraush/tinyasr
- Commit de referencia: `c2e03f2`
- Model card y ficha del recurso: https://huggingface.co/siddarthan007/TinyASR-ne-en-cs-v2/blob/main/README.md
