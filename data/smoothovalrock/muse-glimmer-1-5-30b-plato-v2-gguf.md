# smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Plato-v2-GGUF es una familia de cuantizaciones GGUF del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario smoothovalrock bajo la variante Plato v2. El modelo original es un transformer multimodal de 30.000 millones de parámetros que acepta entradas de imagen y texto (pipeline image-text-to-text) con capacidades de razonamiento, generación de código, tool calling y uso agéntico. La versión Plato v2 aplica entrenamiento nativo sobre la retícula INT4 del modelo base, ajuste con profesores duales y decodificación especulativa DFlash-2.

La contribución diferencial de esta variante es de eficiencia: según la model card, reduce el consumo de tokens de razonamiento en algoritmos competitivos un 39,9 % (de 12.635 a 7.593 tokens, equivalente a respuestas 1,55 veces más rápidas en tiempo de reloj), eleva la tasa de acierto en despacho paralelo de herramientas al 66,7 % (2,28 veces respecto a la versión anterior) y mantiene deriva de cuantización de exportación nula. Se distribuye en tres niveles de VRAM: 9,6 GiB (EvoPress-12GB), 12,1 GiB (IQ3_M) y 14,6 GiB (INT4-Q4_K), lo que permite ejecutarlo en GPU de 12, 16 y 24 GB.

El repositorio suma 8.232 descargas desde su creación el 20 de diciembre de 2026 y está pensado para despliegue local con llama.cpp, Ollama y LM Studio, incluyendo soporte declarado para ROCm y CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), según se deduce del pipeline image-text-to-text; arquitectura interna no detallada en la información disponible |
| Parametros totales | 30B (según el nombre del modelo; recuento sin verificar según Hugging Face) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa `-c 65536` (65.536 tokens) |
| Tipos de cuantizacion | INT4 (Q4_K, INT4-Q4_K), IQ3_M, EvoPress-12GB; cuantización nativa INT4 con group size 256 (`gs=256`) e imatrix |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MITNC-1.0 (MIT + No Claude) para los deltas, cuantización y evaluación; pesos base `meta-models/Muse-Glimmer-1.5-30B` bajo Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de Meta, un modelo multimodal de 30B parámetros con encoder de visión ViT-G/14 y pipeline image-text-to-text. La variante Plato v2 parte de la versión nativa INT4 del base (`meta-models/Muse-Glimmer-1.5-30B-INT4`) y se entrena directamente sobre la retícula de cuantización INT4 con group size 256, lo que según el autor produce deriva de cuantización de exportación nula (`0.0000` KL con `ste_gs256`). El ajuste emplea destilación con dos profesores: Amazon Ergo 1.1T y DeepSeek-V4.1-Flash-1214, supervisados mediante CKA (análisis de similitud de representaciones por kernel). También se etiqueta el uso de DR-GRPO, un método de optimización por política, aunque la model card no detalla su configuración.

Sobre el modelo cuantizado se añade decodificación especulativa DFlash-2 (Plato-v4), que el autor reporta como un +20,3 % de velocidad en modo greedy para código y uso de herramientas respecto a DFlash v3, alcanzando 440,9 tokens por segundo en una RX 7900 XTX de 24 GB. La cuantización se realiza con imatrix y se ofrecen tres variantes: EvoPress-12GB (9,6 GiB), IQ3_M (12,1 GiB) e INT4-Q4_K (14,6 GiB). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think, según la model card: "efficient-thinking" y "token-efficient").
- Generación y edición de código, con evaluación en tareas de ingeniería de software (deepswe-mini).
- Razonamiento matemático y algorítmico (mencionado en la métrica de tokens de razonamiento en "Hard Algos").
- Comprensión de imágenes: pipeline image-text-to-text con encoder ViT-G/14.
- Tool calling y function calling, con despacho paralelo de herramientas (métrica ATEM al 66,7 %).
- Capacidades agénticas y razonamiento multi-paso (etiquetas "agentic" y "tool-calling").
- Decodificación especulativa DFlash-2 integrada para acelerar inferencia en código y uso de herramientas.
- Multilingüe: solo inglés declarado.

## Casos de uso

- Asistente de código en IDE local: el modelo resuelve tareas de reparación de repositorios reales (auditoría de 16 repositorios Docker de deepswe-mini con 9/16 resueltos y cero regresiones sobre 79.948 pruebas P2P), por lo que puede integrarse en flujos de autocompletado y edición agéntica dentro de un editor con 14,6 GiB de VRAM.
- Agente de ingeniería de software en CI/CD: con tool calling y despacho paralelo de herramientas al 66,7 %, puede orquestar llamadas a compiladores, tests y gestores de paquetes en pipelines automáticos de revisión de pull requests.
- Automatización de atención al cliente con imágenes: al aceptar entradas de imagen y texto, sirve para clasificar capturas de error, tickets con adjuntos o documentación escaneada en un flujo conversacional local sin enviar datos a la nube.
- Extracción de información de documentos: el pipeline image-text-to-text permite procesar facturas, formularios y capturas para poblar bases de datos estructuradas, con despliegue en una GPU de 12 GB usando la variante EvoPress-12GB.
- Razonamiento eficiente en portátiles y equipos sin GPU dedicada: la reducción del 39,9 % en tokens de razonamiento hace viable usar el modelo IQ3_M (12,1 GiB) en Mac con memoria unificada o mediante llama.cpp en CPU, donde el ahorro de tokens se traduce directamente en tiempo de respuesta.
- Servidor de inferencia en GPU de consumo: con INT4-Q4_K en una tarjeta de 24 GB (por ejemplo RX 7900 XTX con ROCm) y DFlash-2 se alcanzan hasta 440,9 tok/s en tareas de código, suficiente para servir a varios usuarios concurrentes en herramientas internas.
- Evaluación comparativa de modelos de razonamiento: el modelo sirve como referencia local para reproducir benchmarks de SWE (deepswe-mini) y de eficiencia de tokens frente a modelos propietarios, sin depender de API externas.

