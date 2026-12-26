# Youssofal/Mistral-5-Nano-MTPLX-Bare-Speed-FP16

## Resumen

Mistral 5 Nano MTPLX Bare Speed FP16 es un empaquetado cuantizado en 4 bits del modelo NemoChonk-Nano-95B-A7B-Preview publicado por Mistral (entrenado en colaboración con NVIDIA), preparado por el usuario Youssofal para su ejecución en Macs con Apple Silicon (M1 y M2) mediante el motor MTPLX. El modelo base es un Mixture-of-Experts (MoE) de 95,2 mil millones de parámetros totales, de los que 6,7 mil millones permanecen activos por token, con una ventana de contexto de 1 millón de tokens y capacidades de visión (image-text-to-text).

Este paquete concreto ocupa 56,54 GB y reduce la atención y las capas densas a 4 bits mediante una rotación de Hadamard por bloques de 32, mientras conserva los expertos en el formato MXFP4 original de Mistral byte a byte. Es la variante más pequeña y rápida de la familia MTPLX para Mistral 5 Nano, pensada sobre todo para Macs de 64 GB o más: por encima de 96 GB cabe entero en memoria; con 64 GB, MTPLX lee parte de los expertos desde el SSD.

Resulta relevante ahora porque permite ejecutar localmente un MoE de 95B con visión y decodificación especulativa (multi-token prediction) en hardware consumer de Apple sin recurrir a servidores en la nube, con una degradación medida de la distribución de salida muy contenida (divergencia KL media de 0,0303 frente a los pesos originales calculados en 32 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con multi-token prediction y decodificacion especulativa; vision integrada |
| Parametros totales | 95,2 mil millones (segun el autor del pack, modelo base NemoChonk-Nano-95B-A7B-Preview) |
| Parametros activos | 6,7 mil millones |
| Longitud de contexto | 1.048.576 tokens con todo en memoria; 258.048 tokens con 64 GB (lectura parcial desde SSD) |
| Tipos de cuantizacion | Atencion y capas densas en 4 bits (con rotacion Hadamard en bloques de 32); expertos en MXFP4 original; el tag del repo indica tambien fp16 y 8-bit como referencia de las variantes |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors, libreria mtplx (pack MLX), tamano del repo 56,5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 95,2B de parámetros totales y 6,7B activos por token, preentrenado por Mistral junto con NVIDIA. La model card del pack no detalla la composición del dataset de entrenamiento, el número de tokens usados ni si hubo etapas de RLHF o DPO, por lo que esos datos figuran como no disponibles. Tampoco se especifica el número de capas, la dimensión de las cabezas ni la topología de enrutamiento más allá de la referencia a 512 expertos por capa (se menciona "398 of 512 experts per layer in memory" en el modo con memoria reducida).

La innovación técnica principal de este empaquetado es doble. Por un lado, usa decodificación especulativa basada en multi-token prediction (MTP), que acelera la generación al predecir varios tokens futuros y validarlos en paralelo. Por otro, aplica una rotación de Hadamard en bloques de 32 antes de redondear las matrices de atención y capas densas a 4 bits, de modo que los valores atípicos se reparten entre vecinos y el error de cuantización se reduce; los expertos no se tocan y se conservan en el MXFP4 original de Mistral. El resultado es una divergencia KL media de 0,0303 y un 93,4 % de coincidencia en top-1 respecto a los pesos originales calculados en 32 bits sobre 8.192 posiciones de texto.

## Capacidades

- Generación de texto y razonamiento de varios pasos mediante niveles de esfuerzo de razonamiento configurables (low, high por defecto y xhigh, equivalente al "max" de Mistral).
- Generación de código y asistencia de programación, con integración directa en herramientas como Claude Code, Codex, OpenCode, Pi y Hermes.
- Tool calling y function calling, con soporte explícito de flujos de agentes.
- Capacidades de visión: el pipeline es image-text-to-text y el pack incluye los módulos de imagen; el autor reporta respuestas correctas a preguntas sobre una imagen.
- Decodificación especulativa mediante multi-token prediction para acelerar la inferencia.
- Modelo multilingüe que cubre alrededor de 44 idiomas europeos, asiáticos y de otras familias (ver tabla de especificaciones).
- Servidor local con APIs compatibles con OpenAI y Anthropic en `127.0.0.1:8000` mediante `mtplx serve`.
- Muestreo por defecto de Mistral: temperatura 1,0, top-p 1,0, min-p 0,005.

## Casos de uso

- Programación asistida en local en MacBook Pro o Mac Studio: el pack se arranca con `mtplx start claude-code --model ...` y se usa como backend de un asistente de código en el propio equipo; es adecuado porque el modelo activa solo 6,7B parámetros por token y soporta tool calling y contextos muy largos para revisar repositorios completos.
- Agentes autónomos de varios pasos con llamadas a herramientas: los niveles de esfuerzo de razonamiento (low/high/xhigh) permiten ajustar el coste computacional por tarea, y la ventana de 1M tokens facilita mantener el estado de una tarea larga sin perder el hilo.
- Análisis de documentos largos y recuperación aumentada (RAG): con hasta 1.048.576 tokens de contexto en máquinas de 96 GB o más, se pueden pasar manuales, contratos o bases de conocimiento enteras sin trocear; en equipos de 64 GB el límite baja a 258.048 tokens, suficiente para la mayoría de casos.
- Asistentes multimodal en local: al ser un modelo image-text-to-text, puede responder preguntas sobre capturas, diagramas o documentos escaneados sin subir datos sensibles a la nube, algo relevante en entornos con requisitos de privacidad.
- Desarrollo de herramientas de IA para usuarios de Apple Silicon: el pack se distribuye como repositorio MLX y se integra con `mtplx` (API OpenAI/Anthropic), lo que permite prototipar aplicaciones que llamen al modelo como si fuese un servicio remoto sin salir del Mac.
- Investigación en cuantización y decodificación especulativa: la disponibilidad de tres variantes comparables (Bare Speed, Optimized Speed, Optimized Quality) con divergencia KL y coincidencia top-1 publicadas lo convierte en una referencia útil para evaluar el impacto de diferentes esquemas de cuantización bajo el mismo motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica métricas de fidelidad frente a los pesos originales y de velocidad en inferencia:

| Metrica | Bare Speed FP16 (este pack) | Optimized Speed FP16 | Optimized Quality FP16 |
|---|---:|---:|---:|
| Tamano de descarga | 56,54 GB | 59,30 GB | 63,33 GB |
| Atencion y capas densas | 4 bits | 8 bits | FP16 (desde 16 bits) |
| Divergencia KL media | 0,0303 | 0,0057 | 0,0049 |
| Coincidencia top-1 | 93,4 % | 97,4 % | 97,5 % |

| Memoria disponible | Ubicacion del modelo | Velocidad relativa | Conversacion maxima |
|---|---|---:|---:|
| 64 GB | 398 de 512 expertos por capa en memoria, resto desde SSD | ~75 % | 258.048 tokens |
| 96 GB o mas | Todo en memoria | 100 % | 1.048.576 tokens |

Las cifras de velocidad se midieron en un M5 Max con el código de ruta de un M1 Max: 30, 49 y 54 tokens por segundo con 36, 48 y 64 GB simulados frente a 72 tokens por segundo con todo en memoria. No hay mediciones en hardware M1 o M2, según el propio autor.

## Requisitos de hardware

- Macs con Apple Silicon M1 o M2 y macOS 14 o posterior; requiere MTPLX 3.2 o superior.
- 96 GB o más de memoria unificada: el modelo entra completo (1M de contexto y velocidad 100 %).
- 64 GB: funciona parcialmente desde SSD; velocidad aproximada del 75 % de la máxima y 258.048 tokens de contexto máximo.
- Menos de 64 GB: el pack no cabe; el autor recomienda modelos más pequeños de MTPLX.
- No es compatible con GPUs NVIDIA o AMD: la librería es MLX (Apple Silicon).
- Despliegue: app MTPLX, `mtplx start`, `mtplx serve` (APIs OpenAI y Anthropic en `127.0.0.1:8000`) o `pip install mtplx`.
- Rendimiento observado: 54 tokens/s con 64 GB simulados y 72 tokens/s con todo en memoria, ambos en un M5 Max usando la ruta de código de un M1 Max.

## Comparativa con modelos similares

| Variante | Tamano | Atencion/dense | Divergencia KL | Top-1 | Licencia |
|---|---:|---|---:|---:|---|
| Bare Speed FP16 (este) | 56,54 GB | 4-bit | 0,0303 | 93,4 % | mistral-5-ecosystem-open-weight-license |
| Optimized Speed FP16 | 59,30 GB | 8-bit | 0,0057 | 97,4 % | mistral-5-ecosystem-open-weight-license |
| Optimized Quality FP16 | 63,33 GB | FP16 | 0,0049 | 97,5 % | mistral-5-ecosystem-open-weight-license |

Las tres alternativas comparten el mismo modelo base (NemoChonk-Nano-95B-A7B-Preview) y la misma licencia; la diferencia está en el equilibrio entre tamaño/velocidad y fidelidad a los pesos originales. Los packs sin sufijo FP16 están dirigidos a chips M3, M4 y M5 y no se comparan aquí en detalle porque el autor no incluye sus cifras en esta model card. No se dispone de comparativas con modelos de otras familias (por ejemplo, otros MoE de ~100B) en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado datos de evaluación estándar (benchmarks académicos), por lo que no se puede verificar la calidad general del modelo más allá de las métricas de fidelidad de cuantización.
- La cuantización a 4 bits introduce una pérdida medible frente a los pesos originales: 93,4 % de coincidencia top-1 y divergencia KL de 0,0303, frente a 97,5 % y 0,0049 en la variante Optimized Quality; para tareas sensibles a la precisión conviene considerar esa variante.
- El modelo se ejecuta solo en macOS con Apple Silicon mediante MLX; no hay soporte para CPUs x86 ni GPUs NVIDIA en esta distribución.
- Con 64 GB el modelo lee expertos del SSD, lo que reduce la velocidad al ~75 % y recorta el contexto máximo a 258.048 tokens.
- La licencia es "mistral-5-ecosystem-open-weight-license" (campo license: other): es imprescindible revisar el archivo LICENSE.md antes de cualquier uso comercial, ya que las condiciones no están detalladas en la ficha.
- El autor no ha medido el rendimiento en M1 ni M2 reales; las cifras de velocidad provienen de un M5 Max usando la ruta de código de M1 Max.
- Riesgo habitual de alucinación en modelos generativos; no se han publicado tasas de error concretas para este pack.
- La model card no detalla la composición del dataset de entrenamiento ni procesos de alineación (RLHF/DPO), lo que limita la evaluación de sesgos conocidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Bare-Speed-FP16
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante Optimized Speed FP16: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Speed-FP16
- Variante Optimized Quality FP16: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality-FP16
- Variantes para M3, M4 y M5: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Speed, https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Bare-Speed y https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality
- Motor y aplicación MTPLX: https://mtplx.com
