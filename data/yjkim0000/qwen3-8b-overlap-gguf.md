# yjkim0000/Qwen3-8B-Overlap-GGUF

## Resumen

Qwen3-8B-Overlap-GGUF es una exportación en formato GGUF del modelo Qwen3-8B de Alibaba Qwen, publicada por el usuario yjkim0000 bajo licencia Apache 2.0. No se trata de una nueva versión del modelo ni de un fine-tuning convencional, sino de un artefacto de investigación centrado en la compresión del caché de clave-valor (KV cache) mediante una técnica propietaria denominada ROKI, que combina agrupación de pares de RoPE, entrenamiento en tres etapas (R/P/S) y selección de KV con anchos mixtos.

El modelo conserva los 8.200.190.976 parámetros del Qwen3-8B original y los pesos en BF16, pero incorpora en el propio GGUF matrices R/P/S posteriores a la normalización RMSNorm de Q/K, junto con el orden de frecuencias de RoPE nativo (theta 1.000.000). El objetivo declarado es reducir el coste de memoria del KV cache en inferencia de contexto largo sin reentrenar el modelo base, manteniendo la fidelidad respecto a un profesor FP16 nativo.

Es relevante ahora porque propone una vía poco habitual para optimizar la inferencia de modelos de 8B en contextos de hasta 128K tokens, un escenario cada vez más demandado en agentes y RAG. Sin embargo, su uso requiere un fork de investigación de llama.cpp con acceso restringido, lo que limita seriamente su adopción en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B base) con RoPE nativo; caché KV con agrupación R/P/S |
| Parámetros totales | 8.200.190.976 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 128K en pruebas offline de extrapolación nativa; 32.768 configurado en el ejemplo de ejecución |
| Tipos de cuantización | Pesos en BF16 (GGUF); caché KV mixto: K `q2_0_q4_0_head`, V `q3_0`, con longitudes residuales de 128 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer decoder-only denso de 8.200 millones de parámetros con 36 capas Transformer. Sobre esa arquitectura, la exportación incorpora un esquema de compresión del KV cache basado en tres componentes: agrupación de pares de frecuencias RoPE, entrenamiento de rotaciones (R), ordenación de canales por importancia de pares (P) y aprendizaje de escalas recíprocas Q/K (S). La agrupación se calibra con WikiText-2 usando ventanas separadas A4/B8/C4 sobre prefijos de 2K, 8K, 16K, 32K, 64K y 128K, con C4 reservado para validación y decisiones de agrupación voraz.

El entrenamiento R/P/S emplea ventanas disjuntas de PG-19 (32 de entrenamiento, 8 de validación y 8 de test por longitud). R aprende rotación durante 1.024 actualizaciones, P ordena canales por importancia de pares y S aprende escalas recíprocas Q/K durante otras 1.024 actualizaciones, todo con Adam, learning rate máximo de 5e-4, 32 pasos de warmup y decaimiento coseno hasta 5e-5, con 16 queries por actualización. La función de pérdida compara la contribución de cada cabeza KV tras la proyección de salida con un profesor FP16 nativo, normalizada por el error C0 sin agrupar. La reselección final evalúa 17 candidatos S en validación con V3 y residual relativo a query de 128. Las pruebas de humo de inferencia usaron un prompt de 901 tokens, residual 128 y ocho tokens generados.

## Capacidades

