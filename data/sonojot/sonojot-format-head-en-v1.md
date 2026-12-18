# SonoJot/sonojot-format-head-en-v1

## Resumen

SonoJot Format Head EN v1 es una cabeza de post-procesado para transcripciones de ASR desarrollada por SonoJot. No es un modelo generativo de lenguaje, sino un modulo especializado que anade puntuacion, capitalizacion, normalizacion inversa de texto (ITN) y eliminacion conservadora de muletillas sobre la salida de un sistema de reconocimiento de voz. Se distribuye como tres ficheros ONNX cuantizados a INT8 (6,12-6,25 MB cada uno), uno por cada tier de ASR de SonoJot (desktop, mobile y micro).

El componente principal es un transformer bidireccional de 6 capas con dimension 256, 4 cabezas de atencion, FF de 1024 y RoPE, acoplado a adaptadores FiLM por tier que condicionan el trunk con caracteristicas del encoder acustico congelado. Sobre ese trunk se montan cuatro cabezas paralelas: puntuacion (5 clases), spans BIO para 13 tipos de ITN (27 clases), eliminacion de muletillas (2 clases) y capitalizacion (3 clases). El modelo esta entrenado desde cero con licencia Apache-2.0 y datos publicos permisivos.

Su relevancia practica radica en el coste: con unos 6 MB en INT8 y una latencia de 0,49-0,50 ms para 20 palabras en 4 hilos de CPU, ofrece una alternativa ligera a los transformers de puntuacion de ~181 MB, pensada para despliegue en edge y en pipelines de ASR de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de 6 capas, d=256, nhead=4, FF=1024, RoPE, con adaptadores FiLM por tier y 4 cabezas paralelas |
| Parametros totales | no disponible (tamano de fichero INT8: 6,12-6,25 MB por tier) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de 128 tokens con solapamiento en SmartFormat v6.4) |
| Tipos de cuantizacion | INT8 (ONNX Runtime) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo combina un trunk transformer bidireccional compartido de 6 capas con d=256, 4 cabezas de atencion, FF de 1024 y embeddings rotatorios (RoPE), al que se anaden adaptadores FiLM especificos por tier de encoder ASR congelado. Los adaptadores incorporan un 30% de dropout con `audio_on=0` para permitir un fallback exacto a modo solo texto, ademas de condicionamiento por pistas de superficie del ASR (8 dimensiones) y preservacion de la forma escrita. Sobre el trunk se ejecutan en paralelo cuatro cabezas: `punct_logits` (5 clases: ninguna, punto, coma, interrogacion, punto y coma), `span_logits` (27 clases BIO para 13 tipos de ITN: CARDINAL, DECIMAL, MONEY, PERCENT, MAGNITUDE, YEAR, DATE, TIME, ORDINAL, MEASURE, VERSION, MODEL y AMP), `delete_logits` (KEEP/DELETE, calibrado de forma conservadora en el conjunto de desarrollo) y `case_logits` (lower, Capitalised, UPPER).

El entrenamiento se realizo desde inicializacion aleatoria (clean-room) sobre 481,45 horas y 185.000 clips de corpus publicos permisivos en ingles: VoxPopuli (CC0), LibriSpeech (CC-BY-4.0), AMI train (CC-BY-4.0) y Common Voice 17 train (CC0), mas 25.000 ejemplos sinteticos de ITN generados deterministamente. No se usaron pesos, etiquetas ni destilacion de `sonojot-punct-v4` ni de materiales CC-BY-SA. El repositorio incluye tambien SmartFormat v6.4, un motor de formateo en dos etapas (tagger `fh6_i8.onnx` de 4,8 MB y reranker `sr6_i8.onnx` de 16,4 MB) con renderizadores deterministas para spans numericos, monetarios, fechas, horas, codigos de barras y spans tecnicos.

## Capacidades

