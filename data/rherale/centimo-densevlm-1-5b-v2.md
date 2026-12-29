# RHerAle/Centimo-DenseVLM-1.5B-v2

## Resumen

Centimo-DenseVLM-1.5B-v2 es un modelo vision-language (VLM) de tipo image-text-to-text desarrollado por Ricardo Heredia Alessandrello (investigador independiente afincado en Barcelona) como control denso iso-encoder de la familia Centimo. Combina el backbone de lenguaje Qwen2.5-1.5B-Instruct con el encoder visual SigLIP2-so400m-patch16-512, conectados mediante el proyector MLP `d1omni_v` 2x2 pixel-unshuffle integrado en llama.cpp. Su tarea principal es la extraccion estructurada (OCR + parsing a JSON) de tickets y documentos comerciales en espanol, orientada a despliegue en CPU.

El modelo resuelve un problema concreto: la extraccion local, sin GPU, de importes, nombres de producto y totales desde fotografias de tickets espanoles, con salida JSON validable mediante gramatica GBNF. Con 1.543.714.304 parametros totales en pesos, se distribuye exclusivamente en formato GGUF cuantizado (`Q4_K_M` para el backbone de lenguaje y `q8_0` para el proyector visual), ocupando 1,46 GiB en disco y con un pico de 2,32 GiB de RAM en inferencia C++.

Su relevancia actual radica en que sirve como referencia experimental reproducible frente a la variante ternaria Centimo-BitVLM-2B-v2: mismo esquema de entrenamiento (1.000 pasos de Stage-0, 200 de warmup de proyector, 4.000 de Stage-2), distinta precision de pesos, lo que permite medir el impacto real de la cuantizacion extrema en tareas de extraccion documental. Los resultados publicados muestran paridad estadistica entre ambas variantes dentro del tamano de test empleado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM denso: decoder transformer Qwen2.5 + encoder visual SigLIP2-so400m-patch16-512 + proyector MLP `d1omni_v` 2x2 pixel-unshuffle |
| Parametros totales | 1.543.714.304 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens en la configuracion de evaluacion (`-c 4096`) |
| Tipos de cuantizacion | Backbone `Q4_K_M` (4 bits) y proyector multimodal `q8_0` (8 bits) |
| Idiomas soportados | Espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Centimo-DenseVLM-1.5B-v2-Q4_K_M.gguf`, 986.054.752 bytes; `Centimo-DenseVLM-1.5B-v2-mmproj-q8_0.gguf`, 580.455.296 bytes) |
| Modelos base | Qwen/Qwen2.5-1.5B-Instruct y google/siglip2-so400m-patch16-512 |
| Libreria | gguf (llama.cpp) |
| Tamano del repositorio | 1,6 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un VLM denso con dos torres y un proyector: un backbone de lenguaje Qwen2.5-1.5B-Instruct (decoder transformer) alimentado por embeddings visuales producidos por SigLIP2-so400m-patch16-512. La conexion entre ambos se realiza mediante el proyector MLP `d1omni_v` que implementa llama.cpp, con 2x2 pixel-unshuffle. El entrenamiento replica exactamente el calendario de la variante BitVLM-2B: 1.000 pasos de Stage-0 con `SGE-PA` escalado normalizado sobre 16.000 tiles sinteticos, 200 pasos de warmup del proyector y 4.000 pasos de Stage-2 sobre 16.000 ejemplos. Los datos de Stage-2 se componen de un 30 % de tickets de entrenamiento del dataset publico CORD-v2 mezclados con un 70 % de tickets espanoles sinteticos; no se emplearon fotografias reales espanolas en entrenamiento.

En la exportacion se fusionaron 196 tensores LoRA de lenguaje y los 6 tensores LoRA de SigLIP2 de mayor rango en los pesos base antes de cuantizar el backbone de lenguaje a `Q4_K_M` y el proyector visual a `q8_0`. El repositorio incluye ademas una gramatica GBNF de 9 reglas (`receipt_es.gbnf`) que restringe la generacion al esquema JSON de ticket espanol, para decodificacion guiada por gramatica con llama.cpp.

## Capacidades

- Generacion de texto conversacional con contexto multimodal (pipeline image-text-to-text, tag `conversational`).
- Extraccion estructurada de tickets espanoles: comercio, total, items con nombre, cantidad, precio y categoria (cat_id 0..14) en JSON compacto de una linea.
- OCR implicito mediante el encoder SigLIP2 y grounding visual de elementos ocultos del texto (items y totales tapados), medido en los benchmarks del autor.
- Salida JSON restringible mediante gramatica GBNF (`receipt_es.gbnf`, 9 reglas) para garantizar esquema valido.
- Capacidad multilingue limitada a espanol e ingles segun la model card.
- Uso en modo chat con plantilla Jinja (`--jinja`).
- No soporta tool calling ni function calling de forma nativa: la model card no menciona ninguna capacidad de agente, ni vision de video o audio.

## Casos de uso

- Contabilidad personal y gestion de gastos en local: extraer importes, comercio y lineas de producto de fotos de tickets espanoles a JSON, ejecutandolo en un portatil sin GPU con llama-mtmd-cli (2,32 GiB de RAM y 16,97 tok/s en CPU de 8 hilos).
- Digitalizacion de tickets para software de gestion de gastos: el modelo emite JSON compacto con `cat_id` de 0 a 14 y la gramatica GBNF asegura el esquema antes de insertar los registros en base de datos.
- Verificacion visual de documentos: el grounding visual permite responder cuando un item o total esta tachado o sustituido, util para auditar exportaciones o detectar tickets manipulados.
- Aplicaciones edge y dispositivos con recursos limitados: 1,46 GiB de disco y kernels Qwen2.5 estandar de llama.cpp lo hacen apto para Raspberry Pi o mini-PC con CPU.
- Prototipado de pipelines OCR + LLM como baseline de comparacion: sirve como control denso frente a variantes cuantizadas extremas (ternario `TQ2_0`) en estudios de impacto de cuantizacion.
- Investigacion academica de VLM en espanol: los scripts y metricas publicadas (CORD-v2, ES67, grounding) permiten reproducir evaluaciones con semillas 42 y 123.
- Extraccion por lotes en servidores CPU: con 50,7 s de mediana de tiempo total y un contexto de 4096 tokens, es viable procesar colas de tickets como proceso nocturno sin coste de GPU.

## Benchmarks y rendimiento

Native C++ `llama-mtmd-cli` (N = 67 tickets espanoles reales), decodificacion greedy (`-c 4096 -t 8 --temp 0 --repeat-penalty 1.0 -n 256 --grammar-file receipt_es.gbnf`), servidor x86 de 8 hilos:

| Build | Disco | Pico RAM | Wall med. | Decode med. | JSON valido | Price F1 | NP-F1 | Total Exact | Reconciliado |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Q4_K_M` + `mmproj-q8_0` (GBNF) | 1,46 GiB | 2,32 GiB | 50,7 s | 16,97 tok/s | 97,01 % | 59,77 % | 27,51 % | 77,61 % | 16,42 % |

