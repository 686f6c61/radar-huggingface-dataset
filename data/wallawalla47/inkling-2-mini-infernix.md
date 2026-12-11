# wallawalla47/Inkling-2-Mini-Infernix

## Resumen

Inkling-2-Mini-Infernix es un artefacto de pesos cuantizados del modelo multimodal Inkling 2 Mini de Thinking Machines, empaquetado por wallawalla47 para el motor de inferencia Infernix, un runtime en C++/CUDA. El objetivo es ejecutar el modelo completo en VRAM dentro de una unica GPU de consumo, en concreto una RTX 5090 de 32 GB, sin recurrir a CPU offloading. El paquete integra en un solo fichero el modelo de texto, el drafter DSpark del checkpoint original, la torre de vision y una tabla de ranking de frecuencias de tokens para decodificacion especulativa.

La relevancia del artefacto es practica: demuestra que un modelo MoE multimodal con expertos cuantizados en NVFP4 y MXFP8 puede caber en 20,8 GB y ejecutarse con precision bit-exacta respecto al checkpoint original, siempre que el hardware sea una GPU Blackwell. La conversion preserva los codigos y escalas de los expertos enrutados sin alteracion y mantiene en BF16/FP32 el resto de tensores (atencion, routers, normas, convoluciones).

El modelo base pertenece a la familia Inkling 2 de Thinking Machines, con arquitectura MoE y capacidades imagen-texto. La licencia del artefacto es Apache 2.0. La model card advierte que tanto la conversion como el motor y buena parte de la documentacion se generaron con asistencia de IA y que se trata de trabajo de aficionado, potencialmente incompleto o inexacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con torre de vision y drafter especulativo DSpark; motor de inferencia Infernix en C++/CUDA |
| Parametros totales | no disponible (el checkpoint base no declara el total en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, capas 0-19, activaciones de 4 bits con regla four-over-six), MXFP8 (expertos enrutados, capas 20-23, activaciones de 8 bits), BF16/FP32 para atencion, gates, router, normas y convoluciones; KV cache en int8 recomendado (`--kv-dtype int8`) |
| Idiomas soportados | no disponible de forma oficial; el ranking de tokens se construyo con corpus ponderado ingles 50 %, chino 20 %, codigo 15 %, otros idiomas 12 %, matematicas 3 % |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix); el repositorio incluye `config.json` solo para conteo de descargas, no se lee en inferencia |

## Arquitectura y entrenamiento

El artefacto es una conversion del checkpoint `thinkingmachines/Inkling-2-Mini`, que emplea una arquitectura MoE con 24 bancos de expertos distribuidos en capas. Las capas 0-19 almacenan los expertos enrutados en NVFP4 (codigos y escalas originales, con su `amax` y denominador), mientras que las capas 20-23 los almacenan en MXFP8. El resto de componentes (atencion, gates, router, normas y convoluciones) se conserva en BF16 y FP32, con algunos tensores reordenados pero sin cambios de valor. La torre de vision mantiene sus tensores en BF16, y la fila de clase se obtiene como suma BF16 de dos tensores, tal como hace la referencia.

El proceso de conversion se verifico con la herramienta `tools.convert.verify_inkling2`, que releyo el checkpoint con un lector independiente y comparo palabra a palabra cada tensor almacenado: 1.168 tensores, 24 bancos de expertos, 3 tensores derivados y el ranking de tokens. La conversion es bit-exacta. El paquete incorpora ademas el drafter DSpark del checkpoint (tensores BF16, con `Fold` y `fold_bias` derivados del head y `hidden_out`) y, de forma opcional, el drafter DFlash2 de incoai en un subdirectorio aparte, mas rapido en prompts cortos.

