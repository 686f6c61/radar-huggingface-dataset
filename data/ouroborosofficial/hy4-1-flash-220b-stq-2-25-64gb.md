# ouroborosofficial/Hy4.1-flash-220B-STQ-2.25-64GB

## Resumen

Hy4.1-flash-220B-STQ-2.25-64GB es una cuantización comunitaria de `tencent/Hy4.1-flash`, un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) con 220.000 millones de parámetros totales y 12.000 millones activos por token, más una tabla Engram de 59 GiB y un codificador de visión SigLIP2. Lo publica el usuario `ouroborosofficial` en formato `.basalt` para su motor Nest-LLM, derivado de la librería Basalt v2, y su objetivo explícito es ejecutar el modelo completo en una sola GPU de 16 GB (RTX 5080) junto a 64 GB de RAM del sistema, sin desbordamiento de expertos a SSD.

El pack aplica cuantización STQ PAIR1 W16 a 2,25 bits por peso de media (Hessian-LDLQ más entrenamiento consciente de cuantización E2E-QAT) sobre las 41 capas de expertos enrutados, mantiene el tronco denso en Q8_0 y el `lm_head` en BF16, e incluye un borrador especulativo DFly2.1 de 1,59 GiB para decodificación especulativa. En la información proporcionada el autor reporta 83,4 tok/s de decodificación agregada (86,8 tok/s en caliente), 2.081,6 tok/s de prefill a 16K y el 80,40 % de coincidencia Top-1 con el modelo BF16 de referencia sobre 25.500 tokens.

Su relevancia ahora es práctica: demuestra que un MoE de 220B puede servirse en hardware de consumo con pérdida de calidad medible y acotada (KLD medio de 0,4030 frente al BF16), compitiendo con aceleradores dedicados de 128 GB como la DGX Spark GB10 en velocidad y superándolos en tasa de tokens por segundo. El repositorio tiene 117,4 GB y 959 descargas en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) transformer con tabla Engram, visión SigLIP2 y borrador especulativo DFly2.1 |
| Parametros totales | 220B (modelo base); 12B activos por token |
| Parametros activos | 12B |
| Longitud de contexto | No disponible como cifra explícita en la información proporcionada; el autor reporta prefill medido a 16K |
| Tipos de cuantizacion | STQ PAIR1 W16 (2,25 bpw medio en expertos: 2,50 / 2,25 / 2,00 bpw según experto); tronco denso Q8_0; `lm_head` BF16; tabla Engram F8_E4M3 |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | `tencent-hy-license` (Tencent Hy License Version 1.0) |
| Formato de pesos | Basalt v2 (`.basalt`), más `hy41-engram-e4m3.bin` en formato binario F8_E4M3 |

