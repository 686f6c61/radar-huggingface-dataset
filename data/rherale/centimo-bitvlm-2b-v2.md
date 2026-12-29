# RHerAle/Centimo-BitVLM-2B-v2

## Resumen

Centimo-BitVLM-2B-v2 es un modelo de vision-lenguaje (VLM) de 2.412.820.480 parametros desarrollado por Ricardo Heredia Alessandrello (investigador independiente, Barcelona) que combina un backbone de lenguaje ternario de 1,58 bits (`microsoft/bitnet-b1.58-2B-4T-bf16`) con el codificador visual `google/siglip2-so400m-patch16-512`, conectados mediante el proyector MLP `d1omni_v` de `llama.cpp` con unshuffle de pixeles 2x2. Su proposito es leer tickets de compra reales en espanol sobre CPU con un presupuesto de memoria muy ajustado, un escenario donde la mayoria de VLM de 2-3B en cuantizacion de 4 bits consumen bastante mas RAM.

La relevancia tecnica esta en ser uno de los primeros VLM ternarios exportados a GGUF con formato `TQ2_0` para `llama.cpp`, con un pico de RAM medido de 2,14 GiB en inferencia C++ y un tamano en disco de 1,67 GiB. El entrenamiento se hizo sin fotos reales de tickets espanoles: una primera fase de prealineamiento espacial (`SGE-PA`) sobre 16.000 recortes sinteticos y una segunda fase sobre 16.000 tickets (30% CORD-v2 publico, 70% sinteticos generados a partir de Open Food Facts y Open Beauty Facts Espana). Soporta espanol e ingles y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: backbone de lenguaje BitNet 1,58-bit ternario + codificador visual SigLIP2-SO400M (patch 16, 512 px) + proyector MLP `d1omni_v` (unshuffle 2x2) |
| Parametros totales | 2.412.820.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en la evaluacion con `-c 4096`); contexto maximo del backbone no disponible |
| Tipos de cuantizacion | `TQ2_0` (1,58-bit ternario) para el backbone; `mmproj-q8_0` y `mmproj-f16` para el proyector visual |
| Idiomas soportados | espanol, ingles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo empareja el backbone ternario `microsoft/bitnet-b1.58-2B-4T-bf16` con el codificador visual `google/siglip2-so400m-patch16-512`. La conexion se realiza mediante el proyector `d1omni_v` de `llama.cpp`, un MLP con unshuffle de pixeles 2x2 que reduce la rejilla de parches antes de proyectar a embeddings del modelo de lenguaje, de modo que toda la inferencia corre sobre kernels C++ estandar sin dependencias de PyTorch.

