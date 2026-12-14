# roofkid/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt es un empaquetado en formato Basalt del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) multimodal desarrollado por Alibaba Qwen. El pack lo publica el usuario roofkid y no entrena ni modifica pesos: convierte a un unico fichero `.basalt` la cuantizacion IQ3_S producida por ISTA-DASLab (DASLab, IST Austria) mediante su metodo GSQ-RCO, e incorpora el proyector de vision BF16 del mismo autor. El resultado es un fichero de 60.810.912.678 bytes (56,63 GiB) que incluye pesos, torre de vision, tokenizador y un drafter especulativo DFlash 2.

El modelo base resuelve tareas de texto y de imagen-a-texto con 35.000 millones de parametros totales y 3.000 millones activos por token (top-8 sobre 256 expertos enrutados por capa), lo que permite un coste de computo por token propio de un modelo mucho mas pequeno. La relevancia de este pack concreto es de infraestructura: demuestra un pipeline de conversion que preserva tensores en BF16 (proyecciones QSA K/V), mantiene la tabla n-gram (PLE) de 40,96 GB en BF16 y anade decodificacion especulativa con drafter de bloques, todo dentro de un unico contenedor pensado para el motor Basalt.

La cuantizacion es no uniforme: RCO asigna un tipo distinto a cada tensor bajo un presupuesto total de tamano, de modo que los expertos enrutados alternan IQ3_S, IQ3_XXS, IQ2_S, IQ2_XXS, IQ2_XS e IQ1_M segun la capa. El pack esta pensado para Basalt-Ada en GPUs `sm_89` (RTX 40) y no es compatible sin cambios con el repositorio upstream de Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), con capas QSA, GDN, hiper-conexiones y tabla n-gram (PLE) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (top-8 de 256 expertos enrutados por capa) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); por defecto 8.192 en el motor |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS, IQ2_S, IQ2_XXS, IQ2_XS, IQ1_M (expertos); Q8_0, Q5_K, Q4_K, Q6_K, IQ4_XS (proyecciones); BF16 (QSA K/V, embeddings, tabla PLE, hiper-conexiones); Q6_K (cabeza de salida); int8 (copias `hc8`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico, 56,63 GiB); origen GGUF IQ3_S de ISTA-DASLab |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos enrutados por capa y activacion top-8, lo que da 3B parametros activos sobre 35B totales. La arquitectura incorpora varias peculiaridades que condicionan el empaquetado: capas QSA con tensores `attn_k`/`attn_v` de forma `[2048, 512]` que ISTA-DASLab conserva en BF16, proyecciones GDN, hiper-conexiones (240 tensores, almacenados originalmente en Q8_0 y aqui dequantizados a BF16 con copias int8 para decodificacion) y una tabla n-gram (PLE) de 40,96 GB en BF16 que constituye la mayor parte del fichero.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni las fases de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La innovacion tecnica documentada corresponde al pack y a la cuantizacion: el metodo GSQ (quantizacion por tensor) combinado con RCO (asignacion de tipos bajo presupuesto total) produce una build no uniforme; el pack anade un drafter especulativo DFlash 2 de RadixArk (5 capas objetivo: 19, 23, 27, 31, 35; bloque 8; token de mascara 248077) y descarta la capa MTP del GGUF original, por lo que `--drafter mtp` no tiene nada que ejecutar. El fichero `meta` registra geometria, licencias, huellas SHA-256 de los shards de origen y el registro de conversion por tensor.

## Capacidades

- Generacion de texto y razonamiento multi-paso en modo no thinking (el pack no documenta etiquetas think).
- Procesamiento de imagen-a-texto mediante torre de vision BF16 (proyector `mmproj` de 902.822.048 B).
- Procesamiento de video con presupuesto de tokens configurable (`--video-max-tokens`).
- Capacidades de codigo y matematicas, segun los benchmarks publicados por ISTA-DASLab para esta cuantizacion (AIME25, LiveCodeBench v6, GPQA-Diamond).
- Decodificacion especulativa integrada con drafter DFlash 2 (`--spec 8` por defecto, desactivable con `--spec 0`); la salida greedy es identica bit a bit con y sin drafter.
- Contexto largo: hasta 1.048.576 tokens configurable en el motor, con KV en int8 recomendado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con contexto largo: con `--max-context` hasta 1.048.576 tokens y KV en int8, el modelo puede procesar expedientes, contratos o bases de codigo completas en una sola pasada sin trocear el contexto.
- Asistencia sobre capturas y diagramas: la torre de vision BF16 permite entrada image-text-to-text para interpretar interfaces, graficos o esquemas tecnicos junto a una pregunta en texto.
- Revision de codigo en pipelines: los resultados publicados de LiveCodeBench v6 (72,19) sobre esta cuantizacion lo situan como candidato para tareas de generacion y revision de codigo, aunque la integracion con herramientas debe validarse porque el soporte de tool calling no esta documentado.
- Razonamiento matematico y cientifico asistido: AIME25 94,33 y GPQA-Diamond 86,20 en la evaluacion de ISTA-DASLab lo hacen util para tutoria o verificacion de problemas, con la cautela de que son cifras del GGUF de origen, no del pack.
- Despliegue en estaciones con GPU de 16 GB: el motor mantiene en RAM del sistema los expertos que no caben en VRAM, con swaps adaptativos en el tier del experto compartido, lo que permite servir el modelo en una RTX 4080.
- Procesamiento de video con presupuesto controlado: `--video-max-tokens` acota el coste por clip, adecuado para resumen o descripcion de material audiovisual en lotes.
- Servicio de inferencia con almacenamiento en SSD: `--ple-io direct` lee las filas de la tabla n-gram de 40,96 GB desde disco sin consumir RAM, lo que reduce el requisito de memoria del servidor.

