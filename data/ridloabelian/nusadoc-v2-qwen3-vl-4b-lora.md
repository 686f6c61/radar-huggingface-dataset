# ridloabelian/nusadoc-v2-qwen3-vl-4b-lora

## Resumen

NusaDoc v2.0 es un adaptador LoRA (`r=32`, `lora_alpha=64`) sobre el modelo multimodal `Qwen/Qwen3-VL-4B-Instruct` de Qwen, desarrollado por Ridlo Abelian dentro del ecosistema NusaStack. Su objetivo es la extraccion estructurada de documentos indonesios: convierte imagenes de documentos en registros JSON con campos y lineas de detalle, cubriendo nueve generos documentales (facturas de IVA, extractos bancarios, albaranes logisticos, formularios de la seguridad social, nominas, recibos, entre otros).

La version 2.0 amplia la cobertura de seis a nueve generos respecto a v1.0 y anade robustez frente a fotografias tomadas con camara de movil en perspectiva 3D (efecto keystone, sombras direccionales, pliegues de papel y reflejos de flash). El adaptador se entrena en dos epocas sobre un dataset clean-room de 2.304 documentos con cero fuga entre particiones, y se distribuye con licencia Apache-2.0.

Es relevante porque demuestra que un adaptador ligero (0,3 GB de repositorio) sobre un modelo de vision-lenguaje de 4.000 millones de parametros puede alcanzar un 80,86 % de coincidencia exacta de registro completo en un benchmark no visto de 324 documentos, con mejoras de hasta 19,44 puntos porcentuales en los generos nuevos. El autor indica que esta version ha sido superada por NusaDoc v3.0 sobre Qwen3-VL-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen3-VL-4B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-VL-4B-Instruct tiene 4.000 millones (segun denominacion del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en esta version (la version v3.0 del autor ofrece GGUF cuantizado) |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |
| Tamano del repositorio | 0,3 GB |
| Configuracion LoRA | r=32, lora_alpha=64, 2 epocas |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 montado sobre `Qwen/Qwen3-VL-4B-Instruct`, un modelo de vision-lenguaje de la familia Qwen3-VL. La tarea es image-text-to-text: recibe una imagen de documento y genera una representacion estructurada del registro. El entrenamiento se realizo en una NVIDIA L4 de 22 GB de VRAM en `torch.bfloat16` con la configuracion `none_bf16_lora`, durante 2 epocas (225 pasos de optimizador, tamano de lote efectivo 16, tasa de aprendizaje 1,2e-4, tiempo total de entrenamiento de 7.283,5 segundos y `val_loss` de 0,0012).

El dataset de entrenamiento y evaluacion es `ridloabelian/nusadoc-v2-bench`, con 2.304 documentos clean-room repartidos en 9 generos y sin fuga entre particiones. La evaluacion se realiza sobre 324 documentos no vistos, con tres condiciones por documento (tablas limpias, degradacion por sello e inclinacion, y perspectiva de camara con sombras). No se menciona en la informacion disponible el uso de RLHF, DPO ni datos de entrenamiento del modelo base.

## Capacidades

- Extraccion estructurada de documentos indonesios en 9 generos: factura de IVA (`faktur_pajak_ppn`), carta oficial con disposicion (`surat_resmi_sk_disposisi`), extracto bancario (`rekening_koran_mutasi`), albaran logistico (`surat_jalan_logistik`), formulario de servicio publico de la seguridad social (`formulir_layanan_bpjs_publik`), nomina con retencion (`slip_gaji_pph21`), recibo de comercio (`struk_pos_umkm`), entre otros.
- Generacion de registros JSON con campos y lineas de detalle (`line_items`).
- Robustez frente a fotografias de camara de movil en perspectiva 3D: efecto keystone, sombras direccionales, pliegues de papel y reflejos de flash.
- Procesamiento de documentos degradados por sello e inclinacion.
- Capacidad multimodal de entrada imagen-texto a texto, heredada de Qwen3-VL-4B-Instruct.
- Idiomas: indonesio e ingles.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes o modo de razonamiento explicito para este adaptador.

## Casos de uso

- Digitalizacion de facturas de IVA indonesias: el adaptador alcanza un 94,44 % de coincidencia exacta en `faktur_pajak_ppn`, por lo que puede usarse para extraer numero de factura, fecha, emisor, base imponible e impuesto a partir de una foto o escaneo.
- Procesamiento de extractos bancarios: con un 94,44 % de coincidencia exacta y un 100 % de acierto en `doc_number_ok` en `rekening_koran_mutasi`, es adecuado para conciliacion contable y extraccion de movimientos.
- Gestion de albaranes logisticos: con un 83,33 % de coincidencia exacta en `surat_jalan_logistik`, sirve para digitalizar envios, destinatarios y lineas de mercancia en flujos de almacen.
- Tramitacion de formularios de la seguridad social: el 100 % de acierto en `line_items_ok` en `formulir_layanan_bpjs_publik` lo hace util para extraer lineas de servicio en formularios publicos.
- Captura movil en campo: el adaptador esta entrenado para fotos de camara con perspectiva, sombras y reflejos, de modo que puede integrarse en aplicaciones moviles de inspeccion o auditoria sin requerir escaner plano.
- Automatizacion de nominas: con un 100 % de coincidencia exacta en `slip_gaji_pph21`, puede alimentar sistemas de recursos humanos que necesitan leer retenciones y conceptos salariales.
- Digitalizacion de recibos de comercio: con un 97,22 % de coincidencia exacta en `struk_pos_umkm`, es apto para aplicaciones de contabilidad para pequenos comercios.
- Evaluacion comparativa de pipelines OCR: el benchmark asociado permite medir el rendimiento de alternativas sobre el mismo conjunto de 324 documentos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (`verified: false`) sobre NusaDoc-Bench v2.0 Unseen Test (324 documentos, 9 generos):

| Metrica | Valor |
|---|---|
| Coincidencia exacta de registro completo (9 generos, n=324) | 0,8086 |
| Precision macro de campo (9 generos, n=324) | 0,9781 |
| Lineas de detalle exactas (9 generos, n=324) | 0,9444 |
| Coincidencia exacta en los 3 generos nuevos (n=108) | 0,7963 |
| Coincidencia exacta en perspectiva de camara 3D (n=108) | 0,7870 |

Comparacion frente al modelo base declarada en la model card:

| Cobertura de prueba | Documentos | Base exacto | NusaDoc v2.0 exacto | Base campo | NusaDoc v2.0 campo | Base lineas | NusaDoc v2.0 lineas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Global (9 generos) | 324 | 73,46 % | 80,86 % (+7,40 pp) | 96,64 % | 97,81 % | 87,96 % | 94,44 % |
| 6 generos compartidos (paridad v1) | 216 | 80,09 % | 81,48 % (+1,39 pp) | 97,58 % | 97,84 % | 89,35 % | 93,52 % |
| 3 generos nuevos | 108 | 60,19 % | 79,63 % (+19,44 pp) | 94,75 % | 97,74 % | 85,19 % | 96,30 % |
| `test_clean_tables_idr` | 108 | 79,63 % | 75,93 % | 97,12 % | 97,33 % | 92,59 % | 94,44 % |
| `test_stamp_skew_degraded` | 108 | 80,56 % | 87,96 % (+7,40 pp) | 97,84 % | 98,66 % | 90,74 % | 94,44 % |
| `test_camera_perspective_shadow` | 108 | 60,19 % | 78,70 % (+18,51 pp) | 94,96 % | 97,43 % | 80,56 % | 94,44 % |

Resultados por genero destacados por el autor (n=36 por genero):

| Genero | Exacto base | Exacto NusaDoc v2.0 |
|---|---:|---:|
| `faktur_pajak_ppn` | 77,78 % | 94,44 % |
| `surat_resmi_sk_disposisi` | 50,00 % | 86,11 % (+36,11 pp) |
| `rekening_koran_mutasi` | 75,00 % | 94,44 % |
| `surat_jalan_logistik` | 58,33 % | 83,33 % (+25,00 pp) |
| `formulir_layanan_bpjs_publik` | 47,22 % | 61,11 % |
| `slip_gaji_pph21` | No disponible | 100,00 % |
| `struk_pos_umkm` | No disponible | 97,22 % |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en disco; la VRAM necesaria la determina el modelo base Qwen3-VL-4B-Instruct, que debe cargarse en bfloat16 o cuantizado.
- El entrenamiento se realizo en una NVIDIA L4 de 22 GB de VRAM en `torch.bfloat16`, lo que indica que la inferencia en precision completa cabe en GPUs de esa clase.
- No se proporcionan estimaciones de VRAM para inferencia en cuantizaciones concretas ni listado de GPUs recomendadas.
- El autor no publica cifras de latencia ni throughput.
- Opciones de despliegue: la model card muestra el uso con `transformers` + `peft` (`pip install torch transformers peft accelerate pillow`) y un script `inference_example.py`. No se documenta despliegue con vLLM, llama.cpp, Ollama o TGI para esta version; la version v3.0 del autor si ofrece pesos GGUF cuantizados.
- Existe un Space de demostracion en vivo: `ridloabelian/nusadoc-playground`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaDoc v2.0 (este) | LoRA sobre Qwen3-VL-4B | No disponible | 80,86 % exacto en NusaDoc-Bench v2.0 (n=324) | Apache-2.0 | Hugging Face, repo de 0,3 GB |
| Qwen3-VL-4B-Instruct (base) | 4.000 millones | No disponible | 73,46 % exacto en el mismo benchmark | Apache-2.0 | Hugging Face |
| NusaDoc v3.0 (Qwen3-VL-8B) | LoRA sobre Qwen3-VL-8B | No disponible | No disponible en la informacion proporcionada | No disponible | Hugging Face (LoRA y GGUF) |
| NusaDoc v1.0 (Qwen3-VL-4B) | LoRA sobre Qwen3-VL-4B | No disponible | No disponible en la informacion proporcionada | No disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Version superada: el autor indica que NusaDoc v2.0 ha sido reemplazada por NusaDoc v3.0 (`ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf` y `ridloabelian/nusadoc-v3-qwen3-vl-8b-lora`); este repositorio se conserva para reproducibilidad y referencia.
- Los resultados de benchmarks estan declarados por el autor con `verified: false`; no han sido verificados de forma independiente.
- El ambito documental esta limitado a 9 generos de documentos indonesios; no se garantiza el rendimiento fuera de ese dominio.
- En el subconjunto `test_clean_tables_idr` el adaptador obtiene un 75,93 % de coincidencia exacta frente al 79,63 % del modelo base, es decir, empeora en tablas limpias.
- En `formulario_layanan_bpjs_publik` la coincidencia exacta es del 61,11 %, la mas baja de los generos evaluados.
- El modelo base Qwen3-VL-4B-Instruct puede presentar sesgos y alucinaciones propias de los modelos de vision-lenguaje; no se documentan analisis de sesgo especificos.
- No se documentan politicas de seguridad ni filtros de contenido para el adaptador.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse tambien la licencia del modelo base Qwen3-VL-4B-Instruct (Apache-2.0 segun la model card).
- El adaptador solo cubre indonesio e ingles; no se garantiza soporte para otros idiomas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ridloabelian/nusadoc-v2-qwen3-vl-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusadoc-v2-bench
- Space de demostracion: https://huggingface.co/spaces/ridloabelian/nusadoc-playground
- Codigo fuente: https://github.com/ridloabelian/nusadoc
- Ecosistema NusaStack: https://github.com/ridloabelian/nusastack
- Version anterior v1.0: https://huggingface.co/ridloabelian/nusadoc-qwen3-vl-4b-lora
- Version v3.0 (GGUF): https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf
- Version v3.0 (LoRA): https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-lora
- Informe tecnico en arXiv: https://arxiv.org/abs/2612.31735
