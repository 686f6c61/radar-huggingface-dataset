# sxlvia/SMuT-Omni-v2.3

## Resumen

SMuT-Omni v2.3 (Streaming Multimodal Temporal-Spatial Encoder) es un codificador multimodal desarrollado por el autor sxlvia que unifica vision y audio en un único modelo de 419,94 M de parámetros (más 30,6 M del PatchMerger). Combina un tronco híbrido de 21 capas locales (`window_size=8`, `shift_size=0`) y 6 capas globales con pooling estático `2x2` y caché KV en INT4 con grupo de 64, junto con un `ConvNeXtAudioStem2D` estrictamente causal de 5,87 M de parámetros. El objetivo es procesar flujos de vídeo y audio en streaming con coste de caché y latencia muy reducidos frente a encoders ViT convencionales.

La relevancia de esta versión radica en sus cifras verificadas en RTX 5090: 31,36 ms por fotograma P a 1080p (31,88 FPS) frente a 132,51 ms de un ViT de Qwen4, y una caché KV visual de 7,14 MiB a 1080p (135,53 veces menor). El checkpoint es una release de investigación destilada en 1600 pasos (`val_cos = 0.8269`) pensada para sustituir encoders en LLM congelados, no como VLM listo para producción.

Se publica bajo licencia MIT, con pesos en safetensors BF16 (0,9 GB de repositorio) y código de arquitectura independiente en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder multimodal híbrido: tronco transformer de 21 capas locales + 6 capas globales con 2D axial RoPE global+local, más ConvNeXtAudioStem2D causal |
| Parametros totales | 419,94 M en el tronco (incluye 5,87 M del audio stem) + 30,6 M del PatchMerger |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (definida por ventana local de 8 tokens y pooling estático 2x2 en capas globales) |
| Tipos de cuantizacion | Pesos publicados en BF16; caché KV en INT4 con grupo de 64 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El tronco combina 21 capas de atención local con ventana de 8 tokens y sin desplazamiento (`shift_size=0`), seguidas de 6 capas globales que aplican pooling estático `2x2` y almacenan la caché KV en INT4 con grupo de 64. El posicionamiento emplea 2D axial RoPE con componentes global y local. La rama de audio es un `ConvNeXtAudioStem2D` estrictamente causal con `GRN2D` causal en el tiempo, de 5,87 M de parámetros. El PatchMerger (30,6 M) alinea las salidas visuales y de audio con el espacio de un LLM externo.

El checkpoint corresponde a una destilación de 1600 pasos con `val_cos = 0.8269` tras el merger, según el autor. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Los benchmarks de audio citan que la parte de audio entrenada es de 7,35 M frente a 412,59 M congelados.

## Capacidades

- Codificación visual en streaming de fotogramas P con detección de fotogramas "sucios" (el autor reporta 5% dirty en las pruebas).
- Codificación de interfaz gráfica (GUI) con seguimiento entre transcripciones y deriva local nula reportada.
- Codificación de audio causal, con evaluación en LibriSpeech (52 clips, coseno frente a AuT de 74,80%).
- Compresión de caché KV visual a INT4 (7,14 MiB a 1080p, 28,37 MiB a 4K con `active_frac=0`).
- Escalado multi-sesión: el autor reporta 307,4 FPS a 1080p y 86,1 FPS a 4K con N=128 sesiones.
- Integración mediante zero-shot swap en un LLM congelado de 35B (Qwen4-35B-A3B).
- No se documentan capacidades de tool calling, agentes, generación de texto ni diálogo: el modelo es exclusivamente un encoder.

## Casos de uso

- Sustitución de ViT en pipelines de videovigilancia en tiempo real: a 1080p el encoder procesa 31,88 FPS con 7,14 MiB de caché KV, lo que permite mantener muchas cámaras en una sola GPU junto con un LLM de decisión.
- Análisis de grabaciones de pantalla y automatización GUI: con 42 transcripciones a 1080p y 36% de fotogramas sucios, el autor reporta 20,56 FPS, adecuado para agentes que interpretan interfaces con detección de cambios.
- Evaluación de modelos con LLM congelado en investigación: sirve como banco de pruebas para medir la calidad de un encoder destilado (coseno post-merger de 0,8269) antes de invertir en un SFT end-to-end.
- Transcripción y alineación de audio en streaming: el stem causal permite procesar audio en bloques sin acceso al futuro, útil en subtitulado o monitorización telefónica.
- Reducción de memoria en servidores multi-sesión: con N=128 sesiones el estado total baja a 3,13 GiB a 1080p y 12,45 GiB a 4K, frente a decenas de GiB de un ViT estándar.
- Prototipado de tareas visuales matemáticas con un LLM congelado: el autor reporta 48,0% en MathVista en modo zero-shot, suficiente para validar ideas antes de re-entrenar.
- Compresión de embeddings para almacenes vectoriales: la caché INT4 reduce el estado por fotograma a unos pocos cientos de bytes en la trayectoria 1080p.

## Benchmarks y rendimiento

Datos verificados por el autor en RTX 5090 (comparativa contra Qwen4 Base ViT + 32L AuT):

