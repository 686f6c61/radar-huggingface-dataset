# sionic-ai/Wasabi-30B

## Resumen

Wasabi-30B es un modelo multimodal de tipo image-text-to-text desarrollado por sionic-ai, especializado en la transcripcion de imagenes de paginas de documentos japoneses a Markdown. Se obtiene mediante un fine-tuning con LoRA (fusionado en los pesos BF16) sobre el modelo base Muse-Glimmer-30B de meta-models, y conserva la arquitectura y el tokenizador del original. El modelo tiene 29.776.626.688 parametros (aproximadamente 30B) y su peso en BF16 ocupa unos 60 GB, lo que motivo la publicacion de versiones cuantizadas oficiales (GGUF, FP8 e INT4).

Su relevancia actual radica en que encabeza el leaderboard oficial de MDPBench (MultimodalOCR) con 89.1 en el conjunto publico y 91.7 en el privado, quedando primero entre 43 modelos y primero en 11 de los 17 idiomas evaluados, incluido el japones con 81.2. El modelo resuelve un problema concreto y dificil: la digitalizacion fiel de documentos japoneses que combinan texto, tablas, formulas matematicas y furigana (ruby), manteniendo el orden de lectura y la estructura tipografica en la salida Markdown.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (tipo muse_glimmer, heredada de Muse-Glimmer-30B) |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el procesador admite `max_image_tokens` de 8192 en lectura y 4096 en comprobacion de orientacion) |
| Tipos de cuantizacion | BF16, GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q3_K_S), FP8 (pesos y activaciones), INT4 (W4A16) |
| Idiomas soportados | Japones (ja) declarado oficialmente; evaluado tambien en ingles, coreano, tailandes y otros 13 idiomas en MDPBench |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (modelo principal), GGUF (llama.cpp), FP8 e INT4 para vLLM |

## Arquitectura y entrenamiento

Wasabi-30B es un fine-tuning de Muse-Glimmer-30B (revision `97c77dff50b2797bcc558fa2d909761dbc575c59`) orientado a transcripcion de documentos japoneses. La arquitectura es la del modelo base: un transformer multimodal de tipo image-text-to-text con soporte de vision y decodificacion autoregresiva de texto, integrado en la libreria `transformers` con el tipo de modelo `muse_glimmer`. El modelo procesa imagenes de pagina junto con instrucciones textuales y genera Markdown estructurado.

El entrenamiento consistio en una ronda final de fine-tuning con un adaptador LoRA especializado en transcripcion de documentos japoneses, que posteriormente se fusiono en los pesos BF16. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Como innovacion practica destacable, el pipeline de inferencia incluye una comprobacion de orientacion de pagina previa a la lectura (dos servidores vLLM con el mismo checkpoint, uno para orientacion y otro para lectura) y un paso de dewarping local con UVDoc sobre CPU.

## Capacidades

- Transcripcion de imagenes de paginas de documentos japoneses a Markdown, respetando el orden de lectura.
- Conversion de tablas a HTML (`<table>`).
- Conversion de formulas matematicas a LaTeX, en linea (`$...$`) y en bloque (`$$...$$`).
- Preservacion de furigana (ruby) en linea como `<ruby>base<rt>reading</rt></ruby>`.
- Procesamiento multimodal image-text-to-text con soporte de multiples imagenes por peticion mediante `max_image_tokens`.
- Soporte de modo conversacional y de endpoints compatibles con OpenAI.
- Soporte de razonamiento mediante el parser `muse_glimmer` en vLLM (etiquetas think).
- Capacidad multilingue evaluada en MDPBench (17 idiomas), aunque el idioma declarado oficialmente es el japones.
- Comprobacion de orientacion de pagina integrada en el flujo de lectura.

## Casos de uso

- Digitalizacion de archivos historicos japoneses: el modelo transcribe paginas fotografiadas o escaneadas a Markdown con furigana preservado, lo que permite indexar y buscar documentos antiguos sin perder la lectura fonetica.
- Conversion de documentacion tecnica con formulas: articulos y manuales japoneses con expresiones matematicas se convierten a LaTeX listo para renderizar en Markdown, evitando la transcripcion manual.
- Extraccion de tablas de informes financieros o administrativos: las tablas se emiten como HTML `<table>`, lo que facilita su posterior parseo y carga en bases de datos.
- Automatizacion de OCR en pipelines de ingestion documental: el paquete `inference/` procesa una carpeta de imagenes (`.jpg`, `.jpeg`, `.png`) y genera un `.md` por pagina, integrable en flujos de ETL.
- Atencion al cliente o back-office con documentos japoneses: el modelo puede servir como motor de lectura en endpoints compatibles con OpenAI para digitalizar formularios y correspondencia.
- Investigacion en OCR multimodal: al ser primero en MDPBench, sirve como referencia para comparar y evaluar otros sistemas de transcripcion de documentos.
- Traduccion asistida de documentos: al generar Markdown estructurado con ruby y LaTeX, la salida se puede pasar a un traductor o a un sistema de publicacion sin retrabajo.

## Benchmarks y rendimiento

Resultados en el leaderboard oficial de MDPBench a fecha 2026-11-26 (43 modelos evaluados):

