# ridloabelian/nusadoc-qwen3-vl-4b-lora

## Resumen

NusaDoc-Qwen3-VL-4B-LoRA es un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen/Qwen3-VL-4B-Instruct (Apache-2.0) por el autor ridloabelian. Su objetivo es convertir documentos escaneados en indonesio en JSON estructurado y valido: importes en IDR como enteros, desglose de line_items, impuestos (PPN, PB1, PPh 21), numero de documento y un resumen en Markdown. Forma parte del ecosistema NusaStack como "Stage 0" de un pipeline de extraccion documental.

El adaptador se entrena sobre el dataset clean-room ridloabelian/nusadoc-bench, con particion estricta de entidades y sin PII real. El repositorio pesa 0,1 GB y solo contiene los pesos del adaptador (r=16, 33.030.144 parametros entrenables, un 0,7388 % del total de 4,47B del modelo base), por lo que requiere cargar Qwen3-VL-4B-Instruct para su uso.

Es relevante porque demuestra que un ajuste fino ligero sobre un VLM de 4B puede elevar sustancialmente la exactitud en tareas de extraccion estructurada en un idioma de bajos recursos como el indonesio: la coincidencia exacta de registro completo pasa del 59,17 % (base sin ajustar) al 75,00 % en el conjunto de prueba no visto de 360 documentos. El autor advierte de que esta version v1.0 ha sido reemplazada por NusaDoc v3.0 (adaptador LoRA y GGUF sobre un modelo de 8B) y que el repositorio se mantiene por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-VL-4B-Instruct (VLM transformer multimodal) |
| Parametros totales | 33.030.144 parametros entrenables en el adaptador (0,7388 % de los 4,47B del modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio (el adaptador se publica en safetensors; el autor referencia una version GGUF de v3.0) |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Configuracion LoRA | r=16, lora_alpha=32, lora_dropout=0,05 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 con dropout 0,05 aplicado sobre las proyecciones lineales de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj) del modelo multimodal Qwen3-VL-4B-Instruct. No modifica la arquitectura del base; se carga mediante PeftModel sobre el modelo original y se desactiva con model.disable_adapter() para comparar contra el base sin ajustar.

El entrenamiento se realizo en una GPU NVIDIA L4 de Google Colab (22,0 GB de VRAM, compute capability 8.9) en precision nativa torch.bfloat16, sin cuantizacion 4-bit. Se uso 1 epoca sobre 1.800 documentos, con 113 pasos de optimizador, tamano de batch efectivo 16 y tasa de aprendizaje 1,5e-4 con scheduler coseno y warmup del 6 %. La perdida de entrenamiento bajo de 0,2267 a 0,0002 y la perdida de validacion final sobre 180 documentos fue de 0,0022. El tiempo total de entrenamiento fue de 3.447,6 segundos. La evaluacion se ejecuto de forma determinista (do_sample=False, max_new_tokens=768, use_cache=True) sobre tres splits de prueba con entidades emisoras y numeros de documento completamente separados de los datos de entrenamiento.

## Capacidades

