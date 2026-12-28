# ridloabelian/nusadoc-v2-qwen3-vl-4b-lora

## Resumen

NusaDoc v2.0 es un adaptador LoRA sobre el modelo multimodal Qwen3-VL-4B-Instruct, desarrollado por ridloabelian como parte del ecosistema NusaStack v2.0. Su propósito es la extracción estructurada de información a partir de documentos indonesios en imágenes, cubriendo nueve géneros documentales (facturas fiscales, extractos bancarios, albaranes logísticos, nóminas, recibos de comercio minorista, formularios de servicios públicos, etc.) y manteniendo robustez frente a fotografías tomadas con cámara de smartphone en condiciones adversas: perspectiva en 3D, sombras direccionales, pliegues de papel y reflejos de flash.

El adaptador se entrena con rango 32 y alpha 64 durante dos épocas sobre el modelo base, lo que permite obtener mejoras notables en exactitud de registro completo sin necesidad de reentrenar el modelo completo. En la evaluación sobre el conjunto de prueba no visto de NusaDoc-Bench v2.0 (324 documentos, 9 géneros), el modelo alcanza un 80,86 % de exactitud de registro completo frente al 73,46 % del modelo base, y un 97,81 % de exactitud macro por campo. La relevancia actual radica en que ofrece una solución ligera (0,3 GB de pesos) y con licencia Apache-2.0 para digitalización documental en indonesio, un dominio con escasa cobertura en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-VL-4B-Instruct (transformer multimodal) |
| Parametros totales | No disponible (modelo base de 4B; tamaño de adaptador no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base puede cuantizarse con las herramientas estándar de Qwen3-VL) |
| Idiomas soportados | Indonesio (id), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 entrenado durante dos épocas sobre Qwen/Qwen3-VL-4B-Instruct, un transformer multimodal de 4B parámetros con capacidad de entrada imagen-texto y salida texto. El entrenamiento se realizó en una NVIDIA L4 con 22 GB de VRAM, en precisión bfloat16, con 225 pasos de optimizador, tamaño de lote efectivo 16 y tasa de aprendizaje 1,2e-4, durante 7.283,5 segundos. La pérdida de validación final fue de 0,0012.

El conjunto de datos de entrenamiento se basa en NusaDoc-Bench v2.0, que contiene 2.304 documentos clean-room distribuidos en 9 géneros, con ausencia de fugas entre particiones. Respecto a la versión v1.0 (6 géneros), la v2.0 incorpora tres nuevos géneros: extractos bancarios (rekening_koran_mutasi), albaranes logísticos (surat_jalan_logistik) y formularios de servicios públicos de la BPJS (formulir_layanan_bpjs_publik). Además, se introduce robustez frente a fotografías de cámara smartphone en 3D: perspectiva de piedra angular (keystone), sombras direccionales, pliegues de papel y reflejos de flash. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Extracción estructurada de campos a partir de imágenes de documentos indonesios en 9 géneros documentales.
- Reconocimiento óptico de caracteres (OCR) y extracción de registros completos, incluyendo líneas de detalle (line items).
- Manejo de fotografías tomadas con cámara de smartphone en condiciones degradadas: perspectiva 3D, sombras, pliegues y reflejos.
- Procesamiento de documentos en indonesio e inglés.
- Generación de texto conversacional en el pipeline image-text-to-text.
- Integración con el ecosistema transformers y peft para inferencia.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.

## Casos de uso

- Digitalización de facturas fiscales indonesias (faktur_pajak_ppn): el adaptador extrae campos estructurados como números de documento, importes e impuestos con un 94,44 % de exactitud de registro completo, adecuado para pipelines contables automatizados.
- Procesamiento de extractos bancarios (rekening_koran_mutasi): permite extraer movimientos y saldos a partir de fotografías de extractos, con un 100 % de acierto en número de documento, útil para conciliación bancaria.
- Gestión de albaranes logísticos (surat_jalan_logistik): extracción de datos de envío desde fotografías de albaranes en almacenes, con un 83,33 % de exactitud de registro completo, para sistemas de trazabilidad.
- Tramitación de formularios de servicios públicos (formulir_layanan_bpjs_publik): automatización de la extracción de datos de formularios de la BPJS a partir de imágenes de cámaras, con un 100 % de acierto en líneas de detalle.
- Procesamiento de nóminas (slip_gaji_pph21): extracción de datos salariales y retenciones con un 100 % de exactitud de registro completo, para gestión de recursos humanos.
- Digitalización de recibos de comercio minorista (struk_pos_umkm): extracción de datos de tickets de punto de venta con un 97,22 % de exactitud, para contabilidad de pequeñas empresas.
- Procesamiento de documentos oficiales con sellos y deformaciones (surat_resmi_sk_disposisi): extracción de datos de cartas oficiales y disposiciones con un 86,11 % de exactitud de registro completo, para gestión documental administrativa.

## Benchmarks y rendimiento

