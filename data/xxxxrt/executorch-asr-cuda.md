# XXXXRT/executorch-asr-cuda

## Resumen

`XXXXRT/executorch-asr-cuda` es un repositorio experimental que empaqueta dos modelos de reconocimiento automático de voz (ASR) como programas de ExecuTorch compilados para GPU NVIDIA: Qwen3-ASR-0.6B y MOSS-Transcribe-Diarize. Lo publica el usuario XXXXRT y su propósito no es ofrecer pesos nuevos, sino distribuir checkpoints ya cuantizados y dispuestos en los layouts de memoria que leen los kernels CUDA de ExecuTorch, de modo que puedan ejecutarse directamente desde el ejemplo `examples/executorch_asr` de SGLang Omni.

El paquete cubre dos tareas complementarias: transcripción de voz con un modelo compacto de 0,6 mil millones de parámetros (Qwen3-ASR) y transcripción con diarización de hablantes (MOSS-Transcribe-Diarize). Ambos se acompañan de un modelo draft (dflash) para decodificación especulativa, lo que sugiere un enfoque de inferencia acelerada sobre hardware NVIDIA de gama alta y de consumo reciente.

Es relevante ahora porque muestra una ruta de despliegue de ASR fuera de los runtimes habituales (PyTorch eager, ONNX Runtime), usando el backend CUDA de ExecuTorch 1.6.0 con kernels nativos para sm_90 (H100/H200), sm_89 (RTX 40) y sm_120 (RTX 50). El repositorio es de carácter experimental, con 0 descargas y 0 likes en el momento de la consulta, y solo parte del código compilado ha sido ejecutado realmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos base de transcripción de voz; el repo no detalla la arquitectura interna) |
| Parametros totales | 0,6 B en Qwen3-ASR-0.6B; no disponible para MOSS-Transcribe-Diarize |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 (Qwen3-ASR: pesos int4, encoder bfloat16); int6 en atención y cabeza de salida, int4 en MLP y draft, encoder bfloat16 (MOSS-Transcribe-Diarize) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Programas ExecuTorch con código nativo CUDA (sm_90, sm_89, sm_120) y PTX de sm_89; no son safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: redistribuye checkpoints de terceros modificados. Los pesos originales de Qwen/Qwen3-ASR-0.6B y OpenMOSS-Team/MOSS-Transcribe-Diarize se cuantizan según la tabla anterior y se almacenan en los layouts específicos que esperan los kernels CUDA de ExecuTorch. El encoder se mantiene en bfloat16 en ambos casos, mientras que el decodificador y las cabezas se comprimen a int4 o int6.

Cada programa incluye código nativo compilado para tres arquitecturas de GPU (sm_90 para H100 y H200, sm_89 para RTX 40 y sm_120 para RTX 50), más PTX generado a partir del código sm_89 para GPUs más recientes no cubiertas por el código nativo. Todo se compiló en una única H200, y solo el código de H200 y el PTX se han ejecutado en esa misma máquina; el resto de rutas de ejecución no está verificado según la model card.

