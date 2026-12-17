# ridloabelian/nusadoc-v2-qwen3-vl-4b-lora

## Resumen

NusaDoc v2.0 (`ridloabelian/nusadoc-v2-qwen3-vl-4b-lora`) es un adaptador LoRA sobre el modelo multimodal Qwen3-VL-4B-Instruct, desarrollado por el usuario de Hugging Face ridloabelian dentro del ecosistema NusaStack v2.0. Su proposito es la extraccion estructurada de informacion de documentos indonesios: OCR de 9 generos documentales distintos (facturas de IVA, extractos bancarios, albaranes logisticos, formularios de la seguridad social, nominas, recibos, etc.) con salida en formato de registro estructurado.

El adaptador se entrena con rango 32 y alpha 64 durante 2 epocas sobre el modelo base congelado, y anade robustez frente a fotografias tomadas con camara de movil en perspectiva 3D: distorsion en keystone, sombras direccionales, pliegues de papel y reflejos de flash. Frente al modelo base, mejora el exact match de registro completo del 73,46 % al 80,86 % en un conjunto de test no visto de 324 documentos, y del 60,19 % al 78,70 % en el subconjunto de camara en perspectiva.

Es relevante porque demuestra que un adaptador LoRA pequeno (0,3 GB de repositorio) sobre un modelo de 4B de parametros puede especializarse en extraccion documental de un dominio linguistico poco cubierto (indonesio) con mejoras sustanciales en generos nuevos, y porque el autor publica el benchmark y el codigo de forma abierta. El propio autor indica que esta version ha sido superada por NusaDoc v3.0 sobre Qwen3-VL-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-VL-4B-Instruct (transformer multimodal vision-language) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-VL-4B-Instruct tiene 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite cuantizacion, pero no se documenta en esta ficha) |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-VL-4B-Instruct, un modelo vision-language de la familia Qwen3-VL con 4.000 millones de parametros. La configuracion LoRA declarada es `native_bf16_lora` con `r=32` y `lora_alpha=64`, entrenado durante 2 epocas en una NVIDIA L4 (22 GB de VRAM) en `torch.bfloat16`. El entrenamiento consta de 225 pasos de optimizador con tamano de batch efectivo 16 y tasa de aprendizaje 1,2e-4, con una duracion total de 7.283,5 segundos y una `val_loss` final de 0,0012.

El conjunto de datos de entrenamiento y evaluacion es `ridloabelian/nusadoc-v2-bench`, compuesto por 2.304 documentos generados en entorno controlado (clean-room) repartidos en 9 generos documentales indonesios, sin fugas entre particiones. Respecto a la version v1.0, se anaden tres generos nuevos (`rekening_koran_mutasi`, `surat_jalan_logistik` y `formulir_layanan_bpjs_publik`) y se incorporan condiciones de degradacion realistas de captura con camara de movil: perspectiva 3D, sombras direccionales, pliegues de papel y reflejos de flash. No se documenta en la informacion disponible si hubo fases de RLHF o DPO.

## Capacidades

- Extraccion estructurada de informacion de documentos indonesios en 9 generos: facturas de IVA, extractos bancarios, albaranes logisticos, formularios de la seguridad social, nominas, recibos de comercio, correspondencia oficial, etc.
- OCR y reconocimiento de texto en imagenes de documentos, con salida en registro estructurado (campos y line items).
- Robustez ante fotografias de movil en perspectiva 3D, sombras direccionales, pliegues y reflejos de flash.
- Generacion de texto multimodal (pipeline `image-text-to-text`), con soporte conversacional.
- Capacidad multilingue limitada a indonesio e ingles.
- No se documenta soporte explicito de tool calling, function calling ni capacidad de agente multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas de IVA en contabilidad: el adaptador alcanza un 94,44 % de exact match en el genero `faktur_pajak_ppn`, por lo que puede integrarse en flujos de captura de facturas para extraer numero, importes y lineas sin transcripcion manual.
- Procesamiento de extractos bancarios y mutaciones: en `rekening_koran_mutasi` logra un 94,44 % de exact match y un 100 % de acierto en el numero de documento, util para conciliacion bancaria automatizada.
- Gestion de albaranes y envios logisticos: en `surat_jalan_logistik` alcanza un 83,33 % de exact match, adecuado para alimentar sistemas de trazabilidad de envios a partir de fotos de los albaranes.
- Tramitacion de formularios publicos de la seguridad social: en `formulir_layanan_bpjs_publik` obtiene un 100 % de acierto en line items, util para prellenar formularios administrativos a partir de la imagen.
- Captura de nominas y recibos: en `slip_gaji_pph21` logra un 100 % de exact match y en `struk_pos_umkm` un 97,22 %, lo que permite digitalizar nominas y tickets de comercio con camara de movil.
- Escaneo de documentos oficiales con camara de movil: el adaptador esta entrenado para perspectiva 3D, sombras y reflejos, con un 78,70 % de exact match en el subconjunto de camara en perspectiva, por lo que sirve para aplicaciones de captura movil en campo sin escaner plano.
- Clasificacion y extraccion de correspondencia oficial: en `surat_resmi_sk_disposisi` mejora del 50,00 % al 86,11 % de exact match, util para enrutar y extraer metadatos de cartas oficiales.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre NusaDoc-Bench v2.0 Unseen Test (324 documentos, 9 generos). Los datos provienen del model-index y de la model card; no estan verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Exact match de registro completo, 9 generos (n=324) | 0,8086 |
| Exactitud macro de campo, 9 generos (n=324) | 0,9781 |
| Line items exactos, 9 generos (n=324) | 0,9444 |
| Exact match de registro, 3 generos nuevos (n=108) | 0,7963 |
| Exact match de registro, camara en perspectiva 3D (n=108) | 0,7870 |

