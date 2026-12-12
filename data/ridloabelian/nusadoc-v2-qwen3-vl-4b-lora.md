# ridloabelian/nusadoc-v2-qwen3-vl-4b-lora

## Resumen

NusaDoc v2.0 es un adaptador LoRA sobre el modelo vision-lenguaje Qwen3-VL-4B-Instruct, desarrollado por el usuario ridloabelian en el marco del ecosistema NusaStack. Su proposito es la extraccion estructurada de informacion a partir de documentos administrativos indonesios: facturas, nominas, extractos bancarios, albaranes logisticos, formularios de la seguridad social y otros generos documentales. El adaptador se entrena para producir registros estructurados completos a partir de imagenes, incluyendo fotografias tomadas con camara de movil en condiciones adversas.

La version 2.0 amplia la cobertura de 6 a 9 generos documentales e incorpora robustez frente a perspectivas 3D de camara de movil: distorsion de keystone, sombras direccionales, pliegues de papel y reflejos de flash. El entrenamiento se realizo sobre NVIDIA L4 (22 GB) con 2 epochs, r=32 y lora_alpha=64, y el autor reporta mejoras notables en exactitud de registro completo, especialmente en los generos nuevos y en las condiciones de camara.

Es relevante para equipos que necesiten digitalizar documentacion indonesia con un modelo pequeno y desplegable en hardware modesto, ya que el adaptador ocupa unos 0,3 GB y se apoya en un modelo base de 4 mil millones de parametros con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-lenguaje (Qwen3-VL-4B-Instruct) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en bfloat16; el autor menciona `native_bf16_lora` y `none_bf16_lora`) |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 32 y alpha 64 (`native_bf16_lora`) montado sobre Qwen3-VL-4B-Instruct, un transformer multimodal de 4 mil millones de parametros que procesa imagen y texto. El adaptador se entrena durante 2 epochs (225 pasos de optimizador) con batch efectivo de 16 y tasa de aprendizaje 1,2e-4, en precisión bfloat16 sobre una NVIDIA L4 de 22 GB. El tiempo total de entrenamiento reportado es de 7.283,5 segundos y la perdida de validacion final de 0,0012.

El dataset de entrenamiento no se detalla en la informacion disponible mas alla de su relacion con el benchmark NusaDoc-Bench v2.0, que contiene 2.304 documentos clean-room de 9 generos sin fuga entre particiones. El objetivo de entrenamiento es la extraccion de registros estructurados (campos y lineas de detalle) a partir de imagenes de documentos, incluyendo variantes degradadas con sellos inclinados y fotografias en perspectiva 3D con sombras y reflejos.

## Capacidades

- Extraccion estructurada de documentos indonesios en 9 generos: factura fiscal (PPN), nomina (PPh21), extracto bancario, albaran logistico, formulario de servicios de la seguridad social (BPJS), carta oficial con disposicion, recibo de comercio minorista (UMKM) y otros.
- OCR y comprension de imagen de documento (image-text-to-text) con salida en formato de registro estructurado.
- Robustez ante condiciones de captura adversas: perspectiva de keystone, sombras direccionales, pliegues de papel y reflejos de flash en fotos de movil.
- Extraccion de lineas de detalle (line items) con alta exactitud reportada (94,44 % en el conjunto global).
- Soporte bilingue indonesio-ingles.
- Integracion mediante `transformers` + `peft` con un script de inferencia incluido (`inference_example.py`).
- Verificacion de integridad de pesos mediante `checksums.sha256`.

## Casos de uso

- Digitalizacion de facturas fiscales (faktur_pajak_ppn): el adaptador extrae campos de cabecera y lineas de detalle de facturas con PPN, con exactitud de registro reportada del 94,44 % en el genero, adecuado para automatizar la contabilidad de entrada en empresas indonesias.
- Procesamiento de nominas (slip_gaji_pph21): con exactitud de registro del 100 % reportada en el genero, permite extraer datos salariales y retenciones para sistemas de nomina o auditoria.
- Conciliacion de extractos bancarios (rekening_korban_mutasi): extrae numero de documento y movimientos con `doc_number_ok` del 100 %, util para pipelines de conciliacion financiera automatizada.
- Gestion de albaranes logisticos (surat_jalan_logistik): la mejora de 25 puntos porcentuales en exactitud de registro permite digitalizar documentacion de envio capturada con movil en almacen.
- Tramitacion de formularios de la seguridad social (formulir_layanan_bpjs_publik): con `line_items_ok` del 100 %, sirve para extraer solicitudes de servicios publicos de salud y empleo.
- Recepcion de documentos oficiales (surat_resmi_sk_disposisi): la mejora de 36,11 puntos porcentuales en exactitud de registro facilita la digitalizacion de cartas oficiales y disposiciones administrativas en organismos publicos.
- Digitalizacion de recibos de comercio minorista (struk_pos_umkm): con exactitud de registro del 97,22 %, adecuado para sistemas de gastos y facturacion de pequenos comercios.
- Captura con camara de movil en campo: la robustez frente a perspectiva 3D, sombras y reflejos permite usar el modelo en aplicaciones moviles de captura documental sin necesidad de escaner plano.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre NusaDoc-Bench v2.0 Unseen Test (324 documentos, 9 generos, 3 condiciones). No verificados de forma independiente.