- Generación de texto conversacional y de contexto largo, heredadas del Qwen3-8B base.
- Razonamiento multi-paso y matemáticas, propias del modelo base Qwen3.
- Generación de código, con soporte del modelo base para lenguajes habituales.
- Inferencia con contexto extendido (hasta 128K en pruebas offline de extrapolación nativa).
- Compresión del KV cache en tiempo de ejecución mediante tipos mixtos K `q2_0_q4_0_head` y V `q3_0`.
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta exportación concreta; depende del soporte del fork ROKI.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre compresión de KV cache: el artefacto permite reproducir experimentos de agrupación RoPE y evaluar la fidelidad frente a un profesor FP16 en contextos de 2K a 128K, usando los manifiestos y checksums incluidos.
- Evaluación de inferencia de contexto largo en 8B: útil para medir latencia y consumo de memoria con caché mixto en prompts de decenas de miles de tokens, comparando con el Qwen3-8B original.
- Reproducción de pruebas NIAH: los experimentos YaRN NIAH mencionados en la model card permiten validar la extrapolación nativa del modelo en tareas de recuperación de aguja en pajar.
- Auditoría de artefactos: los ficheros `EXPORT_SUMMARY.json`, `INFERENCE_SMOKE.json`, `ARTIFACTS.json` y `SHA256SUMS` permiten verificar la integridad del export y comparar hashes.
- Prototipado de asistentes conversacionales con memoria extendida en entornos de investigación controlados, siempre que se disponga del fork ROKI autorizado.
- Estudio comparativo de esquemas de cuantización de caché (K2/4 mixto frente a FP16) en cargas de trabajo de generación larga con temperatura 0 y semilla fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta pruebas de humo de inferencia (prompt de 901 tokens, residual 128, ocho tokens generados) y experimentos NIAH con YaRN, sin cifras comparativas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para pesos: aproximadamente 16,4 GB en BF16 (tamaño del repo GGUF); no cabe en GPUs de consumo de 8-12 GB sin cuantización adicional de pesos.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de consumo con 24 GB o más (RTX 3090, RTX 4090) para pesos BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con 24 GB, aunque el contexto largo y el caché residual de 128 reducen el margen disponible.
- Opciones de despliegue: exclusivamente el fork de investigación ROKI de llama.cpp (revisión `5834e82f1900a4c50cadbaa949d1d450d9fff6bf` de `yejin00/rope_specinfer_roki.cpp`), con compilación CUDA (`-DGGML_CUDA=ON`) y banderas `-ctk q2_0_q4_0_head -ctv q3_0 --k-residual-length 128 --v-residual-length 128 -fa on`.
- Un build genérico de llama.cpp puede no reconocer los campos GGUF ni las opciones de caché mixto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-Overlap-GGUF | 8.200 M | Hasta 128K (extrapolación nativa) | Apache 2.0 | GGUF BF16 | Requiere fork ROKI autorizado; caché KV mixto |
| Qwen/Qwen3-8B | 8.200 M | 32K nativo, extensible | Apache 2.0 | Safetensors, GGUF | Modelo base oficial, ecosistema estándar |
| Meta Llama 3.1 8B | 8.030 M | 128K | Llama 3.1 Community | Safetensors, GGUF | Contexto largo nativo, amplio soporte |
| Mistral 7B v0.3 | 7.250 M | 32K | Apache 2.0 | Safetensors, GGUF | Referencia de 7-8B con contexto medio |

## Limitaciones y advertencias

- El código fuente del fork ROKI está en acceso restringido (`yejin00/rope_specinfer_roki.cpp`); sin autorización no es posible ejecutar el modelo tal como se documenta.
- Un llama.cpp estándar probablemente no cargará correctamente el GGUF ni interpretará los campos R/P/S y de frecuencia.
- La reproducibilidad de las puntuaciones reportadas exige el runtime histórico de evaluación, el protocolo de prompt y el manifiesto del dataset, no incluidos en el repo.
- Riesgo de alucinación y sesgos: no evaluado en esta exportación; hereda los del Qwen3-8B base, no documentados aquí.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe más allá del modelo base.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero la dependencia del fork de investigación con acceso restringido puede impedir el despliegue comercial real.
- La cuantización del caché KV a tipos mixtos (K2/4, V3) puede degradar la fidelidad en contextos muy largos; la model card solo valida con residual 128 y pruebas de humo limitadas.
- Fecha de creación del repo (2026-12-03) y escasa tracción (129 descargas, 0 likes) sugieren un artefacto de investigación, no un modelo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/yjkim0000/Qwen3-8B-Overlap-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del fork ROKI (acceso restringido): `yejin00/rope_specinfer_roki.cpp`, revisión `5834e82f1900a4c50cadbaa949d1d450d9fff6bf`
- Metadatos de export: `gguf/EXPORT_SUMMARY.json` (dentro del repo)
- Resultado de prueba de humo: `gguf/INFERENCE_SMOKE.json` (dentro del repo)
- Checksums: `gguf/SHA256SUMS` (dentro del repo)
- Manifiesto de artefactos: `ARTIFACTS.json` (dentro del repo)
- Licencia: `LICENSE` (dentro del repo)
