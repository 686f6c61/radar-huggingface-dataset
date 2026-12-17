# ridloabelian/nusadoc-qwen3-vl-4b-lora

## Resumen

NusaDoc-Qwen3-VL-4B-LoRA es un adaptador LoRA (PEFT) entrenado sobre el modelo multimodal Qwen/Qwen3-VL-4B-Instruct para una tarea muy concreta: extraer documentos escaneados en indonesio a JSON estructurado con importes en rupias (IDR) como enteros, desglose de line_items, impuestos (PPN, PB1, PPh 21), numeros de documento y un resumen en Markdown. Lo desarrolla el usuario ridloabelian como "Stage 0" del ecosistema NusaStack.

El valor diferencial no esta en la arquitectura (heredada del base Qwen3-VL-4B-Instruct, un modelo vision-lenguaje de ~4,47B parametros) sino en el ajuste fino: segun los datos del autor, el adaptador eleva la tasa de coincidencia exacta de registro completo del 59,17% al 75,00% en un conjunto de test de 360 documentos no vistos, y la precision exacta de impuestos del 84,72% al 99,72%. El adaptador ocupa unos 0,1 GB y solo entrena 33.030.144 parametros (0,7388% del total).

Es relevante para desarrolladores que necesiten procesar facturas, nominas, recibos y formularios administrativos indonesios con precision numerica verificable, sin depender de APIs propietarias. El autor marca esta version v1.0 como superseded por NusaDoc v3.0 (variantes de 8B en GGUF y LoRA), por lo que se mantiene principalmente por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-VL-4B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | ~4,47B en el modelo base; adaptador con 33.030.144 parametros entrenables (0,7388%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion, pero no se documenta en la ficha) |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen3-VL-4B-Instruct |
| Configuracion LoRA | r=16, lora_alpha=32, lora_dropout=0.05; modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre las capas lineales de atencion y de MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj) del modelo base Qwen3-VL-4B-Instruct, que es un transformer multimodal que acepta imagen y texto como entrada y genera texto. No se modifica la arquitectura del base; el adaptador anade 33.030.144 parametros entrenables, aproximadamente el 0,7388% de los 4,47B del modelo completo.

El entrenamiento se realizo en una GPU NVIDIA L4 de Google Colab (22,0 GB de VRAM, compute capability 8.9) en precision bfloat16 nativa, sin cuantizacion a 4 bits. Se uso 1 epoca sobre 1.800 documentos del dataset clean-room ridloabelian/nusadoc-bench (particionado estrictamente por entidades y sin PII real), con 113 pasos de optimizador, batch efectivo de 16, learning rate de 1.5e-4 con scheduler coseno y warmup del 6%. La train_loss bajo de 0,2267 a 0,0002 y la val_loss final sobre 180 documentos de validacion fue 0,0022. El tiempo total de entrenamiento fue de 3.447,6 segundos. La evaluacion se ejecuto de forma determinista (do_sample=False, max_new_tokens=768, use_cache=True) sobre 3 splits de test con entidades emisoras y numeros de documento 100% separados de los datos de entrenamiento; el base se evaluo desactivando el adaptador con model.disable_adapter().

## Capacidades

- OCR de documentos escaneados en indonesio: facturas, nominas, recibos de punto de venta, notas de retribucion municipal, cartas oficiales y facturas fiscales.
- Extraccion a JSON estructurado valido con importes IDR como enteros, line_items, impuestos PPN/PB1/PPh 21, numero de documento y emisor.
- Generacion de un campo summary_markdown junto al JSON.
- Comprension de imagen y texto (pipeline image-text-to-text) heredada de Qwen3-VL-4B-Instruct.
- Manejo de documentos degradados: el conjunto de test incluye un split con sellos y sesgo (test_stamp_skew_degraded), donde el adaptador alcanza 80,00% de coincidencia exacta de registro completo.
- Conversacional (tag conversational en la ficha de Hugging Face).
- No se documenta soporte de tool calling, function calling, agentes o modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Digitalizacion de nominas (slip_gaji_pph21): el adaptador pasa de 10,00% a 100,00% de precision en el campo de impuesto y de 10,00% a 90,00% en coincidencia exacta de registro completo en este genero, lo que lo hace apto para extraer salario bruto, deducciones y retencion de PPh 21 a JSON auditable.
- Automatizacion contable de facturas B2B y recibos (invoice_b2b_kwitansi): con 98,33% de precision fiscal y 88,33% de coincidencia exacta, puede alimentar un ERP o un sistema de cuentas por pagar con importes y line_items ya validados.
- Procesamiento de facturas fiscales (faktur_pajak_ppn): util para extraer base imponible, PPN y numero de serie en volumen; la coincidencia exacta de registro completo es del 36,67%, por lo que conviene combinarlo con reglas de validacion o revision humana.
- Gestion de recibos de punto de venta para pymes (struk_pos_umkm): 100% de coincidencia exacta en el conjunto de test, adecuado para conciliacion de gastos y categorizacion automatica de tickets.
- Tramitacion de notas de retribucion municipal (nota_retribusi_pemda) y cartas oficiales con disposicion (surat_resmi_sk_disposisi): extraccion de numero de documento, emisor y campos administrativos para archivo digital y busqueda estructurada.
- Pipeline de ingestion documental por lotes: al ser un adaptador de 0,1 GB sobre un base de 4B, puede desplegarse en una sola GPU consumer o en un L4 para procesar cientos de documentos por ejecucion, con salida JSON directamente insertable en base de datos.
- Verificacion de integridad numerica: la tasa de JSON valido del 100% y el 99,72% de exactitud en impuestos permiten usar la salida como paso previo a validaciones contables automaticas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre NusaDoc-Bench Unseen Test, 360 documentos, comparando el base sin adaptador frente al adaptador LoRA:

