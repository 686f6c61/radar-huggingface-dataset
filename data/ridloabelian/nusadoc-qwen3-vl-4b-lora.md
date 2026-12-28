# ridloabelian/nusadoc-qwen3-vl-4b-lora

## Resumen
NusaDoc-Qwen3-VL-4B-LoRA es un adaptador LoRA para PEFT publicado por el usuario ridloabelian que convierte el modelo multimodal Qwen/Qwen3-VL-4B-Instruct en un extractor de documentos escaneados en indonesio con salida en JSON estructurado. El modelo resuelve un problema muy concreto: digitalizar facturas, nóminas, recibos, notas de retribución local y formularios oficiales indonesios, devolviendo importes en IDR como enteros, listas de líneas (`line_items`), impuestos (PPN, PB1, PPh 21), número de documento y un resumen en Markdown.

El adaptador se entrena sobre un dataset clean-room (NusaDoc-Bench) sin PII real y particionado por entidades, lo que permite evaluar generalización a emisores y numeraciones no vistas durante el entrenamiento. Se entrenó en una única GPU NVIDIA L4 de Colab con bfloat16 nativo y solo 1.800 documentos, lo que demuestra que un ajuste ligero (33 millones de parámetros entrenables, un 0,74% del total del base) puede mejorar de forma sustancial la extracción de campos fiscales.