El entrenamiento se estructuro en dos fases. La fase 0 aplica 1.000 pasos de `SGE-PA` (Spatial Glyph-to-Embedding Pre-Alignment) con normalizacion de escala sobre 16.000 recortes sinteticos, alineando palabras OCR sobre una rejilla de parches 16x16 y dividiendo el termino MSE por el cuadrado de la escala del embedding. La fase 2 entrena sobre 16.000 tickets: 30% ejemplos del split de entrenamiento de CORD-v2 y 70% tickets sinteticos espanoles renderizados desde Open Food Facts y Open Beauty Facts Espana. Antes de la exportacion a `TQ2_0` en una sola pasada, se fusionaron los 6 adaptadores LoRA de SigLIP2 en FP32 y se plegaron los 420 tensores `SN-TLoRA` de vuelta al backbone ternario en FP32. La ablacion publicada indica que eliminar `SGE-PA` reduce la extraccion en CORD-v2 en 34,99 pp de Price F1 y 30,02 pp de NP-F1, y en tickets espanoles reales en 18,56 pp y 18,67 pp respectivamente.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`) orientada a comprension de documentos y tickets.
- Extraccion estructurada de datos de tickets: precios, nombres de producto, totales y conciliacion aritmetica, con salida JSON valida en el 97,01% de los casos evaluados.
- Reconocimiento de texto impreso en tickets espanoles reales (OCR de recibos), con grounding visual verificado: al sustituir la imagen por otra o por un fotograma en blanco, la recuperacion de nombre+precio cae a 0,0%.
- Razonamiento visual multi-paso limitado al dominio de documentos: la evaluacion de grounding oculta items de OCR y pide recuperarlos a partir de los pixeles.
- Capacidades conversacionales basicas (etiqueta `conversational` en el Hub) y compatibilidad con endpoints.
- Multilingue en espanol e ingles.
- No se documentan tool calling, function calling, modo thinking, audio ni soporte de agentes en la informacion disponible.

## Casos de uso

- Digitalizacion de tickets en comercio minorista: el modelo recibe la foto del ticket y devuelve JSON con lineas de producto, precios y total; su pico de 2,14 GiB de RAM permite ejecutarlo en el propio TPV o en un mini-PC sin GPU.
- Auditoria de gastos en movilidad: procesar tickets de restaurantes y supermercados en un dispositivo de campo con CPU de 8 hilos, a 15,16 tok/s de decodificacion y 51,8 s de mediana por ticket.
- Conciliacion contable automatizada: la metrica de Total Exact del 86,57% y la de conciliacion del 13,43% permiten marcar automaticamente los tickets que requieren revision humana, filtrando el volumen antes de pasar a un modelo mayor.
- Pipelines OCR-first con verificacion visual: combinado con el modelo de texto `Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0`, el VLM valida sobre los pixeles los campos dudosos del transcript OCR; la prueba de grounding muestra que no alucina cuando la imagen no coincide.
- Despliegue en edge con restricciones de memoria: escenarios con menos de 2,5 GiB de RAM libre donde un VLM de 4 bits no cabe; el build ternario usa 0,18 GiB menos que el control denso de 1,5B y 2,35 GiB menos que el Qwen2.5-VL-3B ajustado.
- Extraccion de catalogo de productos de alimentacion y belleza: los tickets sinteticos se generaron con Open Food Facts y Open Beauty Facts Espana, por lo que el modelo reconoce nombres de producto de esos catalogos (NP-F1 de 58,30% en items de catalogo sintetico frente a 25,75% en items no vistos).
- Prototipado de investigacion sobre modelos ternarios multimodales: permite reproducir la comparativa ternario frente a denso con el mismo recetario de entrenamiento y el mismo conjunto de evaluacion.

## Benchmarks y rendimiento

Evaluacion nativa en C++ con `llama-mtmd-cli` sobre 67 tickets espanoles reales, decodificacion greedy (`-c 4096 -t 8 --temp 0 --repeat-penalty 1.0 -n 256`) en CPU x86 de 8 hilos:

| Build | Disco | RAM pico | Tiempo mediano | Decode mediano | JSON valido | Price F1 | NP-F1 | Total Exact | Conciliado |
|---|---|---|---|---|---|---|---|---|---|
| `TQ2_0` + `mmproj-q8_0` (sin restriccion) | 1,67 GiB | 2,14 GiB | 51,8 s | 15,16 tok/s | 97,01% | 58,39% | 32,87% | 86,57% | 13,43% |
| `TQ2_0` + `mmproj-q8_0` (GBNF) | 1,67 GiB | 2,14 GiB | 52,3 s | 15,15 tok/s | 97,01% | 58,39% | 32,87% | 86,57% | 13,43% |

Las salidas con y sin gramatica GBNF son identicas en los 67 tickets (delta 0,00 pp, p = 1,0000). Frente al checkpoint PyTorch en GPU (semilla 42), el build C++ desplaza Price F1 en +2,17 pp (p = 0,2993) y Name+Price F1 en -0,10 pp (p = 0,9492). El bundle opcional `mmproj-f16.gguf` ocupa 1,93 GiB en disco y 2,40 GiB de RAM pico, con 47,62 s de mediana, 58,69% de Price F1, 27,71% de NP-F1 y 85,00% de Total Exact en un benchmark ABBA de 20 tickets.

Metricas en PyTorch GPU (media de 2 semillas, {42, 123}):

| Benchmark | Metrica | Valor |
|---|---|---|
| CORD-v2 test (N = 100) | Price F1 / NP-F1 | 82,46 ± 1,51% / 67,18 ± 2,02% |
| ES real 67 (N = 67) | Price F1 / NP-F1 | 59,58 ± 4,76% / 32,14 ± 1,18% |
| ES real 67 (N = 67) | Total Exact | 82,84 ± 1,06% |
| Supermercado (N = 48) / No supermercado (N = 19) | NP-F1 | 33,19 ± 3,26% / 29,51 ± 4,08% |
| Items de catalogo sintetico (n = 68) / no vistos (n = 220) | NP-F1 | 58,30 ± 1,96% / 25,75 ± 2,24% |
| Grounding visual, 2 items OCR ocultos (N = 39) | Drop-Price / Drop-NP (coincidente vs intercambiado vs en blanco) | 64,1 / 35,9% vs 3,2 / 0,0% vs 0,0 / 0,0% |
| Grounding visual, total oculto + 1 item (N = 51) | Drop-Price / Drop-NP (coincidente vs intercambiado vs en blanco) | 57,8 / 33,3% vs 3,9 / 0,0% vs 2,0 / 0,0% |

Ablaciones: quitar `SGE-PA` reduce CORD en 34,99 pp de Price F1 y 30,02 pp de NP-F1, y los tickets espanoles reales en 18,56 pp y 18,67 pp (p_Holm20 = 0,0020). Frente al control denso Qwen2.5-1.5B con el mismo codificador visual y recetario, BitNet-2B supera en medias de dos semillas entre +1,37 y +4,1 pp (dato truncado en la model card).

## Requisitos de hardware

- VRAM estimada: no aplica en el modo de referencia; el modelo esta disenado para CPU con un pico de 2,14 GiB de RAM (bundle `mmproj-q8_0`) o 2,40 GiB con `mmproj-f16`.
- Disco: 1,67 GiB para el build `TQ2_0` + `mmproj-q8_0`; 1,93 GiB con `mmproj-f16`.
- GPU recomendadas: no disponibles; el benchmark publicado se ejecuto en CPU x86 de 8 hilos. No hay datos de inferencia en GPU para esta build GGUF.
- Cabe en hardware consumer de gama baja (mini-PC, Raspberry Pi de 4-8 GiB, portatil sin GPU dedicada) gracias al pico de 2,14 GiB.
- Opciones de despliegue: `llama.cpp` (`llama-mtmd-cli`), con soporte de gramatica GBNF; el Hub marca `endpoints_compatible`. No se documentan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 51,8 s de mediana por ticket y 15,16 tok/s de decodificacion en CPU x86 de 8 hilos con `-c 4096 -t 8 --temp 0 -n 256`.

## Comparativa con modelos similares

| Modelo | Tipo / cuantizacion | Disco | RAM pico (C++) | Tiempo mediano | ES67 P-F1 | ES67 NP-F1 | ES67 Total | Conciliado |
|---|---|---|---|---|---|---|---|---|
| Centimo-BitVLM-2B-v2 | 1,58-bit `TQ2_0` + `mmproj-q8_0` | 1,67 GiB | 2,14 GiB | 51,8 s | 58,39% | 32,87% | 86,57% | 13,43% |
| Centimo-DenseVLM-1.5B-v2 | 4-bit `Q4_K_M` + `mmproj-q8_0` | 1,46 GiB | 2,32 GiB | 50,7 s | 59,77% | 27,51% | 77,61% | 16,42% |
| Centimo-Qwen2.5-VL-3B-Receipts | 4-bit `Q4_K_M` + `mmproj-Q8_0` base | 2,58 GiB | 4,49 GiB | 104,3 s | 86,62% | 82,92% | 67,16% | 44,78% |
| Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0 | Texto solo `TQ2_0` | 0,76 GiB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente al control denso de 1,5B, el modelo ternario usa 0,18 GiB menos de RAM pico y mejora Total Exact en 9 pp, aunque el denso gana ligeramente en Price F1 y en tamano de disco. Frente al Qwen2.5-VL-3B ajustado, el ternario consume 2,35 GiB menos de RAM y es aproximadamente el doble de rapido, pero el 3B supera ampliamente en Price F1 y NP-F1.

## Limitaciones y advertencias

- NP-F1 bajo en tickets espanoles reales (32,87%): los nombres de producto son el punto debil, con 25,75% en items no vistos durante el entrenamiento.
- La tasa de conciliacion aritmetica es baja (13,43%): el modelo rara vez cuadra los totales por si mismo, por lo que conviene recalcular la suma en codigo.
- Entrenado sin fotos reales de tickets espanoles; la brecha entre CORD-v2 (82,46% Price F1) y tickets reales (59,58%) refleja dominio sintetico y posible sobreajuste al render.
- El 2,99% de las salidas no son JSON valido sin restriccion; el uso de gramatica GBNF no cambia los resultados en la evaluacion publicada, pero conviene validar la salida en produccion.
- Contexto de 4096 tokens en la evaluacion; no se documenta el maximo del backbone ni el comportamiento con imagenes de alta resolucion mas alla de los parches de 512 px.
- Solo espanol e ingles; no hay evaluacion multilingue fuera de esos dos idiomas.
- Licencia Apache 2.0 permisiva para uso comercial, pero los modelos base (BitNet y SigLIP2) tienen sus propias condiciones que conviene revisar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de terceros, solo las metricas del autor.
- Riesgo de alucinacion en campos no visibles: aunque la prueba de grounding muestra 0,0% de recuperacion con imagenes en blanco o intercambiadas, el modelo puede inventar nombres de producto plausibles de los catalogos de Open Food Facts y Open Beauty Facts.
- No hay datos de sesgo demografico ni de robustez ante fotos con mala iluminacion, rotacion o tickets manuscritos.

## Enlaces

- Hugging Face: https://huggingface.co/RHerAle/Centimo-BitVLM-2B-v2
- Modelo base de lenguaje: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T-bf16
- Modelo base visual: https://huggingface.co/google/siglip2-so400m-patch16-512
- Centimo-DenseVLM-1.5B-v2: https://huggingface.co/RHerAle/Centimo-DenseVLM-1.5B-v2
- Centimo-Qwen2.5-VL-3B-Receipts: https://huggingface.co/RHerAle/Centimo-Qwen2.5-VL-3B-Receipts
- Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0: https://huggingface.co/RHerAle/Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0
- Perfil del autor: https://www.linkedin.com/in/ricardoherediaalessandrello
- Repositorio de llama.cpp (soporte GGUF y `llama-mtmd-cli`): https://github.com/ggml-org/llama.cpp