Metricas PyTorch GPU (media de 2 semillas ± desviacion, semillas {42, 123}):

| Benchmark | Metrica | Valor |
|---|---|---|
| CORD-v2 test (N = 100) | Price F1 / NP-F1 | 78,31 ± 1,92 % / 65,81 ± 2,84 % |
| ES 67 real (N = 67) | Price F1 / NP-F1 | 56,80 ± 1,49 % / 28,12 ± 0,26 % |
| ES 67 real (N = 67) | Total Exact | 76,12 ± 0,00 % |
| Supermercado (N = 48) / No supermercado (N = 19) | NP-F1 | 29,96 ± 0,52 % / 23,48 ± 2,23 % |
| Items de catalogo sintetico (n = 68) / Items no vistos (n = 220) | NP-F1 | 46,40 ± 1,53 % / 19,63 ± 0,59 % |
| Grounding visual, 2 items ocultos (N = 39) | Drop-Price / Drop-NP (Matched vs Swapped vs Blank) | 60,9 / 29,5 % vs 2,6 / 0,0 % vs 0,0 / 0,0 % |
| Grounding visual, total + 1 item ocultos (N = 51) | Drop-Price / Drop-NP (Matched vs Swapped vs Blank) | 52,9 / 29,4 % vs 4,9 / 0,0 % vs 0,0 / 0,0 % |

Frente al checkpoint PyTorch GPU seed-42, la version C++ desplaza Price F1 en +1,92 pp (p = 0,3268) y Name+Price F1 en -0,80 pp (p = 0,6833). En el benchmark ABBA intercalado de 20 tickets, las ejecuciones sin restricciones y con GBNF devuelven JSON valido, Price F1 y NP-F1 identicos (delta = 0,00 pp, p = 1,0000).

## Requisitos de hardware

