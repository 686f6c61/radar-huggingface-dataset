# yunsooJ/Qwen4-35B-A3B-SC117-GSQ-RCO-QB2

## Resumen

Qwen4-35B-A3B-SC117-GSQ-RCO-QB2 es un paquete de despliegue autocontenido publicado por el usuario yunsooJ que empaqueta una variante del modelo Qwen4-35B-A3B de Alibaba (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos) en formato cuantizado IQ3_XXS, combinada con un LoRA de correccion multilingue y un drafter de decodificacion especulativa. El paquete no contiene pesos: es una imagen OCI con un runtime HTTP que descarga los checkpoints desde Hugging Face y los convierte una sola vez a un formato propio para hardware Tenstorrent.

El interes tecnico del artefacto no reside en el modelo base, sino en la ingenieria de despliegue sobre aceleradores Tenstorrent Blackhole (dos placas P300c, cuatro ASIC, 480 nucleos Tensix y 128 GB de GDDR6). La model card documenta optimizaciones concretas de prefill para contexto de un millon de tokens (de 228,99 s a 63,09 s), cache de estado de prefijo en DDR5 y NVMe del host, y un modo de batch concurrente de dos ranuras con 512K tokens de KV por ranura.

Es relevante para investigadores que evaluen inferencia de modelos MoE grandes sobre silicio no convencional (no NVIDIA), y para quienes necesiten servir contexto ultralargo con latencia de reanudacion baja. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); runtime Tenstorrent tt-lab v5.1 |
| Parametros totales | 35.000 millones (heredado del modelo base) |
| Parametros activos | 3.000 millones (heredado del modelo base) |
| Longitud de contexto | 512K por ranura, 1M total con batch = 2; prefill verificado a 1.048.000 tokens |
| Tipos de cuantizacion | IQ3_XXS (GGUF, via llama.cpp); expertos empaquetados en BFP4C de 4 offsets para Blackhole |
| Idiomas soportados | no disponible (la model card menciona correccion de filtraciones en coreano y chino tradicional) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF cuantizado como origen; conversion a formato propietario Tenstorrent en `/weight-cache` (imagen OCI sin pesos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35.000 millones de parametros totales y 3.000 millones activos por token. Sobre esa base, este paquete aplica una cadena de derivaciones: primero una version "abliterated" publicada por SC117 sobre la cuantizacion GSQ-RCO de ISTA-DASLab, despues un LoRA de correccion multilingue de rango 37 (LPFchan, Global v3.2) fusionado en FP32 antes de redondear a BF16, y finalmente un drafter DFlash2 de RadixArk para decodificacion especulativa. No se documentan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

La innovacion tecnica esta en el runtime. El conversor usa el dequantizador C oficial de llama.cpp (`libggml_dequant.so`) para los 471 tensores densos, con una inversion de ejes en las cabezas V del mecanismo GDN y una comprobacion de similitud coseno minima de 0,9936, y empaqueta los 40x256 expertos enrutados en BFP4C. El prefill a 1M se acelera con un `strip_max` SFPU que salta 16 bloques, un min-heap binario de 512 elementos y chunking balanceado de 120x4 (`--pf-chunk 7680`), con verificacion termica de DVFS a 1300 MHz (maximo 49,8 C sobre 3,14 millones de tokens consecutivos). El cache de estado de prefijo deduplica 11,31 GiB y usa DMA PCIe fijado de 64 MiB.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de contexto ultralargo: hasta 512K tokens por ranura y 1M agregados con batch de dos.
- Decodificacion especulativa mediante el drafter DFlash2, con anillos de contexto independientes por ranura.
- Servicio HTTP concurrente con streaming, tanto en modo greedy como con muestreo (temperatura mayor que cero).
- Prefill segmentado e intercalado entre ranuras para atender peticiones largas sin bloquear la otra.
- Correccion multilingue aplicada via LoRA: la model card reporta ausencia de filtracion de hanzi y chino simplificado en salidas en coreano y chino tradicional.
- Razonamiento matematico basico: la model card reporta 99/100 en GSM8K tras la fusion del LoRA.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 512K tokens por ranura se puede cargar un arbol de codigo extenso en una sola peticion y hacer preguntas sobre el conjunto, aprovechando el prefill acelerado a 1M (63 s en modo LoFi).
- Asistentes con memoria de sesion larga: el cache de estado de prefijo en DDR5 y NVMe permite reanudar una conversacion de 1M tokens en 3,39 s (acierto en RAM) o 6,35 s (reinicio en frio desde NVMe), adecuado para agentes que retoman tareas tras pausas.
- Procesamiento por lotes de documentos legales o cientificos: el modo batch = 2 con KV de 512K por ranura permite atender dos flujos documentales independientes en paralelo sobre el mismo par de placas P300c.
- Evaluacion de modelos MoE sobre hardware no NVIDIA: el paquete sirve como referencia reproducible para medir throughput de prefill y decode en Blackhole frente a alternativas CUDA.
- Generacion multilingue en coreano y chino tradicional: el LoRA v3.2 corrige la filtracion de caracteres simplificados, util para productos dirigidos a esos mercados.
- Servicio de inferencia interno con requisitos de soberania de hardware: al ejecutarse en un contenedor OCI autocontenido sobre placas Tenstorrent, encaja en entornos que evitan dependencia de GPU NVIDIA.
- Investigacion sobre decodificacion especulativa: el drafter DFlash2 y los anillos de contexto por ranura permiten experimentar con estrategias de aceleracion sin copia de KV.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son mediciones de ingenieria del runtime, no benchmarks academicos estandar:

| Metrica | Valor reportado |
|---|---|
| Prefill a 1.048.000 tokens (LoFi F7) | 63,09 s / 16.732 tok/s |
| Prefill a 1.048.000 tokens (HiFi2 F5) | 88,75 s / 11.869 tok/s |
| Mejora de prefill tras optimizacion | 228,99 s a 63,09 s (3,63x) |
| Reduccion de `sync_bar` | 43,85 s a 2,57 s (17,1x, Top-512 bit-exacto) |
| Restauracion de estado 1M desde RAM | 3,39 s |
| Restauracion de estado 1M desde NVMe en frio | 6,35 s |
| Save Device a Host por PCIe | 171,5 s a 3,80 s (45x) |
| GSM8K tras fusion del LoRA | 99/100 |
| Conmutacion de ranura en batch = 2 | menos de 0,5 ms, sin copia de KV |
| Ocupacion KV por canal | 3.153 / 4.080 MiB por canal |
| Conversion inicial de pesos | aproximadamente 110 s |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent QuietBox 2, configuracion p300x2 (2x P300c, 4 ASIC Blackhole, 480 nucleos Tensix, 128 GB GDDR6). No es ejecutable en GPU convencional sin reconvertir los pesos.
- Memoria del host: 256 GB DDR5 recomendados para el cache de estado de prefijo de 1M (11,31 GiB deduplicados) y almacenamiento NVMe para el cache en frio.
- VRAM estimada en GPU equivalente: no disponible; el paquete esta atado al runtime tt-lab y al formato BFP4C de Blackhole.
- GPU recomendadas: no aplica; el artefacto no soporta CUDA.
- Despliegue: contenedor OCI `kind: http-server` sobre Ubuntu 24.04, empaquetado con tt-model-manager 0.1.0 (esquema de manifiesto 5.1). No se mencionan vLLM, llama.cpp como servidor, Ollama ni TGI para este paquete.
- Throughput: 16.732 tok/s en prefill LoFi y 11.869 tok/s en HiFi2 a contexto de 1M; latencia de decode no disponible.
- Los pesos no van incluidos en la imagen: se descargan a `HF_HOME` y se convierten a `/weight-cache`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SC117-GSQ-RCO-QB2 | 35B totales / 3B activos | 512K por ranura, 1M agregado | Apache-2.0 | Tenstorrent p300x2 | Paquete de despliegue con LoRA y drafter; sin benchmarks academicos publicados |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache-2.0 | GPU convencional | Modelo base sin cuantizar ni modificar |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | CPU/GPU via llama.cpp | Variante abliterated en GGUF IQ3_XXS, origen de los pesos |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | CPU/GPU via llama.cpp | Cuantizacion GSQ-RCO upstream |

No se dispone de datos de rendimiento comparables entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no incluye pesos: requiere acceso a los repositorios upstream y una conversion inicial de aproximadamente 110 s antes del primer arranque.
- Dependencia total del runtime tt-lab y del hardware Tenstorrent Blackhole; no es portable a GPU NVIDIA, AMD ni CPU.
- La variante "abliterated" elimina mecanismos de rechazo del modelo base, lo que puede aumentar la probabilidad de generar contenido danino o no filtrado; no es adecuada para exposicion directa a usuarios finales sin moderacion.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- Los idiomas soportados no estan declarados formalmente; la correccion multilingue se limita a lo reportado para coreano y chino tradicional.
- El rendimiento de prefill reportado depende de ajustes termicos y de DVFS especificos (1300 MHz, 49,8 C); en condiciones ambientales distintas puede degradarse.
- El estado del artefacto es experimental: cero descargas y cero likes en el momento de la consulta, creado y actualizado el mismo dia, sin validacion externa.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificar las licencias de cada componente upstream (todas declaradas Apache-2.0, salvo el dequantizador llama.cpp, MIT).
- No hay soporte documentado de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agenticos sin capa adicional.

## Enlaces

- Repositorio del paquete: https://huggingface.co/yunsooJ/Qwen4-35B-A3B-SC117-GSQ-RCO-QB2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos abliterated GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Cuantizacion GSQ-RCO upstream: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Port de Qwen4 a tt-lab: https://huggingface.co/changh95/Qwen4-35B-A3B-p300x2
- Runtime tt-lab: https://github.com/tenstorrent/tt-lab
- Dequantizadores GGML: https://github.com/ggml-org/llama.cpp
- Especificacion de empaquetado: https://github.com/tenstorrent/tt-model-manager