| MDPBench | Puntuacion | Rango (de 43) |
|---|---|---|
| Overall, conjunto publico | 89.1 | 1 |
| Overall, conjunto privado | 91.7 | 1 |
| Japones | 81.2 | 1 |
| Ingles | 93.3 | 1 |
| Coreano | 95.0 | 1 |
| Tailandes | 87.4 | 1 |
| Fotografiado | 88.2 | 1 |
| Digital-born | 91.6 | 2 |
| Escrituras latinas | 91.0 | 1 |
| Escrituras no latinas | 86.8 | 2 |

El modelo queda primero en 11 de los 17 idiomas evaluados. Estas puntuaciones provienen de la submission a MDPBench, que anade pasos de inferencia no incluidos en el lector `inference/`.

Rendimiento de las versiones cuantizadas (porcentaje sobre el modelo a precision completa en las 160 paginas japonesas del conjunto publico de MDPBench):

| Build | Motor | Memoria GPU | % de precision completa |
|---|---|---|---|
| GGUF Q6_K | llama.cpp | 24 GB | 100% |
| GGUF Q3_K_M | llama.cpp | 16 GB | 97.6% |
| FP8 | vLLM | 48 GB por servidor | 99.4% |
| INT4 (W4A16) | vLLM | 32 GB por servidor | 98.9% |

## Requisitos de hardware

- VRAM estimada en BF16: unos 60 GB de pesos, por encima de la mayoria de GPUs de consumo; requiere GPU de 80 GB (A100/H100) o reparto en varios dispositivos.
- GGUF: `Q6_K` recomendado en 24 GB (RTX 4090, A6000, L40S); `Q3_K_M` cabe en 16 GB.
- FP8 para vLLM: 48 GB por servidor (A100 80GB, H100, L40S con suficiente memoria).
- INT4 (W4A16) para vLLM: 32 GB por servidor.
- Opciones de despliegue: llama.cpp (GGUF), vLLM (FP8, INT4 y BF16) y endpoints compatibles con OpenAI.
- vLLM requiere compilar desde el commit `6adad08767583f52eb4d2122111af0bf638ed5e6` (version `0.26.1rc1.dev769`) con soporte de `muse_glimmer`; la version 0.26.0 no sirve el modelo. Ademas hay que aplicar `inference/patch_vllm_max_image_tokens.py --apply` para aceptar `max_image_tokens`.
- Entorno probado: Python 3.12, vLLM `0.26.1rc1.dev769`, transformers 5.15.0, torch 2.13.0, opencv-python-headless 5.0.0.93, numpy 2.3.5 y Pillow 13.0.0.
- El lector local usa FlashInfer para vision attention; si no esta disponible, hay que servir el modelo manualmente y usar el modo endpoint.
- El paquete de inferencia necesita Python 3.10+ y no funciona en Windows; el dewarping con UVDoc se ejecuta en CPU.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MDPBench overall (publico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wasabi-30B | ~30B | no disponible | 89.1 (rango 1 de 43) | AGPL-3.0 | Hugging Face, GGUF, FP8, INT4 |
| Muse-Glimmer-30B (base) | ~30B | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de MDPBench | no disponible | no disponible | inferior a 89.1 (rango 2-43) | no disponible | no disponible |

No se dispone de datos detallados de los modelos comparables en la informacion proporcionada; el unico punto de comparacion cuantitativo es el ranking de MDPBench, donde Wasabi-30B supera a los otros 42 modelos evaluados.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y puede no ser adecuada para productos comerciales cerrados sin revision legal.
- El idioma declarado oficialmente es solo el japones; el rendimiento en otros idiomas proviene de la evaluacion en MDPBench y no de un entrenamiento declarado.
- Riesgo de alucinacion en documentos de baja calidad, fotografias con perspectiva o iluminacion deficiente; el pipeline mitiga esto con dewarping y comprobacion de orientacion, pero no lo elimina.
- La integracion con vLLM requiere una compilacion especifica desde un commit concreto y un parche al procesador; la version estable 0.26.0 no sirve el modelo.
- El paquete de inferencia no funciona en Windows y necesita torch y OpenCV incluso en modo endpoint.
- El modelo base y los detalles de entrenamiento (tokens, dataset, RLHF/DPO) no estan documentados en la informacion disponible.
- El modelo no esta disenado para generacion de texto general ni para tareas ajenas a la transcripcion documental; su uso fuera de ese dominio no esta validado.
- Los pesos BF16 (~60 GB) no caben en GPUs de consumo; es necesario usar las versiones cuantizadas oficiales, con la perdida de precision asociada (hasta un 2,4% en Q3_K_M).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sionic-ai/Wasabi-30B
- Modelo base Muse-Glimmer-30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Version GGUF: https://huggingface.co/sionic-ai/Wasabi-30B-GGUF
- Version FP8: https://huggingface.co/sionic-ai/Wasabi-30B-FP8
- Version INT4: https://huggingface.co/sionic-ai/Wasabi-30B-INT4
- Coleccion Wasabi-30B: https://huggingface.co/collections/sionic-ai/wasabi-30b-6b12176e03c40ababb36943c
- Leaderboard MDPBench: https://huggingface.co/spaces/Delores-Lin/MDPBench-leaderboard
- Repositorio MDPBench (MultimodalOCR): https://github.com/Yuliang-Liu/MultimodalOCR/tree/main/MDPBench
- Repositorio vLLM (commit probado): https://github.com/vllm-project/vllm.git@6adad08767583f52eb4d2122111af0bf638ed5e6
