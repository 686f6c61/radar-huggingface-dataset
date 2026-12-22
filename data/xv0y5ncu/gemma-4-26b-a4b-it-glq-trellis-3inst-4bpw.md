# xv0y5ncu/gemma-4-26B-A4B-it-GLQ-trellis-3inst-4bpw

## Resumen

`xv0y5ncu/gemma-4-26B-A4B-it-GLQ-trellis-3inst-4bpw` es una cuantización de 4 bits por peso del modelo MoE `google/gemma-4-26B-A4B-it` de Google, realizada con la herramienta GLQ (Global Linear Quantization) de cnygaard. Emplea un codebook trellis de estilo QTIP (TCQ, Trellis-Coded Quantization) en la variante "3INST" sin tablas de búsqueda (lookup-free), y reduce el checkpoint de unos 52 GB en bf16 a 13,95 GB en disco (14,4 GiB cargados en vLLM).

El modelo base es un transformer con mezcla de expertos (MoE) de 26B parámetros totales y 4B activos, con 128 expertos enrutados por capa. La cuantización está pensada para despliegues con memoria limitada: en una RTX PRO 6000 Blackwell ocupa un 21 % menos que la versión NVFP4 oficial de NVIDIA y 3,4 veces menos que bf16, con una calidad en AIME 2026 idéntica a NVFP4 (86,25 % avg@8).

