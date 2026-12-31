# ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-DeepSeek-V4.1-Flash-1214-NVFP4-12x32GB-PP3xTP4

## Resumen

V100-MegaSpeed-Honeypot-V-12 es un paquete de pesos derivado (cuantizado y troceado) de DeepSeek-V4.1-Flash-1214, un modelo MoE de DeepSeek, preparado por Nick Mermiges (PLI Labs / ProprietaryLegal) para ejecutarse en doce GPU NVIDIA V100-SXM2 de 32 GB organizadas en tres placas NVLink de cuatro tarjetas, con un reparto pipeline-parallel 3 x tensor-parallel 4 (PP3xTP4). El paquete no es un checkpoint general: los ficheros están cortados para tres etapas de pipeline y cuatro tarjetas, con los 15.360 expertos enrutados en MXFP4 (conservando los valores exactos del origen NVFP4), y solo los consume el motor propio V100 Megaspeed Honeypot Engine (antes 1Cat-vLLM).

Su relevancia es práctica: permite servir un modelo MoE de DeepSeek en hardware Volta (SM70), arquitectura que no soporta nativamente los formatos NVFP4/MXFP4 de las GPU modernas, mediante kernels propios, y con decodificación especulativa (drafter DSpark) para acelerar la generación. El autor publica mediciones del 29 de diciembre de 2026 a 128K de contexto: 15.239 tokens/s de lectura y 360 tokens/s escribiendo código en un chat, o 916 tokens/s con tres chats simultáneos.

El repositorio ocupa 414,8 GB y agrupa expertos por capas y tarjeta, tablas Engram, un `dense.gguf` con el resto de pesos y un drafter separado. La conversión se puede reproducir desde el checkpoint original de 429 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de DeepSeek-V4.1-Flash-1214); expertos enrutados en MXFP4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE; expertos enrutados: 15.360) |
| Longitud de contexto | 128K tokens (mediciones publicadas a 128K) |
| Tipos de cuantizacion | MXFP4 para expertos enrutados (valores exactos del origen NVFP4); `dense.gguf` con el resto de pesos; drafter en safetensors |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `experts/*.bin` (formato propio por capa y tarjeta), `engram.bin`, `dense.gguf`, `drafter/` en safetensors, `base/` con configuracion y tokenizer |

| Parametro adicional | Valor |
|---|---|
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Reparto de paralelismo | PP3 x TP4 (12 tarjetas, 3 placas NVLink de 4) |
| Tamano del repo | 414,8 GB |
| Descargas | 5.120 |
| Fecha de creacion | 2026-12-25 |
| Ultima actualizacion | 2026-12-30 |
| Nombre anterior | Volta 12X AmPLIfy (hasta el 28 de diciembre de 2026) |

## Arquitectura y entrenamiento

El paquete hereda la arquitectura MoE de DeepSeek-V4.1-Flash-1214, con 40 capas y 15.360 expertos enrutados, mas expertos compartidos, atencion, routers, embedding y cabeza de salida. La particularidad es el formateo del peso: cada capa se reparte en cuatro ficheros (uno por tarjeta de la etapa de pipeline), con `experts/L00-r0-hot.bin` a `L39-r3-hot.bin` (160 ficheros de 1,80 GB cada uno) y ficheros `cold` vacios reservados para builds que mantengan expertos en memoria host. Los expertos estan en MXFP4 y conservan los valores exactos del checkpoint NVFP4 de origen. Ademas incluye dos tablas Engram (capas 1 y 14, 110,6 GB en total), `dense.gguf` con el resto de pesos (7,47 GB) y un drafter DSpark de 7,93 GB para decodificacion especulativa.

No se dispone de datos del entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) en la informacion proporcionada. Tampoco se detallan innovaciones internas del modelo base distintas del MoE. Lo especifico de esta publicacion es la ingenieria de cuantizacion y troceado: kernels propios para Volta, conversion a MXFP4 desde NVFP4 y un drafter asociado para acelerar la generacion. La vision tower no esta incluida, por lo que el modelo habilitado en este paquete es exclusivamente de texto.

## Capacidades

- Generacion de texto en ingles con ventana de 128K tokens.
- Razonamiento y escritura de codigo: el autor reporta generacion de codigo a 360 tokens/s (un chat) y 916 tokens/s (tres chats simultaneos).
- Decodificacion especulativa mediante un drafter DSpark incluido en el paquete.
- Ejecucion de un MoE de gran tamano en GPU Volta (SM70) gracias a kernels propios y cuantizacion MXFP4 de expertos.
- Procesamiento de contexto largo: el motor lee `engram.bin` mientras responde, con mediciones a 128K.
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponibles en la informacion proporcionada (el paquete es solo texto).
- Multilingue: la model card solo declara ingles (`en`).

## Casos de uso

