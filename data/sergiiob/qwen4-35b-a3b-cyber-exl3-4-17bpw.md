# SergiioB/Qwen4-35B-A3B-Cyber-EXL3-4.17bpw

## Resumen

Qwen4-35B-A3B-Cyber-EXL3-4.17bpw es una cuantizacion EXL3 de 4,17 bits por peso (codebook `mul1`) del modelo especializado en ciberseguridad `sergiogmn/Qwen4-35B-A3B-Cyber`, a su vez derivado del modelo base MoE `Qwen/Qwen4-35B-A3B`. La cuantizacion la publica el usuario SergiioB y esta orientada a ejecucion nativa en GPUs Intel Arc Battlemage (B570, B580, Pro B50, Pro B60, Pro B65 y Pro B70) mediante el motor `xe-serve` (v0.15.0 o superior), con kernels EXL3 `mul1` sin conversion previa.

El checkpoint conserva la arquitectura `qwen4_moe` (`Qwen4MoeForConditionalGeneration`) e incluye decoder, cabeza MTP y encoder de vision. El peso combinado de decoder, MTP y vision ocupa 19,39 GiB (31.923 tensores EXL3 de 17,48 GiB, 224 tensores BF16 de 1,15 GiB y 756 tensores FP16 de 0,75 GiB), a los que se suma una tabla PLE n-gram de 20,8 GB en `ngram_embedding.safetensors` alojada en host o NVMe. La cuantizacion usa 5 bpw para la cabeza, 8 bpw para la tabla PLE n-gram y 6 bpw para el encoder de vision, con calibracion de 125 x 4096.

