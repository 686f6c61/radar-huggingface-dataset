# ridloabelian/nusadoc-qwen3-vl-4b-lora

## Resumen

NusaDoc-Qwen3-VL-4B-LoRA es un adaptador LoRA desarrollado por ridloabelian sobre el modelo base Qwen/Qwen3-VL-4B-Instruct, orientado a la extraccion de documentos escaneados en indonesio a JSON estructurado. Forma parte del ecosistema NusaStack como modulo de etapa inicial (Stage 0) y resuelve un problema concreto: convertir facturas, nominas, recibos de punto de venta y formularios oficiales indonesios en registros JSON validos con importes en IDR entero, line_items, impuestos (PPN, PB1, PPh 21), numeros de documento y un resumen en markdown. El adaptador anade 33.030.144 parametros entrenables (0,7388% del total de 4,47B) sobre una arquitectura vision-lenguaje multimodal.

La relevancia actual del modelo radica en su enfoque de dominio estrecho: en lugar de un OCR generico, ofrece extraccion estructurada verificable con metricas de coincidencia exacta sobre registros completos. En la evaluacion head-to-head sobre 360 documentos no vistos, el adaptador eleva la coincidencia exacta de registro completo del 59,17% al 75,00% (+15,83 pp) y la exactitud de identificadores fiscales IDR del 84,72% al 99,72% (+15,00 pp). El modelo base y el adaptador se distribuyen bajo licencia Apache-2.0.

El modelo esta pensado para pipelines de automatizacion documental en el mercado indonesio, con un playground interactivo de 12 muestras y un repositorio de codigo y generador de datos. Su tamano compacto (4B) y su naturaleza de adaptador PEFT lo hacen desplegable en hardware modesto, incluyendo GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (Qwen3-VL) con adaptador LoRA sobre modulos lineales |
| Parametros totales | 4,47B (modelo base) + 33.030.144 parametros del adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento en bfloat16 nativo, sin cuantizacion 4-bit) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3-VL-4B-Instruct, un modelo vision-lenguaje que procesa imagenes de documentos y genera texto. La configuracion LoRA usa rango r=16, lora_alpha=32, lora_dropout=0.05 y aplica sobre los modulos lineales q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento se realizo en una NVIDIA L4 de Google Colab (22,0 GB de VRAM, cc=8.9) en bfloat16 nativo, sin cuantizacion 4-bit, durante 1 epoch sobre 1.800 documentos (113 pasos de optimizador, batch efectivo 16, lr=1.5e-4 con cosine y warmup del 6%). La perdida de entrenamiento descendio de 0,2267 a 0,0002 y la perdida de validacion final sobre 180 documentos fue de 0,0022, con un tiempo total de 3.447,6 segundos.

El dataset de entrenamiento, ridloabelian/nusadoc-bench, es un conjunto clean-room con particionado estricto por entidad y sin PII real. Los documentos se generan a partir de plantillas sinteticas degradadas (inclinacion, sellos, pliegues, desenfoque, desvanecimiento termico), lo que aporta robustez ante escaneos imperfectos. La innovacion principal no es arquitectonica sino de dominio: el adaptador aprende a emitir JSON valido con campos normalizados (importes IDR enteros, identificadores fiscales, line_items) y un resumen en markdown, con evaluacion determinista (do_sample=False, max_new_tokens=768, use_cache=True).

## Capacidades

- Extraccion de documentos escaneados en indonesio a JSON estructurado valido.
- Normalizacion de importes monetarios a IDR entero y desglose de line_items.
- Extraccion de impuestos y deducciones: PPN, PB1 y PPh 21.
- Extraccion de numeros de documento, NPWP y numeros de registro del emisor.
- Generacion de un campo summary_markdown con el resumen del documento.
- Procesamiento image-text-to-text conversacional (pipeline image-text-to-text).
- Clasificacion del tipo de documento (Doc Type Accuracy del 100% en la evaluacion).
- Manejo de documentos degradados: inclinacion, sellos, pliegues, desenfoque y desvanecimiento termico.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al indonesio segun la model card.
- Modo thinking, vision adicional o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de contabilidad para pymes indonesias: el adaptador convierte facturas B2B y kwitansi en JSON con line_items e importes IDR enteros, listo para ingesta en sistemas contables, evitando transcripcion manual y reduciendo errores de redondeo.
- Procesamiento de nominas y retenciones PPh 21: con una exactitud fiscal que pasa del 10% al 100% en el genero slip_gaji_pph21, es adecuado para pipelines de nomina que necesitan extraer deducciones fiscales de forma fiable.
- Digitalizacion de facturas fiscales (faktur_pajak_ppn): util para prellenar declaraciones de PPN, aunque requiere validacion adicional del numero de serie por su tasa de error residual.
- Gestion de recibos de punto de venta (struk_pos_umkm): con coincidencia exacta del 100% en este genero, sirve para conciliacion de caja y reportes de ventas de pequenos comercios.
- Tramitacion de documentos oficiales y disposiciones (surat_resmi_sk_disposisi): extrae numero de documento y emisor para archivo digital y enrutamiento interno.
- Extraccion de recibos de tasas municipales (nota_retribusi_pemda): automatiza el registro de pagos de retribuciones locales con alta exactitud en importes y emisor.
- Preprocesamiento en pipelines RAG o de auditoria: el JSON estructurado y el summary_markdown generados pueden alimentar indices de busqueda o sistemas de revision documental.