- Puntuacion de transcripciones ASR en 5 clases (sin signo, punto, coma, interrogacion, punto y coma).
- Capitalizacion en 3 clases (minuscula, capitalizada, mayuscula).
- Normalizacion inversa de texto (ITN) para 13 tipos de span mediante etiquetado BIO: cardinales, decimales, dinero, porcentajes, magnitudes, anos, fechas, horas, ordinales, medidas, versiones, modelos y amperios.
- Eliminacion conservadora de muletillas y repeticiones, calibrada en desarrollo.
- Condicionamiento por caracteristicas acusticas y prosodicas del encoder ASR, con fallback exacto a modo solo texto cuando el audio no esta disponible.
- Preservacion de la forma escrita original (evita mutaciones de digitos).
- Integracion con tres tiers de ASR de SonoJot (desktop 1024-d, mobile 1024-d, micro 512-d).
- SmartFormat v6.4 anade reranking de spans ambiguos y renderizadores deterministas para codigos de barras y spans tecnicos.
- No soporta tool calling, agentes, vision, audio de entrada directo ni modo de razonamiento: es un modulo de post-procesado, no un modelo conversacional.
- Solo ingles.

## Casos de uso

- Post-procesado de transcripciones en tiempo real en dispositivos edge: el modelo cabe en 6 MB y procesa 20 palabras en ~0,5 ms en 4 hilos de CPU, por lo que puede insertarse en el pipeline de ASR de un movil o un dispositivo empotrado sin anadir latencia perceptible.
- Subtitulado y transcripcion de reuniones: convierte la salida cruda de un ASR (sin puntuacion ni mayusculas) en texto legible con comas, puntos, interrogaciones y capitalizacion correcta, usando las caracteristicas prosodicas del encoder para desambiguar.
- Normalizacion de entidades en dominios financieros y tecnicos: la cabeza de ITN reconoce importes, porcentajes, fechas, horas, versiones y modelos, y los renderiza en su forma escrita canonica sin alterar digitos.
- Limpieza de transcripciones para alimentar indices de busqueda o RAG: la eliminacion conservadora de muletillas (0,24-0,42 borrados por 1.000 palabras en FormatBench-v1) reduce ruido en el texto indexado manteniendo la fidelidad.
- Integracion en pipelines de ASR de terceros: al ser un modulo ONNX independiente con perfiles de inferencia JSON, puede acoplarse a cualquier salida de ASR que proporcione embeddings del encoder y tokens.
- Evaluacion comparativa de sistemas ASR: la metrica PC-WER (WER con puntuacion y capitalizacion) que el modelo mejora (por ejemplo, de 20,95% a 18,99% en el tier micro) sirve para medir calidad de transcripcion en benchmarks internos.
- Despliegue en servidores de bajo coste: con +23 MB de RSS y latencia sub-milisegundo, puede ejecutarse junto a otros servicios en CPU sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en `SonoJot-FormatBench-v1` (5.229 enunciados: FLEURS-EN, Earnings-22 Test, VoxPopuli Test), evaluacion zero-shot con perfiles de inferencia calibrados en desarrollo (Mode B, mezcla residual que preserva la superficie):

| Sistema | PC-WER (FE) | FLEURS PC-WER | E22 PC-WER | Sent F1 | Comma F1 | Q? F1 | Case F1 | Real ITN % | wDel/1k |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Desktop Live (raw) | 16,13% | 12,23% | 20,02% | 0,933 | 0,731 | 0,826 | 0,877 | 73,4% | 0,00 |
| Desktop Live + Format Head (Mode B) | 15,88% | 11,84% | 19,93% | 0,933 | 0,734 | 0,823 | 0,890 | 76,0% | 0,24 |
| Mobile v2 (raw) | 19,28% | 16,13% | 22,43% | 0,926 | 0,690 | 0,663 | 0,874 | 61,8% | 0,00 |
| Mobile v2 + Format Head (Mode B) | 18,80% | 15,56% | 22,03% | 0,926 | 0,692 | 0,663 | 0,884 | 68,8% | 0,29 |
| Micro b128+PE (raw) | 20,95% | 15,59% | 26,31% | 0,923 | 0,571 | 0,761 | 0,898 | 0,0% | 0,00 |
| Micro + Format Head (Mode B) | 18,99% | 14,01% | 23,97% | 0,926 | 0,579 | 0,764 | 0,902 | 55,4% | 0,42 |