| Cobertura de prueba | Documentos | Base exact record | NusaDoc v2.0 exact record | Base field acc | NusaDoc v2.0 field acc | Base line items | NusaDoc v2.0 line items |
|---|---:|---:|---:|---:|---:|---:|---:|
| Global (9 generos) | 324 | 73,46 % | 80,86 % (+7,40 pp) | 96,64 % | 97,81 % | 87,96 % | 94,44 % |
| 6 generos compartidos (paridad v1) | 216 | 80,09 % | 81,48 % (+1,39 pp) | 97,58 % | 97,84 % | 89,35 % | 93,52 % |
| 3 generos nuevos | 108 | 60,19 % | 79,63 % (+19,44 pp) | 94,75 % | 97,74 % | 85,19 % | 96,30 % |
| `test_clean_tables_idr` | 108 | 79,63 % | 75,93 % | 97,12 % | 97,33 % | 92,59 % | 94,44 % |
| `test_stamp_skew_degraded` | 108 | 80,56 % | 87,96 % (+7,40 pp) | 97,84 % | 98,66 % | 90,74 % | 94,44 % |
| `test_camera_perspective_shadow` | 108 | 60,19 % | 78,70 % (+18,51 pp) | 94,96 % | 97,43 % | 80,56 % | 94,44 % |

Resultados por genero (n = 36 por genero):

| Genero | Exact record base | Exact record NusaDoc v2.0 |
|---|---:|---:|
| `faktur_pajak_ppn` | 77,78 % | 94,44 % |
| `surat_resmi_sk_disposisi` | 50,00 % | 86,11 % (+36,11 pp) |
| `rekening_koran_mutasi` | 75,00 % | 94,44 % |
| `surat_jalan_logistik` | 58,33 % | 83,33 % (+25,00 pp) |
| `formulir_layanan_bpjs_publik` | 47,22 % | 61,11 % |
| `slip_gaji_pph21` | no disponible | 100,00 % |
| `struk_pos_umkm` | no disponible | 97,22 % |

## Requisitos de hardware

- El adaptador ocupa 0,3 GB; el modelo base Qwen3-VL-4B-Instruct requiere memoria adicional para pesos y cache de activaciones.
- Entrenamiento realizado en NVIDIA L4 de 22 GB en bfloat16; ese mismo perfil es valido como referencia de inferencia holgada.
- GPU consumer: un modelo base de 4B en bfloat16 ocupa aproximadamente 8 GB, por lo que cabe en GPUs de 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090). En cuantizacion de 8 bits o 4 bits cabria en GPUs de 8 GB o menos, aunque el adaptador se distribuye en bfloat16 y no se documentan recetas de cuantizacion.
- Despliegue: el autor documenta `transformers` + `peft` + `accelerate` con un script de inferencia. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI; la compatibilidad con estos servidores no esta confirmada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| NusaDoc v2.0 (este) | Adaptador LoRA sobre 4B | No disponible | Apache-2.0 | Extraccion estructurada de documentos indonesios |
| Qwen3-VL-4B-Instruct (base) | 4B | No disponible | Apache-2.0 | Vision-lenguaje general |
| NusaDoc v1.0 (`ridloabelian/nusadoc-qwen3-vl-4b-lora`) | Adaptador LoRA sobre 4B | No disponible | No disponible | Extraccion de 6 generos documentales indonesios |

El autor reporta que NusaDoc v2.0 supera al modelo base en todas las metricas globales y en los generos nuevos, y mantiene paridad o mejora ligera en los 6 generos compartidos con v1. No se dispone de comparaciones con otros modelos de OCR documental de la region.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El ambito linguistico se limita a indonesio e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- El modelo esta especializado en 9 generos documentales indonesios; fuera de ese dominio su comportamiento no esta garantizado.
- En `test_clean_tables_idr` el exact record empeora respecto al base (79,63 % frente a 75,93 %), es decir, hay una regresion en tablas limpias que conviene tener en cuenta.
- El genero `formulir_layanan_bpjs_publik` sigue siendo el mas debil (61,11 % de exact record), por lo que requiere revision humana en produccion.
- Riesgo de alucinacion en campos no visibles o degradados: al ser un modelo generativo, puede completar valores plausibles; se recomienda validacion posterior y uso de `checksums.sha256` para verificar la integridad de los pesos.
- No se documentan sesgos especificos ni evaluaciones de robustez mas alla del benchmark del autor.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-VL-4B-Instruct; conviene revisar la licencia del base.
- No se documentan longitudes de contexto ni recetas de cuantizacion, lo que limita la planificacion de despliegues de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusadoc-v2-qwen3-vl-4b-lora
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusadoc-v2-bench
- Space de demostracion: https://huggingface.co/spaces/ridloabelian/nusadoc-playground
- Codigo fuente (v2.0.0): https://github.com/ridloabelian/nusadoc
- Ecosistema NusaStack: https://github.com/ridloabelian/nusastack
- Version anterior (v1.0): https://huggingface.co/ridloabelian/nusadoc-qwen3-vl-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
