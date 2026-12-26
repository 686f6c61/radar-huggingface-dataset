# XXXXRT/qwen3-asr-0.6b-executorch-cuda

## Resumen

`XXXXRT/qwen3-asr-0.6b-executorch-cuda` es una conversión a ExecuTorch del modelo de reconocimiento automático de voz Qwen3-ASR-0.6B de Qwen, empaquetada como programas `.pte` precompilados y cuantizados para su ejecución en GPU NVIDIA a través del backend CUDA de ExecuTorch. El autor original del modelo base es Qwen (Alibaba); este repositorio, publicado por XXXXRT, no añade entrenamiento nuevo, sino que transforma los pesos del checkpoint y de su modelo borrador en artefactos listos para despliegue en entornos nativos de servidor.

La relevancia de esta conversión radica en que permite ejecutar ASR de 0,6 mil millones de parámetros en GPUs de consumo (RTX 30/40/50) y de centro de datos (H100, H200) sin el peso de un runtime de Python completo, con el decodificador cuantizado a int4 y un borrador de decodificación especulativa (`Qwen3-ASR-0.6B-dflash`) para reducir la latencia por token verificado. Está pensada para integrarse en los servidores de voz de SGLang Omni y en los scripts de ejemplo `executorch_asr`.

El repositorio ocupa 1,3 GB e incluye los pesos en formato `.ptd` (independientes del sistema y de la GPU), los programas `.pte` para Linux y Windows, `settings.json` y `tokenizer.json`. No se dispone de datos de descargas ni de valoraciones (0 descargas, 0 likes) en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de reconocimiento automático de voz derivado de Qwen3-ASR; decodificador cuantizado a int4, encoder en bfloat16; soporta decodificación especulativa con modelo borrador dflash |
| Parametros totales | 0,6B (modelo base Qwen/Qwen3-ASR-0.6B; el borrador dflash es un checkpoint adicional) |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | La caché del decodificador almacena 6144 filas; no se explicita la ventana de audio máxima |
| Tipos de cuantizacion | int4 (decodificador y borrador), bfloat16 (encoder) |
| Idiomas soportados | No disponible (la model card no los enumera; los idiomas del modelo base no se detallan en la información proporcionada) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ptd` (pesos), `.pte` (programas compilados ExecuTorch), `settings.json`, `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo Qwen3-ASR-0.6B, un sistema encoder-decoder orientado a ASR, con más de 0,6 mil millones de parámetros. La conversión en este repositorio mantiene el encoder en bfloat16 y cuantiza a int4 tanto el decodificador como el modelo borrador (dflash) usado para decodificación especulativa. El borrador propone varios tokens simultáneamente y el modelo principal los verifica en un solo paso, lo que reduce el coste por token generado.

Los kernels tanto del encoder como del decodificador fueron seleccionados y compilados en una única H100, donde también se probaron los programas de Linux. Los programas para tarjetas RTX (30/40/50) y para Windows no se han ejecutado todavía en ese hardware según la model card. Los programas incluyen código PTX de respaldo para otras GPU de compute capability 8.6 o superior, lo que amplía la compatibilidad más allá de las arquitecturas específicamente compiladas. No se detalla el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base pasó por fases de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto mediante un pipeline `automatic-speech-recognition` estándar.
- Decodificación especulativa con el modelo borrador dflash, que propone varios tokens por paso y el modelo principal verifica en uno solo.
- Ejecución en GPU NVIDIA mediante el backend CUDA de ExecuTorch, sin dependencia de Python en el servidor de inferencia.
- Compatibilidad con los servidores de voz de SGLang Omni (`sglang_omni_mlx/native/executorch`) y con los scripts `examples/executorch_asr`.
- Soporte de aceleración por PTX genérico para GPU de compute capability 8.6 y superior.
- Soporte para Linux x86-64 (glibc 2.34 o superior) y Windows.
- No se documentan en la información disponible capacidades adicionales como tool calling, agentes, visión o razonamiento multi-paso.

## Casos de uso

