# yash456k/Muse-Glimmer-1.5-30B-EXL3-1.93bpw-Basalt

## Resumen

Muse-Glimmer-1.5-30B-EXL3-1.93bpw-Basalt es un paquete de inferencia empaquetado en un único archivo `.basalt` que combina una cuantización EXL3 de 1,93 bits por peso del modelo denso Muse-Glimmer 1.5 30B de meta-models con un asistente de decodificación especulativa DFlash-2 de 5 capas y 439 MiB en precisión mixta. Lo publica el usuario `yash456k` y está pensado para ejecutarse en GPUs de la serie RTX 40 con 8 GB de VRAM y 16 GB de RAM del sistema (arquitectura `sm_89`).

El problema que resuelve es la ejecución local de un modelo de 30 000 millones de parámetros en hardware de portátil con VRAM muy limitada: mediante cuantización SC-QAD a 1,93 bpw, residencia del KV en host y detección especulativa, el pack reduce el espacio de trabajo en GPU a unos 429,6 MiB de staging por PCIe en contexto de 4K y mantiene un pico de RSS del motor de aproximadamente 1,33 GiB sin streaming de pesos desde SSD. Según las cifras del autor, alcanza 98,9 tok/s en tareas de código nuevas (4K) y 39,3 tok/s en chat plano con decodificación codiciosa exacta sobre una RTX 4060 Laptop de 8 GB.

Es relevante ahora porque demuestra que un modelo denso de 30B puede correr en un portátil de 8 GB con latencia interactiva aceptable y contexto largo (hasta 256K en pruebas de Needle-in-a-Haystack), sin requerir 32 GB de RAM ni paginación en frío de expertos desde disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer 1.5 30B) con asistente de decodificación especulativa DFlash-2 de 5 capas |
| Parametros totales | 30B (modelo base, denso); asistente DFlash-2: 439 MiB en precisión mixta |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K probado en Needle-in-a-Haystack (contexto máximo de la ejecución base 4K; KV en host para 131072+ y 256K) |
| Tipos de cuantizacion | EXL3 a 1,93 bpw (SC-QAD); KV int8 o nvfp4-int8; opción de prompt int8 (con pérdida); asistente en 5 capas de precisión mixta Win8GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (archivo único de 10.373.695.100 bytes / 9,661 GiB); tabla de embeddings BF16 en disco, mmap en RAM de host |

Datos adicionales verificados en la model card: 712 tensores y 7 sumas de comprobación de secciones coinciden con los checkpoints origen de Hugging Face (`tools/convert/convert.py --verify`). Tamaño del repositorio: 10,4 GB.

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer 1.5 30B, un transformer denso de 30.000 millones de parámetros. El pack no entrena un modelo nuevo: aplica una cuantización EXL3 de 1,93 bits por peso mediante el método SC-QAD y le acopla un asistente DFlash-2 de 5 capas en precisión mixta que actúa como modelo borrador para decodificación especulativa, con `--spec 16` (hasta 16 tokens especulados por paso). El motor Basalt-Ada verifica de forma codiciosa exacta los tokens propuestos, y el autor reporta que las salidas coinciden bit a bit con el port original `48d8950` a lo largo de 8.782 tokens por pasada (17.564 tokens en dos pasadas) sobre 24 prompts codiciosos de 4K en INT8.

