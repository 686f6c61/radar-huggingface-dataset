# XXXXRT/moss-transcribe-diarize-executorch-cuda

## Resumen

MOSS-Transcribe-Diarize en formato ExecuTorch para CUDA es una exportación cuantizada y compilada *ahead-of-time* del modelo de reconocimiento automático del habla con diarización de hablantes `OpenMOSS-Team/MOSS-Transcribe-Diarize`, publicado por el usuario XXXXRT. El paquete incluye el codificador y el decodificador junto con su modelo borrador (`wilsonzheng0327/MOSS-Transcribe-Diarize-dflash`), pensado para decodificación especulativa, todo compilado como programas `.pte` de ExecuTorch dirigidos a GPU NVIDIA.

El objetivo es desplegar transcripción con diarización en servidores de voz con inferencia nativa de bajo nivel, sin depender de un runtime de PyTorch completo: los programas están pensados para los servidores de `sglang_omni_mlx/native/executorch` de SGLang Omni y para los scripts de `examples/executorch_asr`. Requiere ExecuTorch 1.7.0 con backend CUDA, driver NVIDIA 580 o superior y CPU x86-64 con AVX2.

El repositorio ocupa 1,9 GB e incluye pesos cuantizados (int6/int4 en el decodificador, bfloat16 en el codificador) y binarios separados para Linux y Windows. Su relevancia es práctica: ofrece una ruta de despliegue lista para producción en GPU NVIDIA con decodificación especulativa y caché de 6144 filas, aunque con el aviso explícito de que solo se ha probado en una H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de transcripción con diarización, con decodificador y codificador separados; decodificación especulativa con modelo borrador dflash) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 6144 filas de caché del decodificador (no se especifica la duración de audio equivalente) |
| Tipos de cuantizacion | int6 (atención y cabeza de salida del decodificador), int4 (MLP del decodificador y modelo borrador), bfloat16 (codificador) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch: `.ptd` (pesos) y `.pte` (programas compilados), con `settings.json`, `processor_config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base `OpenMOSS-Team/MOSS-Transcribe-Diarize` ni sus datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO). Lo que sí detalla es el formato de exportación: un codificador y un decodificador compilados por separado, con pesos por tensor ajustados a precisión mixta —bfloat16 para el codificador, int6 para atención y cabeza de salida del decodificador e int4 para el MLP del decodificador y para el modelo borrador.

La innovación técnica destacada es la decodificación especulativa: el borrador `dflash` propone varios tokens a la vez y el decodificador principal los verifica en un solo paso. La caché del decodificador ocupa 6144 filas. Todos los *kernels* se seleccionaron y compilaron en una única H100, donde se probaron los programas de Linux; los binarios para tarjetas RTX y para Windows aún no se han ejecutado en esas GPU. Los `.pte` de Linux cubren RTX 30, RTX 40, RTX 50, H100 y H200, además de PTX genérico para GPUs con compute capability 8.6 o superior; los de Windows cubren RTX 30, RTX 40 y RTX 50 con el mismo PTX de respaldo.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) con diarización de hablantes, según la tarea declarada (`automatic-speech-recognition`) y el nombre del modelo base.
- Decodificación especulativa mediante modelo borrador, que reduce el número de pasos de decodificación.
- Ejecución nativa en GPU NVIDIA vía backend CUDA de ExecuTorch 1.7.0, sin runtime de PyTorch.
- Integración con los servidores de voz de SGLang Omni y con los scripts de ejemplo `examples/executorch_asr`.
- Soporte de Linux (x86-64, glibc 2.34+, CPU con AVX2) y Windows.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modos de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo base está orientado a ASR con diarización, de modo que puede etiquetar qué hablante pronuncia cada fragmento en grabaciones multi-participante, algo crítico para actas automáticas.
- Servidores de voz en producción sobre SGLang Omni: los programas `.pte` están diseñados para los servidores de `sglang_omni_mlx/native/executorch`, por lo que se integran directamente en despliegues de voz existentes que ya usan SGLang Omni.
- Subtitulado y accesibilidad: transcripción de audio/vídeo con marcas de hablante para generar subtítulos que indiquen quién habla, útil en plataformas educativas y de streaming interno.
- Análisis de llamadas de atención al cliente: la diarización permite separar agente y cliente y automatizar el etiquetado de turnos antes de pasar el texto a un sistema de QA o de resumen.
- Procesamiento por lotes en GPU NVIDIA: al estar compilado con backend CUDA y admitir RTX 30/40/50, H100 y H200, encaja en pipelines de transcripción masiva en nodos con esas GPU, con menor sobrecarga de runtime que una pila PyTorch.
- Evaluación de latencia y rendimiento en entornos controlados: los scripts de `examples/executorch_asr` incluyen instrucciones para medir tiempos, lo que facilita comparar throughput con otras pilas de ASR antes de adoptarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que los programas de Linux se probaron en una H100 y que los de RTX y Windows aún no se han ejecutado en esas tarjetas; no aporta métricas de WER, latencia ni throughput.

## Requisitos de hardware

- GPU NVIDIA con backend CUDA de ExecuTorch 1.7.0 y driver 580 o superior.
- Programas Linux: RTX 30, RTX 40, RTX 50, H100 y H200, más PTX para cualquier GPU de compute capability 8.6 o superior.
- Programas Windows: RTX 30, RTX 40 y RTX 50, más PTX desde compute capability 8.6.
- CPU x86-64 con AVX2; sistema Linux con glibc 2.34 o superior, o Windows.
- VRAM estimada: no disponible. El repositorio ocupa 1,9 GB, pero no se indica el pico de memoria en inferencia.
- Opciones de despliegue: servidores de `sglang_omni_mlx/native/executorch` de SGLang Omni y scripts de `examples/executorch_asr`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XXXXRT/moss-transcribe-diarize-executorch-cuda | ExecuTorch `.pte`/`.ptd` para CUDA | int6, int4, bfloat16 | Caché de 6144 filas | Apache-2.0 | Publicado en HF, 0 descargas |
| OpenMOSS-Team/MOSS-Transcribe-Diarize | No disponible | No disponible | No disponible | Apache-2.0 | Modelo base original en HF |
| wilsonzheng0327/MOSS-Transcribe-Diarize-dflash | No disponible | No disponible | No disponible | No disponible | Modelo borrador en HF |

Los tres comparten la misma familia de transcripción con diarización: el paquete de ExecuTorch es una reempaquetación cuantizada y compilada del original y de su borrador. No hay datos de benchmarks ni de tamaño de parámetros que permitan comparar rendimiento con otros modelos ASR de la misma categoría; esa información no está disponible.

## Limitaciones y advertencias

- Los programas para tarjetas RTX y para Windows no se han ejecutado todavía en esas GPU; el único entorno validado es una H100 con Linux.
- La cuantización int4 del MLP y del borrador y el int6 de atención/cabeza pueden degradar la precisión respecto al checkpoint original, y no se publicado evaluación de la pérdida de calidad.
- Riesgo de alucinación y de errores de diarización no cuantificado: no hay métricas de WER ni de tasa de error de hablante en la información disponible.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe sin consultar el modelo base.
- Dependencias estrictas de versión: ExecuTorch 1.7.0, driver NVIDIA 580+, glibc 2.34+ y CPU con AVX2; no funciona en sistemas fuera de esos requisitos.
- Licencia Apache-2.0 heredada del modelo base, sin restricciones comerciales conocidas, pero conviene revisar la licencia del borrador `dflash`, que no se indica.
- Repositorio con 0 descargas y 0 likes: sin validación de comunidad ni mantenimiento demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/XXXXRT/moss-transcribe-diarize-executorch-cuda
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Modelo borrador: https://huggingface.co/wilsonzheng0327/MOSS-Transcribe-Diarize-dflash
- SGLang Omni: https://github.com/sgl-project/sglang-omni
