# RHerAle/Centimo-BitVLM-2B-v2

## Resumen

Centimo-BitVLM-2B-v2 es un modelo de vision-lenguaje (VLM) de codigo abierto desarrollado por Ricardo Heredia Alessandrello (investigador independiente, Barcelona) que combina un backbone de lenguaje ternario de 1.58 bits con un codificador visual SigLIP2. El objetivo es evaluar si un modelo de lenguaje ternario puede leer tickets de compra reales en espanol sobre CPU con un presupuesto de memoria muy ajustado. El modelo toma una imagen (por ejemplo, la foto de un ticket) y un texto, y devuelve texto, en concreto transcripciones estructuradas en JSON.

La arquitectura une `microsoft/bitnet-b1.58-2B-4T-bf16` (backbone ternario de 1.58 bits) con `google/siglip2-so400m-patch16-512` (codificador visual) mediante el proyector MLP `d1omni_v` con pixel-unshuffle 2x2 integrado en `llama.cpp`, de modo que la inferencia se ejecuta sobre kernels C++ estandar. El paquete publicado pesa 1,67 GiB en disco (formato cuantizado `TQ2_0` mas `mmproj-q8_0`) y alcanza un pico de 2,14 GiB de RAM en CPU con 8 hilos.

Es relevante porque demuestra que un VLM ternario puede ejecutarse en hardware modesto (CPU de servidor, portatiles, dispositivos edge) con un consumo de memoria inferior al de alternativas densas de 4 bits del mismo rango de tamano, manteniendo un 86,57% de exactitud total en extraccion de tickets en espanol. Los idiomas soportados son espanol e ingles, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: backbone de lenguaje ternario 1.58-bit (BitNet-style) + codificador visual SigLIP2 (`siglip2-so400m-patch16-512`) + proyector MLP `d1omni_v` con pixel-unshuffle 2x2 |
| Parametros totales | 2.412.820.480 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de evaluacion `-c 4096`) |
| Tipos de cuantizacion | `TQ2_0` (ternario 1.58-bit) para el backbone; `mmproj-q8_0` (y opcionalmente `mmproj-f16`) para el proyector visual |
| Idiomas soportados | espanol, ingles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para `llama.cpp`) |

## Arquitectura y entrenamiento

El backbone de lenguaje es `microsoft/bitnet-b1.58-2B-4T-bf16`, un transformer de pesos ternarios (1,58 bits) con parametros en {-1, 0, +1}. El codificador visual es `google/siglip2-so400m-patch16-512`, con parches de 16x16 sobre imagenes de 512 píxeles. Ambos se conectan mediante el proyector `d1omni_v` de `llama.cpp`, que aplica un pixel-unshuffle 2x2 y una MLP para reducir la secuencia visual antes de inyectarla en el modelo de lenguaje. Todo el pipeline se ejecuta con kernels C++ estandar de `llama.cpp` (herramienta `llama-mtmd-cli`).

El entrenamiento no utilizo ninguna foto real de ticket espanol. La fase 1 consistio en 1000 pasos de prealineamiento espacial normalizado por escala (*Spatial Glyph-to-Embedding Pre-Alignment*, SGE-PA) sobre 16.000 tiles sinteticos, alineando palabras OCR sobre una rejilla de parches de 16x16 y dividiendo el termino MSE por el cuadrado de la escala del embedding. La fase 2 se entreno sobre 16.000 tickets: un 30% ejemplos de entrenamiento publicos de CORD-v2 y un 70% tickets espanoles sinteticos renderizados a partir de Open Food Facts y Open Beauty Facts Spain. Antes de la exportacion a `TQ2_0` en una sola pasada, se fusionaron en FP32 los 6 mejores adaptadores LoRA de SigLIP2 y los 420 tensores `SN-TLoRA` volvieron a plegarse en el backbone ternario tambien en FP32. La evaluacion muestra ablaciones: eliminar SGE-PA reduce la extraccion en CORD en 34,99 pp de Price F1 y 30,02 pp de NP-F1 (el resto de la ablacion no esta disponible en la informacion proporcionada).

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline `image-text-to-text`).
- Extraccion estructurada de informacion de tickets: salida en JSON con nombres de producto, precios y totales.
- Document understanding orientado a OCR de recibos y compras, con integracion de transcripciones OCR parciales junto a la imagen.
- Grounding visual: el modelo utiliza los pixeles de la imagen para recuperar campos faltantes (en pruebas con imagen intercambiada o en blanco, la recuperacion de Name+Price cae a 0,0%).
- Capacidades multilingues limitadas a espanol e ingles.
- Modo conversacional (`conversational` en los metadatos del Hub).
- Soporte de decodificacion restringida por gramatica GBNF en `llama.cpp` (aunque en la evaluacion no cambio el JSON producido respecto a decodificacion sin restriccion).
- Ejecucion en CPU con presupuesto de memoria reducido (perfil edge-AI).
- No dispone de vision general, audio, tool calling ni modo de razonamiento (*thinking*) segun la informacion disponible.

## Casos de uso

