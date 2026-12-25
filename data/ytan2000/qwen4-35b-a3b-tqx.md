# YTan2000/Qwen4-35B-A3B-TQX

## Resumen

Qwen4-35B-A3B-TQX es una cuantización del modelo Qwen4-35B-A3B (un transformer MoE de 35 000 millones de parámetros totales y 3 000 millones activos) realizada por el usuario independiente YTan2000 para el motor de inferencia tqLLM. El modelo base es propiedad de Qwen (Alibaba), mientras que esta versión cuantizada se publica bajo licencia Apache 2.0 y utiliza el formato propietario TQX en lugar de los formatos GGUF estándar convencionales.

El objetivo de esta cuantización es hacer viable un modelo MoE de 35B en tarjetas gráficas de consumo: la variante TQX_M ocupa 15,88 GiB (media de 3,89 bits por peso) y está pensada para GPUs de 16 GB, mientras que TQX_mini ocupa 7,82 GiB y apunta a tarjetas de 8 GB. Según el autor, TQX_M conserva un 95,00 % de fidelidad respecto al original BF16 (KL 0,0513), y TQX_mini un 78,37 % (KL 0,2437).

La relevancia principal reside en el mecanismo de cuantización: no se limita al redondeo, sino que ajusta parcialmente los pesos cuantizados contra el modelo original. Además, incorpora la cabeza MTP (multi-token prediction) para decodificación especulativa y mantiene una ventana de contexto configurable de hasta 65 536 tokens. La contrapartida es la dependencia estricta de tqLLM 3.8.0 o superior y de una GPU NVIDIA; no funciona en macOS ni con llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), derivada de Qwen4-35B-A3B; incluye cabeza MTP integrada |
| Parametros totales | 35 000 millones (metadatos del Hub: 56 376 690 560 pesos) |
| Parametros activos | 3 000 millones |
| Longitud de contexto | Hasta 65 536 tokens (configurada con `--context 65536`); ejemplo con DFlash2 a 32 768 |
| Tipos de cuantizacion | TQX_M (3,89 bits por peso, 15,88 GiB) y TQX_mini (7,82 GiB sin capa draft); tabla de palabras en Q8_0 |
| Idiomas soportados | No disponible (la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF modificado con tipos de tensor propietarios de tqLLM (no compatible con llama.cpp estándar) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer con capas de mezcla de expertos del tipo MoE: 35B parámetros totales con 3B activos por token, lo que permite velocidad de inferencia propia de un modelo de 3B con capacidad representacional de 35B. La cuantización de YTan2000 conserva todas las capas y expertos del original, tanto en TQX_M como en TQX_mini, y aplica un ajuste posterior de parte de los pesos cuantizados contra el modelo BF16 original para reducir la deriva; según el autor, ni la calibración ni el ajuste utilizaron textos de QuantMark.

El formato TQX incluye una cabeza MTP (multi-token prediction) integrada para decodificación especulativa y mantiene la tabla de palabras en Q8_0, tomada sin cambios de ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF. La parte 2 del repositorio (21,76 GB) es esa tabla de palabras y permanece en memoria del sistema, no en VRAM. La visión del modelo base no está incluida en esta versión. La model card no proporciona detalles sobre dataset de entrenamiento del modelo base, número de tokens ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (evaluados en MMLU-Pro).
- Generación de código (evaluada en HumanEval+).
- Tool calling y function calling (evaluados en BFCL v3).
- Decodificación especulativa mediante cabeza MTP integrada o drafter externo DFlash2.
- Contexto largo de hasta 65 536 tokens, útil para resumen de documentos extensos.
- Ajuste de pesos posterior a cuantización (no solo redondeo).
- No incluye visión ni entrada multimodal.
- Idiomas concretos no disponibles en la model card.

## Casos de uso

- **Asistente de código en estación de trabajo con RTX 3090 o similar**: TQX_M con drafter DFlash2 alcanza 410 tokens/s en generación de código según datos del autor, lo que permite autocompletado interactivo sin latencia perceptible.
- **Generación estructurada de JSON en backend**: el modelo mantiene 488 tokens/s en salida JSON con DFlash2, lo que lo hace adecuado para pipelines de extracción de datos y clasificación con esquema fijo.
- **Agentes con tool calling**: BFCL v3 con 702 aciertos de 800 indican soporte sólido para encadenar llamadas a funciones; el autor recomienda TQX_M sobre TQX_mini para tareas de agente por mejor fidelidad.
- **Resumen de documentos largos**: con contexto de 65 536 tokens y velocidad de lectura de 6 223-6 343 tokens/s en RTX 3090, es viable procesar contratos o informes extensos en una sola pasada.
- **Despliegue en equipo con GPU de 16 GB**: TQX_M con MTP alcanza 171 tokens/s en código y 180 en matemáticas en RTX 5060 Ti, suficiente para servicios internos de baja concurrencia.
- **Evaluación de modelos MoE comprimidos en 8 GB**: TQX_mini permite ejecutar un MoE de 35B en tarjetas como RTX 3060 o 4060 Ti de 8 GB, útil para prototipado y pruebas locales.
- **Pipelines de CI con generación de tests unitarios**: las cifras de HumanEval+ (151 de 164 para TQX_M) apoyan casos de generación de pruebas y revisión automática de código.

## Benchmarks y rendimiento

Tabla de tareas reales publicada por el autor (mismas preguntas y mismo evaluador para las tres cuantizaciones):

| Test | TQX_M (15,88 GiB) | FITQ2 3.75 (15,86 GiB) | KFC 3.50 (15,80 GiB) |
|---|---:|---:|---:|
| HumanEval+ (164) | 151 | 149 | 146 |
| BFCL v3 (800) | 702 | 694 | 706 |
| MMLU-Pro (1 400) | 1 130 | 1 125 | 1 134 |

El propio autor señala que las diferencias entre las tres cuantizaciones no superan el margen de azar.

Métricas de fidelidad frente al BF16 original:

| Variante | Tamaño | Bits/peso | Score (100 × exp(−KL)) | KL | Corpus |
|---|---:|---:|---:|---:|---|
| TQX_M | 15,88 GiB | 3,89 | 95,00 % | 0,0513 | 70 textos QuantMark (72 743 tokens) |
| TQX_mini | 7,82 GiB | no disponible | 78,37 % | 0,2437 | 210 textos QuantMark (211 298 tokens) |

Comparativa de TQX_mini contra Morrowmake FITQ2 1.75bpw: 78,37 % frente a 75,32 % (KL 0,244 frente a 0,283) en los 210 textos; en textos de agente y tool use, FITQ2 obtiene 0,141 de KL frente a 0,114 de TQX_mini. Según el autor, estos scores son de sus propias ejecuciones y no son entradas oficiales del tablero QuantMark.

Velocidad en tokens por segundo (un usuario, decodificación greedy, mediana de cinco prompts, tqLLM 3.8):

| Configuración | Código | Matematicas | Historia | JSON | Resumen largo | Lectura |
|---|---:|---:|---:|---:|---:|---:|
| RTX 3090 24 GB, DFlash2 | 410 (377-426) | 475 (416-550) | 209 (193-227) | 488 (444-564) | 223 (210-258) | 6 343 (6 264-6 482) |
| RTX 3090 24 GB, MTP | 328 (304-343) | 344 (316-352) | 201 (194-213) | 376 (354-386) | 247 (230-267) | 6 223 (6 043-6 326) |
| RTX 5060 Ti 16 GB, MTP | 171 (171-184) | 180 (171-194) | 116 (106-116) | 206 (192-225) | 121 (117-131) | 2 644 (2 558-2 780) |

## Requisitos de hardware

- VRAM: TQX_M requiere una GPU de 16 GB o más (la model card apunta a tarjetas de 16 GB con parte de los expertos en RAM del sistema; 32 GB de RAM del sistema recomendados). TQX_mini está pensada para GPUs de 8 GB, con 32 GB de RAM del sistema recomendados.
- GPU: el autor ha probado en RTX 3090 24 GB y RTX 5060 Ti 16 GB. Requiere NVIDIA; no funciona en Mac.
- Software: tqLLM 3.8.0 o superior obligatorio. No es compatible con llama.cpp, Ollama ni LM Studio por el tipo de tensor propietario.
- Descarga: TQX_M son 39,3 GB (incluye parte 2 de 21,76 GB de tabla de palabras en Q8_0). TQX_mini son 30,67 GB, también en dos partes que deben mantenerse en la misma carpeta.
- Drafter adicional: DFlash2 Q8_0 mejora la velocidad en código, matemáticas, historias y JSON en RTX 3090; MTP integrado es más rápido para resúmenes largos.
- Throughput según tabla del autor: 410 tokens/s en código en RTX 3090 con DFlash2; 171 tokens/s en código en RTX 5060 Ti con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen4-35B-A3B-TQX_M | 35B MoE (3B activos) | 65 536 | Score 95,00 % (KL 0,0513) | Apache 2.0 | HF (requiere tqLLM) |
| FITQ2 3.75 (Morrowmake y terceros) | 35B MoE | no disponible | HumanEval+ 149, BFCL 694, MMLU-Pro 1 125 | según repo del autor | HF |
| KFC 3.50 | 35B MoE | no disponible | HumanEval+ 146, BFCL 706, MMLU-Pro 1 134 | según repo del autor | HF |
| Morrowmake FITQ2 1.75bpw (8 GB) | 35B MoE | no disponible | Score 75,32 % (KL 0,283) | según repo del autor | HF |

Las tres cuantizaciones de ~16 GiB están estadísticamente igualadas en MMLU-Pro, HumanEval+ y BFCL v3 según los datos del autor. TQX_mini supera a FITQ2 1.75bpw en los 210 textos QuantMark, aunque se queda por detrás en tareas de agente y tool use.

## Limitaciones y advertencias

- Dependencia de tqLLM 3.8.0+: no hay soporte para llama.cpp, Ollama ni LM Studio.
- Requiere GPU NVIDIA; no ejecuta en silicio de Apple ni en CPU.
- El repo no incluye visión, pese a que el modelo base puede tenerla en su versión original.
- La fidelidad de TQX_mini (78,37 %) es notablemente inferior a TQX_M (95,00 %); el autor recomienda TQX_M para todo si la GPU dispone de 16 GB.
- Los scores publicados no están registrados en el tablero oficial QuantMark; son mediciones propias del autor.
- Ventana de contexto de 65 536 tokens: mayor longitud no soportada según la model card.
- Riesgo de alucinación inherente a modelos generativos; no hay datos de calibración de confianza.
- Sesgos conocidos del modelo base no documentados en la ficha de la cuantización; idiomas soportados no declarados.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar términos del modelo base Qwen4-35B-A3B.
- Tamaño real de descarga (39,3 GB TQX_M, 30,67 GB TQX_mini) mucho mayor que el tamaño en VRAM por la tabla de palabras en Q8_0.
- Velocidad publicada por el autor en condiciones de un solo usuario y decodificación greedy; concurrencia real degradará el throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YTan2000/Qwen4-35B-A3B-TQX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GGUF de referencia para la tabla de palabras: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantización comparada FITQ2 1.75bpw: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ2-1.75bpw
- Motor tqLLM: https://tqllm.com
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