## Benchmarks y rendimiento

Los datos comparativos publicados en la model card se refieren a auditorías internas de la familia Plato; no hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Métrica | Stock Muse-Glimmer-1.5-30B-INT4 | Plato v2 |
|---|---|---|
| Despacho paralelo de herramientas (ATEM) | Línea base | 66,7 % (2,28× vs v1) |
| Tokens de razonamiento (Hard Algos) | 12.635 | 7.593 (-39,9 %; 1,55× más rápido) |
| Deriva de cuantización de exportación (KL) | 0,0000 | 0,0000 (ste_gs256) |
| Velocidad especulativa DFlash-2 | Soportado | 440,9 tok/s (7900 XTX 24 GB) |

| Evaluación deepswe-mini (auditoría del base) | Resultado |
|---|---|
| Repositorios resueltos | 9/16 (56,25 %) |
| Pruebas F2P | 622/771 |
| Pruebas P2P | 79.948/79.948 (0 regresiones) |
| Comparación declarada | Claude Opus 4.8 (max) 55,0 %; Muse Spark 1.2 816B (xhigh) 54,69 %; GPT-5.6-Luna (xhigh) 54,69 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: tres variantes publicadas con tamaños de archivo de 9,6 GiB (EvoPress-12GB), 12,1 GiB (IQ3_M) y 14,6 GiB (INT4-Q4_K).
- GPU recomendadas: la model card cita tarjetas AMD RX 7900 XTX de 24 GB con ROCm (440,9 tok/s con DFlash-2) y soporte CUDA en general; no se especifican modelos NVIDIA concretos.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB (variante EvoPress-12GB), 16 GB (IQ3_M) y 24 GB o más (INT4-Q4_K). También funciona en Mac con memoria unificada y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (servidor con `-ngl 999 -fa on --jinja`), Ollama (`ollama run hf.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF:Fast-INT4-Q4_K`) y LM Studio (`lms get smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF`).
- Latencia y throughput: 440,9 tok/s en RX 7900 XTX de 24 GB con decodificación especulativa DFlash-2 en modo greedy para código y herramientas; la reducción de tokens produce una mejora de 1,55× en tiempo de respuesta sobre cualquier hardware, con valores citados de 40 tok/s en portátil, 85 tok/s en Mac Studio y más de 200 tok/s en GPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Plato-v2-GGUF | 30B | No disponible (ejemplo `-c 65536`) | MITNC-1.0 + Apache-2.0 del base | Hugging Face, GGUF, Ollama, LM Studio |
| Muse-Glimmer-1.5-30B-INT4 (base) | 30B | No disponible | Apache-2.0 (según la model card) | Hugging Face (`meta-models`) |
| Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF | 30B | No disponible | No disponible (misma familia) | Hugging Face (smoothovalrock) |

No se dispone de datos de contexto ni de benchmarks estándar para trazar una comparativa más amplia con modelos de la misma categoría; no disponible.

## Limitaciones y advertencias

- Alcance de idioma limitado: solo inglés declarado, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia MITNC-1.0 (MIT + No Claude): los deltas y la cuantización no pueden usarse con Claude ni en contextos que la cláusula "No Claude" restrinja; verificar el archivo LICENSE antes de uso comercial. Los pesos base siguen bajo Apache-2.0.
- El recuento de parámetros (30B) está marcado como no verificado por Hugging Face; no debe usarse para inferir tamaño de pesos ni VRAM.
- Los benchmarks citados en la model card (deepswe-mini, ATEM, tokens de razonamiento) proceden de evaluaciones del propio autor y no de organismos independientes; conviene reproducirlos antes de decisiones de producción.
- Riesgo de alucinación no evaluado en la información disponible; el modelo es multimodal y de razonamiento, por lo que las salidas sobre imágenes o código deben validarse en flujos críticos.
- Las cifras de velocidad (440,9 tok/s) corresponden a una configuración específica (RX 7900 XTX, 24 GB, DFlash-2, modo greedy) y no son extrapolables a otros entornos.
- La cuantización INT4 puede degradar la precisión en tareas no evaluadas pese a la deriva KL reportada como nula en exportación.
- La model card menciona una variante "Heretic-Uncensored" con abliteración; los costes de seguridad de esa variante no aplican a esta, pero el autor agrupa ambos modelos y conviene no asumirlos equivalentes.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Variante sin censura: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF
- Colección Plato Muse Glimmer 1.5: https://huggingface.co/collections/smoothovalrock/plato-muse-glimmer-15-native-int4-and-heretic-ggufs-6b2750599166be37cabc2400
- Dataset de evaluación deepswe-mini: https://huggingface.co/datasets/LocalLLaMA/deepswe-mini
- GitHub (platos-key y kernel W4A8 gfx1100): https://github.com/Clifford-Swartz/platos-key
- Substack del autor: https://smoothovalrock.substack.com
- X del autor: https://x.com/SmoothOvalRock
- Licencia MITNC-1.0: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF/blob/main/LICENSE