- Transcripción en tiempo real en servidores de voz self-hosted: los programas `.pte` se cargan en los servidores de SGLang Omni y atienden audio con baja latencia gracias a la cuantización int4 del decodificador y a la decodificación especulativa.
- Despliegue en equipos de consumo con GPU RTX: los programas para RTX 30, RTX 40 y RTX 50 permiten transcripción local en estaciones de trabajo sin depender de un runtime de Python o de servicios en la nube.
- Servicios de subtitulado y transcripción de reuniones: el modelo encoder-decoder procesa audio de forma nativa y puede integrarse en flujos que generen subtítulos o actas en un backend de voz.
- Procesamiento por lotes de grandes volúmenes de audio en centros de datos: los programas para H100/H200, con PTX genérico, permiten escalar la inferencia en clústeres GPU existentes.
- Prototipado rápido de aplicaciones ASR: los scripts de `examples/executorch_asr` incluyen instrucciones de medición de tiempos, útiles para estimar latencia antes de pasar a producción.
- Sistemas embebidos o de borde con Linux x86-64 y GPU NVIDIA: la ausencia de dependencia de Python en el runtime facilita empaquetar el modelo en imágenes mínimas.
- Investigación reproducible en decodificación especulativa: el par modelo principal + borrador dflash se puede usar como banco de pruebas de técnicas de verificación multi-token en ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El decodificador está en int4 y el encoder en bfloat16, por lo que el footprint es bajo (repositorio de 1,3 GB); los pesos en memoria deberían caber holgadamente en una GPU de consumo.
- GPU recomendadas: H100 y H200 (compilación y pruebas realizadas en una H100); RTX 30, RTX 40 y RTX 50 en Linux y Windows; otras GPU de compute capability 8.6 o superior mediante PTX.
- GPU de consumo: sí, las RTX 30/40/50 tienen programas específicos, aunque los programas para RTX y Windows no se han probado en tarjeta física todavía.
- Requisitos de entorno: ExecuTorch 1.7.0 con backend CUDA, driver NVIDIA 580 o superior, CPU con AVX2, Linux x86-64 (glibc 2.34 o superior) o Windows.
- Opciones de despliegue: servidores de voz de SGLang Omni (`sglang_omni_mlx/native/executorch`) y scripts `examples/executorch_asr`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; los scripts de `examples/executorch_asr` permiten medir tiempos pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| XXXXRT/qwen3-asr-0.6b-executorch-cuda | 0,6B (decoder int4, encoder bf16) | No disponible | No disponible | Apache-2.0 | `.ptd` + `.pte` (ExecuTorch) |
| Qwen/Qwen3-ASR-0.6B (base) | 0,6B | No disponible | No disponible | Apache-2.0 | Checkpoint original |
| wilsonzheng0327/Qwen3-ASR-0.6B-dflash (borrador) | No disponible | No disponible | No disponible | Apache-2.0 | Checkpoint original |

No se dispone de datos de rendimiento ni de contexto para establecer una comparación cuantitativa con alternativas. La diferencia principal de este repositorio frente al checkpoint original es el formato: artefactos ExecuTorch precompilados por arquitectura de GPU y sistema operativo, con decodificador cuantizado a int4 y borrador especulativo.

## Limitaciones y advertencias

- Los programas para RTX y Windows no se han ejecutado todavía en esas tarjetas, por lo que su comportamiento en producción no está validado en la información proporcionada.
- No se enumeran los idiomas soportados en el repositorio, lo que impide garantizar cobertura multilingüe concreta.
- La cuantización int4 del decodificador puede introducir degradación de precisión frente al checkpoint original en bfloat16; no se publican evaluaciones de esta diferencia.
- Riesgo de alucinación en transcripción: como todo ASR, el modelo puede generar texto plausible en pasajes de silencio o ruido; se recomienda validación humana o segmentación con detección de actividad vocal en producción.
- Requiere GPU NVIDIA con compute capability 8.6 o superior (o las arquitecturas específicamente compiladas) y driver 580 o superior; no funciona en hardware AMD, Apple Silicon ni CPU.
- Licencia Apache-2.0: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base y del borrador dflash, ambos Apache-2.0 según la model card.
- No se han publicado métricas de latencia ni de throughput; las estimaciones deben medirse con los scripts de ejemplo antes de dimensionar infraestructura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XXXXRT/qwen3-asr-0.6b-executorch-cuda
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo borrador (dflash): https://huggingface.co/wilsonzheng0327/Qwen3-ASR-0.6B-dflash
- Repositorio SGLang Omni: https://github.com/sgl-project/sglang-omni
- Scripts de ejemplo: `examples/executorch_asr` dentro de SGLang Omni (no se proporciona URL directa)
- Model card original de Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