- Servicio de generacion de codigo sobre infraestructura Volta existente: un cluster con doce V100-SXM2 ya instaladas puede ejecutar este MoE con decodificacion especulativa, alcanzando 360-916 tokens/s segun concurrencia, sin migrar a A100/H100.
- Asistentes en contexto largo (hasta 128K tokens): analisis de documentos extensos o repositorios completos en una sola ventana, con lectura rapida de contexto (15.239 tokens/s segun mediciones del autor).
- Reutilizacion de plantas de servidor con GPU de 32 GB: el paquete esta troceado para PP3xTP4 sobre tres placas NVLink de cuatro tarjetas, por lo que encaja en nodos ya cableados de esa forma.
- Evaluacion y reproducibilidad de cuantizacion NVFP4 a MXFP4: el paquete permite medir el efecto de conservar los valores exactos de NVFP4 en MXFP4 sobre un MoE real, con `SHA256SUMS` por fichero y generacion reproducible desde el checkpoint original.
- Comparativas de rendimiento en inferencia de MoE: puede usarse como exponente de throughput en hardware antiguo frente a alternativas en Ampere/Hopper, con cifras publicadas a 128K de contexto.
- Pruebas de decodificacion especulativa: el drafter DSpark (7,93 GB) permite estudiar la ganancia de throughput con distintos drafter y configuraciones de concurrencia en un modelo MoE.
- Entornos de investigacion con presupuesto de hardware fijo: permite trabajar con un MoE de DeepSeek sin adquirir GPU con soporte nativo FP4, siempre que se disponga de las doce V100-SXM2 y Ubuntu 24.04.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Solo hay cifras de rendimiento de inferencia publicadas por el autor el 29 de diciembre de 2026, a 128K de contexto:

| Metrica | Valor |
|---|---|
| Lectura de contexto | 15.239 tokens/s |
| Generacion de codigo, 1 chat | 360 tokens/s |
| Generacion de codigo, 3 chats simultaneos | 916 tokens/s |
| Hardware de las mediciones | 12 x V100-SXM2 32 GB, PP3xTP4 |

## Requisitos de hardware

- 12 GPU NVIDIA V100-SXM2 de 32 GB, en tres placas NVLink de cuatro tarjetas (reparto PP3xTP4). El motor tambien se ha probado en 4 y 8 tarjetas, segun el autor.
- Sistema operativo: Ubuntu 24.04.
- Espacio en disco: aproximadamente 450 GB para el motor y el modelo convertido; el paquete de pesos ocupa 415 GB. Para construir desde el checkpoint original de DeepSeek se necesitan 1,1 TB de disco y una descarga de 510 GB.
- Almacenamiento NVMe rapido recomendado: el servidor lee `engram.bin` mientras responde, y `MODEL_DIR` puede redirigirse a NVMe rapido mediante `config/settings.env`.
- No cabe en GPU de consumo: la arquitectura esta disenada para un nodo de 12 x V100 32 GB; no hay estimacion de VRAM para configuraciones de una o varias RTX.
- Opciones de despliegue: exclusivamente mediante el motor V100 Megaspeed Honeypot Engine (versiones 1Cat-vLLM) mediante `scripts/install.sh` o `scripts/start.sh`. La model card indica explicitamente que Transformers, llama.cpp, Ollama, LM Studio y un vLLM convencional no pueden cargar estos ficheros; `dense.gguf` nombra los expertos enrutados pero no contiene sus pesos.
- Throughput estimado: ver la tabla de rendimiento (15.239 tokens/s de lectura; 360-916 tokens/s de generacion de codigo).

## Comparativa con modelos similares

| Modelo | Relacion | Formato | Hardware | Licencia | Notas |
|---|---|---|---|---|---|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Checkpoint original | safetensors (48 shards) | Segun configuracion de DeepSeek | no disponible en la informacion proporcionada | Es la fuente; el paquete V-12 es una cuantizacion/troceado para V100 |
| LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4 | Cuantizacion NVFP4 del mismo base | NVFP4 | GPU con soporte NVFP4 | no disponible en la informacion proporcionada | Alternativa recomendada por el autor para otra maquina |
| V100-MegaSpeed-Honeypot-V-12 (este) | Cuantizacion MXFP4 + troceado | `experts/*.bin`, `dense.gguf`, `engram.bin` | 12 x V100-SXM2 32 GB, PP3xTP4 | MIT | Solo con el motor propio; texto unicamente |

No se dispone de parametros totales ni activos de los modelos comparados, ni de resultados de calidad para comparar rendimiento.

## Limitaciones y advertencias

- No es un checkpoint general: solo lo carga el motor V100 Megaspeed Honeypot Engine (y su version 1Cat-vLLM). Transformers, llama.cpp, Ollama, LM Studio y vLLM estandar no pueden usar estos ficheros.
- `dense.gguf` no contiene los pesos de los expertos enrutados; no sirve como GGUF independiente.
- El motor actual (version 4) acepta solo texto para DeepSeek; la vision tower del modelo base no esta incluida.
- Los pesos estan troceados para PP3xTP4 (tres etapas de pipeline y cuatro tarjetas); otro reparto de tarjetas no funciona sin reconvertir.
- Idioma declarado: solo ingles (`en`), lo que limita el uso multilingue.
- No hay datos de calidad (benchmarks) ni de sesgos en la informacion disponible; riesgo de alucinacion no cuantificado.
- Requiere coincidencia estricta de hardware: doce V100-SXM2 de 32 GB y Ubuntu 24.04; ademas, ~450 GB de disco y NVMe rapido para las tablas Engram.
- La licencia del paquete es MIT, pero no se indica la licencia del modelo base; el uso comercial de los pesos derivados puede depender de los terminos de DeepSeek.
- Las mediciones de latencia y throughput son del autor y no han sido verificadas de forma independiente.
- La distribucion de expertos usa `even-counts.npz`, una tabla de unos, por lo que no hay ranking de expertos por uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-DeepSeek-V4.1-Flash-1214-NVFP4-12x32GB-PP3xTP4
- Repositorio del paquete (instalacion y velocidad): https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-DeepSeek-V4.1-Flash-1214-NVFP4-12x32GB-PP3xTP4
- Motor V100 Megaspeed Honeypot: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-Engine
- Sitio del autor: https://proprietarylegal.ai y https://proprietarylegal.ai/labs.html
- Checkpoint original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion NVFP4 alternativa: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