- Pico de RAM en inferencia C++: 2,32 GiB (8 hilos, `-c 4096`, `-n 256`), segun la propia model card.
- Disco: 1,46 GiB (backbone `Q4_K_M` 986 MB + proyector `q8_0` 580 MB), sobre un repositorio de 1,6 GB.
- CPU: el modelo esta disenado para inferencia en CPU; en un servidor x86 de 8 hilos alcanza 16,97 tok/s en decodificacion y 50,7 s de mediana de tiempo total por ticket.
- GPU no recomendadas ni necesarias: la model card no publica requisitos de VRAM para inferencia en GPU; los datos de VRAM para GPU no estan disponibles. El modelo cabe en cualquier tarjeta consumer con GGUF via llama.cpp, aunque no se documentan cifras concretas.
- Opciones de despliegue: `llama.cpp` con `llama-mtmd-cli` (documentado), y por extension del formato GGUF, `ollama` u otros runners GGUF; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: mediana de 50,7 s de tiempo total y 16,97 tok/s de decodificacion en CPU de 8 hilos con salida limitada a 256 tokens y gramatica GBNF.

## Comparativa con modelos similares

| Modelo | Tipo / cuantizacion | Disco | Pico RAM (C++) | Wall med. | ES67 Price F1 | ES67 NP-F1 | ES67 Total Exact | Reconcilio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Centimo-BitVLM-2B-v2 | 1,58-bit `TQ2_0` + `mmproj-q8_0` | 1,67 GiB | 2,14 GiB | 51,8 s | 58,39 % | 32,87 % | 86,57 % | 13,43 % |
| Centimo-DenseVLM-1.5B-v2 (este) | 4-bit `Q4_K_M` + `mmproj-q8_0` | 1,46 GiB | 2,32 GiB | 50,7 s | 59,77 % | 27,51 % | 77,61 % | 16,42 % |
| Centimo-Qwen2.5-VL-3B-Receipts | 4-bit `Q4_K_M` + `mmproj-Q8_0` | 2,58 GiB | 4,49 GiB | 104,3 s | 86,62 % | 82,92 % | 67,16 % | 44,78 % |
| Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0 | Texto solo, `TQ2_0` | 0,76 GiB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente al control denso, la variante ternaria BitVLM-2B-v2 aventaja a este modelo en las medias PyTorch de dos semillas en +1,37 a +4,14 pp. Solo el CORD Price F1 alcanza p = 0,0407 nominal, ninguno sobrevive a la correccion Holm-20 (p = 0,2849 a 1,0000), y el MDE con 80 % de potencia es de 5,54 a 7,51 pp, por lo que ambos builds estan en paridad estadistica dentro del tamano de test. Si la precision de nombres de producto es critica y hay mas de 4,5 GiB de RAM, Centimo-Qwen2.5-VL-3B-Receipts supera claramente a ambos (NP-F1 82,92 % frente a 27,51 %).

## Limitaciones y advertencias

- Nombres de producto espanoles no vistos: el entrenamiento solo uso CORD-v2 publico y tickets espanoles sinteticos, sin fotografias reales espanolas; NP-F1 cae a 19,63 % en items no vistos frente a 46,40 % en items de catalogo sintetico.
- Riesgo de alucinacion en items y precios: el modelo puede completar nombres o importes plausibles cuando el texto de la imagen es ilegible; la gramatica GBNF garantiza el esquema pero no la exactitud del contenido.
- Rendimiento bajo en nombre de producto: NP-F1 de 27,51 % en tickets reales espanoles (C++ GBNF), muy por debajo del Price F1 (59,77 %); la reconciliacion de totales es de solo 16,42 %.
- Idiomas limitados a espanol e ingles; el comportamiento en otros idiomas no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse LICENSE y NOTICE del repositorio.
- El autor es investigador independiente; el modelo tiene 0 descargas y 0 likes en el Hub en la fecha de consulta, por lo que no hay validacion externa ni comunidad activa.
- Tamano de evaluacion reducido (N = 67 tickets reales, 2 semillas), lo que impide detectar diferencias menores de 5,54 a 7,51 pp segun el MDE declarado.
- No apto para tareas generales de vision o conversacion multimodal sin tickets: la informacion disponible no documenta datos de entrenamiento fuera del dominio de recibos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RHerAle/Centimo-DenseVLM-1.5B-v2
- Modelo base de lenguaje: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Encoder visual: https://huggingface.co/google/siglip2-so400m-patch16-512
- Modelo de la familia BitVLM-2B-v2: https://huggingface.co/RHerAle/Centimo-BitVLM-2B-v2
- Modelo de la familia Qwen2.5-VL-3B-Receipts: https://huggingface.co/RHerAle/Centimo-Qwen2.5-VL-3B-Receipts
- Modelo de la familia BitNet espanol: https://huggingface.co/RHerAle/Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/ricardoherediaalessandrello
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, demo o repositorios adicionales.
