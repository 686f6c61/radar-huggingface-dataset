# ridloabelian/nusadoc-qwen3-vl-4b-lora

## Resumen

NusaDoc-Qwen3-VL-4B-LoRA es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen/Qwen3-VL-4B-Instruct (Apache-2.0) por el desarrollador ridloabelian. Su funcion es convertir documentos escaneados en indonesio en JSON estructurado y valido: importes en rupias (IDR) como enteros, line_items, impuestos PPN/PB1/PPh 21, numeros de documento y un resumen en summary_markdown. Forma parte del ecosistema NusaStack como modulo de etapa 0 (Stage 0).

El adaptador tiene 33.030.144 parametros entrenables, un 0,7388% del total del modelo base de 4,47B, con rango LoRA r=16, alpha=32 y dropout de 0,05 sobre los modulos lineales q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Se entreno durante 1 epoch sobre 1.800 documentos sinteticos clean-room del dataset ridloabelian/nusadoc-bench, sin PII real y con particionado estricto por entidad.

Su relevancia actual reside en que mejora de forma sustancial la extraccion de campos fiscales sobre el modelo base sin reentrenar: la tasa de acierto exacto en impuestos y deducciones pasa del 84,72% al 99,72%, y el match exacto de registro completo sube del 59,17% al 75,00% en un conjunto de test de 360 documentos no vistos. El repositorio ocupa 0,1 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer vision-language Qwen3-VL |
| Parametros totales | 4,47B en el modelo base; adaptador de 33.030.144 parametros entrenables (0,7388%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento en bfloat16 nativo, sin cuantizacion 4-bit) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-4B-Instruct, un modelo vision-language de tipo image-text-to-text. La configuracion LoRA usa r=16, lora_alpha=32 y lora_dropout=0,05, con adaptadores insertados en las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) y en las proyecciones del bloque feed-forward (gate_proj, up_proj, down_proj). El entrenamiento se realizo en una GPU NVIDIA L4 de Google Colab (22,0 GB de VRAM, cc=8,9) en precision torch.bfloat16 nativa, sin cuantizacion 4-bit.

El proceso de entrenamiento consistio en 1 epoch sobre 1.800 documentos (113 pasos de optimizador, batch efectivo de 16, learning rate de 1,5e-4 con schedule cosine y warmup del 6%). La train_loss descendio de 0,2267 a 0,0002 y la val_loss final sobre 180 documentos de validacion fue de 0,0022. El tiempo total de entrenamiento fue de 3.447,6 segundos. Los datos provienen de plantillas sinteticas clean-room con degradaciones controladas (inclinacion, sellos, pliegues, desenfoque, desvanecimiento termico) y particionado por entidad para evitar fuga de informacion entre train y test.

## Capacidades

- Extraccion OCR de documentos escaneados en indonesio a JSON estructurado y valido.
- Normalizacion de importes monetarios a enteros IDR.
- Extraccion de line_items detallados por documento.
- Identificacion de impuestos y deducciones: PPN, PB1 y PPh 21.
- Extraccion de numeros de documento, NPWP y numeros de registro.
- Clasificacion del tipo de documento (doc type).
- Generacion de un resumen en markdown (summary_markdown) junto al JSON.
- Procesamiento image-text-to-text con pipeline conversacional.
- Cobertura de generos documentales: nominas (slip_gaji_pph21), facturas B2B y recibos, tickets POS de pymes, notas de retribucion municipal, cartas oficiales y disposiciones, y facturas fiscales de IVA.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al indonesio segun la model card.

## Casos de uso

- Digitalizacion de nominas y calculo de retenciones: el adaptador eleva la precision exacta en impuestos y deducciones al 99,72% y el acierto exacto en nominas PPh 21 del 10% al 90%, lo que permite automatizar la contabilizacion de nominas escaneadas en sistemas de RR. HH.
- Procesamiento de facturas B2B y recibos: con un 98,33% de acierto fiscal y un 88,33% de registro exacto, sirve para extraer datos de proveedores y conciliar pagos en un ERP.
- Gestion de tickets de punto de venta de pymes: alcanza el 100% de exactitud tanto en campos fiscales como en registro completo, adecuado para pipelines de gastos de pequeno comercio.
- Tramitacion de notas de retribucion municipal: con 100% en campos fiscales, permite extraer importes y datos de liquidacion de tasas locales.
- Indexacion de cartas oficiales y disposiciones (SK): mejora el match exacto del 46,67% al 55,00%, util para archivos administrativos y busqueda documental estructurada.
- Extraccion de facturas fiscales de IVA (faktur_pajak_ppn): con 100% en campos fiscales, permite poblar registros tributarios, aunque el numero de serie complejo sigue siendo el principal foco de error.
- Enriquecimiento de repositorios documentales: la salida JSON valida (100% de tasa de JSON valido) y el summary_markdown facilitan la ingesta en bases de datos y motores de busqueda sin postprocesado de formato.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre NusaDoc-Bench Unseen Test (360 documentos), comparando el modelo base sin adaptador frente al adaptador LoRA:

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

