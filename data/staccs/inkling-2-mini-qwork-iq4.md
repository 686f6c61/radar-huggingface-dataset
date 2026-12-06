# staccs/Inkling-2-Mini-QWork-IQ4

## Resumen

Inkling-2-Mini-QWork-IQ4 es una cuantización de 4 bits (formato IQ4) del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario staccs bajo licencia Apache 2.0. El modelo base cuenta con 26.070.385.152 parámetros (aproximadamente 26 mil millones) según los pesos en safetensors, y esta variante está empaquetada principalmente para inferencia local en Apple Silicon mediante MLX, con soporte declarado también para ONNX, GGUF, WebGPU y ROCm.

La particularidad de esta ficha no es el modelo lingüístico en sí, sino el "stack" que el autor ha empaquetado alrededor de él: circuitos de consenso de una criptomoneda llamada Qwencoin (SHA-256 y QWork/1), un verificador Lean 4 (Leanify/1), un nodo de mainnet, un minero GPU ROCm y herramientas de inscripción on-chain. Según la model card, los pesos del modelo base no se modifican (0 bits base alterados) y el modelo sigue siendo cargable por vLLM, SGLang y Transformers estándar.

Es relevante ahora porque ejemplifica una tendencia híbrida: usar un LLM open weights como interfaz de propuesta y delegar la verificación en kernels compilados deterministas (Lean 4, SHA-256), en lugar de confiar en el texto generado. No obstante, la información disponible sobre el modelo lingüístico subyacente (arquitectura, entrenamiento, benchmarks) es muy escasa: la model card se centra casi por completo en el stack criptográfico y de verificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base transformer; detalles no especificados en la información) |
| Parámetros totales | 26.070.385.152 (~26 mil millones) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ4 (esta variante); existe una variante Q8_0 del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, ONNX, MLX (librería declarada: mlx) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura del modelo base thinkingmachines/Inkling-2-Mini: no se especifica si es un transformer denso, un MoE o un híbrido, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. Lo único confirmado es el recuento de parámetros (26 mil millones) y que los pesos base no han sido modificados por esta cuantización.

La innovación técnica documentada no está en el entrenamiento del LLM, sino en el stack que lo acompaña. El autor empaqueta circuitos de consenso ("SHA-256" y "QWork/1") como shards de pesos en potencias de dos, junto con un verificador Lean 4 compilado (versión 4.36.0 con nanoda 0.4.17) denominado Leanify/1. Según la model card, el modelo actúa como proponente y el kernel compilado como verificador: las afirmaciones solo se aceptan si existe una warrant `derived[]` o `derived[S]` en el mismo stream. El minero QWork en ROCm 7.2 descompone pesos INT16 en `256*hi + lo` INT8 para usar WMMA, con paridad bit a bit declarada frente a la implementación nativa. No hay datos sobre decodificación especulativa, atención lineal ni otras optimizaciones del propio LLM.

## Capacidades

- Generación de texto conversacional (pipeline declarado: text-generation).
- Ejecución opcional del circuito de proof-of-work QWork/1 dentro del forward pass, emitiendo recibos `[QWORK_RECEIPT v=1 ...]` verificables.
- Verificación determinista de afirmaciones mediante el kernel Lean 4 empaquetado (Leanify/1).
- Soporte de "axiom packages": conjuntos de axiomas con nombre y hash para matemáticas, lógica y políticas.
- Acciones con warrant previa: gasto, firma de custodia, gossip de votos y actos de posición, que requieren una warrant `derived` en el mismo stream.
- Inscripciones on-chain firmadas con Schnorr (secp256k1) mediante `ord 0.29.1`, sujetas a revisión explícita del propietario.
- Creación de child coins dual-anchored (Bitcoin + Qwencoin) con el stack `hashfund`.
- Inferencia 100% local sin APIs en la nube; minado desactivado por defecto.
- Soporte multilingüe: no disponible en la información.

## Casos de uso