Su relevancia radica en que demuestra inferencia local de un MoE de 35B parametros totales en hardware consumer Intel Arc con velocidades medidas de 106,2 tok/s en modo EXL3 plano y 140,9 tok/s con el drafter especulativo `Glimpse-Qwen4-35B-A3B` (`--dflash-k 7`), con paridad codiciosa verificada (`ndiff = 0`) frente al modelo sin drafter. La licencia es Apache-2.0, heredada del modelo base y del modelo intermedio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_moe` (`Qwen4MoeForConditionalGeneration`), MoE multimodal con cabeza MTP |
| Parametros totales | 35B (segun nomenclatura del modelo base); parametros de pesos completos en metadatos del Hub: 10.408.877.696 |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | Hasta 262.144 tokens (`--max-seq 262144` en el ejemplo de despliegue) |
| Tipos de cuantizacion | EXL3 4,17 bpw (`mul1`, `format_version 1.7.4`, `had_block 128`); cabeza a 5 bpw; tabla PLE n-gram a 8 bpw; encoder de vision a 6 bpw; calibracion 125 x 4096 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | EXL3 (safetensors) + `ngram_embedding.safetensors` (tabla PLE, 20,8 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `qwen4_moe` (`Qwen4MoeForConditionalGeneration`), un transformer de mezcla de expertos multimodal con cabeza de prediccion multi-token (MTP) y encoder de vision. El checkpoint cuantizado incluye los pesos del decoder, la cabeza MTP y el encoder de vision, ademas de una tabla PLE n-gram externa que actua como memoria de n-gramas para el mecanismo PLE del modelo. La cuantizacion se realizo con ExLlamaV3 y emplea un codebook `mul1` con bloques Hadamard de 128 elementos, con precisiones diferenciadas por componente: 4,17 bpw globales en el decoder, 5 bpw en la cabeza, 8 bpw en la tabla PLE n-gram y 6 bpw en el encoder de vision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de especializacion en ciberseguridad ni si hubo fases de RLHF o DPO en el modelo base o en el modelo intermedio `Qwen4-35B-A3B-Cyber`. La innovacion tecnica destacable de esta publicacion es la cuantizacion EXL3 `mul1` optimizada para kernels nativos en Intel Arc Battlemage sin conversion de formato, junto con la compatibilidad con un drafter especulativo (`Glimpse-Qwen4-35B-A3B`) que acelera la decodificacion un 32,6% en prompts de ciberseguridad manteniendo paridad codiciosa.

## Capacidades

- Generacion de texto y razonamiento, con salida coherente verificada en prompts de razonamiento y codigo bajo muestreo real (`T=1.0`, `top_p=0.95`, `top_k=20`).
- Especializacion en ciberseguridad heredada de `sergiogmn/Qwen4-35B-A3B-Cyber`.
- Capacidades multimodales mediante el encoder de vision incluido (cuantizado a 6 bpw); en la verificacion publicada se desactivo con `--no-vision`.
- Prediccion multi-token (MTP) integrada en la arquitectura, aprovechable por el motor de inferencia.
- Decodificacion especulativa con el drafter `SergiioB/Glimpse-Qwen4-35B-A3B` (`--dflash-k 7`), con paridad sin perdida (`ndiff = 0` en 96 tokens en modo codicioso).
- Contexto largo de hasta 262.144 tokens con cuantizacion de KV en INT8 (`--kv-quant int8`).
- Compatibilidad con cualquier tabla PLE de tres niveles de `Qwen4-35B-A3B` (LM4 de 9,54 GiB, INT8 de 19,37 GiB o BF16 de 38,15 GiB).
- Soporte de tool calling, function calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de codigo y configuraciones con fines defensivos: el modelo puede revisar repositorios, scripts de despliegue y ficheros de infraestructura en busca de vulnerabilidades, aprovechando su especializacion en ciberseguridad y su ventana de hasta 262.144 tokens para procesar ficheros o conjuntos de ficheros grandes en una sola pasada.
- Asistencia en respuesta a incidentes: con decodificacion a 106-141 tok/s en una unica Intel Arc Pro B70, es viable generar resumenes de logs, hipotesis de compromiso y pasos de contencion en tiempo casi interactivo sin depender de la nube.
- Triaje de alertas SOC en local: el modelo puede clasificar y explicar alertas de seguridad manteniendo los datos dentro de la infraestructura del cliente, lo que resulta adecuado para entornos con requisitos de confidencialidad estrictos.
- Generacion de reglas de deteccion y firmas: puede redactar reglas de IDS/IPS, expresiones YARA o consultas de SIEM a partir de descripciones de amenazas, con la ventaja de ejecutarse en GPUs consumer Intel Arc B570/B580 de bajo coste.
- Formacion y concienciacion: generacion de escenarios de phishing simulado, explicaciones de tecnicas de ataque y material didactico de seguridad, ejecutado en un equipo de escritorio con una Arc Pro B50 o B60.
- Desarrollo de herramientas de seguridad con contexto largo: el modelo puede razonar sobre documentacion extensa de protocolos, RFC y codigo fuente simultaneamente gracias a la ventana de 262.144 tokens y al soporte de cuantizacion INT8 del KV cache.
- Inferencia en estaciones de trabajo sin GPU NVIDIA: el soporte nativo en `xe-serve` sobre Battlemage permite desplegar un MoE de 35B en entornos con hardware Intel, escenario no cubierto por la mayoria de cuantizaciones GGUF/AWQ orientadas a CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento publicados son mediciones de inferencia en una Intel Arc Pro B70 con `xe-serve`, `--kv-quant int8` y `--no-vision`, bajo muestreo `T=1.0, top_p=0.95, top_k=20`:

| Configuracion | Throughput | Notas |
|---|---|---|
| EXL3 plano | 106,2 tok/s (rango 105,4-107,2) | Salida coherente en razonamiento y codigo |
| EXL3 + Glimpse (`--dflash-k 7`) | 140,9 tok/s (rango 129,0-155,3) | +32,6% en prompts de ciberseguridad |
| Paridad codiciosa (`--greedy`) | ndiff = 0 | 0 diferencias en 96 tokens frente a EXL3 plano |

## Requisitos de hardware

- VRAM estimada para inferencia: 19,39 GiB para decoder, MTP y encoder de vision en EXL3 4,17 bpw, mas el KV cache (cuantizable a INT8). La tabla PLE n-gram de 20,8 GB reside en host o NVMe, no en VRAM.
- GPU recomendadas: Intel Arc Battlemage B570, B580, Pro B50, Pro B60, Pro B65 y Pro B70, con `xe-serve` v0.15.0 o superior y kernels EXL3 `mul1` nativos.
- Cabe en GPU consumer: si, en Intel Arc B570/B580 y en las Arc Pro de la misma generacion, siempre que la VRAM disponible cubra los ~19,4 GiB del checkpoint mas el KV cache. No hay datos de despliegue en GPUs NVIDIA o AMD en la informacion proporcionada.
- Opciones de despliegue: `xe-serve` (Linux nativo, Intel Arc Battlemage) es el motor soportado y verificado; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: 106,2 tok/s en EXL3 plano y 140,9 tok/s con el drafter Glimpse en una Arc Pro B70; no se publican latencias de primer token ni throughput en otras GPUs.
- Almacenamiento: el repositorio ocupa 41,7 GB, incluyendo el checkpoint EXL3 y la tabla PLE n-gram de 20,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-EXL3-4.17bpw (este) | 35B (MoE) | 262.144 tokens | EXL3 4,17 bpw, `mul1` | Apache-2.0 | Optimizado para Intel Arc Battlemage con `xe-serve`; 106-141 tok/s en Arc Pro B70 |
| sergiogmn/Qwen4-35B-A3B-Cyber | 35B (MoE) | No disponible | Pesos sin cuantizar del modelo intermedio | Apache-2.0 (heredada) | Modelo fuente de la cuantizacion; especializado en ciberseguridad |
| Qwen/Qwen4-35B-A3B | 35B (MoE) | No disponible | Pesos originales | Apache-2.0 | Modelo base generalista del que deriva la variante Cyber |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada, por lo que no es posible establecer comparaciones de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad ni alucinacion para este checkpoint ni para el modelo intermedio especializado en ciberseguridad.
- El modelo esta especializado en ciberseguridad; su comportamiento en dominios generales puede diferir del modelo base `Qwen4-35B-A3B` y no ha sido medido.
- La cuantizacion a 4,17 bpw introduce perdida de precision frente a los pesos originales; aunque la paridad codiciosa con el drafter es exacta (`ndiff = 0`), no se ha comparado la calidad frente al modelo sin cuantizar.
- El despliegue verificado se limita a Intel Arc Battlemage con `xe-serve` en Linux; no hay soporte documentado para CUDA, ROCm ni otros motores de inferencia.
- La tabla PLE n-gram de 20,8 GB debe residir en host o NVMe, lo que exige almacenamiento rapido y suficiente RAM para evitar cuellos de botella.
- El contexto de 262.144 tokens se verifico con KV cache en INT8; el impacto en calidad de la cuantizacion del KV cache no esta documentado.
- Aunque la licencia es Apache-2.0, el uso del modelo en tareas ofensivas de ciberseguridad puede estar sujeto a normativa local; el autor no documenta restricciones adicionales de uso.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-Cyber-EXL3-4.17bpw
- Modelo intermedio (Cyber): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia `xe-serve`: https://github.com/SergiioB/xe-serve
- Drafter especulativo Glimpse: https://huggingface.co/SergiioB/Glimpse-Qwen4-35B-A3B
- ExLlamaV3 (herramienta de cuantizacion): https://github.com/turboderp-org/exllamav3
