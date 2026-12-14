# taiphan74/Qwen4-18B-VL-K128-RL-GGUF

## Resumen

Qwen4-18B-VL-K128-RL-GGUF es una cuantización GGUF de un modelo vision-language multimodal con arquitectura Mixture of Experts (MoE), derivado del modelo base Qwen/Qwen4-35B-A3B mediante un proceso de poda de expertos (REAP con K=128), ajuste fino supervisado de reparación y entrenamiento con refuerzo online. Lo publica el usuario taiphan74 en el marco del proyecto Photo Advisor (PTIT-CLC-HK1-2026-2027), un editor de retratos agéntico que combina percepción visual con emisión de llamadas a herramientas en JSON.

El modelo resuelve un problema muy concreto: dado un retrato junto con métricas de color y luminancia, genera una cadena de llamadas JSON a herramientas deterministas de edición de imagen (`editor_core`), autoevaluando las métricas entre pasos y ejecutando `rollback` cuando un paso recorta o degrada la imagen. No genera píxeles directamente; actúa como planificador agéntico sobre herramientas externas.

Es relevante ahora porque demuestra un flujo completo de compresión agresiva (poda de 256 a 128 expertos enrutados por capa) seguido de reparación vía SFT y RL, empaquetado en un GGUF IQ2_XS de 16,31 GiB que cabe en una GPU de portátil de 8 GB de VRAM. El modelo base declara 39.401.452.672 parámetros totales según los metadatos del Hub, y el nombre comercial hace referencia a "18B", presumiblemente por los parámetros activos tras la poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language), con capas GDN (gated delta network) y expertos enrutados |
| Parametros totales | 39.401.452.672 (metadatos Hub, sobre el modelo base); el nombre indica 18B |
| Parametros activos | no disponible (modelo MoE; el nombre "18B" sugiere ~18B activos, sin confirmar) |
| Longitud de contexto | 4096 tokens en la configuración de llama-server documentada |
| Tipos de cuantizacion | IQ2_XS (3,5538 BPW) para el modelo principal; proyector multimodal en f16; tensores `output_hc_*` en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo principal y `mmproj` separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE multimodal. El proceso de construcción documentado consta de cuatro fases. Primero, una poda REAP con K=128 que reduce los expertos enrutados de 256 a 128 por capa, conservando el 100 % del codificador de visión y el pool PLE completo. Inmediatamente después de la poda el modelo producía 0 de 3 llamadas a herramienta JSON válidas, lo que evidencia el daño funcional de la compresión.

Segundo, un ajuste fino supervisado de reparación (healing SFT) sobre 560 turnos, una época, con pares de retratos PPR10K y 373,47 M de parámetros entrenables (LoRA r=16 en atención/GDN, LoRA r=8 en expertos, experto compartido y router), con learning rate 3,5e-5. La pérdida bajó de 2,2752 a 0,0479 y la validación retenida alcanzó 9 de 10 JSON válidos con llamada a herramienta. Tercero, un entrenamiento con refuerzo online combinando Dr. GRPO, muestreo dinámico DAPO, Clip-Higher y una recompensa multiexperto estilo RetouchIQ (24 episodios, 19 grupos conservados, 7 pasos de optimizador), con recompensa media que pasó de −2,40 a +3,98. Cuarto, la cuantización GGUF IQ2_XS con una imatrix específica de Photo-Advisor (52 conversaciones de calibración).

La innovación destacable no es solo arquitectónica sino de pipeline: la combinación de poda de expertos con reparación SFT y RL orientada a una tarea agéntica concreta, y el uso de una imatrix derivada del dominio de uso para preservar la calidad en una cuantización de muy baja precisión (3,55 BPW).

## Capacidades

- Percepción visual multimodal sobre imágenes de entrada (retratos y métricas asociadas).
- Generación de cadenas de llamadas a herramientas en JSON estructurado, compatible con `response_format: json_schema` en endpoint OpenAI.
- Autoevaluación de métricas entre pasos de edición y ejecución de `rollback` ante degradación.
- Razonamiento agéntico multi-paso orientado a edición de imagen determinista.
- Servicio mediante llama-server con endpoint compatible con OpenAI.
- Capacidad conversacional (tag `conversational`).
- Modo de razonamiento desactivable mediante `--reasoning-budget 0` (etiquetas think gestionadas por el servidor).

## Casos de uso