Los resultados declarados por el autor sobre el conjunto de prueba no visto de NusaDoc-Bench v2.0 (324 documentos, 9 géneros, 3 condiciones) son los siguientes:

| Cobertura de prueba | Documentos | Exactitud registro base | Exactitud registro NusaDoc v2.0 | Exactitud campo base | Exactitud campo NusaDoc v2.0 | Líneas de detalle base | Líneas de detalle NusaDoc v2.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Global (9 géneros) | 324 | 73,46 % | 80,86 % | 96,64 % | 97,81 % | 87,96 % | 94,44 % |
| 6 géneros compartidos (paridad v1) | 216 | 80,09 % | 81,48 % | 97,58 % | 97,84 % | 89,35 % | 93,52 % |
| 3 géneros nuevos | 108 | 60,19 % | 79,63 % | 94,75 % | 97,74 % | 85,19 % | 96,30 % |
| test_clean_tables_idr | 108 | 79,63 % | 75,93 % | 97,12 % | 97,33 % | 92,59 % | 94,44 % |
| test_stamp_skew_degraded | 108 | 80,56 % | 87,96 % | 97,84 % | 98,66 % | 90,74 % | 94,44 % |
| test_camera_perspective_shadow | 108 | 60,19 % | 78,70 % | 94,96 % | 97,43 % | 80,56 % | 94,44 % |

Resultados destacados por género (n = 36 por género) según la model card:

| Género | Exactitud registro base | Exactitud registro NusaDoc v2.0 |
|---|---:|---:|
| faktur_pajak_ppn | 77,78 % | 94,44 % |
| surat_resmi_sk_disposisi | 50,00 % | 86,11 % |
| rekening_koran_mutasi | 75,00 % | 94,44 % |
| surat_jalan_logistik | 58,33 % | 83,33 % |
| formulir_layanan_bpjs_publik | 47,22 % | 61,11 % |
| slip_gaji_pph21 | no disponible | 100,0 % |
| struk_pos_umkm | no disponible | 97,22 % |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en disco; el modelo base Qwen3-VL-4B-Instruct requiere VRAM según la cuantización elegida.
- El entrenamiento se realizó en una NVIDIA L4 con 22 GB de VRAM en bfloat16, por lo que una GPU con al menos 22 GB es suficiente para el ajuste.
- Para inferencia en bfloat16 se estima que el modelo base de 4B requiere aproximadamente 8-10 GB de VRAM, aunque no se proporciona una cifra oficial.
- Cabe en GPU de consumo como la RTX 4090 (24 GB) en bfloat16; en GPUs con menos VRAM se puede recurrir a cuantización del modelo base (no se especifican formatos concretos en la información disponible).
- Opciones de despliegue: transformers con peft y accelerate, según el ejemplo de inferencia incluido en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaDoc v2.0 (este modelo) | Adaptador LoRA sobre Qwen3-VL-4B | No disponible | 80,86 % exactitud registro en NusaDoc-Bench v2.0 | Apache-2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (modelo base) | 4B | No disponible | 73,46 % exactitud registro en NusaDoc-Bench v2.0 | Apache-2.0 | Hugging Face |
| NusaDoc v3.0 (qwen3-vl-8b) | Adaptador LoRA sobre Qwen3-VL-8B | No disponible | No disponible | No disponible | Hugging Face (versión sucesora) |
| NusaDoc v1.0 | Adaptador LoRA sobre Qwen3-VL-4B | No disponible | No disponible | No disponible | Hugging Face (versión anterior) |

## Limitaciones y advertencias

- El modelo está especializado en documentos indonesios; su rendimiento en otros idiomas o formatos documentales no está garantizado.
- La exactitud de registro completo global es del 80,86 %, lo que implica que aproximadamente uno de cada cinco documentos no se extrae de forma exacta; en formularios de servicios públicos la exactitud baja al 61,11 %.
- La versión v2.0 ha sido reemplazada por NusaDoc v3.0 (qwen3-vl-8b-lora y gguf); este repositorio se mantiene por reproducibilidad y referencia.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- Riesgo de alucinación en la extracción de campos no presente en la imagen; no se dispone de datos sobre sesgos específicos.
- La licencia Apache-2.0 permite uso comercial, pero debe cumplirse con las obligaciones de atribución y aviso de licencia.
- Para producción se recomienda validar el adaptador en el dominio documental concreto, especialmente en géneros con menor exactitud como formularios de servicios públicos.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusadoc-v2-qwen3-vl-4b-lora
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusadoc-v2-bench
- Live Playground Space: https://huggingface.co/spaces/ridloabelian/nusadoc-playground
- Código fuente: https://github.com/ridloabelian/nusadoc
- Repositorio NusaStack: https://github.com/ridloabelian/nusastack
- Versión anterior v1.0: https://huggingface.co/ridloabelian/nusadoc-qwen3-vl-4b-lora
- Versión sucesora v3.0 (GGUF): https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf
- Versión sucesora v3.0 (LoRA): https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-lora
- Informe técnico: https://arxiv.org/abs/2612.31735
