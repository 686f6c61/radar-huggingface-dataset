# tecxmate/VoiceTecx-models

## Resumen

VoiceTecx-models es un repositorio de modelos de reconocimiento automático del habla (ASR) empaquetados en formato ggml para whisper.cpp, mantenido por el usuario tecxmate. No contiene pesos entrenados desde cero: reúne conversiones y cuantizaciones de cuatro modelos base distintos (Breeze-ASR-25 y Breeze-ASR-26 de MediaTek Research, PhoWhisper-large de VinAI y Whisper large-v3-turbo de OpenAI) destinados a la app privada de asistencia y dictado offline SkyTecx para Macs con Apple silicon.

El interés del repositorio es práctico: ofrece artefactos listos para ejecutar en local con whisper.cpp, verificables mediante sha256, con tamaños que van de los 474 MB del large-v3-turbo en q4_k a los 1,66 GB de los Breeze en q8_0. Cubre chino mandarín de Taiwán, mezcla mandarín-inglés, taichino (台語) transcrito en caracteres mandarines y vietnamita, además de inglés.

Al tratarse de un agregador de conversiones, los méritos técnicos pertenecen a los modelos originales; el valor añadido aquí está en la distribución en ggml, las cuantizaciones k-quant y las comprobaciones de integridad que el propio autor documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer tipo Whisper (todos los modelos base) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | q8_0, q6_k, q5_k, q5_0, q4_k (formato ggml) |
| Idiomas soportados | Zh (mandarin de Taiwan y transcrito), en, nan (台語 escrito en caracteres mandarines), vi |
| Licencia | Apache-2.0 (Breeze-ASR-25/26), MIT (Whisper large-v3-turbo), BSD 3-Clause (PhoWhisper-large); agregado etiquetado como apache-2.0-mit-and-bsd-3-clause |
| Formato de pesos | ggml (binarios para whisper.cpp) |
| Tamano del repositorio | 8,5 GB |

Detalle por archivo:

| Archivo | Origen | Formato | Tamano (bytes) |
|---|---|---|---|
| `ggml-breeze-asr-25-q8_0.bin` | Breeze-ASR-25 (fp16 `.pt`) | ggml q8_0 | 1.656.129.691 |
| `ggml-breeze-asr-25-q6_k.bin` | Breeze-ASR-25 rev. `cffe7ccb` | ggml q6_k | 1.284.518.758 |
| `ggml-breeze-asr-25-q5_0.bin` | Breeze-ASR-25 rev. `cffe7ccb` | ggml q5_0 | 1.080.732.108 |
| `ggml-breeze-asr-26-q5_k.bin` | Breeze-ASR-26 (fp16 ggml) | ggml q5_k | 1.080.732.108 |
| `ggml-breeze-asr-26-q8_0.bin` | Breeze-ASR-26 (mismo fp16) | ggml q8_0 | 1.656.129.708 |
| `ggml-phowhisper-large-q6_k.bin` | PhoWhisper-large (`pytorch_model.bin`) | ggml q6_k | 1.284.518.758 |
| `ggml-large-v3-turbo-q4_k.bin` | Whisper large-v3-turbo via `ggml-large-v3-turbo.bin` de ggerganov | ggml q4_k | 473.992.235 |

## Arquitectura y entrenamiento

Todos los archivos derivan de la familia Whisper: un transformer encoder-decoder que recibe espectrogramas mel de 30 segundos y emite tokens de texto con tokens especiales de inicio, fin y timestamps. Breeze-ASR-25 y Breeze-ASR-26 son ajustes finos de MediaTek Research orientados a mandarín de Taiwán; Breeze-ASR-26, desarrollado junto al NYCU Speech AI Research Center (arXiv 2603.19259), añade reconocimiento de 台語 transcrito en caracteres mandarines. PhoWhisper-large es un ajuste fino de VinAI para vietnamita. Whisper large-v3-turbo es la variante destilada de OpenAI con menos capas de decoder y una latencia menor.

Este repositorio no ha reentrenado ni modificado los pesos: cada binario es una conversión de formato a ggml mediante los scripts de whisper.cpp (`convert-pt-to-ggml.py` o `convert-h5-to-ggml.py`, a fp16) seguida de cuantización con `whisper-quantize`. Los k-quants (q4_k, q5_k, q6_k) pueden variar según la CPU con la que se generen, por lo que el autor publica el sha256 del archivo finalmente subido. No hay datos sobre corpus de entrenamiento, número de tokens ni técnicas de alineamiento (RLHF/DPO), al ser modelos heredados.

## Capacidades

- Transcripción de audio a texto en mandarín de Taiwán, inglés, mezcla mandarín-inglés y vietnamita, según el archivo elegido.
- Reconocimiento de 台語 con salida en caracteres mandarines mediante Breeze-ASR-26, ejecutado con `-l zh` y sin prompt.
- Selección de idioma y detección automática de idioma mediante las banderas `-l` de whisper.cpp.
- Emisión de timestamps opcional en whisper.cpp (desaconsejada en PhoWhisper).
- Ejecución completamente offline en Apple silicon con whisper.cpp y servidor HTTP opcional con `whisper-server`.
- Control de integridad mediante sha256 por archivo.
- No soporta visión, audio generation, tool calling, agentes ni razonamiento multi-paso: es exclusivamente ASR.

## Casos de uso