La innovación técnica es el empaquetado y el planificador de memoria: `load_plan.cpp` limita a una sesión de texto activa en los packs EXL3, de modo que más VRAM no se traduce en más usuarios concurrentes sino en menos staging por PCIe y más contexto en tarjeta. La tabla de embeddings BF16 se mantiene mapeada en memoria del host, no en VRAM, y el KV puede residir en host (`--kv-resident host`) con cuantizaciones int8 o nvfp4-int8. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto y chat conversacional en contexto corto y largo (probado hasta 261.888 tokens de entrada en tarea de recuperación tipo aguja en un pajar).
- Generación de código en Python y edición guiada de archivos y JSONL: HumanEval+ con 151/164 estricto y 159/164 base a 74,8 tok/s en KV int8; 160/164 base a 81,0 tok/s en KV nvfp4.
- Decodificación especulativa con asistente DFlash-2 integrado, con verificación codiciosa exacta.
- Soporte de contexto largo con KV residente en host, necesario para ventanas de 131K y 256K.
- Caché de prompt (`--prompt-cache 1`) para reducir el coste de prefijos repetidos en contexto corto.
- Capacidad de lectura de prompt en int8 con pérdida como opción de aceleración en trozos largos no finales.
- Tool calling, function calling, modo pensamiento, visión, audio y capacidades de agentes multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Autocompletado y generación de código en portátiles de 8 GB: el pack alcanza 98,9 tok/s de media (104,0 de media real, 149,8 pico) en 24 tareas Python nuevas de 4K, con salidas verificadas bit a bit frente al port de referencia, lo que lo hace utilizable como asistente de código interactivo en equipos sin GPU de gama alta.
- Edición guiada de archivos y generación de JSONL: con 191,6 tok/s en edición de archivo y 172,0 tok/s en JSONL (196,9 y 140,2 tok/s en la pasada emparejada de 16K) es adecuado para tareas de transformación estructurada de documentos largos ejecutadas localmente.
- Chat local de un solo usuario: 39,3 tok/s con decodificación codiciosa exacta (40,3 de mediana, 44,4 tok/s en cuatro chats de desarrollo), suficiente para conversación interactiva en un portátil RTX 4060 con 16 GB de RAM.
- Recuperación sobre documentos extensos: con `--kv nvfp4-int8 --kv-resident host` procesa 261.888 tokens de entrada y resuelve exactamente el experimento de Needle-in-a-Haystack, útil para búsqueda y preguntas sobre corpus largos sin subir el modelo a la nube.
- Evaluación y benchmarking de cuantizaciones: el pack es reproducible con hashes SHA-256 y sumas de comprobación de secciones verificadas, lo que permite a investigadores comparar EXL3 a 1,93 bpw frente a otras precisiones en las mismas condiciones de hardware.
- Desarrollo en portátiles con restricción de RAM: con un pico de RSS del motor de aproximadamente 1.359 MiB en la pasada de 16K bajo un límite de proceso WSL de 4,5-5 GiB y cero streaming de pesos desde SSD durante 191 peticiones cronometradas, permite trabajar en máquinas con 16 GB de RAM total.
- Pruebas de CI/local de agentes de código acotados: la ventana especulativa de 16 tokens y la verificación exacta del asistente hacen viable ejecutar suites de pruebas generadas de forma local sobre hardware de consumo, limitadas a una sesión activa por diseño del planificador.

## Benchmarks y rendimiento

Todos los datos siguientes provienen de la model card del autor y se midieron en un HP OMEN 16 con RTX 4060 Laptop de 8 GB (AD107, `sm_89`, ~247 GB/s GDDR6), 16 GB de RAM, Windows 11 con WSL2 Ubuntu, commit `55bcc17`, `--kv int8`, `--spec 16`, `--vram-reserve-mib 64`.

| Carga de trabajo | Port original `48d8950` | Release `55bcc17` | Notas |
|---|---:|---:|---|
| Python nuevo retenido (12 tareas x 2, 4K) | 46,9 tok/s | 98,9 tok/s | Media 104,0; mediana 101,1; 12/24 >= 100; pico 149,8; 1,96x neto (52,1 a 102,0 sin pausas de refrigeración) |
| Python nuevo de desarrollo (4 tareas, 4K) | | 115,5 tok/s | 4/4 >= 100 tok/s; rango 106,5 a 124,7 |
| Edición guiada de archivo / JSONL (4K) | | 191,6 / 172,0 tok/s | 196,9 / 140,2 tok/s en la pasada emparejada de 16K |
| Chat plano, codicioso exacto (12 x 2, 4K) | 13,3 tok/s | 39,3 tok/s | Mediana 40,3; 2,17x neto (19,0 a 41,1 sin pausas); 44,4 tok/s en 4 chats de desarrollo |
| HumanEval+ (164 tareas, 16K) | | 151/164 estricto | 159/164 base a 74,8 tok/s con KV int8; 160/164 base a 81,0 con KV nvfp4 |
| Prefill de 16K (16.128 tokens, `c1c545c`) | | 51,4 s -> 26,2 s | ~314 a ~616 tok/s neto (1,96x sin pausas); misma clave recuperada (765/768 top-1, KL 0,00017) |
| 256K Needle-in-a-Haystack (`ec2fcd1`) | | Exacto | 261.888 tokens de entrada; solo recuperación; tiempos retirados por reloj WSL antiguo y pausas |

Perfil de memoria medido por el autor:

| Métrica | Valor medido |
|---|---|
| Staging de pesos por PCIe (4K INT8) | 429,6 MiB (25 prefijos de down-projection en 2 slots DMA asíncronos; 3,11 ms de espera expuesta en código y 5,14 ms en chat) |
| Staging de pesos por PCIe (16K INT8) | 543 a 555 MiB (otras ejecuciones de 16K: 515 a 562 MiB) |
| RSS pico del proceso del motor | 1.359 MiB (~1,33 GiB) en la pasada emparejada de 16K; ~1.460 MiB en ejecuciones aisladas de 4K |
| Streaming de pesos desde SSD | 0 GB durante peticiones (0,70 GiB leídos en total por el proceso Linux en 191 peticiones cronometradas, solo lookups de embeddings mmap) |

## Requisitos de hardware

