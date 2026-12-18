# scaryrawr/NemoChonk-Nano-95B-A7B-Preview-MXFP4-MXFP8

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MXFP4-MXFP8 es una conversión a formato MLX del modelo mixto de expertos Mistral 5 Nano (NemoChonk) de 95B, publicada por el usuario scaryrawr para ejecutarse en Apple Silicon mediante el servidor oMLX. El modelo base, desarrollado por Mistral AI, combina 95,2B de parámetros totales con 6,7B activos por token, acepta entrada de texto e imagen y ofrece una ventana de contexto de 1M de tokens con esfuerzo de razonamiento configurable.

La conversión preserva los expertos enrutados en MXFP4 originales (copiados byte a byte), almacena el resto del tronco en MXFP8 y 8-bit affine, y mantiene el codificador visual en BF16, reduciendo el peso en disco a 54,38 GiB. Incluye además una cabeza de predicción multi-token (MTP) de 3 tokens para decodificación especulativa.

Su relevancia radica en que permite ejecutar un MoE de 95B con contexto de un millón de tokens en hardware de Apple Silicon con 128 GB de memoria unificada, con una degradación de calidad mínima frente a la referencia en BF16 (KL media de 0,0038 y 97,4% de acuerdo en top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixto de expertos (MoE) con atención dispersa y capas de atención lineal GDP; `model_type: mistral_large5` |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (grupo 32) en expertos enrutados; MXFP8 (grupo 32) en expertos compartidos y proyecciones; 8-bit affine (grupo 64) en embeddings, LM head y proyecciones GDP; BF16 en codificador visual, normas y router |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX safetensors (`model-*.safetensors` con índice), más `params.json`, `tekken.json` y tokenizer Hugging Face |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 512 expertos enrutados por capa MoE y selección top-10, complementado con expertos compartidos y MLPs densos. Incorpora proyecciones de atención dispersa (`qkv`/`o`), proyecciones de atención lineal GDP (`wqkv_gate`/`o`) y proyecciones latentes down/up del MoE. El codificador visual y su adaptador se mantienen en BF16 para preservar la calidad en tareas de imagen-texto.

Sobre el entrenamiento del modelo base no se proporcionan datos en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO). La conversión de scaryrawr no modifica ni reentrena ningún peso: los expertos enrutados MXFP4 se copian sin cambios, el resto del tronco se redondea a MXFP8 usando las escalas de bloque propias del checkpoint, y el tokenizer se convierte de `tekken.json` a `tokenizer.json` de Hugging Face. El chat template se reescribió para oMLX y se validó contra el encoder V15 de `mistral-common` con 35 casos de prueba, obteniendo prompts idénticos a nivel de token.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (`low`, `high`, `max`); no existe un modo sin razonamiento.
- Comprensión de imágenes (pipeline `image-text-to-text`) mediante codificador visual en BF16.
- Generación de código y matemáticas, con decodificación especulativa vía cabeza MTP de 3 tokens.
- Soporte de tool calling / function calling con el formato de Mistral, parseado por oMLX.
- Razonamiento multi-paso y uso en agentes, con ventana de contexto de hasta 1M de tokens.
- Capacidades multilingües en 50 idiomas.
- Modo de razonamiento con etiquetas think, devuelto en el campo `reasoning_content` por oMLX.
- Parámetros de muestreo recomendados: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto muy largo (hasta 1M de tokens) y admite entrada de imágenes, útil para tickets con capturas de pantalla.
- Generación de código en producción: soporta tool calling y decodificación especulativa MTP, integrándose en pipelines de CI/CD o asistentes de código con latencia de 74-78 tok/s en M4 Max.
- Análisis de documentos extensos con imágenes: informes, contratos o manuales técnicos de cientos de páginas combinando texto y figuras dentro de la ventana de 1M tokens.
- Agentes autónomos multi-paso: el razonamiento configurable (`low`/`high`/`max`) permite ajustar el coste computacional según la complejidad de la tarea.
- Traducción y procesamiento multilingüe: cobertura de 50 idiomas, incluyendo lenguas de bajos recursos como nepalí, serbio o gaélico.
- Asistencia matemática y científica: el modo de razonamiento `high` o `max` con etiquetas think favorece problemas de varios pasos.
- Desarrollo local en Apple Silicon: despliegue en Mac con 128 GB de memoria unificada sin depender de GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye mediciones de calidad de la cuantización y velocidad:

| Medición | Referencia BF16 | Esta conversión |
|---|---|---|
| Perplejidad `docs/CONTRIBUTING.md` (768 tokens) | 7,160 | 7,169 |
| Perplejidad `README.md` (2.000 tokens) | 3,729 | 3,716 |
| Perplejidad `omlx/scheduler.py` (2.000 tokens) | 4,247 | 4,236 |
| Perplejidad `omlx/settings.py` (2.000 tokens) | 3,217 | 3,214 |
| KL divergencia media vs. referencia | — | 0,0038 |
| Acuerdo top-1 vs. referencia | — | 97,4% |

| Medición de velocidad (Apple M4 Max, 128 GB, macOS 27.2.1) | Resultado |
|---|---|
| Decodificación greedy, MTP off, prompt de 256 tokens | 69,1 tok/s |
| Servidor oMLX, MTP on, respuesta de código de 512 tokens (3 ejecuciones) | 74,1-78,1 tok/s |
| Tamaño cargado reportado por oMLX | 54,58 GB |
| Throughput bajo carga sostenida (calentamiento) | ~50 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 54,58 GB cargados según oMLX; el repo ocupa 58,5 GB en disco.
- Hardware objetivo: Apple Silicon con memoria unificada; la medición se realizó en un Apple M4 Max (Mac16,6) con 128 GB.
- No cabe en GPUs consumer de 24 GB ni en configuraciones de 64 GB con margen amplio; requiere al menos ~64 GB de memoria unificada y se recomienda 128 GB para contexto largo.
- Despliegue: exclusivamente mediante oMLX (commit `360255b` o posterior; `0d5c445` añade los kernels fusionados de decodificación MoE). Las versiones fijadas de `mlx-lm` y `mlx-vlm` no implementan `mistral_large5`.
- Instalación vía Homebrew: `scaryrawr/formulae/omlx`.
- Latencia/throughput: 69,1 tok/s greedy sin MTP; 74,1-78,1 tok/s con MTP en servidor; cae a ~50 tok/s bajo carga sostenida por calentamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MXFP4-MXFP8 (esta conversión) | 95,2B totales / 6,7B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | MLX, solo oMLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | Pesos originales en Hugging Face |
| Alternativas de mismo tamaño o tarea | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" con términos propios; revisar `LICENSE.md` antes de uso comercial.
- La conversión solo funciona con oMLX; no es compatible con `mlx-lm`, `mlx-vlm` ni con el pull request upstream `jundot/omlx#6567`, que no estaba fusionado a fecha de 2026-12-17.
- El modelo no tiene modo sin razonamiento: `reasoning_effort: "none"` se renderiza como `low`, por lo que siempre genera tokens de razonamiento.
- La cuantización MXFP4/MXFP8 introduce una degradación pequeña pero medible (KL 0,0038, 97,4% de acuerdo top-1 frente a BF16).
- El rendimiento cae bajo carga sostenida (~50 tok/s frente a 74-78 tok/s) por calentamiento del equipo.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; aplicar las advertencias de seguridad de la model card de Mistral.
- La cabeza MTP y el formato de tool calling dependen de que oMLX parsee correctamente el formato de Mistral.
- El alcance del recuento de parámetros no está verificado según la metadata de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/scaryrawr/NemoChonk-Nano-95B-A7B-Preview-MXFP4-MXFP8
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio oMLX: https://github.com/scaryrawr/omlx
- Pull request upstream oMLX: https://github.com/jundot/omlx/pull/6567