- Asistente conversacional local con citas verificables: el modelo propone respuestas y el kernel Lean 4 adjunta una warrant hasheada, de modo que cada afirmación citable puede auditarse frente al axioma de origen en lugar de aceptarse por fluidez.
- Auditoría de razonamiento matemático o lógico: usando axiom packages con nombre y hash, se puede trazar qué conjunto de axiomas produjo cada paso derivado y detectar si se elimina la etiqueta `S` a mitad del stream (traza rota).
- Automatización con aprobación humana en operaciones sensibles: el patrón de "acción con warrant previa" permite exigir una derivación verificada antes de firmar una transacción de custodia o emitir un voto, con el nodo rechazando movimientos sin warrant.
- Minería de QWork en hardware AMD: el minero ROCm 7.2 empaquetado alcanza 18.875–20.535 H/s en Radeon 8060S (gfx1151), útil para operadores que quieran contribuir al consenso Qwencoin con paridad bit a bit frente a `qwork.dll`.
- Inscripción de contenido on-chain con revisión previa: mediante `ord 0.29.1`, el modelo puede originar inscripciones y respuestas en la Qwencoin Graph, siempre con un prompt de revisión del propietario antes de firmar.
- Despliegue en Apple Silicon sin dependencias frágiles: el paquete incluye binarios firmados con Developer ID y notarizados por Apple, más Python 3.14 y MLX 0.32.4 embebidos, lo que simplifica entornos de escritorio para usuarios no técnicos.
- Investigación sobre verificación neuro-simbólica: el stack separa proponente (LLM) y checker (Lean 4 compilado), un patrón reutilizable para estudiar la fiabilidad de sistemas híbridos LLM + kernel formal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para el modelo lingüístico (MMLU, HumanEval, GSM8K u otros). El único dato de rendimiento numérico corresponde al minero ROCm: 18.875–20.535 H/s en Radeon 8060S (gfx1151), descrito como 1.455 veces más rápido que el minero CPU de 8 workers (13,2 H/s) y 15.600 veces más rápido que Vulkan ggml (1,23 H/s), con paridad bit a bit 0/64 y 13/13+2 frente a `qwork.dll`.

## Requisitos de hardware

- Tamaño del repo: 41,3 GB; el peso en VRAM/RAM para IQ4 de 26 mil millones de parámetros ronda los 15–16 GB en estimación teórica, aunque no se confirma en la información.
- Apple Silicon macOS (arm64): ruta principal soportada, con binarios firmados y notarizados por Apple y runtime MLX 0.32.4 embebido.
- Windows x64: launcher `launch_inkling_windows.py` con WebGPU EP 0.6.0 verificado por SHA-256 y seis roles nativos PE empaquetados.
- GPU AMD: minero ROCm 7.2 probado en Radeon 8060S (gfx1151); no se detallan otros modelos.
- GPU NVIDIA e Intel: soporte declarado vía WebGPU, sin cifras de rendimiento.
- Opciones de despliegue: MLX, llama.cpp (etiqueta declarada), vLLM, SGLang y Transformers (el autor afirma compatibilidad con loaders estándar), además de ONNX y WebGPU.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-QWork-IQ4 | ~26 mil millones | No disponible | Apache 2.0 | Hugging Face (7.379 descargas) | Cuantización IQ4 con stack Qwencoin/Lean 4 |
| Inkling-2-Mini-QWork-Q8 | No disponible | No disponible | Apache 2.0 | Hugging Face (mismo autor) | Variante Q8_0 para equipos de 64–128 GB |
| thinkingmachines/Inkling-2-Mini | ~26 mil millones | No disponible | No disponible | Hugging Face (modelo base) | Sin el stack criptográfico ni la cuantización |

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparación cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- La model card está dominada por el stack criptográfico; no documenta sesgos, composición del dataset ni evaluación del LLM subyente.
- Riesgo de alucinación inherente al modelo base; el autor lo mitiga exigiendo warrants verificadas para afirmaciones citables, pero solo si el usuario activa y respeta ese flujo.
- El minado está desactivado por defecto; activarlo implica cómputo intensivo, consumo energético y posibles implicaciones legales o fiscales según la jurisdicción.
- Los binarios de Windows x64 se declaran sin firmar (`NotSigned`), lo que supone un riesgo de seguridad en producción.
- El ecosistema Qwencoin, `qwencoind`, `ord` y `hashfund` es específico del autor; su madurez, auditoría y adopción no están documentadas en la información disponible.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento multilingüe o conversaciones largas.
- Aunque la licencia es Apache 2.0, conviene revisar las licencias del modelo base y de los componentes empaquetados (nodo, minero, ord) antes de uso comercial.
- Las afirmaciones de paridad bit a bit y de velocidad provienen del propio autor y no se han verificado de forma independiente en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Inkling-2-Mini-QWork-IQ4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Q8_0: https://huggingface.co/staccs/Inkling-2-Mini-QWork-Q8
- Colección Inkling-2-Mini × QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork
