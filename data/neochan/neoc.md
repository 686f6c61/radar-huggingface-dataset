# NeoChan/NeoC

## Resumen

NeoC es un modelo de lenguaje especializado en ciberseguridad, descubrimiento de vulnerabilidades en C/C++ y generación de parches, desarrollado por NeoChan. Se construye como un fine-tuning LoRA de rango 32 sobre el modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE con 35B parámetros totales y 3B activos) y se fusiona posteriormente con el adaptador OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA. El resultado se distribuye en dos formatos: un GGUF cuantizado Q4_K_M listo para ejecutar y el adaptador LoRA completo en safetensors.

El modelo está orientado a auditoría de código, detección de vulnerabilidades de memoria, análisis de CVEs de alta severidad y asistencia en pruebas de penetración autorizadas. Su relevancia radica en la combinación de una arquitectura MoE eficiente en cómputo (3B parámetros activos) con un dataset de entrenamiento específico de dominio que incluye corpus de OSS-Fuzz/ARVO, datos de Exploit-DB y briefings de NVD 2024-2026.

La licencia es Apache 2.0, con una cláusula explícita de atribución obligatoria mediante fichero NOTICE. El modelo solo soporta inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, 40 capas, 256 expertos por capa) |
| Parametros totales | 35B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 16384 tokens (configuración recomendada por el autor con Flash Attention y KV cache Q8_0) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 5.1161 BPW); LoRA en safetensors (BF16/FP32) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 (con atribución obligatoria vía NOTICE) |
| Formato de pesos | GGUF (NeoC-Q4_K_M.gguf, ~33.59 GiB) y safetensors (LoRA rank-32, ~7.48 GB) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen4-35B-A3B-FP8`, un backbone MoE de solo texto con 40 capas y 256 expertos por capa. El fine-tuning se realizó con Unsloth en FP8 sobre una NVIDIA H20 (96 GB VRAM), aplicando un LoRA de rango 32 (`lora_alpha=64`) que cubre los 256 expertos MoE, los expertos compartidos y las proyecciones de atención completa de las 40 capas, totalizando 240 módulos LoRA. El dataset `v2_balanced` contiene 127.000 muestras (~103,9M tokens) e incluye: 1.922 muestras SFT del corpus ARVO/OSS-Fuzz de vulnerabilidades C/C++ (734 grupos únicos con aislamiento estricto train/eval), 1.790 muestras de código y auditoría de seguridad, 61.465 muestras de inteligencia de vulnerabilidades y tooling (Exploit-DB, Kali, Code4rena), 19.000 briefings de CVEs de alta severidad de NVD 2024-2026 y 42.823 muestras multi-turno y de razonamiento en formato ShareGPT.

La convergencia en validación (1.000 muestras held-out) muestra `eval_loss` de 0,5578 en el paso 400, 0,5387 en el paso 800 y 0,5295 en el paso 1200, con checkpoint guardado en el paso 1400 (epoch 0,945, lr 6,57e-7). La fusión final se realizó des-cuantizando los pesos FP8 a BF16 (33 shards) y fusionando en float32 el 100% de los tensores LoRA de ciberseguridad (30.720 tensores de expertos MoE + 160 densos/atención) y el 100% del adaptador OpenUncensored (52 densos + 6.656 `down_proj` de expertos). La conversión a GGUF se hizo con `llama.cpp` (`qwen4exp`) y la cuantización final a Q4_K_M.

## Capacidades

- Generación de texto y razonamiento técnico especializado en ciberseguridad.
- Descubrimiento de vulnerabilidades en código C/C++ (corpus ARVO/OSS-Fuzz).
- Generación de parches y diffs unificados para vulnerabilidades identificadas.
- Auditoría de código de seguridad con datos de Exploit-DB, Kali y Code4rena.
- Análisis de CVEs de alta severidad (briefings NVD 2024-2026).
- Soporte de conversaciones multi-turno y razonamiento multi-paso (42.823 muestras ShareGPT).
- Modo de razonamiento configurable con presupuesto de tokens think (512-1024 recomendado, o desactivado para bucles de agente rápidos).
- Compatible con API OpenAI Chat Completions (`/v1/chat/completions`) y tool calling según la configuración recomendada por el autor.
- Capacidad multilingüe limitada a inglés y chino.
- No se mencionan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Auditoría de código C/C++ en pipelines de CI/CD: el modelo puede analizar diffs y ficheros fuente para detectar vulnerabilidades de memoria (buffer overflows, use-after-free) y proponer parches en formato diff unificado, integrándose vía API OpenAI-compatible en herramientas de revisión automática.
- Triage de vulnerabilidades OSS-Fuzz/ARVO: con 1.922 muestras SFT específicas del corpus, el modelo puede clasificar y priorizar hallazgos de fuzzing, generando explicaciones de causa raíz y parches candidatos.
- Asistente de pentesting autorizado: con datos de Exploit-DB y Kali en el entrenamiento, puede guiar fases de reconocimiento, enumeración y explotación en entornos de laboratorio o con autorización explícita.
- Análisis de CVEs y briefings de seguridad: puede resumir y contextualizar CVEs de alta severidad 2024-2026, ayudando a equipos SOC a priorizar parches.
- Generación de reglas y firmas de detección: a partir de descripciones de vulnerabilidades, puede producir borradores de reglas para sistemas de detección.
- Agentes multi-paso de auditoría: con tool calling y modo think configurable (512-1024 tokens), puede orquestar cadenas de análisis donde cada paso invoca herramientas de escaneo y consolida resultados.
- Formación y concienciación en seguridad: puede generar explicaciones didácticas de vulnerabilidades y vectores de ataque para equipos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica cuantitativa reportada es la evolución de `eval_loss` en validación (0,5578 → 0,5387 → 0,5295 en pasos 400, 800 y 1200) sobre 1.000 muestras held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa ~33,59 GiB en disco; la VRAM necesaria para cargarlo completo en GPU es del mismo orden (~34-36 GB, más overhead de KV cache).
- Con contexto de 16384 tokens y KV cache Q8_0, se requiere margen adicional de VRAM (varios GB según batch).
- GPU recomendadas: NVIDIA H20 (96 GB) fue la usada para entrenamiento; para inferencia en Q4_K_M son adecuadas GPUs con ≥40 GB (A100 40/80 GB, H100, L40S 48 GB). En GPUs de 24 GB (RTX 4090) no cabe el modelo completo en una sola GPU; requeriría offloading a CPU/RAM o sharding multi-GPU.
- No cabe en GPUs consumer de 24 GB en su totalidad; sí es viable con llama.cpp usando offload parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp, LM Studio, ARTEX (mencionados por el autor), y servidores compatibles con API OpenAI Chat Completions. El autor no menciona vLLM ni TGI explícitamente.
- Latencia y throughput: no disponibles. El autor recomienda temperatura 0,2-0,3 para auditoría y tool calling, 0,5-0,6 para análisis abierto, repeat penalty 1,0-1,05.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NeoC (este) | 35B totales / 3B activos (MoE) | 16384 recomendado | Apache 2.0 + NOTICE | GGUF Q4_K_M y LoRA safetensors | Especializado en ciberseguridad C/C++ |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible en la información | Apache 2.0 (según repo base) | Hugging Face | Modelo generalista sin especialización en seguridad |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA | Adaptador LoRA sobre el base | heredado del base | no disponible | Hugging Face | Adaptador sin censura, sin especialización en seguridad |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada para establecer diferencias de rendimiento cuantitativas.

## Limitaciones y advertencias

- Riesgo de alucinación en la identificación de vulnerabilidades y generación de parches: los resultados deben validarse con herramientas de análisis estático y pruebas reales antes de aplicar cambios en producción.
- Solo soporta inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- Contexto recomendado de 16384 tokens; ventanas mayores no están verificadas.
- La licencia Apache 2.0 incluye una cláusula de atribución obligatoria mediante fichero NOTICE: cualquier redistribución, fine-tuning, cuantización, hosting, benchmark, paper o integración debe conservar el NOTICE y citar el modelo, la URL de origen y los modelos upstream (Qwen/Qwen4-35B-A3B y OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA).
- El modelo incorpora el adaptador OpenUncensored, lo que puede reducir las salvaguardas de contenido; el autor restringe el uso a auditoría autorizada, investigación defensiva y pentesting con autorización explícita.
- Los usuarios son responsables de cumplir la legislación aplicable y obtener autorización antes de probar sistemas.
- El recuento de parámetros no está verificado oficialmente; las cifras de 35B/3B provienen del nombre del modelo base.
- No hay benchmarks públicos publicados que permitan comparar su rendimiento real frente a alternativas.
- El modelo se creó en diciembre de 2026 (según metadatos del repo) y tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/NeoChan/NeoC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- Backbone FP8 usado en entrenamiento: `unsloth/Qwen4-35B-A3B-FP8` (referenciado en la model card)
