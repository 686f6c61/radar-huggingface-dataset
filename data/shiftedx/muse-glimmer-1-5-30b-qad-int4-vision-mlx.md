# Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX

## Resumen

Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX es una conversión no oficial a MLX del modelo Muse-Glimmer 1.5 30B de Meta, en su variante cuantizada INT4 con QAD (quantization-aware distillation) y torre de visión en BF16. La publica el usuario Shiftedx en Hugging Face y está pensada para ejecutarse en Apple Silicon mediante los motores Splash, oMLX y mlx-vlm. El modelo es multimodal (image-text-to-text) y combina un backbone de texto de 30B parámetros cuantizado a 4 bits con un encoder visual sin cuantizar.

La conversión es relevante porque preserva los códigos enteros de la cuantización original de Meta (sin recuantizar) y los reempaqueta como afín 4-bit g128 de MLX, con escalas en bf16, manteniendo una divergencia KL media de 0,074 frente al modelo BF16 de referencia. El resultado ocupa 18,6 GB en disco y alcanza unos 95 tok/s de media en un M4 Max de 64 GB con decodificación especulativa (DFlash2), lo que lo convierte en una opción práctica para inferencia local multimodal de alta calidad en portátiles y estaciones de trabajo Apple.

El repositorio tiene 38,1 GB de tamaño total (incluyendo el historial y artefactos auxiliares) y se distribuye bajo licencia Apache 2.0, sujeta además a la política de uso de Muse Glimmer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de texto + torre de vision); detalles internos no disponibles |
| Parametros totales | 30B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (QAD de Meta, reempaquetado a MLX affine 4-bit g128); torre de vision en BF16 |
| Idiomas soportados | no disponible (se menciona dominio "multilingual" en las metricas KL) |
| Licencia | Apache 2.0 + Muse Glimmer Usage Policy |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base (tipo de atención, número de capas, configuración de la torre de visión) más allá de que es un modelo multimodal de tipo image-text-to-text. La conversión de Shiftedx parte del checkpoint INT4 oficial de Meta (`meta-models/Muse-Glimmer-1.5-30B-INT4`, commit `a40eef9`) y lo reempaqueta a formato MLX affine 4-bit con grupo de 128, manteniendo los códigos enteros bit-idénticos y las escalas en bf16, sin recuantización. La torre de visión se toma sin cuantizar (BF16) del modelo `meta-models/Muse-Glimmer-1.5-30B` (commit `4bc2b40`), requisito de Splash.

La fidelidad de la conversión se documenta con métricas KL de vocabulario completo sobre 2 × 2048 tokens retenidos por dominio: KL media de 0,074 frente al BF16 de Meta (0,023 en código, 0,054 en prosa, 0,114 en agéntico, 0,104 en multilingüe). Los tensores de texto son byte-idénticos a la build anterior; el cambio de torre de visión no afecta al comportamiento textual. Se incluyen scripts reproducibles (`glimmer_int4_to_mlx.py`, `vision_bf16.py`, `patch_mlxvlm_glimmer15.py`) y sumas de verificación SHA256.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y texto (pipeline image-text-to-text).
- Razonamiento con control de esfuerzo (`reasoning_effort`: low, medium, high, xhigh).
- Generación de código y JSON estructurado (el dominio JSON alcanza 142 tok/s en Splash).
- Flujos agénticos de múltiples pasos (el benchmark "agentic" evalúa este uso).
- Capacidades multilingües (se reporta dominio multilingüe en las métricas KL).
- Decodificación especulativa mediante drafter DFlash2 (modelo asistente separado).
- Compatible con motores Splash ≥ 1.9.0, oMLX ≥ 0.8.7 y mlx-vlm/mlx-lm.

## Casos de uso

- Asistente multimodal local en Mac: el modelo procesa imágenes y texto en un M4 Max de 64 GB a ~95 tok/s, adecuado para prototipos y uso personal sin depender de la nube.
- Atención al cliente automatizada: conversaciones multi-turno con imágenes adjuntas (capturas, documentos) usando Splash u oMLX como servidor local.
- Generación de código en producción: soporta salida JSON estructurada y decodificación especulativa que acelera la generación de código (95 tok/s en código con Splash), integrable en pipelines locales de CI/CD.
- Agentes autónomos de largo horizonte: el modo `reasoning_effort` alto o xhigh está pensado para tareas agénticas largas, aunque consume hasta 5× más tokens.
- Procesamiento de documentos con imágenes: extracción de información de capturas o páginas escaneadas gracias a la torre de visión BF16 sin cuantizar.
- Evaluación e investigación de cuantización: el repositorio incluye métricas KL y scripts reproducibles, útil para estudiar el impacto de la cuantización INT4 en modelos multimodales.
- Despliegue en portátiles Apple Silicon: con 18,6 GB de pesos cabe en equipos de 32 GB o más, permitiendo inferencia offline.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Shiftedx Bench (Splash) | 124/134 |
| Shiftedx Bench (oMLX, ajustes tuneados) | 125/134 |
| KL media vs BF16 de Meta | 0,074 |
| KL código / top-1 | 0,023 / 95,0% |
| KL prosa / top-1 | 0,054 / 91,4% |
| KL agéntico / top-1 | 0,114 / 92,6% |
| KL multilingüe / top-1 | 0,104 / 87,5% |