| Metrica | Base Qwen3-VL-4B | NusaDoc LoRA | Delta |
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

Desglose por split de test (n=120 cada uno):

| Split | Base Field Acc | NusaDoc Field Acc | Base Exact | NusaDoc Exact | Delta Exact |
|---|---:|---:|---:|---:|---:|
| test_clean_tables_idr | 92,50% | 96,67% | 34,17% | 70,00% | +35,83 pp |
| test_stamp_skew_degraded | 95,65% | 97,69% | 69,17% | 80,00% | +10,83 pp |
| test_public_forms_sk | 96,94% | 96,94% | 74,17% | 75,00% | +0,83 pp |

Desglose por genero de documento (n=60 cada uno):

| Genero | Base tax_ok | NusaDoc tax_ok | Base Exact | NusaDoc Exact |
|---|---:|---:|---:|---:|
| slip_gaji_pph21 | 10,00% | 100,00% | 10,00% | 90,00% |
| invoice_b2b_kwitansi | 98,33% | 98,33% | 78,33% | 88,33% |
| struk_pos_umkm | 100,00% | 100,00% | 100,00% | 100,00% |
| nota_retribusi_pemda | 100,00% | 100,00% | 86,67% | 80,00% |
| surat_resmi_sk_disposisi | 100,00% | 100,00% | 46,67% | 55,00% |
| faktur_pajak_ppn | 100,00% | 100,00% | 33,33% | 36,67% |

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa ~0,1 GB; el modelo base Qwen3-VL-4B-Instruct en bfloat16 requiere aproximadamente 9-10 GB de VRAM (4,47B parametros a 2 bytes), mas overhead de activaciones y procesador de imagen. En cuantizacion 4-bit el base baja a unos 3-4 GB, aunque la ficha no documenta cuantizaciones probadas para este adaptador.
- GPU recomendadas: NVIDIA L4 (22 GB), usada por el autor para el entrenamiento; tambien valida cualquier A100, H100 o RTX 4090 para inferencia holgada.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con bfloat16 sin problema; en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) es viable con precision reducida o cuantizacion del base.
- Opciones de despliegue: transformers + peft (metodo documentado por el autor con Qwen3VLForConditionalGeneration y PeftModel.from_pretrained), vLLM o TGI para el base con adaptadores LoRA, y llama.cpp/Ollama solo si se fusiona el adaptador y se convierte a GGUF (no documentado en la ficha).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| NusaDoc-Qwen3-VL-4B-LoRA | ~4,47B (base) + 33M adaptador | No disponible | OCR y extraccion JSON de documentos indonesios | Apache-2.0 | v1.0, superseded |
| NusaDoc v3 Qwen3-VL-8B LoRA (ridloabelian/nusadoc-v3-qwen3-vl-8b-lora) | ~8B (base) + adaptador | No disponible | Version posterior del mismo proyecto | No disponible | Vigente |
| NusaDoc v3 Qwen3-VL-8B GGUF (ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf) | ~8B (base) cuantizado | No disponible | Version posterior del mismo proyecto en GGUF | No disponible | Vigente |
| Qwen/Qwen3-VL-4B-Instruct | ~4,47B | No disponible | Vision-lenguaje generalista | Apache-2.0 | Base sin ajuste |

No se dispone de datos publicados en la informacion proporcionada para comparar con otros modelos de OCR documental de terceros (por ejemplo, Donut o modelos especializados en documentos indonesios).

## Limitaciones y advertencias

- La version v1.0 esta marcada por el autor como superseded por NusaDoc v3.0 (8B, GGUF y LoRA); se conserva solo por reproducibilidad y referencia historica.
- La coincidencia exacta de registro completo es del 75,00%, lo que implica que uno de cada cuatro documentos no se extrae perfectamente; en generos como faktur_pajak_ppn la coincidencia exacta es solo del 36,67%.
- El numero de documento exacto se queda en 85,00%, por debajo del resto de campos; conviene validar este campo en produccion.
- La model card menciona limitaciones con numeros de serie de facturas fiscales complejos (el texto citado se corta en ese punto), por lo que hay que asumir riesgo en ese tipo de documentos.
- El modelo esta entrenado y evaluado solo en indonesio; no hay evidencia de generalizacion a otros idiomas.
- Riesgo de alucinacion en campos numericos no cubiertos por el dataset de entrenamiento; se recomienda validacion cruzada de importes e impuestos.
- Sesgos: el dataset es clean-room y sin PII real, por lo que el comportamiento sobre documentos reales con ruido, sellos, sesgos de escaneo o formatos no vistos puede degradarse respecto a las cifras de test.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct tiene su propia licencia (Apache-2.0 segun la ficha) que debe respetarse.
- Los benchmarks son declarados por el autor y figuran como no verificados en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusadoc-qwen3-vl-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset: https://huggingface.co/datasets/ridloabelian/nusadoc-bench
- Playground interactivo (12 muestras): https://huggingface.co/spaces/ridloabelian/nusadoc-playground
- Repositorio de codigo y generador: https://github.com/ridloabelian/nusadoc
- Hub del ecosistema: https://huggingface.co/spaces/ridloabelian/ecosystem-hub
- Ecosistema NusaStack: https://github.com/ridloabelian/nusastack
- Version superseding GGUF: https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf
- Version superseding LoRA: https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-lora