## Benchmarks y rendimiento

Cifras publicadas por ISTA-DASLab para su build GGUF IQ3_S (evaluacion propia con llama.cpp), no medidas sobre este pack:

| Benchmark | IQ3_S (ISTA-DASLab) | Modelo base |
|---|---|---|
| AIME25 | 94,33 | no disponible |
| GPQA-Diamond | 86,20 | no disponible |
| LiveCodeBench v6 | 72,19 | no disponible |
| Media de tareas | 84,24 | 84,97 (99,1 % retenido) |

Validacion del pack en RTX 4080 16 GB: paridad bit a bit del producto BF16 K/V frente a `bf16_w` redondeado una vez para T = 1…16.384 y todos los anchos; KLD 0,019 sobre 13,7K tokens de codigo y prosa como comprobacion de consistencia interna, no de calidad. No se han publicado resultados de benchmarks del pack en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 15,11 GB de pesos en GPU segun ISTA-DASLab para esta cuantizacion; el pack completo ocupa 56,63 GiB en disco.
- GPU recomendadas: RTX 4080/4090 (`sm_89`, build Basalt-Ada); en GPUs de 16 GB los expertos que no caben pasan a RAM del sistema con swaps adaptativos.
- Cabe en GPU de consumo: si, en RTX 40 de 16 GB, con degradacion por intercambio de expertos.
- Almacenamiento: el fichero `.basalt` requiere 56,63 GiB; con `--ple-io ram` hay que presupuestar unos 41 GB adicionales de RAM para la tabla n-gram.
- Despliegue: motor Basalt (`basalt serve ... --kv int8 --max-context 262144`); requiere Basalt-Ada `main` (commits `278092a90` → `d74056c8b`, PR #56) para la lectura BF16 de QSA K/V. El upstream jesdga95/basalt no incluye esa lectura y necesitaria recuantizar esos tensores. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt | 35B | 3B | hasta 1.048.576 | Apache-2.0 | `.basalt` | Pack con vision BF16 y drafter DFlash 2; solo Basalt-Ada |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (IQ3_S) | 35B | 3B | no disponible | Apache-2.0 | GGUF | Origen de la cuantizacion; incluye capa MTP para decodificacion especulativa en llama.cpp |
| Qwen/Qwen4-35B-A3B (BF16) | 35B | 3B | no disponible | Apache-2.0 | safetensors | Modelo base sin cuantizar; referencia de calidad (84,97 de media de tareas) |

No se dispone de datos de contexto ni de rendimiento del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- El pack no ha sido evaluado con benchmarks propios: las cifras de AIME25, GPQA-Diamond y LiveCodeBench corresponden al GGUF de ISTA-DASLab.
- Compatibilidad restringida: requiere Basalt-Ada `main`; el upstream jesdga95/basalt no soporta la lectura BF16 de QSA K/V y exigiria recuantizar esos tensores.
- La capa MTP no esta incluida, por lo que `--drafter mtp` no funciona; la decodificacion especulativa depende del drafter DFlash 2 embebido.
- La tabla n-gram de 40,96 GB en BF16 condiciona el despliegue: con `--ple-io ram` se necesitan unos 41 GB de RAM; con `--ple-io direct` la latencia depende del SSD.
- En GPUs de 16 GB el intercambio de expertos a RAM del sistema introduce latencia adicional no cuantificada en la informacion disponible.
- Cuantizacion agresiva en parte de los expertos (hasta IQ1_M en una capa y IQ2_XXS/IQ2_XS en varias): la perdida de calidad por capa no esta documentada; la media de tareas retiene el 99,1 %, pero la varianza por tarea es desconocida.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; aplican las cautelas habituales de un modelo de 35B con cuantizacion de 3,50 bpw.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera de los idiomas del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la procedencia de los pesos y del drafter DFlash 2 de RadixArk antes de redistribuir.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/roofkid/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de origen (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Drafter DFlash 2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt upstream: https://github.com/jesdga95/basalt
- Basalt-Ada (build `sm_89`): https://github.com/KurrynDev13/Basalt-Ada
- PR #56 de Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada/pull/56
- Issue #38 de Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada/issues/38
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
