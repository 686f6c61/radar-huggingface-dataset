# Xylolabs/whisper-large-v3-turbo-Tenstorrent-Tensix

## Resumen

`Xylolabs/whisper-large-v3-turbo-Tenstorrent-Tensix` es una exportación cuantizada de `openai/whisper-large-v3-turbo` preparada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Blackhole y Wormhole). El modelo mantiene la tarea de reconocimiento automático de voz (ASR) del original, pero reorganiza los pesos en tiles nativos de TT-NN y los comprime con formatos de bloque de coma flotante (`bfloat4_b` y `bfloat8_b`), lo que reduce el tamaño del repositorio a 1,4 GB frente a los aproximadamente 1,6 GB en FP16 del modelo base.

La relevancia de esta ficha radica en que permite ejecutar Whisper large-v3-turbo sobre hardware de inferencia no convencional (aceleradores Tensix) con tasas de tiempo real muy por encima de lo necesario para transcripción en directo: RTF de 0,020 en modo trazado con kernels precompilados, es decir, unas 50 veces más rápido que tiempo real. Se distribuye en dos variantes (`bfp4-packed` y `bfp8-packed`) con licencia MIT, la misma que el modelo original.

No se trata de un modelo nuevo entrenado desde cero, sino de una adaptación de despliegue: la arquitectura, el tokenizador y el comportamiento lingüístico provienen íntegramente de Whisper large-v3-turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), con pesos empaquetados en tiles Tensix |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base Whisper large-v3-turbo tiene 809 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos (caracteristica del modelo base Whisper) |
| Tipos de cuantizacion | `bfloat4_b` (encoder FFN en `bfp4-packed`), `bfloat8_b` (encoder attn y decoder attn/FFN), `bf16` (LM head y normas) |
| Idiomas soportados | No disponibles en la informacion proporcionada (el modelo base es multilingue) |
| Licencia | MIT |
| Formato de pesos | Tiles TT-NN Tensix (`tensix_pack.json`, `quant4.json`), empaquetados en safetensors; se desempaquetan a `bf16` con `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper large-v3-turbo: un encoder convolucional seguido de bloques transformer que procesan espectrogramas de audio de 30 segundos, y un decoder autorregresivo que genera tokens de texto. La innovación de esta exportación no está en el entrenamiento, sino en la representación de los pesos: las matrices cuantizadas se almacenan como tiles nativos de Tensix (`tensix_pack.json` y `quant4.json`) y se desempaquetan a `bf16` mediante la librería `tensix_bfp.packed` del proyecto `tensix-bfp-gptq`.

La variante `bfp4-packed` aplica cuantización GPTQ de 4 bits en bloque (`bfloat4_b`) únicamente a las capas FFN del encoder, mientras que las atenciones del encoder y las atenciones/FFN del decoder permanecen en `bfloat8_b`, y la LM head y las normas en `bf16`. La calibración GPTQ se realizó con 17 clips de desarrollo del dataset FLEURS (licencia CC BY 4.0). La variante `bfp8-packed` mantiene todo en `bfloat8_b` salvo LM head y normas en `bf16`. No se especifica en la información disponible si hubo entrenamiento adicional, destilación o ajuste fino más allá de la cuantización.

## Capacidades

- Reconocimiento automático de voz (ASR) con el pipeline `automatic-speech-recognition`.
- Detección automática de idioma por ventana de 30 segundos si se omite el parámetro `--language`.
- Transcripción con marca de tiempo y segmentación por ventanas, heredadas del modelo base Whisper.
- Soporte multilingüe (heredado del modelo base; la lista concreta de idiomas no figura en la información proporcionada).
- Ejecución sobre NPU Tensix mediante `tensix-runner` (versión `e4361257` o posterior).
- Modo de inferencia con kernels trazados (`--kernels`) para reducir el RTF.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento extendido; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción en tiempo real de reuniones y llamadas: con un RTF de 0,020 en modo trazado sobre una Blackhole p300c, el modelo procesa audio mucho más rápido que tiempo real, lo que permite transcripción en directo con margen de sobra para tareas posteriores (diarización, resumen).
- Subtitulado automático de vídeo: la detección de idioma por ventana de 30 segundos y la salida con marcas de tiempo lo hacen adecuado para pipelines de generación de subtítulos en múltiples idiomas.
- Procesamiento por lotes de archivos de audio en servidores con aceleradores Tenstorrent: la variante `bfp8-packed` reduce el tiempo de carga a 4,2 s y mantiene un WER de 1,38 % en LibriSpeech `test-clean`, útil para granjas de transcripción.
- Despliegue en entornos de bajo consumo energético: el consumo medido es de 41,7 W (bfp4) y 43,7 W (bfp8) por chip, lo que permite integrar transcripción en dispositivos o nodos con presupuesto térmico y eléctrico limitado.
- Investigación en cuantización de bloques flotantes: el repositorio sirve como referencia reproducible de cuantización GPTQ a `bfloat4_b`/`bfloat8_b` con calibración FLEURS y evaluación LibriSpeech.
- Integración en pipelines de accesibilidad (transcripción de contenido audiovisual para personas con discapacidad auditiva) ejecutados sobre hardware Tensix en lugar de GPU convencionales.
- Evaluación comparativa de precisión frente a velocidad: al ofrecer dos variantes con distinto compromiso (1,48 % vs 1,38 % WER y 0,0266 vs 0,0239 RTF en modo eager), permite elegir el punto de operación según el caso.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre una Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`), con 40 clips de LibriSpeech `test-clean` (362,0 s de audio) usando `tensix-runner transcribe`:

| Variante | RTF eager | WER LibriSpeech | RTF trazado `--kernels` | Consumo del chip | Tiempo de carga (s) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 0,0266 | 1,48 % | 0,0200 | 41,7 W | 6,6 |
| `bfp8-packed/` | 0,0239 | 1,38 % | 0,0209 | 43,7 W | 4,2 |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni mediciones de WER multilingüe.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c y, por los tags, Wormhole). No es ejecutable directamente en GPU o CPU sin reconversión de pesos.
- VRAM/memoria del dispositivo: no se indica explícitamente; el repositorio ocupa 1,4 GB en disco y cada variante pesa 691,20 MiB (`bfp4-packed`) y 891,20 MiB (`bfp8-packed`), por lo que el requisito de memoria del acelerador es del orden de 1 GB más overhead de runtime.
- GPU recomendadas: no aplica; el modelo está empaquetado para Tensix, no para CUDA/ROCm.
- Cabe en GPU de consumo: no, al no estar en formato compatible con GPU (safetensors con tiles TT-NN y JSON de cuantización propietarios).
- Opciones de despliegue: `tensix-runner` (`e4361257` o posterior) con el comando `tensix-runner transcribe`; descarga vía `hf download`. No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,020–0,0266 según variante y modo, lo que equivale a procesar 362 s de audio en aproximadamente 7,2–9,6 s (eager) o 7,2–7,6 s (trazado). Consumo de 41,7–43,7 W por chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/whisper-large-v3-turbo-Tenstorrent-Tensix` (`bfp4`) | No disponible (base 809 M) | Ventanas de 30 s | WER 1,48 % LibriSpeech test-clean; RTF 0,020 | MIT | Hugging Face, solo Tensix |
| `Xylolabs/whisper-large-v3-turbo-Tenstorrent-Tensix` (`bfp8`) | No disponible (base 809 M) | Ventanas de 30 s | WER 1,38 % LibriSpeech test-clean; RTF 0,0209 | MIT | Hugging Face, solo Tensix |
| `openai/whisper-large-v3-turbo` (base, FP16) | 809 M | Ventanas de 30 s | No disponible en la información proporcionada | MIT | Hugging Face, ejecutable en GPU/CPU |
| Otras alternativas ASR (p. ej. Whisper large-v3, distil-whisper) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a las dos variantes del propio repositorio y al modelo base, ya que la información proporcionada no incluye datos de benchmarks de modelos alternativos.

## Limitaciones y advertencias

- Dependencia exclusiva de hardware Tenstorrent Tensix: los pesos no son directamente utilizables en GPU NVIDIA/AMD ni en CPU sin una reconversión no documentada.
- Requiere `tensix-runner` en versión `e4361257` o posterior; versiones anteriores no cargarán los tiles.
- La cuantización `bfloat4_b` introduce una pérdida de precisión medible (WER 1,48 % frente a 1,38 % en `bfp8`), por lo que en aplicaciones sensibles a errores de transcripción conviene la variante `bfp8-packed`.
- La calibración GPTQ de `bfp4-packed` se hizo con solo 17 clips de FLEURS, lo que puede sesgar el comportamiento hacia las características acústicas y lingüísticas de ese conjunto.
- No se proporciona la lista de idiomas soportados en la información disponible; aunque el modelo base es multilingüe, no hay mediciones de WER por idioma en esta exportación.
- El modelo base Whisper tiene ventanas de 30 segundos y puede alucinar texto en silencios o audio de baja calidad; esta limitación se hereda.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia MIT: permite uso comercial, pero el usuario debe conservar el aviso de licencia y el archivo `NOTICE` con los cambios respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo (revisión `41f01f3fe87f28c78e2fbf8b568835947dd65ed9`)
- Runtime de inferencia: https://github.com/XylolabsInc/tensix-runner
- Librería de cuantización y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Dataset de calibración: https://huggingface.co/datasets/google/fleurs