Metricas adicionales del repositorio:

| Metrica | Valor |
|---|---|
| Paridad INT8/FP32 (desktop / mobile / micro) | 100,00% / 99,98% / 99,95% |
| ITN-763 (exact span) | 763/763 en los tres tiers |
| Latencia CPU 4 hilos, 20 / 60 / 120 palabras | 0,491-0,499 / 0,972-0,974 / 1,706-1,720 ms |
| Delta de RSS pico | +22,7 a +23,1 MB |
| Paridad Rust nativo vs Python ORT (SmartFormat v6.4) | 21.000/21.000 (100,00%) |
| Falsos positivos por 1.000 palabras en prosa (120.347 palabras) | 0,0 |
| Mutaciones de digitos en 10.458 salidas ciegas | 0 |
| Test de estres de codigos de barras | 10.000/10.000 sin descartes |

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU (ONNX Runtime INT8). Memoria adicional en RAM: ~23 MB de RSS.
- GPU recomendadas: no se especifican; el modelo no requiere GPU y no se han publicado resultados en GPU.
- Cabe en cualquier CPU consumer: la latencia de ~0,5 ms para 20 palabras se midio en 4 hilos de CPU; en Apple Silicon, SmartFormat v6.4 reporta 0,021 ms p50 en fast-path, 0,284 ms p50 en FH6-only y 1,861 ms p50 / 2,900 ms p95 en spans complejos con SR6.
- Opciones de despliegue: ONNX Runtime (Python y runtime Rust nativo de SonoJot 0.28.19+). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modulo.
- Latencia y throughput: 0,491-0,499 ms para 20 palabras, 0,972-0,974 ms para 60 palabras y 1,706-1,720 ms para 120 palabras en 4 hilos de CPU; throughput no publicado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La model card solo compara el tamano del fichero con "transformers de puntuacion solo texto de ~181 MB" (96,6% menor), sin nombrar modelos concretos ni ofrecer resultados comparativos. Por tanto, la comparativa cuantitativa con alternativas como cabezas de puntuacion basadas en BERT o modelos de ITN dedicados queda como no disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion ni entrenamiento documentado para otros idiomas.
- Es un modulo de post-procesado acoplado a las salidas de encoder de los tres tiers de ASR de SonoJot; su uso con otros ASR requiere adaptar el condicionamiento de caracteristicas (dimensiones 1024-d o 512-d) y validar el comportamiento.
- La eliminacion de muletillas es conservadora por diseno (0,24-0,42 borrados por 1.000 palabras); no debe esperarse una limpieza agresiva de disfluencias.
- El modo solo texto (`audio_on=0`) rinde peor que el modo con audio y prosodia segun la model card, por lo que en despliegues sin acceso a caracteristicas acusticas la calidad de puntuacion y ITN puede degradarse.
- Los resultados de FormatBench-v1 son zero-shot con perfiles calibrados en desarrollo; no hay garantia de generalizacion a dominios muy alejados (jerga, acentos no representados en los corpus de entrenamiento).
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero el modelo se distribuye como ficheros ONNX sin codigo de entrenamiento en el repo (tamano 0,0 GB), lo que limita la reproducibilidad completa.
- El repositorio incluye dos generaciones de cabezas (Phase 10 legacy y SmartFormat v6.4); mezclar ficheros de distintas versiones puede romper la paridad verificada por SHA-256.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de sustituciones erroneas en ITN; la model card reporta 0 mutaciones de digitos en 10.458 salidas ciegas, aunque no se documentan tasas de error por tipo de span.

## Enlaces

- Hugging Face: https://huggingface.co/SonoJot/sonojot-format-head-en-v1
- Portal de investigacion y benchmarks: https://cody-stevens.github.io/sonojot-research/
- Repositorio publico de investigacion: https://github.com/Cody-Stevens/sonojot-research
- Aplicacion SonoJot: https://sonojot.com
