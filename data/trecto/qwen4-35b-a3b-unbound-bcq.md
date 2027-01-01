# Trecto/Qwen4-35B-A3B-Unbound-BCQ

## Resumen

Qwen4-35B-A3B-Unbound-BCQ es una cuantización en formato BCQ v3.0 del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.3, un ajuste fino sin censura (uncensored) de Qwen4-35B-A3B. Lo publica el usuario Trecto y está pensado específicamente para ejecutarse en GPUs AMD BC-250 mediante el runtime PreonStar (p36), no en llama.cpp ni en vLLM. El resultado es un empaquetado de 47,4 GB que mantiene 11,80 GiB de VRAM residente y alcanza entre 96 y 148 tokens por segundo en decodificación sobre una BC-250.

El modelo original es un MoE de 35B de parámetros totales con aproximadamente 3B activos por token (metadatos del Hub: 20.480.458.752 parámetros en los pesos publicados). Soporta entrada imagen-texto y está orientado a casos de uso de agentes, código y matemáticas, con cobertura multilingüe de al menos ocho idiomas. La versión Unbound elimina la capa de seguridad del modelo base, por lo que el autor advierte explícitamente de que no debe exponerse a usuarios finales sin moderación propia.

La relevancia actual reside en que demuestra una vía de cuantización nativa para hardware AMD BC-250 con decodificación especulativa (MTP) activada, algo poco habitual en el ecosistema. El pack está bajo licencia Apache 2.0, aunque el modelo base tiene sus propios términos de atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atención, capas GatedDeltaNet y cabeza MTP; 40 capas y 256 expertos enrutados por capa |
| Parámetros totales | 35B nominales (20.480.458.752 en los pesos publicados según metadatos del Hub) |
| Parámetros activos | A3B (aproximadamente 3B activos por token) |
| Longitud de contexto | Contexto seguro de ~128K con cuantización Q8/Q4 y ~180K con Q4/Q4 (MTP desactivado) en BC-250 de 16 GB; el ejemplo de servidor usa `-c 65536` |
| Tipos de cuantización | BCQ v3.0 con mezcla: cabeza `q8r` (58.969 filas calientes) + `nf4b` (189.351 filas frías); opción PLE en `Q8_0`; visión en `q6r` o `q8r` |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar y multilingüe |
| Licencia | Apache 2.0 (con términos de atribución heredados del modelo base nokeep) |
| Formato de pesos | BCQ v3.0 nativo (no GGUF); safetensors por componentes: `experts/`, `ple/`, `trunk.safetensors`, `head.safetensors`, `mtp.safetensors`, `vision/mmproj-*.safetensors`; requiere PreonStar (`p36`) commit `4882b3d` o superior |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa, complementado con proyecciones GatedDeltaNet, un experto compartido y una cabeza de predicción multi-token (MTP) para decodificación especulativa. El ajuste Unbound de nokeep labs modifica sustancialmente el modelo: según la diferencia de tensores publicada, cambian los 256 expertos enrutados en las 40 capas (gate_up 0,7 %, down 3,8 %), las proyecciones de atención q/k/v/o y los in/out de GatedDeltaNet (hasta 3,9 %), y de forma destacada `lm_head` (22,5 %, descrito como corrección multilingüe) y los 31 tensores de la cabeza MTP (hasta 34 %). `embed_tokens`, routers y PLE se mantienen sin cambios según el diff.

La cuantización BCQ v3.0 elimina el rango dinámico completo por capa y reparte precisión entre filas: 58.969 filas calientes (21.446 que acumulan el 99,5 % de la masa en eval6 de Unbound más 37.523 que cubren el 99,5 % de la masa en una calibración de Wikipedia en 20 idiomas) se conservan en `q8r`, mientras que 189.351 filas frías pasan a `nf4b`. Con la cabeza completa en `q8r`, la KL medida sobre Wikipedia retenida en PreonStar es 0,0032 con un 98,87 % de acuerdo top-1, con mayores pérdidas en chino y coreano (0,0049 y 0,0078 frente a 0,0016 en español o 0,0017 en árabe). El modelo retiene la cabeza MTP reentrenada, lo que permite decodificación especulativa con una pérdida de rendimiento de solo el 5 % respecto al Qwen4 base.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas (los dominios evaluados en eval6 incluyen tools, agentic_code, math y chat).
- Entrada multimodal imagen-texto (`pipeline_tag: image-text-to-text`), con soporte de proyector de visión en formato BCQ nativo (`q6r` o `q8r`) y compatibilidad con el mmproj GGUF del modelo original.
- Uso de herramientas y function calling: las métricas de eval6 muestran una perplejidad de 1,438 frente a 1,425 del profesor BF16 y un 97,44 % de coincidencia top-1 en el dominio de herramientas.
- Comportamiento agéntico y razonamiento multi-paso (dominio agentic_code evaluado con 10.013 tokens).
- Multilingüe en eight idiomas declarados más categoría multilingüe; la cabeza fue ajustada específicamente por nokeep para corregir deficiencias multilingües (22,5 % de cambio en `lm_head`).
- Decodificación especulativa mediante MTP (parámetros `--mtp-draft 5 --mtp-margin 1.0` en el runtime).
- Modo sin censura: sigue instrucciones dañinas que Qwen4-35B-A3B declina, sin capa de seguridad añadida.
- Carga opcional de la tabla PLE en `Q8_0` mediante mapeo de memoria del host (20,27 GiB).