- Digitalizacion de tickets de compra en aplicaciones moviles o de escritorio: el modelo convierte la foto del ticket en JSON con articulos y precios usando 2,14 GiB de RAM pico, lo que permite ejecutarlo en portatiles y equipos sin GPU dedicada.
- Procesamiento en tienda o TPV edge: despachadores locales que corren sobre CPUs de tienda pueden extraer lineas de ticket sin enviar imagenes a la nube, gracias a los kernels C++ de `llama.cpp` y al bajo consumo de memoria.
- Automatizacion contable para autonomos y pequenas empresas: extraccion de recibos para clasificacion de gastos en aplicaciones de contabilidad, con salida JSON valida en el 97,01% de los casos evaluados.
- Auditoria y conciliacion de gastos: el campo "Reconciled" (13,43% en la evaluacion) permite identificar tickets donde el total coincide con la suma de lineas, util para detectar discrepancias.
- Recuperacion asistida de campos faltantes: dado un OCR incompleto y la imagen del ticket, el modelo puede rellenar nombres o precios que el OCR no capturo; las pruebas de grounding visual muestran recuperacion del 64,1% de precios ocultos con imagen correcta y 0% con imagen en blanco.
- Despliegue en entornos con limites estrictos de memoria: comparado con el control denso de 4 bits (Centimo-DenseVLM-1.5B-v2, 2,32 GiB pico) y con el modelo de 3B (4,49 GiB pico), es la opcion con menor pico de RAM entre los tres VLM de la familia.
- Prototipado de investigacion en modelos ternarios: sirve como referencia reproducible para estudiar alineamiento visual-lenguaje con backbones BitNet y exportacion a `TQ2_0` con `llama.cpp`.

## Benchmarks y rendimiento

Evaluacion con `llama-mtmd-cli` (C++, 8 hilos de CPU x86, decodificacion greedy `-c 4096 -t 8 --temp 0 --repeat-penalty 1.0 -n 256`), sobre 67 tickets reales espanoles (`ES67`):

| Build | Disco | RAM pico | Tiempo mediano | Decodificacion | JSON valido | Price F1 | NP-F1 | Total Exact | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `TQ2_0` + `mmproj-q8_0` (sin restriccion) | 1,67 GiB | 2,14 GiB | 51,8 s | 15,16 tok/s | 97,01% | 58,39% | 32,87% | 86,57% | 13,43% |
| `TQ2_0` + `mmproj-q8_0` (GBNF) | 1,67 GiB | 2,14 GiB | 52,3 s | 15,15 tok/s | 97,01% | 58,39% | 32,87% | 86,57% | 13,43% |

La decodificacion sin restriccion y con gramatica GBNF producen el mismo JSON en los 67 tickets (delta 0,00 pp, p = 1,0000). El paquete opcional `mmproj-f16.gguf` ocupa 1,93 GiB en disco y alcanza 2,40 GiB de RAM pico, con 47,62 s de tiempo mediano, Price F1 de 58,69%, NP-F1 de 27,71% y Total Exact de 85,00% en una evaluacion ABBA de 20 tickets.

Metricas en PyTorch sobre GPU (media ± desviacion de 2 semillas, {42, 123}):

| Benchmark | Metrica | Valor |
|---|---|---:|
| CORD-v2 test (N = 100) | Price F1 / NP-F1 | 82,46 ± 1,51% / 67,18 ± 2,02% |
| Real ES 67 (N = 67) | Price F1 / NP-F1 | 59,58 ± 4,76% / 32,14 ± 1,18% |
| Real ES 67 (N = 67) | Total Exact | 82,84 ± 1,06% |
| Supermercado (N = 48) / No supermercado (N = 19) | NP-F1 | 33,19 ± 3,26% / 29,51 ± 4,08% |
| Catalogo sintetico (n = 68) / Items no vistos (n = 220) | NP-F1 | 58,30 ± 1,96% / 25,75 ± 2,24% |
| Grounding visual, 2 items OCR ocultos (N = 39) | Drop-Price / Drop-NP (coincide vs intercambiada vs en blanco) | 64,1 / 35,9% vs 3,2 / 0,0% vs 0,0 / 0,0% |
| Grounding visual, total oculto + 1 item (N = 51) | Drop-Price / Drop-NP (coincide vs intercambiada vs en blanco) | 57,8 / 33,3% vs 3,9 / 0,0% vs 2,0 / 0,0% |

## Requisitos de hardware

- RAM pico en CPU: 2,14 GiB con `mmproj-q8_0`; 2,40 GiB con `mmproj-f16.gguf`.
- Espacio en disco: 1,67 GiB con `mmproj-q8_0`; 1,93 GiB con `mmproj-f16.gguf`.
- Inferencia en CPU: validada en un servidor x86 de 8 hilos, con 15,16 tok/s de decodificacion y 51,8 s de tiempo mediano por ticket.
- GPU: no se especifican GPU concretas en la informacion disponible; las metricas PyTorch se reportaron sobre GPU sin detallar el modelo.
- `TQ2_0` con kernels C++: la evaluacion se realizo en CPU con `llama.cpp`. No se proporcionan datos de VRAM para GPU ni de si el modelo cabe en GPUs de consumo como la RTX 4090.
- Opciones de despliegue conocidas: `llama.cpp` (`llama-mtmd-cli`) con `TQ2_0` y `mmproj-q8_0` o `mmproj-f16`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 15,16 tok/s de decodificacion, 51,8 s de tiempo mediano por ticket en CPU de 8 hilos.

