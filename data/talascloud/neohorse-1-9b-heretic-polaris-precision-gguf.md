# TalasCloud/NeoHorse-1-9B-Heretic-Polaris-Precision-GGUF

## Resumen

NeoHorse-1-9B-Heretic-Polaris-Precision-GGUF es una cuantizacion mixta en formato GGUF del modelo Dingdust/NeoHorse-1-9B-heretic (9B parametros, familia Qwen3.5, segun las etiquetas del repositorio), publicada por TalasCloud el 28 de diciembre de 2026. El objetivo declarado es ejecutar un modelo de 9B en una Radeon RX 580 2048SP de 8 GB junto a un Xeon E5-2696 v3 bajo Windows x64, manteniendo pesos rapidos para la decodificacion token a token y anadiendo matrices de mayor precision (Q6_K) para procesar el prompt.

La innovacion principal es el esquema de "precision polaris": 427 tensores base mas 48 matrices adicionales que solo se usan en lotes multivector (prefill), con un launcher que selecciona cuantas matrices adicionales cargar segun la VRAM libre en el arranque. Esto exige un runtime parcheado (Nekko Polaris con llama.cpp b13743 y shaders Vulkan); los cargadores GGUF estandar pueden rechazar el archivo por los tensores `.prefill` extra.

El repositorio incluye ademas un proyector de imagenes Qwen3.5-9B en Q8_0 (624 MB) que se ejecuta en CPU, lo que indica soporte multimodal heredado del modelo base. El autor reporta 30,4 tokens/s en generacion corta y 17,95 tokens/s de salida con la ventana completa de 131.072 posiciones en el hardware de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; etiqueta `qwen3_5`), con proyector multimodal de imagenes |
| Parametros totales | 9B (1-9B segun el nombre; sin desglose exacto publicado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 posiciones (131008 en el test de ventana completa) |
| Tipos de cuantizacion | Mixta: 177 F32, 96 IQ3_XXS, 89 Q4_K, 64 Q6_K, 48 BF16, 1 Q8_0; proyector mmproj en Q8_0 |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (5.598.621.760 bytes) + proyector Qwen3.5-9B.mmproj-Q8_0.gguf (624.229.696 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente (Dingdust/NeoHorse-1-9B-heretic) pertenece a la familia Qwen3.5, segun la etiqueta `qwen3_5` del repositorio, y dispone de un proyector de imagenes compatible con Qwen3.5-9B. La model card de esta cuantizacion no documenta el entrenamiento del modelo base: no se indican numero de tokens, composicion del dataset ni si hubo RLHF/DPO. El sufijo "heretic" sugiere un ajuste para reducir rechazos/ablacion de directivas de seguridad, pero el autor no detalla el procedimiento.

La aportacion tecnica de esta variante es la cuantizacion mixta en dos capas. Los 427 tensores principales constituyen los pesos "Fast" usados en cada paso de decodificacion individual; las 48 matrices adicionales en Q6_K se aplican solo en peticiones multivector (prefill), elevando la precision de ciertas proyecciones al procesar el contexto. En total hay 475 tensores. En una GPU de 8192 MiB, el launcher decide cuantas matrices adicionales cargar segun la memoria ocupada: hasta 1661 MiB libres con carga conocida carga 44 matrices (+735 MiB), entre 1662 y 2291 MiB carga 8 (+105 MiB), y con mas carga o lectura desconocida carga 0. El perfil recomendado usa Vulkan con todos los layers en GPU, Flash Attention, TurboQuant4 para K/V, DIO con lectura buferizada de respaldo, 1 slot, 4 hilos CPU, batch 1024 y ubatch 512; el proyector corre en CPU. MTP, Loop T2 y el modo de razonamiento se desactivan en el perfil.

## Capacidades

- Generacion de texto en ruso e ingles.
- Comprension de imagenes mediante el proyector Qwen3.5-9B (qwen3.5_5, 9B de proyector *mmproj* en Q8_0), ejecutado en CPU.
- Salida en JSON estructurado (el autor lo verifica junto con vision en sus pruebas).
- Tool calling / function calling (verificado en las pruebas del autor).
- Ventana de contexto de 131.072 posiciones con el perfil Vulkan indicado.
- Modo de razonamiento disponible en el modelo base, pero desactivado en el perfil recomendado por el autor.
- Capacidades multilingues limitadas explícitamente a ru y en.
- No se documentan capacidades de audio ni de codigo/matematicas de forma especifica en la informacion disponible.

## Casos de uso

- Asistente local en GPU modesta (RX 580 8 GB): el esquema de matrices adicionales seleccionables permite equilibrar memoria y precision en tarjetas con 8 GB, ejecutando un 9B con ventana de 131K sin descargar capas a RAM.
- Analisis de imagenes junto a texto: el proyector Qwen3.5-9B en Q8_0 sobre CPU permite describir capturas, diagramas o documentos escaneados con la GPU dedicada integramente a la generacion.
- Atendimiento en ruso/ingles: con ventana de 131K posiciones, es apto para conversaciones multi-turno extensas y resumen de documentos largos en esos idiomas.
- Automatizacion con llamadas a herramientas: la salida JSON y el tool calling verificados permiten integrarlo en flujos de agentes locales que invoquen APIs o scripts.
- Extraccion estructurada de datos: en el test de 131K tokens el modelo extrajo tres etiquetas en orden, lo que encaja con tareas de extraccion sobre contextos muy largos.
- Despliegue offline en Windows x64 con hardware antiguo: perfil pensado para Xeon E5-2696 v3 y RX 580, util en entornos sin acceso a GPU de datacenter.
- Prototipado de agentes con razonamiento desactivable: al poder apagar MTP/Loop T2 y razonamiento, reduce latencia en tareas deterministas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye mediciones propias de velocidad y de calidad interna en la maquina del autor (RX 580 2048SP 8 GB + Xeon E5-2696 v3, 28 de diciembre de 2026):

| Perfil | Cortas (tok/s) | 512 tok (tok/s) | Prefill (tok/s) | Principal /174 | Adicional /128 | Control /96 | Pedidos /35 | Tablas /36 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| abenzerps IQ4_XS, motor Polaris temprano | 27,342 | 27,27 | 178,27 | 86 | 33 | — | 32 | — |
| Heretic Fast, b13721 | 29,932 | 29,878 | 193,50 | 100 | 40 | 43 | 27 | 35 |
| Precision 44, b13721, calidad | — | — | — | 105 | 40 | 45 | 27 | 35 |
| Precision 44, b13743 | 30,303 | 30,264 | — | — | — | — | — | — |
| Precision 32, b13743 | 30,263 | 30,363 | 186,49 | 100 | 39 | 41 | 24 | 35 |
| Precision 8, b13743 | 29,677 | 30,282 | 190,69 | 103 | 41 | 43 | 26 | 35 |
| Precision 8, b13743, repetido | 30,454 | 30,387 | — | — | — | — | 26 | — |

Las columnas de calidad son puntuaciones internas del autor (no rankings independientes). Con la espera del primer token incluida, el ultimo perfil dio 29,444 tok/s. En ventana completa (131008 tokens de entrada sin cache y 64 de salida) reporto 61,35 tok/s en entrada y 17,95 tok/s en salida, con 503 MiB libres al final y 34 de 1060 muestras por debajo de 500 MiB.

## Requisitos de hardware

- Peso del archivo principal: 5.598.621.760 bytes (~5,6 GB); proyector adicional de 624 MB.
- VRAM estimada: el perfil de referencia funciona en 8192 MiB; las matrices adicionales suman hasta +735 MiB (44 matrices) o +105 MiB (8 matrices) segun el margen de memoria al arrancar.
- GPU recomendada por el autor: Radeon RX 580 2048SP 8 GB con Vulkan; cualquier GPU con Vulkan y AVX2 puede intendarse, pero no hay mediciones publicadas para otras.
- Cabe en GPU de consumo de 8 GB; no se documentan pruebas en GPUs de mas capacidad ni en GPUs NVIDIA.
- Despliegue: requiere el runtime Nekko Polaris con llama.cpp parcheado b13743 y shaders Vulkan (rama `polaris/feravolt38`); los cargadores GGUF estandar pueden rechazar el modelo por los tensores `.prefill`. El proyector corre en CPU.
- Configuracion probada: Vulkan con todos los layers, Flash Attention, TurboQuant4 K/V, 131072 posiciones, 1 slot, 4 hilos CPU, batch 1024, ubatch 512; se recomienda NTFS y Python 3.11+ para el script de verificacion/enlace (SHA-256).
- Rendimiento medido: ~30,4 tok/s en generacion corta y 17,95 tok/s de salida con 131K de contexto; prefill en torno a 186-193 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| NeoHorse-1-9B-Heretic-Polaris-Precision | 9B | 131.072 | GGUF mixto (runtime parcheado) | Apache 2.0 | ~30,4 tok/s cortas; 17,95 tok/s con 131K (RX 580) |
| Dingdust/NeoHorse-1-9B-heretic (base BF16) | 9B | No disponible | BF16 (safetensors) | No disponible | Base del cuantizado; requiere ~18 GB en BF16 |
| abenzerps/NeoHorse-1-9B-Uncensored-GSQ-RCO-GGUF (IQ4_XS) | 9B | No disponible | GGUF IQ4_XS | No disponible | 27,34 tok/s cortas; calidad interna 86/33 vs 105/40 del perfil Precision 44 |
| Heretic Fast (perfil del mismo runtime) | 9B | No disponible | GGUF | Apache 2.0 (hereda) | 29,93 tok/s; calidad 100/40/43/27/35 |

Los datos de comparacion provienen de mediciones del propio autor en una sola maquina y no constituyen un ranking independiente; la model card advierte que las diferencias entre variantes no pueden atribuirse a la cuantizacion por separado (cambian pesos, kernels y ajustes).

## Limitaciones y advertencias

- Requiere runtime no estandar (Nekko Polaris con llama.cpp b13743 y shaders Vulkan); no es cargable en llama.cpp, Ollama o vLLM de serie, y los tensores `.prefill` extra pueden provocar rechazo.
- La generacion depende del tamano de lote y de la reutilizacion de prefijo: la salida puede variar respecto a un paso de decodificacion puro.
- Las pruebas de calidad son internas (174 respuestas de 69 preguntas con multiples semillas) y no son un ranking independiente; algunas fueron usadas para ajustar el perfil.
- El perfil de ventana completa dejo 34 de 1060 muestras por debajo de 500 MiB libres; el autor anadio un margen de 48 MiB para picos que no se volvio a medir.
- El modelo puede cometer errores (advertencia explicita del autor; el texto de la model card queda truncado).
- Idiomas limitados a ruso e ingles; no se garantiza castellano.
- El sufijo "heretic" sugiere reduccion de rechazos, con implicaciones de seguridad y sesgo no cuantificadas.
- El rendimiento reportado corresponde a un Xeon E5-2696 v3 con RX 580 2048SP; no hay datos para otros hardware.
- No se documentan por separado las licencias del proyector ni del modelo base; la licencia del repositorio es Apache 2.0.
- Repositorio recien creado (28 de diciembre de 2026) con 0 descargas y 0 likes, y la propia model card indica que los pesos se estaban subiendo y requieren verificacion SHA-256.

## Enlaces

- Hugging Face: https://huggingface.co/TalasCloud/NeoHorse-1-9B-Heretic-Polaris-Precision-GGUF
- Modelo base: https://huggingface.co/Dingdust/NeoHorse-1-9B-heretic
- Revision del modelo base cuantizada: https://huggingface.co/Dingdust/NeoHorse-1-9B-heretic/tree/f4203ce717cdb10cc79df0fcda1387ec361be3cd
- Runtime Nekko Polaris (rama): https://github.com/aktalascloud/nekko-agent/tree/polaris/feravolt38
- Scripts Polaris: https://github.com/aktalascloud/nekko-agent/tree/polaris/feravolt38/scripts/polaris
- Parches de llama.cpp: https://github.com/aktalascloud/nekko-agent/tree/polaris/feravolt38/patches/llama.cpp
- Cuantizacion alternativa de referencia: https://huggingface.co/abenzerps/NeoHorse-1-9B-Uncensored-GSQ-RCO-GGUF