Es relevante ahora porque los modelos de visión-lenguaje de 4B ya alcanzan tasas de JSON válido del 100% en este tipo de tareas, y un adaptador pequeño permite especializar esos modelos de propósito general para dominios regulados (contabilidad, hacienda, administración pública) sin reentrenar el backbone. Además, el autor ha publicado versiones posteriores cuantizadas en GGUF y LoRA de 8B (NusaDoc v3), lo que evita bloquear los despliegues en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QLoRA/PEFT LoRA sobre Qwen3-VL-4B-Instruct (transformer multimodal) |
| Parametros totales | ~4,47B en el modelo base (adaptador de 33.030.144 parámetros) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-VL-4B-Instruct) |
| Tipos de cuantizacion | no disponible (el repo solo contiene el adaptador en safetensors; existen versiones GGUF en NusaDoc v3) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento
El modelo no es un modelo completo: es un adaptador LoRA de rango 16 (`lora_alpha=32`, `lora_dropout=0.05`) que modifica los módulos lineales `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de un Qwen3-VL-4B-Instruct (Apache-2.0). El adaptador añade 33 millones de parámetros entrenables, aproximadamente el 0,7388% de los 4,47B del modelo base.

El entrenamiento se realizó en una GPU NVIDIA L4 (22 GB, cc=8.9) en Google Colab, en precisión nativa bfloat16 sin cuantización 4-bit durante el ajuste. Se ejecutó 1 epoch sobre 1.800 documentos (113 pasos de optimización con batch efectivo 16), con tasa de aprendizaje 1.5e-4, decaimiento coseno y warmup del 6%. La pérdida de entrenamiento bajó de 0,2267 a 0,0002 y la de validación cerró en 0,0022 sobre 180 documentos, en un total de 3.447,6 segundos de entrenamiento.

El dataset NusaDoc-Bench está construido con un esquema de partición estricta por entidad: los emisores y numeraciones de los splites de test están 100% separados de los de entrenamiento. Las evaluaciones se hicieron de forma determinista (`do_sample=False`, `max_new_tokens=768`, `use_cache=True`) y desactivando el adaptador (`model.disable_adapter()`) para medir la línea base.

## Capacidades
- Reconocimiento óptico de caracteres (OCR) sobre documentos escaneados en indonesio, incluyendo sellos, inclinación y degradaciones de imagen.
- Extracción de JSON estructurado y validado: importes en IDR como enteros, `line_items`, impuestos PPN, PB1 y PPh 21, número de documento y `summary_markdown`.
- Razón lógica sobre aritmética documental: normalización de importes, cálculo de totales y desgloses fiscales.
- Clasificación de tipo de documento entre géneros como nóminas (PPh 21), facturas B2B, kwitansi, recibos POS de UMKM, notas de retribución municipal, cartas oficiales/SK y facturas de PPN.
- Soporte de conversación multi-turno en formato image-text-to-text (pipeline `image-text-to-text`, `conversational`).
- Capacidades heredadas de Qwen3-VL-4B-Instruct para razonamiento visual general, aunque fuera del dominio documental no se evalúan en esta ficha.
- Tool calling y function calling: no disponible de forma explícita en la información publicada (heredado del base, sin validar en este adaptador).
- Capacidades en idiomas distintos del indonesio: no evaluadas en la información disponible.

## Casos de uso
- Digitalización de nóminas y recibos de sueldos indonesios: el adaptador alcanza el 100% de acierto en la retención de PPh 21 y el 90% de coincidencia exacta de registro completo en el género `slip_gaji_pph21`, frente al 10% del base. Es adecuado para departamentos de RRHH que digitalizan nóminas en papel.
- Contabilidad y cumplimiento fiscal: la extracción automática de PPN, PPh 21 y bases imponibles con tasas exactas superiores al 99,7% permite contabilizar facturas B2B y fakturas `faktur_pajak_ppn` con muy poco retrabajo manual.
- Automatización de cuentas a pagar: el 89,44% de coincidencia exacta en `line_items` y el 100% en el total IDR permiten integrar el modelo en pipelines de OCR-a-ERP para facturas y recibos de proveedores.
- Administración pública local: los formularios oficiales (`surat_resmi_sk_disposisi`) y las notas de retribución municipal (`nota_retribusi_pemda`) se extraen con nombres de emisor y número de documento correctos, interlocutores típicos de la gestión de archivo y expedientes.
- Digitalización de recibos de PYMEs: la tasa de acierto del 100% de registro completo en `struk_pos_umkm` permite archivar automáticamente tickets térmicos de comercios sin retrasos.
- Evaluación como línea base para dominios documentales: por ser un LoRA entrenado en 1.800 documentos y con benchmark reproducible, sirve como referencia para ingenieros que quieran adaptar modelos VL de 4B a otros idiomas o legislaciones.
- Prototipado con playground: el sandbox con 12 muestras permite validar el formato de salida JSON y los campos extraídos antes de construir un pipeline propio con `peft` y `transformers`.

## Benchmarks y rendimiento

Evaluación head-to-head sobre 360 documentos no vistos de NusaDoc-Bench, comparando el base sin adaptador (`disable_adapter`) con el LoRA.

| Metrica | Base sin adaptador | LoRA | Delta |
|---|---:|---:|---:|
| Valid JSON Rate | 100,0% | 100,0% | 0,0 pp |
| Doc Type Accuracy | 100,0% | 100,0% | 0,0 pp |
| Issuer Name Exact | 100,0% | 100,0% | 0,0 pp |
| NPWP / Reg ID Exact | 99,72% | 99,72% | 0,0 pp |
| Doc Number Exact | 84,17% | 85,00% | +0,83 pp |
| Tax / Deduction IDR Exact | 84,72% | 99,72% | +15,00 pp |
| Total IDR Exact Match | 100,0% | 100,0% | 0,0 pp |
| All Line Items Exact | 86,67% | 89,44% | +2,77 pp |
| Macro Field Accuracy (9 campos) | 95,03% | 97,10% | +2,07 pp |
| Full Record 100% Exact Match | 59,17% | 75,00% | +15,83 pp |

Resultados por split de test (120 documentos cada uno):

| Split de test | Field Acc Base | Field Acc LoRA | Exact Base | Exact LoRA | Delta Exact |
|---|---:|---:|---:|---:|---:|
| `test_clean_tables_idr` | 92,50% | 96,67% | 34,17% | 70,00% | +35,83 pp |
| `test_stamp_skew_degraded` | 95,65% | 97,69% | 69,17% | 80,00% | +10,83 pp |
| `test_public_forms_sk` | 96,94% | 96,94% | 74,17% | 75,00% | +0,83 pp |

Resultados por género documental (60 documentos cada uno), métrica `tax_ok`:

| Genero | tax_ok Base | tax_ok LoRA | Exact Base | Exact LoRA |
|---|---:|---:|---:|---:|
| `slip_gaji_pph21` | 10,00% | 100,00% | 10,00% | 90,00% |
| `invoice_b2b_kwitansi` | 98,33% | 98,33% | 78,33% | 88,33% |
| `struk_pos_umkm` | 100,00% | 100,00% | 100,00% | 100,00% |
| `nota_retribusi_pemda` | 100,00% | 100,00% | 86,67% | 80,00% |
| `surat_resmi_sk_disposisi` | 100,00% | 100,00% | 46,67% | 55,00% |
| `faktur_pajak_ppn` | 100,00% | 100,00% | 33,33% | 36,67% |

No hay benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Memoria en GPU: el adaptador pesa 0,1 GB y se carga junto al base de ~4,47B parámetros; con bfloat16 el conjunto ronda los 9-10 GB de VRAM, más el coste del procesador de imagen.
- GPU de entrenamiento usada por el autor: NVIDIA L4 con 22 GB de VRAM (Google Colab), suficiente también para inferencia con margen.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100 o L40S para servir con `vLLM` o `TGI` a varios usuarios; en consumer, RTX 4090/3090 de 24 GB permiten cargar el modelo en bfloat16; tarjetas de 12-16 GB como RTX 4070 Ti pueden usar cuantización int8 o hacer offload con `accelerate`.
- Despliegue: compatible con `transformers` + `peft` como en el ejemplo oficial del repo; existen versiones cuantizadas GGUF en el modelo sucesor NusaDoc v3 (`ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf`), lo que abre la puerta a `llama.cpp` y Ollama.
- Latencia y throughput: no disponible en la información publicada; la inferencia oficial se declaró con `max_new_tokens=768` y `use_cache=True`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en esta tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **NusaDoc-Qwen3-VL-4B-LoRA** (este) | 4B base + 33M LoRA | no disponible | Full exact 75,00%; tax_ok 99,72% | Apache-2.0 | Hugging Face, playground y código público |
| Qwen3-VL-4B-Instruct sin adaptador | ~4,47B | no disponible | Full exact 59,17%; tax_ok 84,72% | Apache-2.0 | Hugging Face |
| NusaDoc v3 (LoRA 8B y GGUF) | 8B base + LoRA | no disponible | no disponible en esta ficha; el autor lo indica como sucesor del v1.0 | no disponible | Hugging Face |
| Modelos generalistas de OCR multimodal (p. ej. Qwen-VL estándar) | Variables | Variables | no están evaluados en NusaDoc-Bench en la información disponible | depende del modelo | no disponible |

## Limitaciones y advertencias
- El repositorio está marcado por el autor como supersedido: la versión vigente es NusaDoc v3.0, con un LoRA sobre base de 8B y una versión GGUF. Este repo se mantiene solo para reproducibilidad.
- El adaptador está diseñado exclusivamente para indonesio y documentos indonesios (IDR, PPN, PB1, PPh 21, NPWP). Fuera de ese dominio no hay garantías de desempeño.
- La coincidencia exacta de registro completo es del 75%, lo que deja un 25% de documentos con algún campo erróneo; no es apto para ingestión ciega sin revisión humana parcial.
- La exactitud del número de documento y la exactitud de líneas `line_items` son las métricas más débiles (85% y 89,44%), por lo que conviene validar identificadores únicos en el pipeline.
- En el género `nota_retribusi_pemda` el rendimiento empeora tras el ajuste (exact cae de 86,67% a 80%); hay que tenerlo en cuenta si el uso principal son notas de retribución municipal.
- La model card menciona explícitamente (en una sección truncada en el extracto) limitaciones con respecto a números de serie complejos de facturas fiscales (faktur pajak), por lo que esos campos requieren validación adicional.
- Los datos de evaluación son declarados por el autor y están marcados con `verified: false` en el model-index; conviene reproducirlos antes de usarlos como referencia en producción.
- Existe riesgo de alucinación de campos numéricos, típico de los modelos VL en documentos degradados; la parte de OCR y aritmética debe cruzarse con reglas de negocio deterministas (checksum de totales, formato de NPWP).
- La licencia Apache-2.0 aplica al adaptador, pero los usuarios deben verificar también la licencia del base Qwen3-VL-4B-Instruct y la de los documentos de entrada.
- La longitud de contexto y las tarifas de cuantización no están documentadas en la información disponible; hay que consultar la ficha de Qwen3-VL-4B-Instruct para inferir context window y requisitos reales.

## Enlaces
- Hugging Face: https://huggingface.co/ridloabelian/nusadoc-qwen3-vl-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset: https://huggingface.co/datasets/ridloabelian/nusadoc-bench
- Playground (12 muestras): https://huggingface.co/spaces/ridloabelian/nusadoc-playground
- Repositorio de código: https://github.com/ridloabelian/nusadoc
- Ecosystem Hub: https://huggingface.co/spaces/ridloabelian/ecosystem-hub
- Sucesor LoRA 8B (v3): https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-lora
- Sucesor GGUF (v3): https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf
- Artículo arXiv referenciado: arxiv:2612.31735
