# Tilas/darija-asr-edge-bench

## Resumen

Este repositorio no contiene un modelo de IA generativa, sino un banco de pruebas reproducible para evaluar el impacto de la cuantización en modelos de reconocimiento automático del habla (ASR) en dariya marroquí, desplegados en hardware de borde. Lo publica el usuario Tilas bajo licencia Apache 2.0 y combina código, configuraciones y resultados para que cualquier equipo con Linux o macOS pueda repetir el experimento completo.

El benchmark compara dos familias de ASR: por un lado, el fine-tune en dariya Nemotron 3.5 ASR Streaming 0.6B v1.1 (Tilas/nemotron-3.5-darija-v1.1) frente a su modelo base de NVIDIA, ejecutados con ONNX Runtime 1.31.1 en fp32, fp16, int8 dinámico e int4 (RTN, k-quant y RTN con cómputo int8); por otro, fihrIA-ASR 0.6B y 1.7B frente a Qwen3-ASR 0.6B como referencia, ejecutados con llama.cpp en BF16, Q8_0, Q5_K_M y Q4_K_M. La evaluación usa los conjuntos DarijaCS Prism (357 clips, 1,49 h) y Probe (109 clips, 0,25 h), con métricas WER, CER y CER de esqueleto bajo dos normalizadores.

