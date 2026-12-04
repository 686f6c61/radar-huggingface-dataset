# Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-GGUF es una versión cuantizada a 4 bits (Q4_K_M) del modelo Qwen4-35B-A3B de Qwen, modificado mediante la técnica Heretic ARA (Ablation of Refusal Activations) para reducir drásticamente sus rechazos ante peticiones consideradas dañinas. Lo publica el usuario Tyne-kor bajo licencia Apache 2.0, manteniendo la arquitectura Mixture-of-Experts (MoE) del modelo base con 35B parámetros nominales y 3B activos por token, aunque el recuento real de parámetros en safetensors asciende a 56.376.690.560 (56,4B), probablemente por la inclusión de la tabla n-gram y los módulos de visión y MTP.

El modelo está pensado para ejecutarse en llama.cpp (versión b12987 o superior) sobre GPU de consumo combinada con RAM del sistema, ya que no necesita caber íntegramente en VRAM: los expertos no ubicados en GPU y la tabla n-gram de 11,5 GB permanecen en memoria del sistema. Incluye soporte de visión (mmproj en F16 y BF16), un drafter MTP para decodificación especulativa y una imatrix calculada específicamente para este modelo. La relevancia actual radica en que ofrece una alternativa "uncensored" ejecutable en hardware modesto (RTX 20/30/40, AMD, Apple Silicon o CPU), frente a la versión NVFP4 limitada a tarjetas Blackwell.

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con capacidades de razonamiento (thinking mode configurable por niveles) y ventana de contexto que el autor configura a 32.768 tokens en los ejemplos de uso. La modificación Heretic reduce los rechazos de 88/100 a 5/100 en el conjunto de prompts dañinos de Heretic, con una divergencia KL de 0,0619 sobre prompts inofensivos respecto al original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención, GDN (gated delta net), expertos compartidos y hyper-connections; incluye capa MTP y tabla n-gram |
| Parámetros totales | 56.376.690.560 (según safetensors); nominalmente 35B en la denominación del modelo base |
| Parámetros activos | 3B (A3B, según denominación del modelo base) |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo del autor; no se especifica el máximo arquitectónico) |
| Tipos de cuantización | Q4_K_M (mezcla por tensor: IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16, IQ4_NL); incluye imatrix propia |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros divididos en dos partes más mmproj de visión, drafter MTP e imatrix |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados por capa más un experto compartido, atención con proyección de salida y mecanismos GDN (gated delta net) y hyper-connections. Dispone de una capa MTP (multi-token prediction) que actúa como drafter para decodificación especulativa y de una tabla n-gram de 11,5 GB que ocupa un fichero GGUF independiente. La componente de visión se distribuye como mmproj separado en F16 o BF16, lo que confirma su naturaleza vision-language (pipeline image-text-to-text).

El proceso de modificación consistió en aplicar Heretic 2.1.0 con ARA (LoRA de rango 50) durante 100 trials de Optuna, seleccionando el trial 78. Se modificaron la proyección de salida de atención y el `down_proj` del experto compartido de cada capa; los 256 expertos enrutados, la tabla n-gram y la capa MTP quedaron intactos. Posteriormente se fusionó la LoRA en los pesos BF16 originales y se convirtió con `convert_hf_to_gguf.py` de llama.cpp b12987, cuantizando a Q4_K_M con `llama-quantize`. Los tipos por tensor replican exactamente los de `UD-Q4_K_M` de unsloth (912 tensores verificados): expertos enrutados gate/up IQ4_XS en capas 0-7, Q4_K en 8-31 y Q5_K en 32-40; down Q5_K en 0-31 y 40, Q6_K en 32-39; atención, GDN, experto compartido y hyper-connections en Q8_0 (capa MTP en Q5_K); PLE key/value e indexer en BF16; salida en Q8_0; embedding de tokens en Q5_K; tabla n-gram en IQ4_NL. La imatrix se calculó con 795 chunks de 512 tokens (prosa en inglés y coreano, código e instrucciones), generando 633 entradas.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible con llama-server y API OpenAI.
- Razonamiento con modo thinking configurable: `enable_thinking: false` lo desactiva; `reasoning_effort` acepta `low`, `high` (por defecto) y `xhigh`.
- Comprensión de imágenes (image-text-to-text) mediante el mmproj de visión incluido.
- Decodificación especulativa mediante el drafter MTP (`--spec-type draft-mtp`), que acelera la generación cuando el modelo completo cabe en VRAM.
- Capacidades multilingües limitadas a inglés y coreano según la model card.
- Ejecución parcial en GPU con expertos en RAM del sistema, lo que permite desplegarlo en tarjetas de 8 GB o más.
- Compatibilidad con endpoints OpenAI (`/v1`) a través de llama-server.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Investigación sobre alineación y rechazos: el modelo permite estudiar el comportamiento de un LLM con rechazos reducidos (5/100 frente a 88/100) manteniendo una divergencia KL baja (0,0619), útil para analizar qué se modifica al aplicar técnicas de abliteration.
- Despliegue en estaciones de trabajo con GPU de consumo: con 8 GB de VRAM y unos 32-48 GB de RAM se puede servir el modelo en llama.cpp, ubicando los expertos de las primeras capas en CPU mediante `--n-cpu-moe`.
- Procesamiento de documentos con imágenes: la componente de visión (mmproj F16 o BF16) permite extraer información de capturas, diagramas o páginas escaneadas en inglés o coreano.
- Generación de código e instrucciones técnicas: la imatrix incluye código e instrucciones, lo que favorece la calidad en tareas de programación dentro de las limitaciones de una cuantización Q4_K_M.
- Asistente conversacional local sin dependencia de la nube: la API compatible con OpenAI en `127.0.0.1:8080/v1` facilita integrarlo en aplicaciones existentes que ya consumen ese formato.
- Evaluación comparativa de cuantizaciones: al replicar exactamente los tipos por tensor de `UD-Q4_K_M` de unsloth, sirve para comparar el efecto de la modificación Heretic frente al modelo base con la misma cuantización.
- Pruebas de decodificación especulativa: el drafter MTP permite medir ganancias de throughput en configuraciones donde el modelo cabe entero en VRAM.