- VRAM objetivo del pack: 8 GB en GPUs RTX 40-series (`sm_89`), con reserva de 64 MiB (`--vram-reserve-mib 64`). El archivo en disco es de 9,661 GiB, pero la tabla de embeddings BF16 se mantiene mmap en RAM de host, no en VRAM.
- RAM de sistema: 16 GB es el mínimo recomendado por el autor; el pico de RSS medido del motor es de aproximadamente 1,33 GiB en 16K y unos 1.460 MiB en 4K aislado.
- Contexto largo: con `--kv-resident host` el KV sale de la tarjeta; 131072 y 256K requieren RAM adicional de host. El autor indica que 32 GB de RAM aportan headroom para KV de 256K a 512K y multitarea, no más velocidad de decodificación.
- Otras GPU: no disponible en la información proporcionada (solo se validan tarjetas RTX 40-series de 8 GB como la RTX 4060 Laptop).
- Despliegue: exclusivamente mediante el motor Basalt-Ada (https://github.com/Yash456k/Basalt-Ada, tag `v0.10.0-muse-exl3-8gb`, build con `-DCMAKE_CUDA_ARCHITECTURES=89 -DBASALT_MODELS=museglimmer`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Servidor HTTP incluido: `bin/basalt serve <archivo>.basalt --host 127.0.0.1 --port 8874`, con un único slot activo (`--max-running 1`).
- Latencia y throughput: ver la tabla de benchmarks (98,9 tok/s en código nuevo a 4K, 39,3 tok/s en chat codicioso exacto, prefill de 16K en 26,2 s con `--prompt-int8`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3-1.93bpw-Basalt | 30B denso, EXL3 a 1,93 bpw | Hasta 256K probado | 98,9 tok/s Python 4K; 39,3 tok/s chat; 151/164 HumanEval+ estricto | Apache 2.0 | Pack `.basalt` en Hugging Face; motor Basalt-Ada en GitHub |
| Muse-Glimmer 1.5 30B (base sin cuantizar) | 30B denso | No disponible | No disponible | No disponible (modelo base de meta-models) | Hugging Face (`meta-models/Muse-Glimmer-1.5-30B`) |
| Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw | 30B denso, EXL3 a 1,93 bpw | No disponible | No disponible en esta información | No disponible | Hugging Face (`yash456k`) |
| Qwen4-35B-A3B (MoE disperso) | 35B totales, 3B activos | No disponible | Mayor throughput en chat informal según el autor del pack | No disponible | No disponible en esta información |

El autor señala explícitamente que, en máquinas con 32 GB o más de RAM, los MoE dispersos de 3B activos como Qwen4-35B-A3B superan en throughput de chat informal a este pack, mientras que este destaca en portátiles reales de 8 GB de VRAM y 16 GB de RAM con código de usuario único.

## Limitaciones y advertencias

- Una sola sesión de texto activa: `load_plan.cpp` impone `1` sesión activa en los packs EXL3, por lo que no apto para servicios multiusuario concurrentes.
- Sin datos de idiomas ni de sesgos: la ficha de Hugging Face no declara idiomas soportados ni evaluación de sesgos.
- Cuantización muy agresiva: 1,93 bits por peso con SC-QAD, más KV int8/nvfp4 y opción de prompt int8 con pérdida; el autor documenta KL de 0,00017 y 765/768 top-1 en la prueba de aguja, pero el riesgo de degradación en tareas fuera de las evaluadas no está medido.
- Riesgo de alucinación: no se publican evaluaciones de veracidad ni de calibración; el único benchmark factual es la recuperación tipo needle.
- Licencia: el pack es Apache 2.0 y el modelo base procede de `meta-models/Muse-Glimmer-1.5-30B`, cuya licencia concreta no se detalla en la información proporcionada; conviene verificar la del checkpoint base antes de uso comercial.
- Dependencia de hardware: validado únicamente en RTX 40-series (`sm_89`) de 8 GB con Linux o WSL2; el rendimiento fuera de esa configuración no está documentado.
- Cifras de rendimiento con matices: las cifras de la model card incluyen pausas de refrigeración en las comparativas brutas; los valores netos excluyen dichas pausas. Los tiempos de la prueba de 256K quedaron retirados por problemas de reloj en WSL.
- Repositorio sin despliegue verificado de la comunidad: 0 descargas y 2 likes en el momento de la consulta, creado el 31 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-EXL3-1.93bpw-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pack de destino SC-QAD 1.93 bpw: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw
- Asistente DFlash-2 de 439 MiB: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-assistant-exl3-Win8GB-439MiB
- Motor Basalt-Ada: https://github.com/Yash456k/Basalt-Ada
- Rama del motor específica del pack: https://github.com/Yash456k/Basalt-Ada/blob/muse-exl3-ada/docs/models/museglimmer-exl3.md
- Papeles, blogs y demos adicionales: no disponibles.