## Casos de uso

- Atención al cliente conversacional: con ~128K de contexto seguro en BC-250 de 16 GB, el modelo mantiene conversaciones multi-turno extensas con historial completo, aunque conviene anteponer una capa de moderación por el carácter uncensored del ajuste.
- Automatización de agentes sobre APIs internas: el 97,44 % de coincidencia top-1 en el dominio de herramientas lo hace apto para pipelines de function calling con esquemas relativamente estables, siempre respaldados por validación sintáctica en servidor.
- Generación de código en producción: sirve para asistencia en el editor y generación de parches dentro de un pipeline de CI/CD, con revisión humana o tests automáticos como puertas de calidad antes del merge.
- Análisis de capturas e imágenes técnicas: la ruta multimodal permite describir diagramas, extraer texto de capturas de pantalla o revisar logs en imagen, con el proyector `q6r` (338 MiB) para un equilibrio de precisión y velocidad.
- Despliegue en hardware de bajo coste: es una de las pocas vías prácticas para correr un MoE de 35B en una AMD BC-250 con 16 GB a 96-148 tokens por segundo, útil para inferencia en el borde (edge) o laboratorios sin GPUs NVIDIA.
- Investigación sobre cuantización y decodificación especulativa: el pack incluye evaluaciones de perplejidad, KL y acuerdo top-1 frente al profesor BF16, y herramientas (`bcq_pack_head_bucket.py`) para reconstruir la cabeza por buckets con distintos umbrales, lo que lo hace apto para experimentos reproducibles.
- Asistencia multilingüe interna (español, portugués, japonés, ruso, árabe): la corrección de `lm_head` mejora la fidelidad del modelo base en estos idiomas, aunque con mayor degradación relativa en chino y coreano.

## Benchmarks y rendimiento

Calidad sobre eval6 (tokens de turno asistente, profesor BF16 de Unbound, top-4096, evaluador Torch `bcq_eval6.py` sin cuantización KV en runtime):

| Dominio | Tokens | PPL BF16 | PPL BCQ | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,425 | 1,438 | 0,0200 | 97,44 % | 99,98 % |
| agentic_code | 10.013 | 2,375 | 2,367 | 0,0400 | 93,75 % | 99,71 % |
| math | 14.916 | 1,804 | 1,808 | 0,0470 | 95,66 % | 99,89 % |
| chat | 17.080 | 3,165 | 3,179 | 0,0714 | 91,25 % | 99,83 % |
| Todos los tokens asistente | 47.398 | 2,279 | 2,285 | 0,0513 | 93,87 % | 99,84 % |

Referencia de la misma receta sobre Qwen4-35B-A3B base: KL 0,0671 y 92,79 % de top-1 frente a su propio profesor; Unbound se mantiene más cerca de su profesor que el modelo base.

Cabeza por buckets frente a la cabeza completa en `q8r` (preonStar, Wikipedia retenida, KL):

| pt | es | zh | ja | ru | ar | ko | Global |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,0019 | 0,0016 | 0,0049 | 0,0025 | 0,0023 | 0,0017 | 0,0078 | 0,0032 (acuerdo top-1 98,87 %) |

Velocidad en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `2dd0e50`, 2026-12-11, 3 repeticiones intercaladas contra Qwen4-35B-A3B-BCQ v3.0):

| Decodificación | Qwen4-35B-A3B-BCQ v3.0 | Unbound BCQ |
|---|---:|---:|
| MTP desactivado | 96,4-96,8 t/s | 96,5-96,8 t/s |
| MTP activado (`--mtp-draft 5 --mtp-margin 1.0`) | 153,3-155,3 t/s | 146,5-148,4 t/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son métricas internas de cuantización y rendimiento.

## Requisitos de hardware

