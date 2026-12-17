# Xylolabs/whisper-large-v3-Tenstorrent-Tensix

## Resumen

Whisper large-v3 Tenstorrent Tensix es una exportación cuantizada del modelo de reconocimiento automático de voz openai/whisper-large-v3, preparada por Xylolabs para aceleradores Tenstorrent Tensix (NPUs Blackhole y Wormhole). El modelo mantiene la arquitectura encoder-decoder transformer original de Whisper large-v3, pero sus pesos se almacenan en formato de bloque de coma flotante (block-floating-point, BFP) empaquetado en tiles Tensix, con cuantización `bfloat4_b` y `bfloat8_b`, lo que reduce el espacio en disco a 1,4-1,6 GiB frente a los aproximadamente 3 GB del modelo base en FP16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de reconocimiento de voz de gran calidad (WER del 1,16 % en LibriSpeech test-clean) sobre hardware Tenstorrent sin GPU, con un factor de tiempo real (RTF) de aproximadamente 0,075-0,078 y un consumo de chip de 43-44 W. Requiere el runtime `tensix-runner` (commit `e4361257` o posterior) y no es un modelo ejecutable con las herramientas estándar de Hugging Face (transformers, llama.cpp, vLLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | No disponible (el modelo base Whisper large-v3 tiene aproximadamente 1,55 mil millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | `bfloat4_b` (encoder FFN) y `bfloat8_b` (encoder attn y decoder attn/FFN); LM head y normas en `bf16`; exportacion alternativa `bfp8-packed` con todo en `bfloat8_b` |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Whisper large-v3 soporta multitud de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); se descomprimen a `bf16` mediante `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper large-v3: un encoder y un decoder transformer con atención multi-cabeza, entrenado originalmente por OpenAI para reconocimiento automático de voz y traducción. La variante de Xylolabs no reentrena el modelo, sino que aplica cuantización de bloque de coma flotante (BFP) con GPTQ para los pesos de las capas lineales. Los pesos cuantizados se almacenan como tiles Tensix (formato nativo de los NPUs Tenstorrent) y se descomprimen a `bf16` en tiempo de carga mediante la librería `tensix-bfp-gptq`.

La calibración GPTQ para la carpeta `bfp4-packed/` utiliza 17 clips de desarrollo del dataset FLEURS (CC BY 4.0). El modelo base se almacena en FP16 y las modificaciones respecto a él se documentan en el archivo `NOTICE`. No se proporcionan datos sobre el número de tokens de entrenamiento ni sobre técnicas de ajuste adicionales (RLHF, DPO), ya que se trata de una exportación cuantizada del modelo original.

## Capacidades

- Reconocimiento automático de voz (ASR) en ventanas de audio de 30 segundos, con detección automática de idioma por ventana si no se especifica `--language`.
- Transcripción de audio a texto con calidad cercana al modelo base (WER del 1,16 % en LibriSpeech test-clean).
- Soporte multilingüe heredado del modelo base Whisper large-v3 (la lista concreta de idiomas no está disponible en la información proporcionada).
- Ejecución en NPUs Tenstorrent Tensix mediante el runtime `tensix-runner`, con modo eager y modo trazado (`--kernels`) para reducir la latencia.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo procesa audio en ventanas de 30 segundos con detección automática de idioma, lo que permite transcribir conversaciones multilingües sin configurar el idioma manualmente.
- Subtitulado de vídeo en pipelines de producción: con un RTF de 0,075 en Blackhole p300c, un minuto de audio se transcribe en aproximadamente 4,5 segundos, lo que facilita el procesamiento por lotes de archivos de vídeo.
- Atención al cliente con voz: integrado en un sistema de telefonía o chat de voz, el modelo puede transcribir las intervenciones del usuario para alimentar un sistema de respuesta o un registro de calidad.
- Archivado y búsqueda de grabaciones: transcripción masiva de archivos de audio históricos para indexación y búsqueda textual, aprovechando el bajo consumo energético (43-44 W) en despliegues con NPUs Tenstorrent.
- Evaluación de calidad de audio en entornos embebidos: al ejecutarse en hardware Tenstorrent sin GPU, el modelo puede desplegarse en dispositivos con restricciones térmicas o de consumo para monitorizar audio en tiempo real.
- Investigación en ASR con cuantización BFP: el modelo sirve como referencia para estudiar el impacto de `bfloat4_b` y `bfloat8_b` en la precisión de transcripción, comparando las carpetas `bfp4-packed` y `bfp8-packed` con el modelo base en FP16.

## Benchmarks y rendimiento

Medidos en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`) con 40 clips de LibriSpeech `test-clean` (362,0 s de audio) mediante `tensix-runner transcribe`:

| Carpeta | Eager RTF | LibriSpeech WER | Traced `--kernels` RTF | Consumo del chip | Carga (s) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 0,0779 | 1,16 % | 0,0757 | 44,0 W | 15,5 |
| `bfp8-packed/` | 0,0782 | 1,16 % | 0,0723 | 42,8 W | 9,6 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c y, según las etiquetas, Wormhole). No está diseñado para ejecutarse en GPU convencionales.
- VRAM estimada: no aplica; el modelo se ejecuta en la memoria del NPU Tenstorrent. El tamaño en disco es de 1.436,16 MiB (`bfp4-packed/`) y 1.636,16 MiB (`bfp8-packed/`).
- GPU recomendadas: no aplica (no es compatible con CUDA ni con GPUs NVIDIA/AMD en el formato proporcionado).
- Cabe en GPU consumer: no, el formato de pesos es específico de Tensix y requiere el runtime `tensix-runner`.
- Opciones de despliegue: `tensix-runner` (commit `e4361257` o posterior) con el comando `tensix-runner transcribe`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,0723-0,0782 según carpeta y modo (eager o trazado), lo que equivale a transcribir 362 s de audio en aproximadamente 26-28 s. La carga del modelo tarda 9,6 s (`bfp8-packed/`) o 15,5 s (`bfp4-packed/`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/whisper-large-v3-Tenstorrent-Tensix | No disponible (base ~1,55 B) | Ventanas de 30 s | WER 1,16 % en LibriSpeech test-clean | Apache 2.0 | Hugging Face, requiere `tensix-runner` |
| openai/whisper-large-v3 | ~1,55 B | Ventanas de 30 s | WER ~1,5-2 % en LibriSpeech test-clean (referencia habitual) | Apache 2.0 | Hugging Face, transformers |
| whisper-large-v3-turbo | ~809 M | Ventanas de 30 s | WER ligeramente superior al large-v3 | Apache 2.0 | Hugging Face, transformers |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo es ejecutable en hardware Tenstorrent Tensix con el runtime `tensix-runner`; no funciona con transformers, llama.cpp, vLLM ni GPUs convencionales.
- La cuantización BFP (`bfloat4_b`, `bfloat8_b`) puede introducir degradaciones en dominios distintos a LibriSpeech; solo se ha medido el WER en `test-clean`.
- La calibración GPTQ de `bfp4-packed/` se realizó con solo 17 clips de FLEURS, lo que puede limitar la generalización a otros idiomas o acentos.
- No se documenta la lista de idiomas soportados ni el rendimiento multilingüe en esta exportación.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de audio con ruido o silencio; no se han publicado evaluaciones específicas para esta cuantización.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los cambios deben respetar las condiciones del proyecto original (ver archivo `NOTICE`).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Librería tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
