# ridloabelian/nusadoc-v2-qwen3-vl-4b-lora

## Resumen

NusaDoc v2.0 es un adaptador LoRA (Low-Rank Adaptation) sobre el modelo vision-lenguaje Qwen/Qwen3-VL-4B-Instruct, desarrollado por el usuario ridloabelian en el marco del ecosistema NusaStack v2.0. Resuelve un problema concreto: la extraccion estructurada de datos a partir de documentos administrativos y financieros indonesios, incluyendo generos como facturas fiscales (faktur_pajak_ppn), extractos bancarios (rekening_koran_mutasi), albaranes logisticos (surat_jalan_logistik) o formularios publicos de la seguridad social (formulario BPJS). El adaptador se entrena con rango 32 y alpha 64 durante 2 epocas sobre el modelo base congelado.

La relevancia del modelo reside en su especializacion: amplia la cobertura de 6 a 9 generos documentales y anade robustez frente a fotografias tomadas con camara de movil en condiciones adversas (perspectiva en keystone, sombras direccionales, pliegues de papel y reflejos de flash). Segun la model card, mejora la tasa de acierto exacto de registro del 73,46 % al 80,86 % en el conjunto de evaluacion no visto, con un salto de 18,51 puntos porcentuales en el escenario de camara con perspectiva y sombra.

El modelo base Qwen3-VL-4B-Instruct aporta la arquitectura vision-lenguaje y el conocimiento general multilingue; el adaptador anade la capacidad especifica de extraccion documental en indonesio e ingles. La licencia Apache-2.0 del modelo base y del adaptador facilita su uso comercial, aunque el autor no detalla restricciones adicionales sobre los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-lenguaje Qwen3-VL-4B-Instruct |
| Parametros totales | 4B en el modelo base; el adaptador LoRA es de rango 32 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors bf16; el modelo base admite las cuantizaciones habituales de Qwen3-VL (no especificadas en la model card) |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3-VL-4B-Instruct, un transformer vision-lenguaje de 4.000 millones de parametros. La configuracion LoRA es `native_bf16_lora` con rango 32, alpha 64 y 2 epocas de entrenamiento. El entrenamiento se realizo en una NVIDIA L4 de 22 GB de VRAM con `torch.bfloat16`, alcanzando 225 pasos de optimizador con tamano de lote efectivo 16 y tasa de aprendizaje 1,2e-4; la duracion fue de 7.283,5 segundos y la perdida de validacion final de 0,0012.

El conjunto de datos de entrenamiento es el benchmark `ridloabelian/nusadoc-v2-bench`, compuesto por 2.304 documentos clean-room distribuidos en 9 generos, sin fuga de datos entre particiones. La model card no detalla la composicion exacta del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; el entrenamiento se presenta como ajuste supervisado sobre el adaptador. La innovacion principal es la ampliacion de generos documentales y la inclusion de condiciones de degradacion realistas (perspectiva, sombra, pliegue y reflejo) para mejorar la robustez en capturas con movil.

## Capacidades

- Extraccion estructurada de datos de documentos indonesios en 9 generos: facturas fiscales, extractos bancarios, albaranes logisticos, formularios BPJS, nominas, recibos de punto de venta, entre otros.
- Reconocimiento optico de caracteres (OCR) y conversion de imagen a texto estructurado (image-text-to-text).
- Procesamiento de documentos fotografiados con camara de movil en condiciones adversas: perspectiva en keystone, sombras direccionales, pliegues de papel y reflejos de flash.
- Extraccion de campos y de lineas de detalle (line items) con validacion de numeros de documento.
- Conversacion multi-turno en indonesio e ingles (etiqueta conversational).
- Capacidades heredadas del modelo base Qwen3-VL-4B-Instruct: comprension visual general, razonamiento y generacion de texto (no evaluadas especificamente en la model card).
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingues limitadas a indonesio e ingles segun la model card.

## Casos de uso

- Digitalizacion de facturas fiscales indonesias (faktur_pajak_ppn): el adaptador alcanza un 94,44 % de acierto exacto en este genero, por lo que puede integrarse en flujos de contabilidad para extraer importes, fechas y datos del emisor sin intervencion manual.
- Procesamiento de extractos bancarios (rekening_koran_mutasi): con un 94,44 % de acierto exacto y un 100 % en validacion de numero de documento, es adecuado para conciliacion bancaria automatizada y extraccion de movimientos.
- Gestion de albaranes logisticos (surat_jalan_logistik): el 83,33 % de acierto exacto permite automatizar la recepcion de mercancias y la actualizacion de inventario a partir de fotografias de documentos de transporte.
- Tramitacion de formularios publicos de BPJS: con un 100 % de acierto en line items, sirve para extraer datos de formularios de seguridad social en procesos administrativos o de recursos humanos.
- Nominas y recibos de punto de venta: el 100 % de acierto exacto en nominas (slip_gaji_pph21) y el 97,22 % en recibos (struk_pos_umkm) lo hacen apto para la gestion de gastos y nominas en pequenas empresas.
- Digitalizacion de documentos capturados con movil en campo: la mejora de 18,51 puntos porcentuales en el escenario de camara con perspectiva y sombra permite su uso en aplicaciones moviles de captura documental sin necesidad de escaner.
- Extraccion de datos para pipelines de ingestion documental: la salida estructurada y la validacion de campos facilitan la integracion en sistemas ETL o de gestion documental.