La innovacion principal es la integracion de decodificacion especulativa con verificacion completa: el drafter propone tokens a partir de una lista corta de los 65.536 tokens mas frecuentes, construida a partir de un ranking medido con el propio Inkling sobre 51,7 millones de posiciones de asistente (corpus WildChat-1M, OpenCodeInstruct y OpenMathInstruct-2, entre otros). En 1,35 millones de posiciones reservadas, la lista corta cubre el 99,0 % de los tokens bajo la ponderacion indicada (ingles 99,2 %, codigo 99,9 %, chino 99,7 %, matematicas 99,9 %, otros idiomas 95,8 %). El modelo completo verifica cada token, por lo que la salida no cambia.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat incluida sin modificaciones.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias a la torre de vision integrada.
- Razonamiento y generacion de codigo: el ranking de tokens incluye un 15 % de peso en codigo y el corpus incorpora OpenCodeInstruct.
- Matematicas: el corpus de ranking incluye OpenMathInstruct-2 con un 3 % de peso.
- Capacidades multilingues, con especial cobertura de ingles y chino segun la composicion del corpus de ranking.
- Decodificacion especulativa opcional mediante `--lm-head-draft` con DSpark o con el drafter DFlash2, con hasta ocho peticiones decodificando en paralelo.
- KV cache en int8 opcional (`--kv-dtype int8`), que almacena tambien las ventanas deslizantes en 8 bits.
- Sidecar opcional de ablacion de rechazos (`ablation/refusal-cut-v1-inkling2-mini/`) activable con `--dynamic-ablation on`.
- No se documenta en la informacion disponible soporte explicito de tool calling ni de agentes multi-paso.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo procesa imagenes y texto en una unica RTX 5090, lo que permite desplegar un chatbot con vision sin depender de APIs externas ni de centros de datos.
- Generacion de codigo en entornos de desarrollo: con el ranking de tokens ponderado al 15 % en codigo y cobertura del 99,9 % en la lista corta, la decodificacion especulativa acelera la generacion de parches y autocompletado en IDE sobre GPU de consumo.
- Analisis de documentos con imagenes: la torre de vision permite extraer informacion de capturas, diagramas o formularios, manteniendo el contexto conversacional en la misma sesion.
- Investigacion en cuantizacion: el artefacto sirve como referencia bit-exacta para estudiar el impacto de NVFP4 y MXFP8 en calidad frente al checkpoint BF16 original, con informe por tensor incluido (`conversion.json`).
- Evaluacion de decodificacion especulativa: los dos drafters (DSpark y DFlash2) permiten comparar latencia y aceptacion de tokens en prompts cortos y largos dentro del mismo runtime.
- Despliegue en estaciones de trabajo con GPU Blackwell: al caber en 32 GB de VRAM, es viable en equipos de investigador o en prototipos de producto que requieran privacidad de datos.
- Estudio de alineacion y rechazos: el sidecar de ablacion permite analizar el comportamiento de rechazo del modelo con una puerta configurable, util en investigacion de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de cobertura del ranking de tokens (99,0 % global en 1,35 millones de posiciones reservadas) y el tamano del artefacto (20.287.047.912 bytes para el fichero principal y 515.118.080 bytes para el drafter DFlash2).

## Requisitos de hardware

- VRAM estimada: el modelo completo cabe en 32 GB (una RTX 5090), con el artefacto principal de 20,8 GB y margen para KV cache y buffers.
- GPU recomendadas: RTX 5090 (32 GB) como objetivo declarado; requiere arquitectura Blackwell por el uso de NVFP4 y MXFP8.
- No cabe en GPUs de consumo anteriores (RTX 4090, 3090) segun la informacion disponible, al depender de formatos de cuantizacion de Blackwell.
- Motor de despliegue: Infernix, compilado desde GitHub `main` en el commit `a487ad24f` o posterior, o una release de Windows posterior a `windows-2026.11.20`. El drafter DFlash2 requiere `main` en `6dbeb011d` o posterior; el KV cache int8 con ventanas deslizantes requiere `c0e69d556`.
- Opciones adicionales: `--lm-head-draft` para decodificacion especulativa, `--kv-dtype int8` para cache comprimida y `--dynamic-ablation on` para el sidecar de ablacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Infernix | no disponible | no disponible | NVFP4, MXFP8, BF16/FP32 | Apache 2.0 | Hugging Face, requiere Infernix |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | BF16 (checkpoint original) | no disponible | Hugging Face |
| DFlash2 drafter (incoai) | no disponible | no disponible | NVFP4-MLP | Apache 2.0 | Incluido en subdirectorio `drafter/` |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card advierte explicitamente que el artefacto, el motor y la documentacion se generaron con asistencia de IA y que es trabajo de aficionado, probablemente incompleto o inexacto.
- Dependencia estricta de versiones del motor Infernix: builds anteriores no soportan el modelo, y cada funcionalidad opcional (DFlash2, KV cache int8) requiere un commit minimo distinto.
- Requiere hardware Blackwell; no es desplegable en GPUs de generaciones anteriores ni en CPU.
- El formato `.infernix` es propietario del motor Infernix; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- El ranking de tokens se midio con el propio modelo y un corpus ponderado, lo que puede introducir sesgo hacia los dominios representados (ingles, chino, codigo, matematicas) y penalizar idiomas con menor presencia (cobertura del 95,8 % en "otros idiomas").
- La cuantizacion NVFP4/MXFP8 de los expertos, aunque bit-exacta respecto al checkpoint, puede degradar la calidad frente a una ejecucion BF16 completa; no se aportan benchmarks que lo cuantifiquen.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets del corpus tienen sus propias licencias (ODC-BY 1.0, CC BY 4.0) que deben respetarse.
- El sidecar de ablacion de rechazos modifica el comportamiento de seguridad del modelo; su uso en produccion requiere evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Inkling-2-Mini-Infernix
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Herramienta de ranking de tokens: https://github.com/Wallawalla47/Infernix/tree/main/tools/freq_corpus
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia ODC-BY 1.0: https://opendatacommons.org/licenses/by/1-0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