Otros datos del pack: tamaño total del repositorio de 117,4 GB; `Ouroboros-Hy4.1-flash-64GB-STQ-2.25.basalt` ocupa 50,29 GiB; `hy41-engram-e4m3.bin` ocupa 59,01 GiB; y el borrador DFly2.1 suma 1,59 GiB.

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4.1-flash` sigue un diseño MoE con 41 capas de expertos enrutados, de las que se activan 12.000 millones de parámetros por token, y añade una tabla Engram de 59 GiB almacenada en F8_E4M3 que actúa como memoria de acceso por clave. La parte de visión corre sobre SigLIP2 (0,97 GiB) con carga dinámica, y la inferencia se acelera con DFly2.1, un modelo borrador que permite decodificación especulativa. El pipeline declarado es `image-text-to-text`.

El pack comunitario no reentrena el modelo, sino que traslada los expertos cuantizados STQ PAIR1 W16 (`pair1-w16-v1`, digest `c089b4eb`) del pack `beamster/Hy4.1-Flash-Sushi-STQ-2.25bpw` al formato `experts.layout` v8 de Nest-LLM mediante el script `hy4flash_stq_pack.py`. La cuantización se apoya en captura hessiana con LDLQ y en E2E-QAT, y asigna bits por experto según importancia: 6.298 expertos a 2,50 bpw, 8.396 a 2,25 bpw y 6.298 a 2,00 bpw, para un total de 39,278 GiB. El autor verifica biyección exacta de routers en las 41 capas (`min_cos = 0.99999940`, `max_bias_diff = 0.000e+00`, coseno de normalización del tronco de 1,00000000). No se detalla en la información disponible el proceso de RLHF o DPO del modelo base ni la composición exacta del dataset de entrenamiento.

## Capacidades

- Generación de texto y razonamiento de frontera, con modos de pensamiento evaluados en GPQA-Diamond y AIME 2026.
- Generación de código, evaluada con LiveCodeBench v6.
- Comprensión de imagen y texto (pipeline `image-text-to-text`, codificador SigLIP2).
- Soporte multilingüe, con inglés y chino documentados de forma explícita.
- Decodificación especulativa integrada mediante el borrador DFly2.1 incluido en el pack.
- Memoria de larga duración mediante la tabla Engram de acceso por clave en SSD o RAM.
- No se documenta en la información proporcionada el soporte de tool calling, function calling ni uso en agentes multi-paso.

## Casos de uso

- **Razonamiento matemático de alta dificultad en local**: el autor reporta un 90,0 % (18/20) en AIME 2026 con decodificación greedy a 70,6 tok/s, adecuado para bancos de problemas y evaluación continua sin depender de la nube.
- **Resolución de problemas científicos y técnicos**: el 90,0 % en GPQA-Diamond (18/20, 97,0 % del rendimiento BF16 retenido) permite usar el modelo como asistente de dominio para preguntas de nivel doctoral.
- **Generación y revisión de código en pipelines de CI**: el 80,0 % en LiveCodeBench v6 con 16/16 respuestas sin truncar hace viable la evaluación automática de parches y sugerencias de código.
- **Asistentes multimodales con imágenes**: el pipeline `image-text-to-text` con SigLIP2 permite describir capturas de pantalla, extraer información de documentos escaneados o anotar imágenes técnicas en local.
- **Procesos que requieren contexto largo**: el prefill medido de 2.081,6 tok/s a 16K facilita análisis de documentos extensos, resúmenes de repositorios o registro de conversaciones largas.
- **Despliegue de privacidad estricta en estación de trabajo**: al ejecutarse en una RTX 5080 y 64 GB de RAM con 0 % de desbordamiento a SSD, el modelo puede servir datos sensibles sin transmitirlos a una API externa.
- **Investigación sobre cuantización y motores de inferencia**: el pack incluye auditorías de KLD y scripts de conversión reutilizables para comparar técnicas STQ frente a NVFP4 o GSQ.

## Benchmarks y rendimiento

Velocidad según la tabla `basalt-bench` publicada por el autor (RTX 5080 16 GB + 64 GB DDR5 + Ryzen 9 9950X3D):

| Sistema y motor | Cuantizacion | Decode agg (tok/s) | conv / struct / prose | Prefill 16K (tok/s) | Spill a SSD |
|---|---|---:|---|---:|---:|
| Ouroboros STQ-2.25 (Nest-LLM) | STQ-2.25 | 83,4 (86,8 en caliente) | 53,7 / 104,6 (110,2 pico) / 54,3 (57,2 pico) | 2.081,6 | 0 (0,0 %) |
| RTX 5090 Laptop 24 GB + 96 GB RAM (Basalt de serie) | NVFP4 | 63,0 | no disponible | 1.915,9 | 0 |
| RTX 5080 16 GB + 64 GB RAM (Basalt v0.11) | STQ-2.50 | ~51 | 34,6 / 60,2-64,6 / 33,1-33,6 | 930,3 | 2.050-2.788 |
| NVIDIA DGX Spark GB10 128 GB | NVFP4 | 46,0-47,2 | 31,4 / 58,2 / 27,7 | 835,8 | 0 |
| RTX 5060 Ti 16 GB + 192 GB RAM | NVFP4 | 28,5 | no disponible | 57,1 | 0 |

Fidelidad frente a la referencia BF16 (25.500 tokens, PPL base 31,7396):

| Pack | RAM+VRAM cargada | Top-1 BF16 | KLD medio | KLD mediano | p99 KLD | WikiText-2 PPL |
|---|---:|---:|---:|---:|---:|---:|
| Referencia BF16 | 440,0 GiB | 100,00 % | 0,0000 | 0,0000 | 0,00 | 31,74 |
| 41x NVFP4 | 86,4 GiB | 85,97 % | 0,2273 | 0,0286 | 3,88 | 32,70 |
| STQ-Trellis 3,000 bpw | 60,9 GiB | 83,79 % | 0,2897 | 0,0385 | 4,63 | 34,28 |
| Este pack STQ-2.25 | 46,8 GiB | 80,40 % | 0,4030 | 0,0700 | 5,60 | 36,80 (1,159x) |
| STQ-3.0 + GSQ-IQ2 (retirado) | 49,4 GiB | 75,48 % | 0,6061 | 0,1253 | 7,76 | 37,15 (1,170x) |
| GSQ-RCO IQ2_XXS (retirado) | 39,5 GiB | 72,04 % | 0,8477 | 0,1771 | 10,39 | 38,36 (1,209x) |

Benchmarks de frontera (temperatura 0,0, `max_tokens = 10240`, 0 de 40 respuestas truncadas):

| Suite | Resultado | Retencion BF16 | Velocidad |
|---|---:|---:|---:|
| GPQA-Diamond | 90,0 % (18/20) | 97,0 % | 65,1 tok/s |
| AIME 2026 | 90,0 % (18/20) | no disponible | 70,6 tok/s |
| LiveCodeBench v6 | 80,0 % (16/20) | 96,3 % | 67,0 tok/s |

## Requisitos de hardware

- **VRAM**: el pack está diseñado para 16 GB de VRAM en GPU más 64 GB de RAM del sistema, con 39,28 GiB de expertos fijados en RAM y 3.526 ranuras asignadas a GPU (66-75 % de tasa de acierto de VRAM). El estado cargado medido es de 46,8 GiB entre RAM y VRAM.
- **GPU recomendadas**: RTX 5080 16 GB es la plataforma de referencia; se comparan también RTX 5090 Laptop 24 GB, RTX 5060 Ti 16 GB y DGX Spark GB10 de 128 GB. No se aportan datos para A100 ni H100.
- **GPU de consumo**: sí cabe en GPU de 16 GB, pero solo con el reparto de expertos en RAM del sistema; el pack completo no reside íntegramente en VRAM.
- **Almacenamiento**: se recomienda disco NVMe Gen4/Gen5 para `hy41-engram-e4m3.bin` (59,01 GiB) con `--ple-io direct`, con 0-9 ms de latencia de búsqueda en prompt y 0 ms de parada en decodificación. La carga en frío del `.basalt` es de 26 s.
- **Motores de despliegue**: Nest-LLM (Basalt v2), con la receta `recipe/hy4.1-flash-220b-64gb`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y rendimiento**: 83,4 tok/s de decodificación agregada, 110,2 tok/s de pico estructurado, 2.081,6 tok/s de prefill a 16K, CPU Ryzen 9 9950X3D con 64 GB DDR5.

## Comparativa con modelos similares

| Modelo o pack | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-220B-STQ-2.25-64GB | 220B totales / 12B activos | no disponible (prefill a 16K medido) | Top-1 80,40 %, KLD 0,4030, 83,4 tok/s | tencent-hy-license | Hugging Face, 117,4 GB, formato `.basalt` |
| Hy4.1-Flash-Sushi-STQ-2.25bpw (beamster) | 220B totales / 12B activos | no disponible | mismo esquema STQ PAIR1 W16 de origen | licencia heredada de Tencent | Hugging Face, pack de origen de los expertos |
| Pack NVFP4 de 41 capas | 220B totales / 12B activos | no disponible | Top-1 85,97 %, KLD 0,2273, requiere 128 GB de RAM | licencia heredada de Tencent | requiere 86,4 GiB de RAM+VRAM |
| STQ-Trellis 3,000 bpw | 220B totales / 12B activos | no disponible | Top-1 83,79 %, KLD 0,2897, requiere 96 GB de RAM | licencia heredada de Tencent | pack alternativo de mayor tamaño |

## Limitaciones y advertencias

- Es una cuantización agresiva de 2,25 bpw medio: pierde un 19,6 % de coincidencia Top-1 frente al BF16 y eleva la perplejidad de WikiText-2 de 31,74 a 36,80 (1,159x), con un p99 de KLD de 5,60 que indica colas de degradación en algunos tokens.
- El modelo base es de Tencent y la licencia `tencent-hy-license` (Tencent Hy License Version 1.0) impone condiciones propias; deben revisarse los términos comerciales antes de usarlo en producción. El pack no añade permisos adicionales.
- Los idiomas documentados son inglés y chino, más una etiqueta multilingüe genérica; no hay evaluación publicada en castellano.
- Los resultados de benchmarks proceden del autor del pack, con 20 preguntas por suite en GPQA-Diamond, AIME 2026 y LiveCodeBench v6, tamaños de muestra pequeños que amplían el margen de error.
- La tabla Engram ocupa 59 GiB en SSD y se consulta en tiempo de ejecución: un almacenamiento lento degradará el prefill y la latencia. El pack exige un esquema de doble disco o de gran capacidad para separar pesos y Engram.
- El soporte depende de un motor comunitario (Nest-LLM / Basalt v2) y no de un stack estándar como vLLM o llama.cpp, lo que amplía el riesgo de mantenimiento.
- No se documentan evaluaciones de sesgos, seguridad, alucinación en dominios abiertos ni comportamiento en tool calling.
- La rama estable del repositorio depende de la versión v0.11 de Basalt y de la disposición `experts.layout` v8; cambios de versión pueden romper la compatibilidad del pack.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ouroborosofficial/Hy4.1-flash-220B-STQ-2.25-64GB
- Motor y receta Nest-LLM: https://github.com/ouroborosofficial/Nest-LLM/tree/recipe/hy4.1-flash-220b-64gb
- Script de conversión STQ: https://github.com/ouroborosofficial/Nest-LLM/blob/main/tools/convert/hy4flash_stq_pack.py
- Origen de los expertos cuantizados: https://huggingface.co/beamster/Hy4.1-Flash-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Informe de degradación citado en la model card: `HY41_STQ225_DEGRADATION_REPORT.md`
