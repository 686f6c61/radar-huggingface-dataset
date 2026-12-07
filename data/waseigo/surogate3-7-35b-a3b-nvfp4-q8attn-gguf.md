# waseigo/Surogate3.7-35B-A3B-NVFP4-Q8attn-GGUF

## Resumen

Surogate3.7-35B-A3B-NVFP4-Q8attn-GGUF es una conversión a formato GGUF para llama.cpp del modelo Surogate 3.7, un ajuste fino empresarial orientado a agentes desarrollado por Invergent sobre la base Qwen3.5-35B-A3B-Base. El modelo original emplea una arquitectura Mixture-of-Experts (MoE) con 35 000 millones de parámetros totales y aproximadamente 3000 millones activos por token, combinando atención completa con atención lineal en un esquema híbrido de 40 capas más un bloque MTP (multi-token prediction) para decodificación especulativa nativa.

La relevancia de esta ficha concreta reside en el proceso de conversión: el autor (waseigo) traslada los tensores NVFP4 nativos del checkpoint original sin recuantizar el payload de 4 bits de los expertos enrutados, y mapea la ruta densa FP8 (atención, atención lineal y `lm_head`) a Q8_0 en lugar de BF16. Según la model card, esta decisión produce una trayectoria del drafter MTP mediblemente mejor, con una aceptación de 0,80 en contextos poco profundos y 0,49 a 194 000 tokens de profundidad, y un decode entre un 48 % y un 55 % más rápido que una conversión densa en BF16.

El paquete incluye además el proyector de visión en BF16 (`mmproj`), de modo que texto, imagen y herramientas funcionan en una sola descarga. El contexto nativo es de 262 144 tokens y la licencia es Apache 2.0. El modelo está pensado para servirse en llama.cpp sobre hardware Blackwell (sm_120) con la ruta nativa FP4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (`qwen35moe`): 10 bloques de atención completa + 30 bloques de atención lineal, más 1 bloque MTP |
| Parámetros totales | 35B (etiqueta del modelo); el fichero safetensors del repo declara 446 571 248 parámetros, dato probablemente parcial o de un componente |
| Parámetros activos | ~3B (8 expertos activos de 256 enrutados) |
| Longitud de contexto | 262 144 tokens nativos |
| Tipos de cuantización | NVFP4 en expertos enrutados (120 tensores), Q8_0 en ruta densa (131 tensores), BF16 en embeddings, expertos compartidos, escalares recurrentes y bloque MTP (192 tensores), F32 en normas y sidecars de escala (550 tensores) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (file type 39, MOSTLY_NVFP4); proyector de visión en GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base es un MoE con 256 expertos enrutados de los que se activan 8 por token, distribuidos en 40 capas que alternan 10 bloques de atención completa con 30 bloques de atención lineal, más un bloque MTP adicional (`block_count 41`, `nextn_predict_layers 1`). La receta de cuantización upstream emplea compressed-tensors 0.19.1 en modo `mixed-precision`: NVFP4 sobre los expertos enrutados, FP8-e4m3 sobre atención, atención lineal y `lm_head`, y BF16 en el resto, incluida la torre de visión y la cabeza MTP.

La conversión a GGUF se realizó con llama.cpp mainline en el commit `afe77e18f` (build b12624), usando `--outtype bf16 --fp8-as-q8`. El flag `--fp8-as-q8` es obligatorio para que el conversor nombre correctamente el tipo de fichero, y `prepare_metadata` sobrescribe el outtype a MOSTLY_NVFP4. Se requiere una versión de llama.cpp con soporte del dialecto GGUF de compressed-tensors en precisión mixta; árboles anteriores rechazan la receta de dos grupos y no invierten las escalas globales. La torre de visión se exporta por separado como `mmproj` con proyector `qwen3vl_merger` (27 bloques, hidden 1152, patch 16, fusión espacial 2).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo agéntico como objetivo declarado del ajuste fino.
- Procesamiento de imagen y texto combinados (`image-text-to-text`) mediante el proyector de visión incluido.
- Soporte de tool calling y function calling a través de plantillas Jinja (`--jinja`).
- Razonamiento multi-paso y flujos de agente, potenciado por el bloque MTP para decodificación especulativa.
- Decodificación especulativa nativa con `--spec-type draft-mtp`, con aceptación del drafter de 0,80 en contextos poco profundos y 0,49 a 194 000 tokens.
- Contexto largo efectivo: se procesó un prompt de 196 022 tokens de extremo a extremo a contexto 262 144.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Agentes autónomos con contexto largo: el modelo puede mantener una tarea de múltiples pasos sobre decenas de miles de tokens gracias a su ventana de 262 144 y al drafter MTP que acelera la generación iterativa.
- Automatización de atención al cliente en inglés: conversaciones multi-turno con historial extenso y tool calling para consultar sistemas internos, servido en llama.cpp con plantilla Jinja.
- Análisis de documentos e imágenes combinados: el proyector de visión permite extraer información de capturas, diagramas o formularios junto con texto en un único pipeline.
- Generación de código asistida en pipelines de CI/CD: el soporte de function calling y el modo agéntico permiten integrarlo en herramientas que invocan APIs o ejecutan comandos.
- Procesamiento de repositorios o bases de conocimiento completas: con 196 000 tokens de contexto verificados, es viable resumir o consultar corpus extensos en una sola pasada.
- Despliegue en hardware de consumo: con 14,6 y 14,5 GiB residentes por tarjeta en 2× 16 GB, permite prototipar agentes en estaciones con GPU Blackwell sin infraestructura de centro de datos.
- Extracción de información estructurada con herramientas: combinación de visión y tool calling para clasificar y enrutar entradas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de verificación y servicio:

| Métrica | Valor |
|---|---|
| Fidelidad FP8 → Q8_0 (error medio relativo) | ≤ 0,66 % de la media de |w| |
| Bit-exactitud del payload NVFP4 | Byte-idéntica en superbloques muestreados |
| Aceptación del drafter MTP (superficial) | 0,80 |
| Aceptación del drafter MTP (194 k de profundidad) | 0,49 |
| Prompt processing superficial | 3 478 t/s (n=2 260) |
| Generación superficial | 150,5 t/s |
| Prompt processing a 196 022 tokens | 2 442 t/s |
| Generación a 196 022 tokens | 70,7 t/s |
| Mejora de decode frente a denso BF16 | +48 % a +55 % en todas las profundidades |

## Requisitos de hardware

- VRAM estimada: unos 14,6 GiB por tarjeta en configuración de 2× 16 GB con reparto tensorial y grafo en caliente; el fichero principal pesa 23,09 GB y el proyector 0,9 GB.
- GPU recomendadas: tarjetas Blackwell (sm_120) para aprovechar la ruta nativa FP4 (`BLACKWELL_NATIVE_FP4`); se verificó en 2× 16 GB de consumo.
- Cabe en GPU de consumo: sí, en dos tarjetas de 16 GB; no se documenta un despliegue en una sola tarjeta de consumo.
- Opciones de despliegue: llama.cpp build b12624 o superior con soporte del dialecto NVFP4 de compressed-tensors; `llama-cli`, `llama-mtmd-cli` y servidor con `--jinja`.
- Flags de referencia: `--ctx-size 262144 --parallel 1 -fa on -ctk q8_0 -ctv q8_0 -ctkd q4_0 -ctvd q4_0 --mmproj mmproj-Surogate3.7-35B-A3B-BF16.gguf --no-mmproj-offload --image-min-tokens 1024 --jinja --spec-type draft-mtp --spec-draft-n-max 2 --temp 1.0 --top_p 0.95`.
- Latencia y throughput: 150,5 t/s de generación en contexto superficial y 70,7 t/s a 196 000 tokens de profundidad, con prompt processing de 3 478 y 2 442 t/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato y disponibilidad |
|---|---|---|---|---|
| Surogate3.7-35B-A3B-NVFP4-Q8attn-GGUF (este) | 35B totales, ~3B activos | 262 144 | Apache 2.0 | GGUF NVFP4/Q8_0, llama.cpp b12624+ |
| surogate/Surogate3.7-35B-A3B-NVFP4 (base) | 35B totales, ~3B activos | 262 144 | Apache 2.0 | Safetensors con compressed-tensors mixto |
| waseigo/Ornith-1.5-35B-A3B-NVFP4-Q8attn-GGUF | 35B totales, ~3B activos | no disponible | no disponible | GGUF, misma receta de conversión |
| Qwen/Qwen3.5-35B-A3B-Base | 35B totales, ~3B activos | no disponible | no disponible | Safetensors |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de fidelidad factual.
- La conversión introduce un artefacto conocido: algunas filas denormales (|w| ~1e-37) en tensores `linear_attn.in_proj_qkv` tempranos se codifican como cero porque su escala de bloque fp16 subyace a cero; el autor lo califica de inofensivo.
- Requiere llama.cpp ≥ b12624 con soporte del dialecto NVFP4 de compressed-tensors; versiones anteriores fallan al cargar o no invierten las escalas globales.
- La ruta nativa FP4 está verificada en sm_120 (Blackwell); en otras arquitecturas el rendimiento y la compatibilidad no están garantizados.
- El despliegue verificado usa 2× 16 GB con reparto tensorial; no se documenta funcionamiento en una sola GPU de consumo.
- El proyector de visión está pensado para permanecer en RAM del host (`--no-mmproj-offload`), lo que añade requisitos de memoria del sistema.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.5 y del ajuste fino de Invergent antes de uso comercial en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/waseigo/Surogate3.7-35B-A3B-NVFP4-Q8attn-GGUF
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B-NVFP4
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Repack hermano de referencia: https://huggingface.co/waseigo/Ornith-1.5-35B-A3B-NVFP4-Q8attn-GGUF