- Edición agéntica de retratos: el modelo recibe un retrato y métricas de color/luminancia, y emite llamadas JSON a `editor_core` para aplicar ajustes, verificando métricas tras cada paso y revirtiendo si se produce recorte o degradación. Es el caso de uso nativo del modelo.
- Automatización de pipelines de retoque por lotes: integrado tras un servicio de extracción de métricas, puede procesar lotes de imágenes generando planes de edición estructurados y auditables en JSON.
- Asistente de revelado fotográfico con control de calidad: el autochequeo de métricas y el `rollback` permiten construir flujos donde cada edición queda validada antes de persistirse.
- Orquestación de herramientas deterministas: sirve como planificador que traduce intención visual en secuencias de llamadas a funciones con parámetros acotados, útil en arquitecturas donde el modelo no toca píxeles.
- Despliegue en hardware de consumo para prototipado: con 5.604 MiB de VRAM pico en una RTX 4060 Laptop de 8 GB, permite validar flujos agénticos multimodales en equipos modestos.
- Evaluación de técnicas de compresión de MoE: como artefacto reproducible (poda REAP + SFT + RL + cuantización con imatrix), sirve para estudiar la degradación y recuperación de capacidades tras compresión agresiva.
- Backend de demo de editor de retratos: el repositorio Photo-Advisor incluye `demo_server.py` que lo consume vía API compatible con OpenAI.

## Benchmarks y rendimiento

Evaluación end-to-end (imagen + llamada a herramienta con JSON Schema) sobre 20 retratos PPR10K retenidos, en RTX 4060 Laptop de 8 GB:

| Metrica | Valor |
|---|---|
| VRAM pico | 5.604 MiB |
| Velocidad de decodificacion | 44,47 tok/s |
| TTFT p50 | 639,7 ms |
| Procesamiento de prompt | 421,71 tok/s |
| JSON valido + llamada a herramienta | 90 % (18/20) |
| Fallos restantes | 2 por parámetros fuera de rango (`bokeh_radius_ratio=0.25 > 0.04`), no por sintaxis JSON |
| Recompensa media | +1,4622 |
| Fidelidad estructural | 0,8939 |
| Penalizacion por recorte | 0,0033 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,6 GB pico con IQ2_XS y proyector f16 en la configuración medida; el archivo principal ocupa 16,31 GiB en disco.
- GPU validadas: RTX 4060 Laptop (8 GB VRAM) según la model card.
- Cabe en GPU de consumo de 8 GB o superior; el despliegue documentado usa offload parcial a CPU de embeddings y expertos de las capas 0-13 (`-ot` con `per_layer_token_embd=CPU`, `token_embd.weight=CPU` y expertos de capas 0-13 en CPU).
- Opciones de despliegue: llama-server (documentado, con `--mmproj`, `-fa on`, caché KV `q8_0`, `-ngl 99`); otros runners compatibles con GGUF y `mmproj` no están confirmados en la información disponible.
- Latencia y throughput medidos: 44,47 tok/s de decodificación, TTFT p50 de 639,7 ms y 421,71 tok/s de procesamiento de prompt en el hardware indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-18B-VL-K128-RL-GGUF | 39.401.452.672 totales (metadatos); ~18B según nombre | 4096 (config. documentada) | GGUF IQ2_XS | Apache-2.0 | Poda REAP K=128 + SFT + RL; especializado en edición agéntica |
| Qwen/Qwen4-35B-A3B (base) | 35B A3B (según nombre) | no disponible | safetensors | no disponible | Modelo base sin poda; referencia de partida |
| Alternativas GGUF multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas en parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Modelo altamente especializado: su entrenamiento se orienta a edición de retratos con herramientas deterministas; el rendimiento en tareas generales de visión-lenguaje no está evaluado.
- Los 2 fallos de la evaluación (10 %) se deben a parámetros fuera de rango, lo que indica que el modelo puede emitir valores que violan restricciones del esquema; conviene validar rangos en el backend.
- Contexto limitado a 4096 tokens en la configuración documentada, insuficiente para conversaciones o historiales largos.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Cuantización IQ2_XS (3,55 BPW) conlleva pérdida de precisión frente a los pesos originales; la calidad fuera del dominio de calibración de la imatrix puede degradarse.
- Requiere offload parcial a CPU en GPUs de 8 GB, lo que afecta a latencia en comparación con despliegue totalmente en GPU.
- Licencia Apache-2.0 permite uso comercial, pero la model card menciona uso académico/educativo en el marco del curso PTIT; no se documentan restricciones adicionales.
- Riesgo de alucinación en la generación de parámetros de herramientas no evaluado de forma independiente.
- Sesgos conocidos no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/taiphan74/Qwen4-18B-VL-K128-RL-GGUF
- Repositorio del proyecto: https://github.com/PTIT-CLC-HK1-2026-2027/Photo-Advisor
- Informe de resultados: `docs/nckh-results-summary.md` en el repositorio anterior
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