Desglose por genero documental (n=60 cada uno):

| Genero | Base tax_ok | NusaDoc tax_ok | Base Exact | NusaDoc Exact |
|---|---:|---:|---:|---:|
| slip_gaji_pph21 | 10,00% | 100,00% | 10,00% | 90,00% |
| invoice_b2b_kwitansi | 98,33% | 98,33% | 78,33% | 88,33% |
| struk_pos_umkm | 100,00% | 100,00% | 100,00% | 100,00% |
| nota_retribusi_pemda | 100,00% | 100,00% | 86,67% | 80,00% |
| surat_resmi_sk_disposisi | 100,00% | 100,00% | 46,67% | 55,00% |
| faktur_pajak_ppn | 100,00% | 100,00% | 33,33% | 36,67% |

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB; el requisito real lo marca el modelo base Qwen3-VL-4B-Instruct.
- Entrenamiento realizado en una NVIDIA L4 de 22,0 GB de VRAM en bfloat16, lo que indica que la inferencia en bfloat16 cabe en GPUs con al menos 22 GB.
- GPU recomendadas para bfloat16 completo: NVIDIA L4, A10G, A100 o H100; en consumer, RTX 4090 (24 GB) puede alojar el modelo base en bfloat16.
- Cuantizacion: la model card no documenta cuantizaciones GGUF ni 4-bit; para GPUs consumer con menos VRAM seria necesario aplicar cuantizacion propia, no disponible en la informacion.
- Opciones de despliegue: carga via peft y transformers con AutoProcessor y Qwen3VLForConditionalGeneration; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaDoc-Qwen3-VL-4B-LoRA | 4,47B base + 33M adaptador | no disponible | OCR documental indonesio a JSON | Apache-2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (base) | 4,47B | no disponible | Vision-language general | Apache-2.0 | Hugging Face |
| Alternativas OCR especializadas | no disponible | no disponible | Extraccion documental | no disponible | no disponible |

La comparativa directa mas relevante es contra su propio modelo base, ya que el adaptador mejora el match exacto de registro completo en 15,83 pp y la precision fiscal en 15,00 pp sin cambiar el tamano del modelo. No se dispone de datos de otros adaptadores OCR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Numeros de serie de facturas fiscales complejos: los patrones mixtos con puntos, barras y guiones (formato 010.TCL-xxx) siguen generando errores; el match exacto en faktur_pajak_ppn es solo del 36,67%.
- Dominio sintetico clean-room: el adaptador se entreno con plantillas degradadas sinteticas; no se garantiza su comportamiento en documentos manuscritos completos ni en escaneos extremadamente borrosos o rotos.
- Cobertura linguistica limitada al indonesio; no se documenta soporte para otros idiomas.
- La tasa de match exacto de registro completo es del 75,00%, por lo que uno de cada cuatro documentos puede requerir revision o correccion manual en produccion.
- Riesgo de alucinacion en campos no presentes en el documento: no se documentan mecanismos especificos de abstenicion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud en dominios fuera del entrenamiento.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusadoc-qwen3-vl-4b-lora
- Dataset NusaDoc-Bench: https://huggingface.co/datasets/ridloabelian/nusadoc-bench
- Playground interactivo: https://huggingface.co/spaces/ridloabelian/nusadoc-playground
- Repositorio de codigo y generador: https://github.com/ridloabelian/nusadoc
- Hub del ecosistema NusaStack: https://huggingface.co/spaces/ridloabelian/ecosystem-hub
- Repositorio NusaStack: https://github.com/ridloabelian/nusastack
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