Se incluyen dos modelos draft (wilsonzheng0327/Qwen3-ASR-0.6B-dflash y wilsonzheng0327/MOSS-Transcribe-Diarize-dflash) para decodificación especulativa, técnica que acelera la generación autoregresiva proponiendo varios tokens candidatos y validándolos en paralelo. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (transcripción de audio a texto) con Qwen3-ASR-0.6B.
- Transcripción con diarización de hablantes (identificación de quién habla en cada segmento) con MOSS-Transcribe-Diarize.
- Decodificación especulativa mediante modelos draft dflash para reducir latencia de generación.
- Ejecución sobre el backend CUDA de ExecuTorch 1.6.0, sin depender de PyTorch eager en tiempo de inferencia.
- Integración con el ejemplo `examples/executorch_asr` de SGLang Omni.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas: MOSS-Transcribe-Diarize permite separar intervenciones por hablante, útil para actas automáticas y análisis de conversaciones multi-participante en entornos con GPU NVIDIA.
- Subtitulado y transcripción de contenido audiovisual: Qwen3-ASR-0.6B, al ser un modelo de 0,6 B cuantizado a int4, permite procesar audio por lotes con huella de memoria reducida en GPUs RTX 40 o superiores.
- Despliegue en servidores con SGLang Omni: el paquete está pensado para el ejemplo `executorch_asr`, por lo que encaja en pipelines de inferencia ya basados en ese stack.
- Evaluación de runtimes alternativos: sirve como banco de pruebas para comparar ExecuTorch CUDA frente a PyTorch u ONNX Runtime en tareas de ASR.
- Prototipado de asistentes de voz: la combinación de transcripción rápida (modelo 0,6 B) y diarización cubre la fase de entrada de un asistente conversacional.
- Investigación en cuantización y decodificación especulativa: los checkpoints int4/int6 con draft dflash permiten medir el impacto de la cuantización y del speculative decoding en calidad de transcripción y latencia.
- Procesamiento en estaciones de trabajo con RTX 50: el código nativo sm_120 habilita ejecución en las GPU Blackwell de consumo sin recurrir a PTX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con driver 580 o superior y sistema x86-64 Linux.
- Código nativo incluido para sm_90 (H100, H200), sm_89 (RTX 40) y sm_120 (RTX 50); para otras GPU más recientes se recurre a PTX de sm_89.
- Tamaño del repositorio: 2,5 GB, lo que da una cota superior del espacio en disco necesario para los cuatro checkpoints.
- VRAM estimada: no disponible de forma explícita; por el tamaño de los pesos (0,6 B en int4 más encoder bfloat16 y un segundo modelo de diarización), es previsible que quepa en GPU de consumo, aunque el dato no está confirmado en la documentación.
- Solo se ha ejecutado y verificado el código de H200 y el PTX en una H200; el resto de rutas (sm_89, sm_120) está compilado pero no probado según la model card.
- Runtime: ExecuTorch 1.6.0 con backend CUDA, integrado en el ejemplo `examples/executorch_asr` de SGLang Omni.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| XXXXRT/executorch-asr-cuda (Qwen3-ASR-0.6B) | 0,6 B | No disponible | Apache-2.0 | ExecuTorch CUDA | Experimental, cuantizado int4, con draft dflash |
| Qwen/Qwen3-ASR-0.6B | 0,6 B | No disponible | Apache-2.0 (según repo) | Pesos originales | Modelo base sin cuantizar ni empaquetar para ExecuTorch |
| OpenMOSS-Team/MOSS-Transcribe-Diarize | No disponible | No disponible | Apache-2.0 | Pesos originales | Añade diarización de hablantes; el repo lo empaqueta en int6/int4 |
| wilsonzheng0327/Qwen3-ASR-0.6B-dflash | No disponible | No disponible | No disponible | Pesos draft | Modelo draft para decodificación especulativa |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Carácter experimental: el repositorio tiene 0 descargas y 0 likes, y la model card lo etiqueta explícitamente como experimental.
- Verificación parcial: solo el código nativo de H200 y el PTX se han ejecutado; las rutas sm_89 y sm_120 están compiladas pero no probadas.
- Dependencia estricta de versiones: requiere ExecuTorch 1.6.0 con backend CUDA, x86-64 Linux y driver NVIDIA 580 o superior.
- Restricción de plataforma: no hay soporte documentado para Windows, macOS, ARM ni GPU AMD o Intel.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe sin verificarla.
- Riesgo de alucinación y errores de transcripción propio de modelos ASR, agravado por la cuantización int4/int6; no se han publicado métricas de WER.
- Los pesos han sido modificados (cuantizados y reempaquetados) respecto a los originales, por lo que la calidad puede diferir de la de los modelos base.
- Licencia Apache-2.0 en los cuatro checkpoints según la model card, pero conviene verificar la licencia de los modelos base y drafts de forma independiente antes de uso comercial.
- Longitud de contexto y límites de audio no documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XXXXRT/executorch-asr-cuda
- Modelo base Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo base MOSS-Transcribe-Diarize: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Draft Qwen3-ASR-0.6B-dflash: https://huggingface.co/wilsonzheng0327/Qwen3-ASR-0.6B-dflash
- Draft MOSS-Transcribe-Diarize-dflash: https://huggingface.co/wilsonzheng0327/MOSS-Transcribe-Diarize-dflash
- SGLang Omni (ejemplo `examples/executorch_asr`): https://github.com/sgl-project/sglang-omni