## Benchmarks y rendimiento

Resultados de evaluacion no vista (n = 324 documentos, 9 generos, 3 condiciones) segun la model card:

| Cobertura de prueba | Documentos | Exact record base | Exact record NusaDoc v2.0 | Field acc base | Field acc NusaDoc v2.0 | Line items base | Line items NusaDoc v2.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Global (9 generos) | 324 | 73,46 % | 80,86 % (+7,40 pp) | 96,64 % | 97,81 % | 87,96 % | 94,44 % |
| 6 generos compartidos (paridad v1) | 216 | 80,09 % | 81,48 % (+1,39 pp) | 97,58 % | 97,84 % | 89,35 % | 93,52 % |
| 3 generos nuevos | 108 | 60,19 % | 79,63 % (+19,44 pp) | 94,75 % | 97,74 % | 85,19 % | 96,30 % |
| test_clean_tables_idr | 108 | 79,63 % | 75,93 % | 97,12 % | 97,33 % | 92,59 % | 94,44 % |
| test_stamp_skew_degraded | 108 | 80,56 % | 87,96 % (+7,40 pp) | 97,84 % | 98,66 % | 90,74 % | 94,44 % |
| test_camera_perspective_shadow | 108 | 60,19 % | 78,70 % (+18,51 pp) | 94,96 % | 97,43 % | 80,56 % | 94,44 % |

Resultados por genero (n = 36 por genero):

| Genero | Exact match base | Exact match NusaDoc v2.0 |
|---|---:|---:|
| faktur_pajak_ppn | 77,78 % | 94,44 % |
| surat_resmi_sk_disposisi | 50,00 % | 86,11 % (+36,11 pp) |
| rekening_koran_mutasi | 75,00 % | 94,44 % (doc_number_ok 100 %) |
| surat_jalan_logistik | 58,33 % | 83,33 % (+25,00 pp) |
| formulir_layanan_bpjs_publik | 47,22 % | 61,11 % (line_items_ok 100 %) |
| slip_gaji_pph21 | no disponible | 100,00 % |
| struk_pos_umkm | no disponible | 97,22 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 4B parametros; en bf16 requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion de 4 bits puede reducirse a unos 3-4 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: NVIDIA L4 (22 GB) fue la utilizada para el entrenamiento; para inferencia son suficientes GPUs consumer con 8 GB o mas en bf16.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) en bf16; en cuantizacion de 4 bits podria caber en GPUs de 6-8 GB.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); el modelo base Qwen3-VL admite vLLM, TGI y llama.cpp, aunque la model card no detalla la integracion del adaptador en estos servidores.
- Latencia y throughput estimados: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaDoc v2.0 (este modelo) | 4B (base) + LoRA r=32 | no disponible | Extraccion documental indonesia | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-VL-4B-Instruct (base) | 4B | no disponible | Vision-lenguaje general | Apache-2.0 | Hugging Face |
| NusaDoc v1.0 | 4B (base) + LoRA | no disponible | Extraccion documental indonesia (6 generos) | Apache-2.0 | Hugging Face |
| Modelos OCR/document AI genericos | no disponible | no disponible | OCR y extraccion generica | variable | variable |

La comparativa con alternativas de la misma categoria (motores OCR especializados en indonesio) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en documentos indonesios; su rendimiento fuera de los 9 generos cubiertos o en otros idiomas no esta evaluado.
- En el escenario `test_clean_tables_idr` el acierto exacto empeora respecto al modelo base (79,63 % frente a 75,93 %), lo que indica una posible regresion en tablas limpias.
- El genero `formulir_layanan_bpjs_publik` mantiene un acierto exacto bajo (61,11 %), por lo que requiere revision humana en produccion.
- Riesgo de alucinacion inherente a los modelos generativos: los campos extraidos deben validarse contra el documento original, especialmente importes y numeros de documento.
- La model card no documenta sesgos conocidos ni evaluaciones de robustez fuera de las condiciones descritas.
- La licencia Apache-2.0 permite uso comercial, pero no se detallan las condiciones de los datos de entrenamiento ni posibles restricciones adicionales.
- El modelo se distribuye unicamente como adaptador PEFT; requiere descargar el modelo base Qwen3-VL-4B-Instruct y cargarlo con transformers y peft.
- No se documentan capacidades de tool calling, agentes ni contexto multi-paso; el uso en pipelines agenticos no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusadoc-v2-qwen3-vl-4b-lora
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusadoc-v2-bench
- Playground en vivo: https://huggingface.co/spaces/ridloabelian/nusadoc-playground
- Codigo fuente (v2.0.0): https://github.com/ridloabelian/nusadoc
- Ecosistema NusaStack v2.0: https://github.com/ridloabelian/nusastack
- Version anterior (v1.0): https://huggingface.co/ridloabelian/nusadoc-qwen3-vl-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