- Extraccion de documentos escaneados en indonesio a JSON estructurado y valido.
- Reconocimiento de tipos de documento (facturas, recibos, nominas, formularios publicos, facturas fiscales, notas de retribucion, cartas oficiales).
- Extraccion de importes en IDR como enteros, con desglose de line_items.
- Calculo y extraccion de impuestos: PPN, PB1 y PPh 21.
- Extraccion de identificadores fiscales (NPWP / Reg ID) y numeros de documento.
- Generacion de un resumen en Markdown (summary_markdown) junto al JSON.
- Entrada imagen-texto (pipeline image-text-to-text) y modo conversacional.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas B2B y kwitansi: el adaptador extrae emisor, NPWP, numero de documento, line_items e importes en IDR a JSON valido (100 % de tasa de JSON valido en la prueba), lo que permite ingerir facturas escaneadas en un ERP o sistema contable sin transcripcion manual.
- Procesamiento de nominas y retenciones de PPh 21: en el genero slip_gaji_pph21 la exactitud de impuestos pasa del 10,00 % del base al 100,00 % con el adaptador, por lo que es adecuado para automatizar la extraccion de retenciones en nominas escaneadas.
- Gestion de facturas fiscales (faktur pajak PPN): aunque la coincidencia exacta de registro completo en este genero es baja (36,67 %), la exactitud de campos macro es alta y el modelo sirve como primer paso de un pipeline con validacion posterior para extraer importes e impuestos.
- Tramitacion de formularios y cartas oficiales de administraciones publicas: el adaptador mantiene una exactitud de campos del 96,94 % en el split test_public_forms_sk, util para clasificar y extraer metadatos de documentos administrativos.
- Procesamiento de documentos degradados (sellos, inclinacion, escaneos de baja calidad): en el split test_stamp_skew_degraded la coincidencia exacta sube del 69,17 % al 80,00 %, lo que lo hace apto para lotes de escaneos reales con calidad irregular.
- Automatizacion de cuentas por pagar: combinando la extraccion de totales (100 % de coincidencia exacta en Total IDR) y line_items (89,44 % de coincidencia exacta) se puede pre-rellenar asientos contables y marcar solo las discrepancias para revision humana.
- Generacion de resumenes documentales: la salida incluye summary_markdown, util para alimentar indices de busqueda o paneles de revision sin post-procesado adicional.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre NusaDoc-Bench Unseen Test, 360 documentos, comparando el base Qwen3-VL-4B sin ajustar con el adaptador NusaDoc:

| Metrica | Base sin ajustar | NusaDoc LoRA | Delta |
|---|---:|---:|---:|
| Valid JSON Rate | 100,0 % | 100,0 % | 0,0 pp |
| Doc Type Accuracy | 100,0 % | 100,0 % | 0,0 pp |
| Issuer Name Exact | 100,0 % | 100,0 % | 0,0 pp |
| NPWP / Reg ID Exact | 99,72 % | 99,72 % | 0,0 pp |
| Doc Number Exact | 84,17 % | 85,00 % | +0,83 pp |
| Tax / Deduction IDR Exact | 84,72 % | 99,72 % | +15,00 pp |
| Total IDR Exact Match | 100,0 % | 100,0 % | 0,0 pp |
| All Line Items Exact | 86,67 % | 89,44 % | +2,77 pp |
| Macro Field Accuracy (9 campos) | 95,03 % | 97,10 % | +2,07 pp |
| Full Record 100 % Exact Match | 59,17 % | 75,00 % | +15,83 pp |

Desglose por split de prueba (n=120 cada uno):

| Split | Base Field Acc | NusaDoc Field Acc | Base Exact | NusaDoc Exact | Delta Exact |
|---|---:|---:|---:|---:|---:|
| test_clean_tables_idr | 92,50 % | 96,67 % | 34,17 % | 70,00 % | +35,83 pp |
| test_stamp_skew_degraded | 95,65 % | 97,69 % | 69,17 % | 80,00 % | +10,83 pp |
| test_public_forms_sk | 96,94 % | 96,94 % | 74,17 % | 75,00 % | +0,83 pp |

Desglose por genero documental (n=60 cada uno):