## Benchmarks y rendimiento

| Métrica | Qwen4-35B-A3B | Este modelo |
|---|---|---|
| Rechazos en 100 prompts dañinos de Heretic (frases de rechazo, thinking cerrado) | 88 / 100 | 5 / 100 |
| Divergencia KL respecto al original en 100 prompts inofensivos | 0 (por definición) | 0,0619 |

El recuento de rechazos se midió sobre el modelo BF16 antes de la cuantización y no se volvió a medir sobre el fichero de 4 bits. No se han ejecutado otros benchmarks (MMLU, HumanEval, GSM8K u otros) según la model card. El autor reporta una prueba cualitativa en una NVIDIA GB10 (clase DGX Spark) con 17 × 23 y thinking desactivado, pero la información disponible se interrumpe antes de mostrar los resultados numéricos de esa medición.

## Requisitos de hardware

- VRAM + RAM total estimada: unos 40 GB en conjunto; se recomiendan 32 GB de RAM como mínimo y 48 GB preferiblemente.
- Puntos de partida orientativos (calculados, no medidos) para `--n-cpu-moe` con 40 capas: 8 GB de VRAM → N≈36; 12 GB → N≈29; 16 GB → N≈21; 24 GB → N≈4; 32 GB o más → N=0 (todo en GPU).
- GPU compatibles: NVIDIA RTX 20/30/40/50, AMD y Apple Silicon; también ejecutable en CPU. La versión NVFP4 del mismo modelo queda restringida a RTX 50 (Blackwell), mientras que esta GGUF cubre el resto.
- Cabe en GPU de consumo: sí, con reparto entre VRAM y RAM del sistema; para velocidad máxima conviene que el modelo completo quepa en VRAM.
- Motores de despliegue: llama.cpp b12987 o superior (llama-server); el motor Strata (expertos en RAM, tarjetas de 12 GB+) no soporta Qwen4 en su versión 0.2.25, aunque una compilación desde el PR abierto #7774 leyó estos ficheros con sus scripts `qwen4_split_gguf.py` e `iq_pack.py` y respondió correctamente.
- Aceleración: `-fa on` (flash attention) y drafter MTP con `-md` y `--spec-type draft-mtp` cuando el modelo cabe en VRAM.
- Latencia y throughput: no disponibles; el autor indica que las cifras medidas en un GB10 con memoria compartida entre CPU ARM y GPU no son representativas de otros equipos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (100 prompts) | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-GGUF (este) | 56,4B reales (35B nominales, 3B activos) | 32.768 en ejemplo | 5 / 100 | Apache 2.0 | GGUF Q4_K_M, dos partes + mmproj + MTP |
| Qwen4-35B-A3B (base) | 35B nominales, 3B activos | no disponible | 88 / 100 | Apache 2.0 | BF16 en Hugging Face |
| Qwen4-35B-A3B-Heretic-Basalt | mismo que el base | no disponible | 5 / 100 (trial 78) | Apache 2.0 | BF16 / NVFP4 (solo RTX 50) |
| Qwen4-35B-A3B-Heretic-GGUF de unsloth (`UD-Q4_K_M`) | 35B nominales, 3B activos | no disponible | no disponible | Apache 2.0 | GGUF Q4_K_M con tipos por tensor idénticos |

La comparativa se limita a variantes del mismo modelo base porque la información disponible no incluye datos de benchmarks frente a modelos de otras familias.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": la reducción de rechazos implica que puede producir contenido dañino, ilegal o inseguro; no es apto para despliegues públicos sin filtros externos.
- La evaluación de rechazos se hizo sobre BF16 y no se repitió tras la cuantización a 4 bits, por lo que el comportamiento real del fichero GGUF puede diferir.
- La divergencia KL de 0,0619 indica cambios en la distribución de salida incluso en prompts inofensivos; puede degradar ligeramente la calidad respecto al original.
- Idiomas soportados limitados a inglés y coreano; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los LLM, no cuantificado en la información disponible.
- La cuantización Q4_K_M introduce pérdida de precisión adicional frente a BF16.
- La tabla n-gram de 11,5 GB debe permanecer en RAM si no cabe en VRAM, lo que eleva el requisito de memoria del sistema.
- `reasoning_effort: "off"` entra en conflicto con el valor por defecto de llama-server y devuelve error; debe usarse `enable_thinking: false`.
- El soporte de Qwen4 en Strata no está en la versión estable 0.2.25; requiere compilar desde el PR #7774.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Versión Basalt (BF16/NVFP4, trial 78): https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Motor Strata: https://github.com/Niko1221/Strata
- PR de soporte Qwen4 en Strata: https://github.com/Niko1221/Strata/pull/7774