Es relevante ahora porque demuestra que una cuantización de 4 bpw con trellis puede igualar en razonamiento a FP4 nativo en un MoE grande, aunque a costa de velocidad de decodificación y, sobre todo, de prefill bajo concurrencia. El checkpoint solo es funcional en vLLM con el plugin `glq >= 0.8.1`; la ruta de Hugging Face transformers está rota para este modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: gemma-4-26B-A4B), 128 expertos enrutados por capa |
| Parametros totales | 26B (modelo base); 7.485.075.406 parámetros en los tensores de pesos del checkpoint cuantizado |
| Parametros activos | 4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (las pruebas se hicieron con `max_model_len 2048`) |
| Tipos de cuantizacion | GLQ trellis TCQ, variante 3INST lookup-free, 4 bits/peso |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `trellis`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento (PTQ) del modelo `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos que activa 4B de sus 26B parámetros por token. La cuantización se aplicó con GLQ mediante codebook trellis (TCQ) a 4 bits por peso, variante 3INST sin tablas de búsqueda, usando 128 muestras de calibración de 2048 tokens de WikiText-2 y modo streaming. El proceso tardó 7049 segundos y obtuvo un SQNR medio de 22,11 dB sobre 242 capas (mínimo 21,2, máximo 22,8).

Detalle técnico relevante: los 128 expertos enrutados de cada capa se cuantizan como una única matriz fusionada `[gate; up]` y luego se dividen por proyección. Esa división debe estar alineada a 32 filas porque el trellis empaquetado se almacena en orden de fragmento MMA, donde la permutación de bytes empareja bloques de 16 filas; un corte dentro de un par intercalaría bytes de gate y up en pesos que cargarían y decodificarían, pero de forma incorrecta. No se dispone de información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) más allá de lo que publique Google para gemma-4.

## Capacidades

- Generación de texto y razonamiento multi-paso en modo thinking (etiquetas think), con presupuestos de hasta 32k tokens verificados en las evaluaciones.
- Razonamiento matemático avanzado: el checkpoint resuelve problemas de nivel AIME 2026 con un 86,25 % avg@8.
- Capacidad de agente y tool calling heredada del modelo base instruct (no verificada específicamente en esta cuantización; un smoke test de Terminal-Bench 2 puntuó 0/5, muestra demasiado pequeña para concluir).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada para esta ficha.
- Decodificación compatible con vLLM (fused grouped trellis MoE decode a partir de glq 0.8.1).

## Casos de uso

- Razonamiento matemático y científico en producción: el checkpoint mantiene el 86,25 % avg@8 en AIME 2026, idéntico a NVFP4, por lo que sirve para pipelines de resolución de problemas con modo thinking y presupuesto de 32k tokens en GPUs de 24-48 GB donde bf16 no cabe.
- Despliegue en GPUs con memoria limitada: con 14,4 GiB cargados en vLLM frente a 48,5 GiB de bf16, permite servir el MoE de 26B en tarjetas de 24 GB (por ejemplo RTX 4090 o L40S) que no pueden alojar el modelo original.
- Arranque rápido de servidores efímeros: el tiempo de carga medido es de 6,8 s frente a 67 s en bf16 y 37,7 s en NVFP4, útil en entornos serverless o de autoescalado con arranques frecuentes.
- Evaluación e investigación de cuantización: el checkpoint y su comparativa pareada con NVFP4 (mismo hardware, mismas settings) sirven como referencia reproducible para estudiar el impacto de TCQ a 4 bpw en MoEs grandes.
- Inferencia interactiva de baja concurrencia: con B=1 el TTFT es de 57 ms (mejor que bf16 y NVFP4) y 88,4 tok/s por stream, adecuado para asistentes de un solo usuario o demos.
- Prototipado de agentes con presupuesto de memoria ajustado: el modelo base es instruct y soporta modo thinking; para cargas de agente con pocas peticiones simultáneas se puede usar como alternativa ligera, evitando escenarios de alta concurrencia por la degradación del prefill.

## Benchmarks y rendimiento

| Modelo | Precisión | Peso en disco | AIME 2026 (avg@8) | Fuente |
|---|---|---|---|---|
| bf16 | bf16 | ~52 GB | 88,3 % | Cifra publicada por Google |
| NVFP4 (`nvidia/Gemma-4-26B-A4B-NVFP4`) | FP4 | 18,2 GiB | 86,25 % | Medido por el autor |
| Este checkpoint (GLQ 4 bpw) | 4 bpw trellis | 14,4 GiB | 86,25 % | Medido por el autor |

Detalle de la comparativa pareada GLQ vs NVFP4 (avg@8 sobre 30 problemas, presupuesto 32k, temp 1.0 / top_p 0.95 / top_k 64, vLLM 0.27.1, RTX PRO 6000 Blackwell):

| Métrica | GLQ 4 bpw | NVFP4 |
|---|---|---|
| avg@8 | 207/240 | 207/240 |
| pass@8 | 29/30 | 28/30 |
| Resuelto en las 8 muestras | 23/30 | 21/30 |
| Truncados a 32k | 29 | 24 |
| Sin respuesta | 5 | 10 |

El autor indica que la diferencia GLQ-NVFP4 debe leerse como empate (error estándar de 5,4 puntos con n=30) y que la cifra bf16 es de otro harness, no una medición pareada. No hay perplejidad ni MMLU-Pro medidos.

Rendimiento (RTX PRO 6000 Blackwell, vLLM 0.27.1, prompts de 128 tokens, salidas de 256, `ignore_eos`, `max_model_len 2048`):

| Métrica | GLQ 4 bpw | bf16 | NVFP4 |
|---|---|---|---|
| Cargado en vLLM | 14,4 GiB | 48,5 GiB | 18,2 GiB |
| Tiempo de carga | 6,8 s | 67,0 s | 37,7 s |
| B=1 decode por stream | 88,4 tok/s | 131,4 tok/s | 153,9 tok/s |
| B=1 TTFT | 57 ms | 88 ms | 81 ms |
| B=1 TPOT | 11,31 ms | 7,29 ms | 6,21 ms |
| B=32 agregado | 944 tok/s | 1600 tok/s | 2966 tok/s |
| B=32 TTFT | 2233 ms | 138 ms | 88 ms |
| B=32 TPOT | 25,25 ms | 19,52 ms | 10,47 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: 14,4 GiB cargados en vLLM con el plugin GLQ; el repo ocupa 15,0 GB en disco.
- GPU recomendadas: el autor midió en RTX PRO 6000 Blackwell (96 GB). El checkpoint cabe en GPUs de 24 GB, aunque los números publicados no se reproducen en esas tarjetas.
- Cabe en GPU de consumo: sí, el footprint de 14,4 GiB permite tarjetas de 24 GB (RTX 4090, RTX 3090) con margen para KV cache; el rendimiento relativo frente a bf16/NVFP4 depende del ancho de banda de memoria (la ventaja de GLQ es mayor en tarjetas con poco ancho de banda).
- Opciones de despliegue: vLLM ≥ 0.25 con `glq >= 0.8.1` (única ruta funcional, `--quantization glq`). La ruta de HF transformers está rota para gemma-4 MoE con cualquier codebook GLQ. Se requiere `transformers >= 5.13.1, < 5.15` (verificado en 5.14.1); la 5.15.0 rompe vLLM antes de cargar pesos.
- Latencia y throughput: B=1 88,4 tok/s, TTFT 57 ms, TPOT 11,31 ms; B=32 agregado 944 tok/s con TTFT de 2233 ms (degradación severa de prefill bajo concurrencia).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AIME 2026 avg@8 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GLQ 4 bpw) | 26B totales / 4B activos | No disponible | 86,25 % | Apache 2.0 | HF, solo vLLM + glq ≥ 0.8.1 |
| `nvidia/Gemma-4-26B-A4B-NVFP4` | 26B / 4B | No disponible | 86,25 % | Apache 2.0 (base) | HF, FP4 nativo Blackwell |
| `google/gemma-4-26B-A4B-it` (bf16) | 26B / 4B | No disponible | 88,3 % (publicado) | Apache 2.0 | HF, vLLM/transformers |

Diferencias clave: GLQ es el más pequeño (14,4 GiB frente a 18,2 GiB de NVFP4 y 48,5 GiB de bf16) y el más rápido en carga, pero el más lento en decodificación y con peor prefill concurrente. NVFP4 aprovecha los tensor cores FP4 nativos de Blackwell, que el decode trellis no usa. bf16 es la referencia de calidad y velocidad bruta.

## Limitaciones y advertencias

- La ruta de HF transformers produce salida incoherente para gemma-4 MoE con cualquier codebook GLQ; es imprescindible usar vLLM con `glq >= 0.8.1`.
- `transformers 5.15.0` rompe vLLM al construir `ModelConfig` (`AmbiguousGlobalPerLayerAttributeError` en `config.head_dim`); hay que fijar `transformers < 5.15`.
- Prefill muy degradado bajo concurrencia: TTFT de 2233 ms a B=32 frente a 138 ms en bf16 y 88 ms en NVFP4.
- Decodificación más lenta que bf16 y NVFP4 en el hardware medido; las ventajas de velocidad relativas dependen de la GPU y son mayores en tarjetas con poco ancho de banda.
- Riesgo de alucinación: no evaluado específicamente en esta cuantización; se hereda el del modelo base instruct.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0 en el checkpoint; el modelo base de Google es Apache 2.0 según los metadatos, pero conviene revisar los términos de Google para gemma-4 antes de uso comercial.
- La evaluación de calidad se limita a AIME 2026 (30 problemas); no hay perplejidad, MMLU-Pro ni otras tareas medidas, y el smoke test de Terminal-Bench 2 (0/5) es demasiado pequeño para extraer conclusiones.
- El proceso de cuantización depende de una división alineada a 32 filas de los expertos fusionados; cualquier reempaquetado manual de pesos puede corromperlos silenciosamente.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/gemma-4-26B-A4B-it-GLQ-trellis-3inst-4bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio GLQ: https://github.com/cnygaard/glq
- Documentación trellis 3INST: https://github.com/cnygaard/glq/blob/main/docs/trellis-3inst.md
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