| Genero | Base tax_ok | NusaDoc tax_ok | Base Exact | NusaDoc Exact |
|---|---:|---:|---:|---:|
| slip_gaji_pph21 | 10,00 % | 100,00 % | 10,00 % | 90,00 % |
| invoice_b2b_kwitansi | 98,33 % | 98,33 % | 78,33 % | 88,33 % |
| struk_pos_umkm | 100,00 % | 100,00 % | 100,00 % | 100,00 % |
| nota_retribusi_pemda | 100,00 % | 100,00 % | 86,67 % | 80,00 % |
| surat_resmi_sk_disposisi | 100,00 % | 100,00 % | 46,67 % | 55,00 % |
| faktur_pajak_ppn | 100,00 % | 100,00 % | 33,33 % | 36,67 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador es de 0,1 GB, pero la inferencia requiere cargar el modelo base Qwen3-VL-4B-Instruct (4,47B parametros). En bfloat16 se estima un consumo de aproximadamente 9-10 GB de VRAM (pesos mas cache KV), aunque el autor no publica cifras exactas.
- GPU recomendadas: NVIDIA L4 (22 GB) fue la GPU usada para el entrenamiento; para inferencia son adecuadas GPUs con 16 GB o mas, como RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en GPUs de 16 GB o superiores en bfloat16; no se documentan opciones de cuantizacion del adaptador ni del base en este repositorio.
- Opciones de despliegue: carga mediante peft y transformers (AutoProcessor, Qwen3VLForConditionalGeneration, PeftModel), tal como se muestra en inference_example.py. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaDoc-Qwen3-VL-4B-LoRA | Adaptador LoRA de 33M sobre base de 4,47B | No disponible | Full Record Exact 75,00 % en NusaDoc-Bench | Apache-2.0 | Hugging Face (PEFT) |
| Qwen3-VL-4B-Instruct (base sin ajustar) | 4,47B | No disponible | Full Record Exact 59,17 % en NusaDoc-Bench | Apache-2.0 | Hugging Face |
| NusaDoc v3 LoRA (Qwen3-VL-8B) | Adaptador LoRA sobre base de 8B | No disponible | No disponible | No disponible | Hugging Face (ridloabelian/nusadoc-v3-qwen3-vl-8b-lora) |
| NusaDoc v3 GGUF (Qwen3-VL-8B) | Base de 8B cuantizado | No disponible | No disponible | No disponible | Hugging Face (ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf) |

## Limitaciones y advertencias

- Version obsoleta: el autor indica que v1.0 ha sido reemplazada por NusaDoc v3.0 (sobre Qwen3-VL-8B, en formato LoRA y GGUF); el repositorio se conserva solo por reproducibilidad.
- Ambito idiomatico limitado: el adaptador esta entrenado exclusivamente para documentos en indonesio; no se garantiza su rendimiento en otros idiomas.
- Dominio restringido: solo cubre los generos documentales del dataset NusaDoc-Bench; documentos fuera de ese dominio pueden degradar la precision.
- Exactitud incompleta: la coincidencia exacta del registro completo es del 75,00 %, y en generos como faktur_pajak_ppn o surat_resmi_sk_disposisi es muy baja (36,67 % y 55,00 %), por lo que no es apto para flujos sin revision humana en esos casos.
- El autor menciona una limitacion sobre numeros de serie de facturas fiscales complejos, aunque el texto de la model card esta truncado en la informacion disponible.
- Riesgo de alucinacion inherente a los VLM: aunque la tasa de JSON valido es del 100 %, un JSON valido no garantiza que los valores extraidos sean correctos.
- Licencia Apache-2.0: permite uso comercial, pero el adaptador depende del modelo base Qwen3-VL-4B-Instruct, cuyas condiciones deben respetarse por separado.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- No se documentan datos de sesgo, contexto maximo ni comportamiento multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusadoc-qwen3-vl-4b-lora
- Dataset de evaluacion: https://huggingface.co/datasets/ridloabelian/nusadoc-bench
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Playground interactivo (12 muestras): https://huggingface.co/spaces/ridloabelian/nusadoc-playground
- Repositorio de codigo y generador: https://github.com/ridloabelian/nusadoc
- Hub del ecosistema NusaStack: https://huggingface.co/spaces/ridloabelian/ecosystem-hub
- Version supersedente LoRA (v3, 8B): https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-lora
- Version supersedente GGUF (v3, 8B): https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf
- Paper referenciado: arxiv:2612.31735 (no se proporciona URL directa en la informacion disponible)