## Benchmarks y rendimiento

Evaluacion head-to-head sobre 360 documentos no vistos (n=360), determinista, con el modelo base sin adaptador como referencia:

| Metrica | Base sin ajuste | NusaDoc LoRA | Delta |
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

Resultados por split de prueba (n=120 cada uno):

| Split | Field Acc base | Field Acc LoRA | Exact base | Exact LoRA | Delta Exact |
|---|---:|---:|---:|---:|---:|
| test_clean_tables_idr | 92,50% | 96,67% | 34,17% | 70,00% | +35,83 pp |
| test_stamp_skew_degraded | 95,65% | 97,69% | 69,17% | 80,00% | +10,83 pp |
| test_public_forms_sk | 96,94% | 96,94% | 74,17% | 75,00% | +0,83 pp |

Resultados por genero documental (n=60 cada uno):

| Genero | tax_ok base | tax_ok LoRA | Exact base | Exact LoRA |
|---|---:|---:|---:|---:|
| slip_gaji_pph21 | 10,00% | 100,00% | 10,00% | 90,00% |
| invoice_b2b_kwitansi | 98,33% | 98,33% | 78,33% | 88,33% |
| struk_pos_umkm | 100,00% | 100,00% | 100,00% | 100,00% |
| nota_retribusi_pemda | 100,00% | 100,00% | 86,67% | 80,00% |
| surat_resmi_sk_disposisi | 100,00% | 100,00% | 46,67% | 55,00% |
| faktur_pajak_ppn | 100,00% | 100,00% | 33,33% | 36,67% |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade solo 33M de parametros sobre un modelo base de 4,47B; en bfloat16 el modelo completo ocupa aproximadamente 9 GB, por lo que cabe en GPU de 12 GB o mas con margen limitado para imagenes.
- GPU recomendadas: NVIDIA L4 (22 GB, usada en entrenamiento), A100, H100 para produccion de alto throughput; RTX 4090 (24 GB) para desarrollo.
- GPU de consumo: si cabe en RTX 3090, RTX 4090 y, con cuantizacion adicional del modelo base, en GPU de 12 GB como RTX 3060 o RTX 4070.
- Opciones de despliegue: la model card solo documenta carga via peft + transformers con Qwen3VLForConditionalGeneration y AutoProcessor; el despliegue con vLLM, llama.cpp, Ollama o TGI no esta documentado en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entrenamiento reproducible en una unica NVIDIA L4 de 22 GB durante 3.447,6 segundos para 1.800 documentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaDoc-Qwen3-VL-4B-LoRA | 4,47B + 33M LoRA | no disponible | Extraccion documental indonesia a JSON | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-VL-4B-Instruct (base) | 4,47B | no disponible | Vision-lenguaje generalista | Apache-2.0 | Hugging Face |
| Otros modelos de extraccion documental en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye otros adaptadores o modelos especializados en extraccion documental indonesia con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Numeros de serie de facturas fiscales complejos: aunque tax_ok alcanza el 99,72%, la extraccion de cadenas con patrones mixtos de puntos, barras y guiones en faktur_pajak_ppn (formato 010.TCL-xxx) sigue generando errores, con solo un 36,67% de coincidencia exacta en ese genero.
- Dominio sintetico clean-room: el adaptador se entrena con plantillas sinteticas degradadas; para escritura manual completa, escaneos extremadamente borrosos o danados, o tablas multipagina complejas, se recomienda evaluar con muestras reales locales antes de produccion.
- Cobertura linguistica limitada al indonesio; no se garantiza rendimiento en otros idiomas.
- Riesgo de alucinacion: no cuantificado en la model card; la validacion del esquema JSON y de los importes en produccion es imprescindible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Qwen3-VL-4B-Instruct y del dataset nusadoc-bench.
- El adaptador depende del modelo base exacto Qwen/Qwen3-VL-4B-Instruct; no es un modelo autonomo.
- Longitud de contexto no documentada, lo que limita la planificacion de cargas con documentos extensos o multipagina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusadoc-qwen3-vl-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de evaluacion y entrenamiento: https://huggingface.co/datasets/ridloabelian/nusadoc-bench
- Playground interactivo (12 muestras): https://huggingface.co/spaces/ridloabelian/nusadoc-playground
- Repositorio de codigo y generador: https://github.com/ridloabelian/nusadoc
- Hub del ecosistema NusaStack: https://huggingface.co/spaces/ridloabelian/ecosystem-hub
- Repositorio NusaStack: https://github.com/ridloabelian/nusastack
- Ejemplo de inferencia: inference_example.py (en el repositorio del modelo)