Comparativa declarada frente al modelo base Qwen3-VL-4B-Instruct:

| Cobertura | Exact match base | Exact match NusaDoc v2.0 | Mejora |
|---|---:|---:|---:|
| Global (9 generos, n=324) | 73,46 % | 80,86 % | +7,40 pp |
| 6 generos compartidos con v1 (n=216) | 80,09 % | 81,48 % | +1,39 pp |
| 3 generos nuevos (n=108) | 60,19 % | 79,63 % | +19,44 pp |
| Tablas limpias IDR (n=108) | 79,63 % | 75,93 % | -3,70 pp |
| Sello y sesgo degradado (n=108) | 80,56 % | 87,96 % | +7,40 pp |
| Camara en perspectiva y sombra (n=108) | 60,19 % | 78,70 % | +18,51 pp |

Por genero (n=36 por genero), el autor declara mejoras de exact match como: `faktur_pajak_ppn` de 77,78 % a 94,44 %; `surat_resmi_sk_disposisi` de 50,00 % a 86,11 %; `rekening_koran_mutasi` de 75,00 % a 94,44 %; `surat_jalan_logistik` de 58,33 % a 83,33 %; `formulir_layanan_bpjs_publik` de 47,22 % a 61,11 %; `slip_gaji_pph21` con 100 % exacto; `struk_pos_umkm` con 97,22 % exacto.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,3 GB; el modelo base Qwen3-VL-4B-Instruct en `bfloat16` requiere aproximadamente 8-10 GB de VRAM, y en cuantizacion de 4 bits puede bajar a unos 4-6 GB (estimacion orientativa, no documentada en la ficha).
- GPU recomendadas: el adaptador se entreno en una NVIDIA L4 de 22 GB; para inferencia son adecuadas GPUs con 8-16 GB o superiores (L4, A10, A100, H100, RTX 4090, RTX 4080).
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en `bfloat16`, o 6 GB con cuantizacion de 4 bits (estimacion orientativa).
- Opciones de despliegue: la model card documenta el uso con `transformers` + `peft` + `accelerate` y un script `inference_example.py`. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI para este adaptador en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en NusaDoc-Bench v2.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaDoc v2.0 (este) | 4B base + LoRA r=32 | No disponible | Exact match 80,86 % (9 generos, n=324) | Apache-2.0 | Hugging Face, adaptador PEFT |
| Qwen3-VL-4B-Instruct (base) | 4B | No disponible | Exact match 73,46 % (9 generos, n=324) | Apache-2.0 | Hugging Face |
| NusaDoc v3.0 (Qwen3-VL-8B) | 8B base + LoRA | No disponible | No disponible en esta ficha | Apache-2.0 (segun el repositorio citado) | Hugging Face, GGUF y LoRA |
| NusaDoc v1.0 | 4B base + LoRA | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Version superada: el propio autor indica que v2.0 ha sido reemplazada por NusaDoc v3.0 sobre Qwen3-VL-8B (variantes GGUF y LoRA); este repositorio se mantiene solo por reproducibilidad y referencia historica.
- En el subconjunto de tablas limpias IDR el adaptador rinde peor que el modelo base (75,93 % frente a 79,63 % de exact match), es decir, la especializacion mejora la captura degradada pero no en todos los casos la captura limpia.
- Generos con rendimiento mas bajo: `formulir_layanan_bpjs_publik` con 61,11 % de exact match y `surat_jalan_logistik` con 83,33 %, por lo que conviene validacion humana en esos tipos documentales.
- Cobertura linguistica limitada a indonesio e ingles; no se garantiza el rendimiento en otros idiomas.
- Los resultados de benchmark son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- Riesgo de alucinacion en campos no presentes o ilegibles del documento; no se documentan mecanismos de abstenccion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el adaptador deben cumplir sus respectivas condiciones; no se documentan restricciones adicionales.
- No se documenta la longitud de contexto soportada ni el comportamiento en documentos muy extensos o con multiples paginas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusadoc-v2-qwen3-vl-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusadoc-v2-bench
- Playground: https://huggingface.co/spaces/ridloabelian/nusadoc-playground
- Codigo fuente: https://github.com/ridloabelian/nusadoc
- Ecosistema NusaStack: https://github.com/ridloabelian/nusastack
- Version anterior v1.0: https://huggingface.co/ridloabelian/nusadoc-qwen3-vl-4b-lora
- Version posterior v3.0 (GGUF): https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf
- Version posterior v3.0 (LoRA): https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-lora
