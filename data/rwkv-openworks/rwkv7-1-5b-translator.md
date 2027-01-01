# RWKV-OpenWorks/RWKV7-1.5B-Translator

## Resumen

RWKV7-1.5B-Translator es un modelo de traduccion automatica basado en la arquitectura RWKV-7 (Linear RNN) de BlinkDL, afinado por RWKV-OpenWorks a partir del modelo base `BlinkDL/rwkv7-g1` (variante G1n de 1.5B parametros). Resuelve un caso especifico: traduccion bidireccional EN ↔ ZH y unidireccional JA → ZH con preservacion literal de marcado (placeholders `<xN/>` de KaTeX/MathJax/codigo inline) y soporte para contenido web, articulos academicos, novelas ligeras, manga y dialogos de galgame.

Su relevancia actual radica en dos factores. Por un lado, emplea un Linear RNN con estado recurrente `O(1)` y sin crecimiento de KV-cache, lo que reduce la memoria de inferencia independientemente de la longitud de la secuencia. Por otro, se distribuye en cuantizacion W8A16 (`.rwkvq`) que ocupa 1,60 GiB en disco y 2,38 GiB de VRAM residente, destinado a `rwkv_lighting_cuda`, y cuenta con una extension de navegador (PC y Android) con OCR y tipografiado de manga, ademas de un gateway remoto con autenticacion por API key. Se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 G1n (Linear RNN, estado recurrente `O(1)`, sin KV-cache) |
| Parametros totales | 1,5B (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (pesos Int8 per-row + escalas FP16, formato `.w8a16.rwkvq`) |
| Idiomas soportados | en, zh, ja (traduccion EN ↔ ZH y JA → ZH) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rwkvq` (formato nativo rwkv_lighting_cuda, 1,60 GiB); companion ONNX para detector de bocadillos y OCR |

## Arquitectura y entrenamiento

El modelo se basa en RWKV-7 G1n de 1.5B parametros, un Linear RNN con estado recurrente de coste constante (`O(1)`) y sin crecimiento de KV-cache, entrenado por BlinkDL. La inferencia aprovecha CUDA Graphs para decodificacion por lotes, con un throughput reportado de 4.476 tok/s con batch size 32. La cuantizacion per-row Int8 de pesos con escalas FP16 (`W8A16`) reduce la huella a 1,60 GiB en disco y 2,38 GiB de VRAM residente en `rwkv_lighting_cuda`.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF/DPO. El modelo es un fine-tune del base `BlinkDL/rwkv7-g1` (tag `finetune`), orientado a traduccion de dominio web/academico, novelas ligeras, manga y galgame. No se documentan innovaciones tecnicas adicionales mas alla del propio mecanismo Linear RNN y la decodificacion batched con CUDA Graphs.

## Capacidades

- Traduccion bidireccional EN ↔ ZH y JA → ZH, orientada a paginas web y articulos academicos, con preservacion del 97,7%–100% de placeholders `<xN/>` de KaTeX/MathJax/codigo inline y eliminacion automatica de furigana `<ruby>`.
- Traduccion de manga en navegador: detector ONNX de bocadillos, OCR por lotes (japones/ingles) con 0 MiB extra de VRAM, borrado de tinta a nivel de pixel y tipografiado vertical chino de derecha a izquierda en WebP de bajo ancho de banda.
- Extension de navegador para PC y Android (Lemur, Kiwi, Edge Android, Firefox for Android) con Touch Floating Ball.
- Gateway remoto y local con autenticacion `--api-key` y cabeceras PNA, desplegable en Linux, Docker o Windows via LAN y Tailscale.
- Traduccion de dominio ACG (novelas ligeras, manga, galgame) con calidad reportada superior a modelos generalistas del mismo tamano.
- Soporte multilingue limitado a los pares indicados (en, zh, ja).
- No se mencionan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, agentes, vision ni modo de pensamiento.

## Casos de uso

- Traduccion de paginas web en produccion: la extension inyecta el modelo y realiza sustitucion in-place de nodos de texto, preservando formulas y codigo inline gracias al mecanismo de placeholders `<xN/>`, lo que permite traducir documentacion tecnica sin romper el marcado.
- Traduccion de articulos academicos y papers: el modelo mantiene expresiones STEM y LaTeX, con rendimiento COMET-22 de 87,10 en el benchmark WebSTEM, adecuado para lectura cruzada EN ↔ ZH.
- Localizacion de manga y comics en el navegador: deteccion de bocadillos por ONNX, OCR y tipografiado vertical en `<canvas>`, sin requerir software de escritorio y con bajo consumo de VRAM (2,38 GiB residente).
- Traduccion de novelas ligeras y dialogos de galgame: el fine-tune cubre registros ACG; el benchmark ACG/LN/Galgame JA → ZH reporta COMET-22 de 87,16, lo que lo hace apto para publicacion comunitaria.
- Despliegue en portatiles o entornos de bajos recursos: la cuantizacion W8A16 y el estado recurrente `O(1)` permiten servir el modelo con 2,38 GiB de VRAM, habilitando inferencia en GPUs consumer modestas.
- Servidor remoto con acceso desde movil: el gateway con `--api-key` y la Touch Floating Ball permiten que un equipo Android consuma traduccion de un servidor LAN/Tailscale, util para investigacion o uso personal en movilidad.
- Traduccion por lotes de paginas completas: el modo batched con CUDA Graphs (4.476 tok/s a BS=32) es adecuado para procesar conjuntos de URLs o documentos en pipelines automatizados.

## Benchmarks y rendimiento

Todos los valores son COMET-22 / spBLEU.

| Benchmark (N) | RWKV-7 1.5B Translator (W8A16) | Qwen2.5-1.5B-Instruct | NLLB-200-1.3B | Qwen2.5-3B-Instruct (3.1B) |
|---|---|---|---|---|
| FLORES-200 EN→ZH (1.012) | 87,25 / 33,72 | 86,69 / 28,56 | 76,86 / 20,70 | 87,20 / 30,43 |
| FLORES-200 JA→ZH (1.012) | 86,16 / 22,82 | 85,50 / 20,04 | 77,18 / 15,82 | 86,22 / 21,17 |
| WMT24 Official EN→ZH (997) | 82,72 / 33,09 | 81,19 / 27,13 | 69,38 / 20,10 | 82,24 / 29,81 |
| WMT24 Official JA→ZH (721) | 81,57 / 23,68 | 78,39 / 17,52 | 63,39 / 11,02 | 80,45 / 20,91 |
| FLORES-200 ZH→EN (1.012) | 86,33 / 31,07 | 85,90 / 27,21 | 85,67 / 30,99 | 86,44 / 30,29 |
| WMT23 Official ZH→EN (1.000) | 79,15 / 25,63 | 78,72 / 19,79 | 76,01 / 21,56 | 79,19 / 22,62 |
| WebSTEM (`<xN/>`+LaTeX) (277) | 87,10 / 56,16 | 85,00 / 38,80 | 77,65 / 24,84 | 85,91 / 45,40 |
| ACG / LN / Galgame JA→ZH (200) | 87,16 / 51,07 | 79,58 / 18,94 | 64,62 / 8,17 | 82,40 / 23,42 |
| Media 8-split COMET-22 (6.231) | 84,68 | 82,62 | 73,85 | 83,76 |

## Requisitos de hardware

- VRAM para inferencia: 2,38 GiB residente con cuantizacion W8A16 en `rwkv_lighting_cuda`.
- GPU recomendadas: no se especifican modelos concretos; los valores de throughput reportados (4.476 tok/s a BS=32) provienen de una implementacion CUDA.
- Compatibilidad con GPU consumer: cabe en cualquier GPU con al menos ~3 GiB de VRAM utilizable (por ejemplo, tarjetas consumer de gama media con >=4 GiB); no se detallan modelos exactos.
- Opciones de despliegue: `rwkv_lighting_cuda` (formato `.rwkvq`) como backend principal; el companion ONNX (detector de bocadillos y OCR) se ejecuta sin VRAM adicional. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 4.476 tok/s con CUDA Graph batched decode a BS=32; no se reportan latencias por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | COMET-22 medio (8-split) | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-1.5B-Translator | 1,5B | Linear RNN (W8A16) | Apache 2.0 | 84,68 | Hugging Face + extension navegador |
| Qwen2.5-1.5B-Instruct | 1,5B | Transformer | Apache 2.0 | 82,62 (como traductor) | Hugging Face |
| NLLB-200-1.3B | 1,3B | Transformer seq2seq | CC-BY-NC 4.0 (restriccion comercial) | 73,85 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,1B | Transformer | Apache 2.0 | 83,76 (como traductor) | Hugging Face |

Notas: la comparativa se extrae directamente de la tabla del autor; el modelo destaca especialmente en ACG/LN/Galgame JA → ZH (87,16 frente a 82,40 de Qwen2.5-3B) y en WebSTEM. En FLORES-200 ZH→EN y WMT23 ZH→EN Qwen2.5-3B queda ligeramente por delante. El campo de longitud de contexto no esta disponible para ninguno de los modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura de pares limitada: EN ↔ ZH y JA → ZH. No se documenta ZH → JA, JA → EN ni otros idiomas.
- Sesgos conocidos y riesgo de alucinacion no documentados explicitamente en la model card; en traduccion automatica se recomienda validacion humana en contenido sensible.
- El modelo esta orientado a texto traducido y contenido web/ACG; el comportamiento fuera de esos dominios no esta cuantificado.
- No se especifica la longitud de contexto maxima; secuencias muy largas podrian degradar la calidad aunque el estado recurrente sea constante.
- La cuantizacion W8A16 puede introducir perdida de calidad frente al modelo en FP16, no cuantificada en la informacion disponible.
- La extension de navegador y el gateway remoto son componentes externos (repositorio GitHub `w1c2j3/rwkv-translator`); sus condiciones de licencia y mantenimiento deben verificarse por separado.
- Para uso comercial: la licencia Apache 2.0 es permisiva, pero deben cumplirse sus clausulas de atribucion y aviso de cambios.
- No se mencionan capacidades de tool calling, agentes ni vision, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RWKV-OpenWorks/RWKV7-1.5B-Translator
- Repositorio de la extension (.github): https://github.com/w1c2j3/rwkv-translator
- Release v1.2.0: https://github.com/w1c2j3/rwkv-translator/releases/tag/v1.2.0
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