La relevancia del recurso es práctica: cuantifica cuánta precisión se pierde al cuantizar para portátil o dispositivo de borde y a qué velocidad se ejecuta en una MacBook Air M1 (8 GB, 4 hilos). Los hallazgos clave son que fihrIA aguanta bien la cuantización (Q4_K_M queda a ~1 punto de WER del BF16) mientras que Nemotron en ONNX pierde más (+1,4 a +3,7 WER en int8 y +1,8 a +4,5 en int4), y que Qwen3-ASR 0.6B no maneja dariya (76–83 WER en todas las precisiones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (benchmark de modelos ASR; no se describe la arquitectura interna de cada uno) |
| Parametros totales | 0.6B (Nemotron, fihrIA 0.6B, Qwen3-ASR 0.6B) y 1.7B (fihrIA 1.7B) |
| Parametros activos | no disponible (no se indica si alguno es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX: fp32, fp16, int8 dinámico, int4 RTN, int4 k-quant, int4 RTN con cómputo int8; GGUF: BF16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | ar (dariya marroquí), fr |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX y GGUF (los modelos evaluados); el repo en sí contiene código, config y resultados |

## Arquitectura y entrenamiento

El repositorio es un benchmark, no un modelo entrenado. Evalúa modelos ASR preexistentes: Nemotron 3.5 ASR Streaming 0.6B (fine-tune en dariya v1.1 y base de NVIDIA), fihrIA-ASR 0.6B y 1.7B, y Qwen3-ASR 0.6B como referencia. En Nemotron solo se cuantiza el encoder (más del 95% de los pesos), dejando decoder y joint en fp32; en los GGUF solo se cuantiza el modelo de lenguaje, manteniendo el proyector de audio en BF16, tal como aconseja la model card de fihrIA.

La metodología cubre dos modos de decodificación: para Nemotron, streaming greedy con chunks de 320 ms en modo live y MALSD beam 8 por frase a 1.120 ms en modo corregido; para los GGUF, clip completo de entrada y texto completo de salida. Las métricas se calculan a nivel de corpus con dos normalizadores (uno propio y `normalize_arabic_asr` de MTNRA). La velocidad y la RAM se miden en una MacBook Air M1 con 8 GB y 4 hilos sobre un subconjunto fijo de 50 clips; la latencia se mide con 65 clips listados en `expected/latency_clips.txt`, con tiempos por clip en `results/latency/`.

## Capacidades

- Reconocimiento automático del habla en dariya marroquí (y francés) para los modelos evaluados.
- Evaluación comparativa de precisión bajo cuantización: WER, CER y CER de esqueleto a nivel de corpus.
- Evaluación de velocidad y consumo de RAM en hardware de borde (MacBook Air M1, CPU y Metal).
- Medición de latencia con dos métricas: tiempo hasta la primera palabra y tiempo hasta el texto final, con replay en tiempo real.
- Streaming para Nemotron (texto parcial nuevo cada 320 ms) y modo no streaming para los modelos GGUF.
- Reproducibilidad: smoke test de ~5 minutos que descarga 5 clips, compila llama.cpp en un commit fijado, verifica SHA-256 del modelo y puntúa con tolerancia ±3,0.
- Ejecución completa con `requirements-nemo.txt` (torch 2.9.1 + NeMo en commit fijado) para las filas de Nemotron.
- Soporte de dos runtimes: ONNX Runtime 1.31.1 y llama.cpp build 12775.

## Casos de uso

- Selección de modelo ASR para subtitulado en directo en dariya: Nemotron v1.1 int8 en ONNX es la mejor opción solo-CPU para captions en vivo, con 0,17× tiempo real en M1, 0,9 GB de RAM y texto parcial cada 320 ms; el benchmark permite verificar esa elección con datos propios.
- Despliegue de transcripción por lotes con menor error: fihrIA 0.6B Q4_K_M ofrece menor WER que Nemotron int8 en CPU y corre a 0,06× tiempo real con Metal, adecuado para pipelines de transcripción diferida en portátiles.
- Validación de una decisión de cuantización antes de producción: el repo permite reproducir la curva precisión-tamaño y precisión-velocidad para justificar Q4_K_M frente a Q8_0 o BF16 con números concretos.
- Auditoría de calidad de un fine-tune en un idioma de bajos recursos: comparar el fine-tune dariya v1.1 con el modelo base de NVIDIA en los mismos conjuntos y normalizadores revela cuánto aporta el ajuste y cuánto se degrada al cuantizar.
- Integración en CI/CD de un pipeline de voz: el smoke test con tolerancia ±3,0 y verificación SHA-256 sirve como test de regresión para detectar cambios de precisión tras actualizar runtime o build de llama.cpp.
- Evaluación de hardware de borde antes de comprar: las mediciones en M1 (CPU y Metal) y la nota de que fihrIA 1.7B no es tiempo real en CPU M1 orientan la elección de dispositivo y de precisión para un despliegue embebido.
- Estudio comparativo de runtimes: el benchmark mide ONNX Runtime frente a llama.cpp en la misma máquina y con las mismas métricas, útil para decidir qué runtime adoptar según el modelo y el hardware objetivo.

## Benchmarks y rendimiento

Los resultados están en `results/final_table.csv` (una fila por configuración, solo cifras resumen, sin transcripciones) y en las figuras `results/quant_table.png`, `fig1_quantization_cost.png`, `fig2_wer_vs_size.png`, `fig3_wer_vs_speed_m1.png` y `fig4_latency.png`. Los datos concretos publicados en la model card son:

| Metrica | Valor |
|---|---|
| Mejor precision global | fihrIA 1.7B Q5_K_M: 20,9 WER en Prism |
| fihrIA bajo cuantizacion | Q4_K_M dentro de ~1 punto de WER respecto a BF16; archivo byte-idéntico al publicado |
| Nemotron v1.1 en ONNX | +1,4 a +3,7 WER en int8; +1,8 a +4,5 WER en int4 |
| Nemotron int8 en M1 CPU | 0,17× tiempo real, 0,9 GB RAM, texto parcial cada 320 ms |
| Nemotron int4 en ONNX Runtime 1.31 | sin ganancia de velocidad frente a fp32 |
| fihrIA 0.6B Q4_K_M con Metal | 0,06× tiempo real |
| fihrIA 1.7B en M1 CPU | no es tiempo real |
| Qwen3-ASR 0.6B en dariya | 76–83 WER en todas las precisiones |
| Latencia Nemotron int8 (M1 CPU) | primera palabra a 1,7 s; texto final 0,3 s tras parar el hablante (flush fijo de 2 s) |
| Latencia fihrIA 0.6B (Metal) | texto final 0,7 s tras parar (1,3 s en clips de más de 15 s); sin texto antes |
| Smoke test fihrIA 0.6B Q4_K_M (5 clips) | WER 18,67; WER MTNRA 13,97; CER 6,31 (esperado 6,70), tolerancia ±3,0 |

No se publican en la información disponible cifras completas de MMLU, HumanEval ni GSM8K, que no aplican a un benchmark ASR.

## Requisitos de hardware

- Smoke test: sin GPU, sin token, ~1,5 GB de disco; requiere Python 3.12, ffmpeg, git, cmake y compilador de C++.
- Ejecución completa de las filas Nemotron: torch 2.9.1 y NeMo en un commit fijado (instalados vía `requirements-nemo.txt`).
- Medición de referencia: MacBook Air M1 con 8 GB de RAM y 4 hilos; Nemotron int8 usa 0,9 GB de RAM en CPU.
- fihrIA 0.6B Q4_K_M corre a 0,06× tiempo real en M1 con Metal; fihrIA 1.7B no alcanza tiempo real en CPU M1.
- Runtimes soportados: ONNX Runtime 1.31.1 (Nemotron) y llama.cpp build 12775 (fihrIA y Qwen3-ASR).
- No se especifican requisitos de VRAM para GPU dedicada ni cifras de throughput en A100, H100 o RTX 4090; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Runtime | Mejor precision en dariya | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 ASR Streaming 0.6B dariya v1.1 | 0.6B | ONNX Runtime 1.31.1 | int8: +1,4 a +3,7 WER sobre fp32 | no especificada en la informacion | Hugging Face (Tilas/nemotron-3.5-darija-v1.1) |
| fihrIA-ASR 0.6B | 0.6B | llama.cpp 12775 | Q4_K_M a ~1 punto de WER de BF16 | no especificada en la informacion | Hugging Face (fihriaLab) |
| fihrIA-ASR 1.7B | 1.7B | llama.cpp 12775 | Q5_K_M: 20,9 WER en Prism | no especificada en la informacion | Hugging Face (fihriaLab) |
| Qwen3-ASR 0.6B | 0.6B | llama.cpp 12775 | 76–83 WER en dariya (no apto) | no especificada en la informacion | Hugging Face (ggml-org/Qwen3-ASR-0.6B-GGUF) |

## Limitaciones y advertencias

- El repositorio es un benchmark, no un modelo desplegable; su valor está en el código, la configuración y los resultados, no en pesos propios.
- Las mediciones de velocidad y RAM se limitan a una MacBook Air M1 (8 GB, 4 hilos) y un subconjunto de 50 clips; no hay datos para GPU dedicada ni para otros procesadores.
- La columna "M1 latency" no es comparable entre runtimes: es por chunk de 320 ms para Nemotron y por clip completo para los GGUF.
- La latencia de Nemotron incluye un flush fijo de 2 s que no se probó a menor duración; la de fihrIA incluye el silencio previo a la primera palabra y no se probó un modo pseudo-streaming.
- fihrIA no puede hacer streaming: su primera palabra coincide con el texto final.
- Los conjuntos de evaluación son pequeños (357 y 109 clips) y específicos de dariya; los resultados no se extrapolan a otros dialectos árabes sin validación.
- El smoke test usa tolerancia ±3,0 porque el texto greedy puede variar en empates cercanos entre CPUs y builds.
- Qwen3-ASR 0.6B no es adecuado para dariya según los resultados (76–83 WER).
- La licencia del repositorio es Apache 2.0, pero las licencias de los modelos evaluados no se detallan en la información disponible; verificar antes de uso comercial.
- No se publican transcripciones en `final_table.csv`, solo cifras resumen, lo que limita el análisis cualitativo de errores.

## Enlaces

- Repositorio del benchmark: https://huggingface.co/Tilas/darija-asr-edge-bench
- Fine-tune Nemotron dariya v1.1: https://huggingface.co/Tilas/nemotron-3.5-darija-v1.1
- Nemotron 3.5 ASR Streaming 0.6B base (NVIDIA): https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- fihrIA-ASR (fihriaLab): https://huggingface.co/fihriaLab
- Qwen3-ASR 0.6B GGUF (ggml-org): https://huggingface.co/ggml-org/Qwen3-ASR-0.6B-GGUF
- Dataset DarijaCS ASR eval: https://huggingface.co/datasets/Morocco-MITNRA-Labs/DarijaCS-asr-eval