## Comparativa con modelos similares

Familia Centimo (mismo autor, misma mezcla de entrenamiento y mismo conjunto de evaluacion):

| Modelo | Tipo / cuantizacion | Disco | RAM pico (C++) | Tiempo mediano | ES67 Price F1 | ES67 NP-F1 | ES67 Total Exact | Reconciled |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Centimo-BitVLM-2B-v2 (este repo) | 1,58-bit `TQ2_0` + `mmproj-q8_0` | 1,67 GiB | 2,14 GiB | 51,8 s | 58,39% | 32,87% | 86,57% | 13,43% |
| Centimo-DenseVLM-1.5B-v2 | 4-bit `Q4_K_M` + `mmproj-q8_0` | 1,46 GiB | 2,32 GiB | 50,7 s | 59,77% | 27,51% | 77,61% | 16,42% |
| Centimo-Qwen2.5-VL-3B-Receipts | 4-bit `Q4_K_M` + `mmproj-Q8_0` base | 2,58 GiB | 4,49 GiB | 104,3 s | 86,62% | 82,92% | 67,16% | 44,78% |
| Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0 | Text-only `TQ2_0` | 0,76 GiB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Resumen de diferencias:

- Frente a `Centimo-DenseVLM-1.5B-v2`: este modelo usa 0,18 GiB menos de RAM pico y ocupa 0,21 GiB mas en disco; tiene mejor Total Exact (86,57% frente a 77,61%) pero ligeramente peor Price F1. Si el tamano en disco importa mas que la RAM, el modelo denso es preferible.
- Frente a `Centimo-Qwen2.5-VL-3B-Receipts`: el modelo de 3B es sensiblemente superior en Price F1 y NP-F1, pero consume 2,35 GiB mas de RAM pico y tarda el doble (104,3 s). Es preferible si el equipo dispone de mas de 4,5 GiB de RAM libre y se necesita alta exactitud en nombres de producto.
- Frente al modelo text-only `Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0`: este VLM anade lectura de imagen al backbone ternario de 2B, con un incremento de peso en disco de 0,76 GiB a 1,67 GiB.

## Limitaciones y advertencias

- Entrenamiento sin fotos reales de tickets espanoles: el modelo se entreno con tickets sinteticos y CORD-v2; el rendimiento en tickets reales espanoles (NP-F1 de 32,87%) es notablemente inferior al obtenido en CORD-v2 (NP-F1 de 67,18%).
- NP-F1 bajo en tickets reales: la identificacion precisa de nombres de producto es debil, con mayor acierto en productos de catalogo sintetico (58,30%) que en productos no vistos (25,75%).
- Conciliacion limitada: solo el 13,43% de los tickets evaluados queda completamente conciliado (total coherente con las lineas).
- Idoneidad y alcance: el modelo esta disenado y validado para OCR de tickets y documentos; su comportamiento fuera de ese dominio no esta documentado.
- Idiomas: solo espanol e ingles; no hay evidencia de soporte para otras lenguas.
- Contexto: la evaluacion se realizo con contexto de 4096 tokens; el comportamiento con contextos mayores no esta disponible.
- Rigor de la evaluacion: las metricas CORD-v2 y de grounding se reportan sobre 2 semillas en PyTorch GPU; las metricas C++ corresponden a un unico build exportado y a N = 67 tickets.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y avisos; revisar los terminos de los modelos base (`microsoft/bitnet-b1.58-2B-4T-bf16`, `google/siglip2-so400m-patch16-512`) para confirmar compatibilidad.
- No se especifican sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- Latencia en CPU: 51,8 s de tiempo mediano por ticket en 8 hilos; no apto para escenarios de tiempo real estricto.
- El aviso de la ficha original indica que el modelo se publico como prueba de concepto de investigacion; el mantenimiento y el soporte a produccion no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/RHerAle/Centimo-BitVLM-2B-v2
- Preprint Zenodo (DOI): https://doi.org/10.5281/zenodo.25774824
- DOI de concepto: https://doi.org/10.5281/zenodo.25774823
- Paper 1 (modelo text-only): https://doi.org/10.5281/zenodo.25774274
- Perfil LinkedIn del autor: https://www.linkedin.com/in/ricardoherediaalessandrello
- ORCID del autor: https://orcid.org/0009-0006-7448-736X
- Modelo base de lenguaje: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T-bf16
- Modelo base visual: https://huggingface.co/google/siglip2-so400m-patch16-512
- Centimo-DenseVLM-1.5B-v2: https://huggingface.co/RHerAle/Centimo-DenseVLM-1.5B-v2
- Centimo-Qwen2.5-VL-3B-Receipts: https://huggingface.co/RHerAle/Centimo-Qwen2.5-VL-3B-Receipts
- Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0: https://huggingface.co/RHerAle/Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0