- Dictado offline en Macs con Apple silicon: SkyTecx selecciona el binario según el idioma escogido y ejecuta whisper.cpp en local, sin enviar audio a servidores.
- Transcripción de reuniones en vietnamita: con PhoWhisper-large en q6_k y `whisper-server -nt` se obtienen transcripciones con unos 6,8 errores de palabra por 100, frente a 14,2 de Whisper large-v3-turbo en la misma evaluación.
- Subtitulado de vídeo en mandarín de Taiwán: Breeze-ASR-25 en q8_0 cubre habla taiwanesa y mezcla mandarín-inglés con calidad de cuantización casi completa.
- Archivo y transcripción de 台語: Breeze-ASR-26 en q5_k permite digitalizar grabaciones en taichino con salida en caracteres mandarines y 34,7 % de caracteres erróneos frente a una referencia escrita.
- Asistente de voz con privacidad por diseño: cada descarga se valida contra su sha256 y la inferencia queda en el equipo, útil en entornos regulados.
- Prototipado rápido con whisper.cpp en Linux y macOS: los binarios ggml funcionan directamente con el CLI y la API C de whisper.cpp, sin necesidad de exportar a otro formato.
- Evaluación comparativa de ASR multilingüe: el repositorio concentra variantes cuantizadas de cuatro modelos que se pueden medir en el mismo entorno.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evalúan los modelos base en su cuantización indicada; no son benchmarks estándar como MMLU o HumanEval):

| Modelo / archivo | Evaluación | Resultado |
|---|---|---|
| Breeze-ASR-26 q5_k | 150 clips Common Voice nan-tw (70 hablantes) | 34,7 % de caracteres erróneos frente a referencia en mandarín |
| Breeze-ASR-26 q8_0 | 150 clips Common Voice nan-tw (70 hablantes) | 36,0 % de caracteres erróneos frente a referencia en mandarín |
| PhoWhisper-large q6_k | 201 clips Common Voice vietnamita (67 hablantes) | 6,8 errores de palabra por 100 |
| Whisper large-v3-turbo | 201 clips Common Voice vietnamita (67 hablantes) | 14,2 errores de palabra por 100 |

No se han publicado resultados de benchmarks estándar (WER por conjunto, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: aproximadamente 1,7 GB para Breeze q8_0, 1,3 GB para Breeze q6_k y PhoWhisper q6_k, 1,1 GB para Breeze q5_0 y q5_k, y 0,5 GB para large-v3-turbo q4_k; hay que añadir los buffers de cómputo de whisper.cpp.
- Cabe en Macs con Apple silicon (destino principal de SkyTecx) y en GPUs de consumo tipo RTX 4090 o superiores con amplio margen.
- Recomendación por GPU: una A100 o H100 no aporta ventaja frente a hardware menor para esta carga; en tarjetas consumer, cualquier GPU con 2-4 GB de VRAM libre es suficiente.
- Despliegue: whisper.cpp (CLI y `whisper-server`), SkyTecx en macOS. No se ofrecen safetensors, GGUF ni checkpoints para vLLM, TGI o Ollama en este repositorio; habría que recurrir a los modelos base originales.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato en este repo | Tamano del archivo | Idiomas | Licencia | Procedencia |
|---|---|---|---|---|---|
| Breeze-ASR-25 q8_0 | ggml | 1,66 GB | zh-tw, en | Apache-2.0 | MediaTek Research |
| Breeze-ASR-26 q8_0 | ggml | 1,66 GB | zh-tw, nan, en | Apache-2.0 | MediaTek Research y NYCU |
| PhoWhisper-large q6_k | ggml | 1,28 GB | vi | BSD 3-Clause | VinAI |
| Whisper large-v3-turbo q4_k | ggml | 0,47 GB | multilingüe general | MIT | OpenAI |

Frente a opciones como faster-whisper o los checkpoints safetensors originales, este repositorio no añade mejoras de precisión: solo redistribuye conversiones ggml con hashes verificables. La diferencia de tamaño entre variantes viene de la cuantización, no de cambios de arquitectura.

## Limitaciones y advertencias

- No hay pesos entrenados ni ajustados aquí: la calidad reproduce exactamente la de los modelos base en su cuantización.
- Los k-quants pueden variar entre CPUs; el autor recomienda comprobar el sha256 del archivo descargado, porque el de la card es el del fichero subido.
- PhoWhisper fue ajustado sin tokens de timestamp: si se le pasan, "pierde o inventa el inicio de la frase"; debe ejecutarse con `-nt`.
- Breeze-ASR-26 necesita `-l zh` y ningún prompt para transcribir 台語; otros ajustes degradan el resultado.
- Los porcentajes de caracteres erróneos de Breeze-ASR-26 (34,7-36,0 %) son altos y provienen de 150 clips; la referencia para esa tarea es limitada.
- No hay documentación sobre sesgos, alucinación en audio con ruido extremo ni limitaciones de duración distintas a la ventana estándar de 30 s de Whisper.
- Licencias distintas por archivo: hay que respetar Apache-2.0 (Breeze), MIT (Whisper) y BSD 3-Clause (PhoWhisper) al redistribuirlos; el nombre de VinAI no puede usarse como respaldo.
- El repositorio es de un autor independiente, sin descargas ni likes; no hay garantía de mantenimiento ni trazabilidad más allá de los hashes.
- Los metadatos de idioma mezclan zh, en, nan y vi; un archivo concreto solo cubre su idioma nativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tecxmate/VoiceTecx-models
- MediaTek-Research/Breeze-ASR-25: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- MediaTek-Research/Breeze-ASR-26: https://huggingface.co/MediaTek-Research/Breeze-ASR-26
- vinai/PhoWhisper-large: https://huggingface.co/vinai/PhoWhisper-large
- openai/whisper-large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- ggerganov/whisper.cpp (binarios): https://huggingface.co/ggerganov/whisper.cpp
- Paper citado para Breeze-ASR-26: arXiv 2603.19259 (referenciado en la model card)