| Metrica | Qwen4 Base ViT + 32L AuT | SMuT-Omni v2.3 | Mejora |
|---|---:|---:|---:|
| Parametros del encoder (sin PatchMerger) | 1059,56 M | 419,94 M | 2,52x menor |
| P-frame 1080p (5% dirty) | 132,51 ms (7,55 FPS) | 31,36 ms (31,88 FPS) | 4,23x mas rapido |
| P-frame 1440p (5% dirty) | 318,53 ms (3,14 FPS) | 53,81 ms (18,58 FPS) | 5,92x mas rapido |
| P-frame 4K (5% dirty) | 1302,67 ms (0,77 FPS) | 147,08 ms (6,80 FPS) | 8,86x mas rapido |
| Cache KV visual 1080p / 4K | 968,2 / 3844,3 MiB | 7,14 / 28,37 MiB | 135,53x menor |
| GUI streaming (42 trans., 1080p) | 127,01 ms (7,87 FPS) | 48,64 ms (20,56 FPS) | 2,61x mas rapido |
| Throughput multi-sesion N=128 (1080p / 4K) | 9,58 / 0,90 FPS | 307,4 / 86,1 FPS | 32,1x / 95,7x |
| LibriSpeech audio (52 clips) | 8,47 ms (1180,5x RTF) | 74,80% AuT cos · 451,1x / 30,5x RTF | 412,59 M congelados / 7,35 M audio |

Evaluación 3 vías con VLM (75 tareas, RTX 5090, Thinking-ON, `temp=1.0`, paridad zinfer-PyTorch `cos=0.9827`):

| Brazo VLM | WebClick (25) | ChartQA (25) | MathVista (25) | Global (75) |
|---|---:|---:|---:|---:|
| Qwen4-35B-A3B + ViT nativo | 100,0% | 84,0% | 84,0% | 89,33% |
| Qwen3-Omni-30B-A3B-Thinking (Q4_K_M + Q8 mmproj) | 24,0% | 76,0% | 76,0% | 58,67% |
| Qwen4-35B-A3B + SMuT-Omni v2.3 (zero-shot, LLM congelado) | 4,0% | 8,0% | 48,0% | 20,00% |

## Requisitos de hardware

- Tamaño de los pesos: 0,9 GB en BF16 (419,94 M + 30,6 M); caben holgadamente en cualquier GPU de consumo con 8 GB o más.
- GPU de referencia de las pruebas: RTX 5090 (los benchmarks del autor proceden de este chip).
- VRAM de inferencia: el autor no publica la medición de VRAM total; los 0,9 GB de pesos más la caché KV INT4 de 7,14 MiB a 1080p sitúan la inferencia por debajo de 4 GB para una sesión.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 4-8 GB o más (RTX 3060, 4070, 4090, 5090); no se han publicado estimaciones para A100/H100.
- Opciones de despliegue: el autor solo documenta la ejecución en PyTorch standalone (`smut_arch_vit.py`) e `zinfer` (motor propio con paridad coseno 0,9827); no se mencionan vLLM, llama.cpp, Ollama, TGI ni conversión a GGUF.
- Latencia y throughput reportados: 31,36 ms por fotograma a 1080p, 53,81 ms a 1440p y 147,08 ms a 4K en RTX 5090 con un único fotograma; 307,4 FPS con N=128 sesiones a 1080p.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Streaming / cache KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SMuT-Omni v2.3 | 419,94 M (+30,6 M) | No disponible | Si, KV INT4 7,14 MiB a 1080p | MIT | Hugging Face + Zenodo |
| Qwen4 Base ViT + 32L AuT | 1059,56 M | No disponible | Si, KV 968,2 MiB a 1080p | No disponible | No disponible |
| Qwen3-Omni-30B-A3B-Thinking | ~30B (MoE) | No disponible | No disponible | No disponible | No disponible |
| Qwen4-35B-A3B | 35B (MoE) | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El checkpoint es una release de investigación destilada (1600 pasos, `val_cos = 0.8269`) y no un VLM de producción: en el swap zero-shot sobre Qwen4-35B-A3B obtiene 20,00% global (WebClick 4,0%, ChartQA 8,0%, MathVista 48,0%), muy por debajo del ViT nativo (89,33%).
- Según el propio autor, no es suficiente para OCR con exactitud de carácter ni clics GUI con precisión de píxel hasta alcanzar un coseno post-merger ≥ 0,96 o realizar SFT end-to-end.
- El audio muestra 74,80% de coseno frente a AuT, con RTF de 451,1x / 30,5x; no es un sistema de reconocimiento de voz, solo un stem de codificación causal.
- No se han publicado datos sobre sesgos demográficos, alucinación (no genera texto) ni cobertura de idiomas.
- No se documenta el volumen ni la composición de los datos de entrenamiento, lo que impide evaluar riesgos de contaminación o de sesgo de dominio.
- Los benchmarks proceden exclusivamente del autor y están medidos en RTX 5090; no hay replicación independiente.
- No se ofrecen scripts de conversión a GGUF ni integración con motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita su despliegue fuera de PyTorch/zinfer.
- La licencia MIT no impone restricciones de uso comercial, pero el modelo no genera respuestas por sí mismo: la calidad final depende del LLM al que se conecte el merger.

## Enlaces

- Hugging Face: https://huggingface.co/sxlvia/SMuT-Omni-v2.3
- Repositorio de paper y código: https://github.com/qt715/papers/tree/main/sparse-multimodal-tokenizers
- Zenodo Concept DOI (última versión): https://doi.org/10.5281/zenodo.25544102
- Zenodo v1.0.1 Archive DOI: https://doi.org/10.5281/zenodo.25544103
