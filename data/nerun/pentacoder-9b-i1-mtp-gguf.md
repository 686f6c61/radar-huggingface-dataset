# nerun/PentaCoder-9B-i1-MTP-GGUF

## Resumen

PentaCoder-9B-i1-MTP-GGUF es una distribución de cuantizaciones GGUF del modelo PentaCoder-9B, un merge basado en Qwen3.5-9B orientado a generación de código y flujos agénticos. Lo publica el usuario nerun sobre las cuantizaciones imatrix de mradermacher, y su rasgo diferencial es la incorporación de un bloque MTP (Multi-Token Prediction) embebido que habilita decodificación especulativa nativa en llama.cpp mediante `--spec-type draft-mtp`.

El modelo base es un merge de Qwen3.5-9B que originalmente no incluye tensores MTP. Este repositorio los injerta copiando tensor por tensor un bloque MTP extraído de Qwen3.5-9B original (vía el repositorio a4lg/Qwen3.5-9B-MTP-ONLY-GGUF), sin reentrenamiento. Además sustituye la plantilla de chat por la versión corregida de froggeric (v22.5), embebida en los metadatos del GGUF.

La relevancia práctica es doble: por un lado ofrece un modelo de código de ~9B en un rango de cuantizaciones amplio (de ~2,9 GB a ~7,6 GB), apto para GPU de consumo; por otro, el bloque MTP embebido permite acelerar la generación sin cargar un modelo draft separado, con tasas de aceptación reportadas de ~0,6–0,7. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5-9B, con bloque MTP embebido para decodificación especulativa |
| Parámetros totales | ~9B (el dato de safetensors del repo, 456.010.480, no corresponde al modelo completo; no disponible el recuento exacto) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la configuración de ejemplo usa `-c 0`, contexto nativo del modelo) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para visión) |

## Arquitectura y entrenamiento

El modelo principal es un transformer denso derivado de Qwen3.5-9B, un merge publicado por mradermacher en cuantizaciones imatrix. Este repositorio no entrena nada: copia los tensores del modelo principal sin cambios y les añade un bloque MTP (`blk.32.*`) procedente de Qwen3.5-9B original. El bloque MTP comparte `token_embd` y `output` con el modelo principal, de modo que cada archivo solo crece ~0,2 GiB respecto a la cuantización original y consume menos VRAM que cargar un draft separado.

La innovación técnica es la decodificación especulativa con cabecera MTP embebida, ejecutable en llama.cpp con `--spec-type draft-mtp`. La cabecera fue entrenada sobre Qwen3.5-9B, no sobre PentaCoder-9B, por lo que la aceptación del draft es aproximada (~0,6–0,7 según el autor) y no óptima. La plantilla de chat se reemplaza por Qwen-Fixed-Chat-Templates v22.5. No se dispone de información sobre el dataset de entrenamiento del merge base ni sobre fases de RLHF/DPO.

## Capacidades

- Generación de texto conversacional y razonamiento, con etiqueta `reasoning` en el modelo.
- Generación de código y asistencia en tareas de programación (orientación `code`).
- Flujos agénticos y multi-step (etiqueta `agentic`).
- Decodificación especulativa nativa mediante bloque MTP embebido.
- Capacidades de visión mediante proyectores mmproj incluidos (heredados de Qwen3.5-9B, no entrenados con este merge).
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de código en local: el modelo puede integrarse en editores o CLI para autocompletado y generación de funciones, ejecutándose en GPU de consumo gracias a las cuantizaciones de 4–6 GB.
- Aceleración de inferencia en llama.cpp: el bloque MTP embebido permite activar decodificación especulativa sin cargar un draft aparte, útil en despliegues con VRAM limitada donde un segundo modelo no cabría.
- Pipelines agénticos de refactorización: con orientación agéntica, puede encadenar pasos de análisis, edición y verificación sobre repositorios, siempre que se valide la salida.
- Prototipado rápido en estaciones de trabajo modestas: las cuantizaciones IQ2/IQ3 (~3–4,5 GB) permiten probar el modelo en equipos con 8 GB de VRAM.
- Generación de documentación técnica y explicaciones de código: el modelo conversacional puede resumir y documentar fragmentos de código en flujos de CI.
- Experimentación con decodificación especulativa: sirve como banco de pruebas para medir tasas de aceptación del draft MTP en distintos quants y configuraciones de `--spec-draft-n-max`.
- Descripción de imágenes en entornos de desarrollo (capturas de UI, diagramas): disponible vía mmproj, con la advertencia de que los proyectores no fueron entrenados con este merge.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad de generación (no de calidad) con el quant IQ4_XS en una AMD Radeon RX 6600M (8 GB), Ryzen 5 5000 y 32 GB DDR4-3200, llama.cpp build b12230. La información disponible se corta en la tabla; solo se confirma que `--spec-draft-n-max 2` fue consistentemente algo mejor que 3, y que valores de 1 o ≥4 fueron más lentos. En 8 GB de VRAM con `-ub 1024` o `-ub 2048`, la generación con MTP cayó a ~22 t/s.

| Configuración | Generación (t/s) | Aceptación del draft |
|---|---|---|
| Sin MTP (baseline) | No disponible (dato truncado) | No aplica |
| MTP, `--spec-draft-n-max 2` | No disponible (dato truncado) | ~0,6–0,7 (reportado por el autor) |
| MTP, `--spec-draft-n-max 3` | No disponible (dato truncado) | No disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde ~2,9 GB (IQ1_S) hasta ~7,6 GB (Q6_K); un quant intermedio IQ4_XS ocupa ~5,4 GB y Q4_K_M ~5,8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más para quants Q4; 12–16 GB para Q5/Q6 con contexto amplio. El autor valida funcionamiento en AMD RX 6600M (8 GB).
- Cabe en GPU de consumo: sí, desde 4 GB (quants IQ1/IQ2) hasta 8 GB (Q4) y 12 GB+ (Q5/Q6).
- Opciones de despliegue: llama.cpp (requiere build con soporte `--spec-type draft-mtp`, p. ej. b12230 o superior); llama-server; no se mencionan vLLM, TGI ni Ollama en la información.
- Latencia y throughput: el autor reporta ~22 t/s con MTP en 8 GB de VRAM usando `-ub 1024`/`-ub 2048`; el resto de cifras de la tabla están truncadas en la información disponible.
- Ajuste: se recomienda `-ngl auto -c 0 -fit on -fitc 32768 -fa on -np 1 -ctk q8_0 -ctv q8_0` con `--temp 0.6 --top-k 20 --min-p 0.0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PentaCoder-9B-i1-MTP (este) | ~9B | No disponible | Apache 2.0 | GGUF en HF | MTP embebido, visión vía mmproj heredado |
| PentaCoder-9B-i1 (mradermacher) | ~9B | No disponible | Apache 2.0 | GGUF en HF | Sin bloque MTP; requiere draft separado para especulación |
| Qwen3.5-9B | ~9B | No disponible | No disponible | HF | Modelo base del merge; incluye MTP original |
| Qwen3.5-9B-MTP-ONLY (a4lg) | ~9B | No disponible | No disponible | GGUF en HF | Solo bloque MTP, usado como donante |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El bloque MTP fue entrenado sobre Qwen3.5-9B, no sobre PentaCoder-9B; la aceptación del draft (~0,6–0,7) es subóptima y puede variar por quant y prompt.
- Los proyectores de visión (mmproj) provienen de Qwen3.5-9B y nunca se entrenaron con los pesos de este merge: las descripciones de imágenes pueden ser menos precisas.
- Requiere una build de llama.cpp con soporte `--spec-type draft-mtp`; versiones anteriores no funcionarán.
- No se debe pasar el archivo como `--model-draft`; el bloque MTP ya está embebido.
- En 8 GB de VRAM, micro-batches grandes (`-ub 1024` o superior) degradan el throughput con MTP (~22 t/s).
- Riesgo de alucinación inherente a modelos de ~9B, especialmente en código y razonamiento multi-paso; se recomienda validación.
- Sesgos conocidos: no disponibles en la información.
- Idiomas soportados: no disponibles; verificar antes de usar en producción multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y del merge original.
- El dato de "parámetros totales" del repo (456 M) no corresponde al modelo completo; no usarlo como referencia de tamaño.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerun/PentaCoder-9B-i1-MTP-GGUF
- Modelo base (cuantizaciones): https://huggingface.co/mradermacher/PentaCoder-9B-i1-GGUF
- Donante del bloque MTP: https://huggingface.co/a4lg/Qwen3.5-9B-MTP-ONLY-GGUF
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Proyectores de visión (mmproj): https://huggingface.co/mradermacher/Qwen3.5-9B-GGUF
- Plantillas de chat corregidas: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- llama.cpp (soporte MTP draft): no disponible enlace directo en la información