Rendimiento por motor (M4 Max 64 GB, 1 petición, greedy, tok/s):

| Motor | Código | Prosa | Agente | JSON | Media | Prefill | Primer token (prompt agéntico de 10,7K tokens) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Splash 1.9.0 + DFlash2 | 95 | 57 | 87 | 142 | ~95 | 532 | 21,5 s |
| oMLX 0.8.7 + DFlash2 block 8 | 67 | 59 | 59 | 79 | 66 | 251 | 43,3 s |
| Sin drafter | 30 | 30 | 30 | 30 | 30 | no disponible | no disponible |

Con muestreo tuneado (temperatura 1,0), Splash alcanza 67 tok/s en un flujo y 106 tok/s combinados en 4 flujos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 18,6 GB de pesos en disco; en Apple Silicon se comparte memoria unificada, por lo que se recomienda un equipo con al menos 32 GB de RAM unificada.
- GPU recomendadas: Apple Silicon (M4 Max 64 GB es la plataforma medida). No hay soporte documentado para GPU NVIDIA en esta conversión MLX.
- Cabe en consumer: sí, en Mac con 32 GB o más de memoria unificada.
- Opciones de despliegue: Splash ≥ 1.9.0 (`splash serve --model ... --reasoning-effort low`), oMLX ≥ 0.8.7, mlx-vlm / mlx-lm (requiere `patch_mlxvlm_glimmer15.py` para imágenes no cuadradas).
- Latencia y throughput: ~95 tok/s media y 532 tok/s de prefill en M4 Max 64 GB con Splash + DFlash2; primer token en 21,5 s para un prompt agéntico de 10,7K tokens.
- Drafter recomendado: `meta-models/Muse-Glimmer-1.5-30B-assistant` (4-bit preferible a 8-bit y BF16; block size 8 mejor que 6 o 16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Plataforma |
|---|---|---|---|---|---|
| Este (Muse-Glimmer 1.5 30B QAD INT4 MLX) | 30B | no disponible | Apache 2.0 + política de uso | MLX safetensors INT4 | Apple Silicon |
| Shiftedx Muse-Glimmer 30B MXFP4 Vision MLX | 30B | no disponible | Apache 2.0 | MLX MXFP4 | Apple Silicon |
| Shiftedx Muse-Glimmer 30B MXFP8 Vision MLX | 30B | no disponible | Apache 2.0 | MLX MXFP8 | Apple Silicon |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | no disponible | Apache 2.0 | INT4 (original) | Multiplataforma |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada a Meta; el usuario debe verificar la integridad con `SHA256SUMS`.
- Licencia dual: Apache 2.0 más la Muse Glimmer Usage Policy, que puede imponer restricciones adicionales al uso comercial.
- Solo Apple Silicon: el formato MLX no se ejecuta en GPU NVIDIA ni en CPU x86 sin conversión adicional.
- Requiere Splash ≥ 1.9.0 para aprovechar la torre de visión BF16; en mlx-vlm las imágenes no cuadradas fallan sin aplicar el parche `patch_mlxvlm_glimmer15.py`.
- El modo `reasoning_effort` alto o xhigh multiplica por hasta 5 el consumo de tokens con ganancias de calidad marginales (41-42/50 con low frente a 40/50 con xhigh).
- Riesgo de alucinación no cuantificado en la información disponible; el dominio agéntico tiene la mayor divergencia KL (0,114).
- Idiomas soportados no documentados explícitamente; la métrica multilingüe muestra la mayor pérdida de fidelidad tras el código y el agéntico.
- Longitud de contexto no disponible; el prompt de prueba de 10,7K tokens sugiere soporte de al menos esa longitud.

## Enlaces

- Hugging Face: https://huggingface.co/Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Build MXFP4: https://huggingface.co/Shiftedx/Muse-Glimmer-30B-MXFP4-Vision-MLX
- Build MXFP8: https://huggingface.co/Shiftedx/Muse-Glimmer-30B-MXFP8-Vision-MLX