- VRAM estimada: 11,80 GiB residentes para el cuerpo del modelo; la tabla PLE opcional en `Q8_0` ocupa 20,27 GiB mapeados en memoria del host, no en VRAM.
- GPU objetivo: AMD BC-250 (16 GB de VRAM unificada) con Vulkan; es el único hardware validado explícitamente en la documentación.
- Cabe en GPU de consumo: el presupuesto de 11,80 GiB lo sitúa dentro del rango de tarjetas de 12-16 GB, pero el formato BCQ v3.0 solo se ejecuta en PreonStar, por lo que no hay ruta estándar en CUDA ni ROCm.
- Opciones de despliegue: únicamente PreonStar (`p36-server`) con backend Vulkan; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI. Requiere compilación (`make`) y commits mínimos `4882b3d` (cabeza por buckets) o `9c7d94e` (PLE en Q8_0).
- Visión: proyector opcional `q6r` (338 MiB, -42 % frente a los 586 MiB del GGUF, ~2x más rápido en codificación de imagen) o `q8r` (444 MiB, cuasi sin pérdida en 8 bits).
- Latencia y throughput: 96,5-96,8 t/s sin MTP y 146,5-148,4 t/s con MTP `d5/m1` en BC-250, contexto 2K y 128 tokens generados.
- Almacenamiento: 47,4 GB de repositorio completo; los archivos `ple/*` son idénticos entre releases y pueden enlazarse con hardlinks.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-BCQ (este) | 35B, ~3B activos | ~128K-180K en BC-250 | 96-148 t/s en BC-250; KL 0,0513 frente al profesor | Apache 2.0 | Solo PreonStar (BCQ v3.0) |
| Qwen4-35B-A3B-BCQ v3.0 (base, sin Unbound) | 35B, ~3B activos | No disponible | 96,4-96,8 t/s sin MTP; 153,3-155,3 con MTP; KL 0,0671 | Apache 2.0 | PreonStar (BCQ v3.0) |
| nokeepai/Qwen4-35B-A3B-Unbound v1.3 | 35B, ~3B activos | No disponible | No disponible (formato original BF16) | No disponible | Hugging Face (modelo base de este pack) |
| Qwen4-35B-A3B (stock) | 35B, ~3B activos | No disponible | No disponible | No disponible | Hugging Face oficial |

La alternativa más directa es el Qwen4-35B-A3B-BCQ v3.0 base, que comparte formato, runtime y velocidad (con MTP ligeramente superior, 153-155 t/s frente a 146-148 t/s) pero no incorpora el ajuste sin censura ni la corrección multilingüe de `lm_head`. Frente a los modelos en BF16, este pack reduce drásticamente el consumo de VRAM a cambio de una pérdida mínima de fidelidad (KL 0,0513).

## Limitaciones y advertencias

- Modelo uncensored: sigue instrucciones dañinas que Qwen4-35B-A3B declina y no añade ninguna capa de seguridad. El autor advierte explícitamente de no exponerlo a usuarios finales sin moderación propia.
- Riesgo de alucinación inherente a los modelos 35B, agravado por el proceso de ajuste sin alineamiento de seguridad y por la cuantización de filas frías a `nf4b`.
- Degradación mayor en chino y coreano con la cabeza por buckets (KL 0,0049 y 0,0078 frente a 0,0023 en ruso o 0,0017 en árabe); se puede mitigar reconstruyendo la cabeza con un corte `--extra-hot` del 99,9 % (unas 26K filas adicionales en 8 bits, ~+26 MiB).
- Dependencia total de PreonStar: no funciona en llama.cpp, vLLM, Ollama ni otros runtimes; requiere commits mínimos del repositorio y backend Vulkan, lo que limita portabilidad y soporte a largo plazo.
- Contextos seguros dependientes del hardware: ~128K con Q8/Q4 y ~180K con Q4/Q4 en BC-250 de 16 GB con MTP desactivado; por encima de esos límites el riesgo de degradación no está cuantificado.
- La evaluación eval6 se realizó con el evaluador Torch y no se ha ejecutado en el runtime `p36` para este pack; se espera una desviación de ±6 % respecto a la cifra Torch, según mediciones en los packs base y ThinkingCap.
- Licencia Apache 2.0 del pack, pero el modelo base nokeepai/Qwen4-35B-A3B-Unbound tiene sus propios términos de atribución (aviso `NOTICE`) que deben respetarse en uso comercial.
- Tamaño total del repositorio de 47,4 GB, lo que complica distribución y almacenamiento en entornos con cuota limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-BCQ
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio del autor del modelo base: https://nokeep.ai
- Runtime PreonStar (`p36`): https://github.com/Trecto34/PreonStar
- Referencia al script de empaquetado de cabeza por buckets: `gguf-tools/bcq_pack_head_bucket.py` dentro del repositorio PreonStar
- Referencia al evaluador `bcq_eval6.py` mencionado en la model card (sin URL directa proporcionada)
