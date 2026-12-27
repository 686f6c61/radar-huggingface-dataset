# ufadev/Inkling-2-Mini-VQ4D-v2-Compact

## Resumen

Inkling-2-Mini-VQ4D-v2-Compact es una version cuantizada de forma ultracompacta del modelo thinkingmachines/Inkling-2-Mini, un MoE con bucle (looped MoE) de 26,4B parametros. La publica el usuario ufadev y esta destinada al runtime lattice-ml, que soporta Apple Silicon via Metal y NVIDIA via CUDA con un objetivo de 8 GB de VRAM. El modelo aplica cuantizacion vectorial por reticulos (lattice vector quantization) con dos esquemas complementarios: VQ4D-9b-sgn en el nucleo con bucle y VQ8D-u8 en las capas externas.

El interes practico esta en el tamano final: aproximadamente 5,8 GiB en el repositorio (6,1 GB segun los metadatos de Hugging Face), lo que permite mantener el modelo completamente residente en una GPU de consumo de 8 GB como la RTX 4060 en Windows sin desbordamiento a PCIe, y en equipos Apple Silicon de 8 a 16 GB. Ademas se incluye una LoRA de recuperacion de rango 32 destilada por KL que se fusiona automaticamente en Q8_0 al cargar, sin coste en tiempo de ejecucion.

La ficha refleja unicamente la informacion disponible en la model card y en los metadatos del repositorio; numerosos datos tecnicos del modelo base (contexto, licencia original, benchmarks, idiomas) no estan publicados en esta pagina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE); capas L06..L17 ejecutadas 3 veces |
| Parametros totales | 26,4B (segun model card, del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VQ4D-9b-sgn (nucleo, 2,375 bpw, LUT half4 de 2 KB en SRAM, 11,64 dB SQNR) y VQ8D-u8 (capas externas, 1,125 bpw, LUT half4 de 4 KB, 136,7 MiB por capa) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 6,1 GB; ~5,8 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base es un MoE con arquitectura de bucle: 24 capas (L00..L23) donde el nucleo L06..L17 se ejecuta 3 pasadas, mientras que las capas externas L00..L05 y L18..L23 se ejecutan una sola vez. Esta version cuantiza por separado ambos grupos: el nucleo usa VQ4D-9b-sgn con 2,375 bits por peso y una tabla de busqueda half4 de 2 KB en SRAM, con una relacion senal-ruido de cuantizacion (SQNR) de 11,64 dB; las capas externas usan VQ8D-u8 con 1,125 bits por peso, tabla half4 de 4 KB y 136,7 MiB por capa.

Se anade una LoRA de recuperacion de rango 32 destilada por divergencia KL durante 600 pasos, que reduce la perdida de 2,013 a un rango de 0,435 a 0,801. Esta LoRA se fusiona automaticamente en Q8_0 en el momento de la carga, con un 0% de sobrecoste en tiempo de ejecucion. No se dispone de informacion sobre el numero de tokens, composicion del dataset ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto en el dominio cubierto por el modelo base Inking-2-Mini (no se detallan capacidades especificas en la model card).
- Razonamiento iterativo aprovechando la arquitectura de bucle (3 pasadas sobre el nucleo).
- Ejecucion en Apple Silicon via Metal y en NVIDIA via CUDA, a traves del runtime lattice-ml.
- Inferencia con huella de memoria reducida (objetivo de 8 GB de VRAM en GPU NVIDIA de consumo).
- Soporte de tool calling, agentes, capacidades multilingues, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en portatil con RTX 4060 8 GB: el modelo cabe residente completo en VRAM sin derrame a PCIe, lo que permite experimentar con un MoE de 26,4B en hardware de consumo sin infraestructura cloud.
- Desarrollo y pruebas en Apple Silicon: con 8 a 16 GB de memoria unificada se puede ejecutar el modelo via Metal, util para equipos de desarrollo que trabajan en macOS sin GPU dedicada NVIDIA.
- Evaluacion de tecnicas de cuantizacion por reticulos: el artefacto sirve como referencia reproducible para medir el efecto de VQ4D/VQ8D frente a cuantizaciones escalares (Q4_0, Q8_0) sobre un MoE con bucle.
- Despliegue en entornos con restricciones severas de memoria: aplicaciones de generacion de texto en servidores sin GPU de gran capacidad (A100/H100), aprovechando que la huella es de ~5,8 GiB.
- Integracion en pipelines de investigacion sobre modelos con bucle: permite estudiar el comportamiento de las 3 pasadas del nucleo L06..L17 a un coste de memoria muy inferior al del modelo base.
- Base para fine-tuning ligero: al incluir una LoRA de recuperacion ya fusionada en Q8_0, puede servir como punto de partida para adaptaciones especificas sin partir del modelo de 26,4B sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unico dato de rendimiento cualitativo publicado: la LoRA de recuperacion de 600 pasos reduce la perdida de 2,013 a 0,435-0,801, y el nucleo cuantizado con VQ4D-9b-sgn alcanza un SQNR de 11,64 dB.

## Requisitos de hardware

- VRAM estimada: ~5,8 GiB para los pesos (~6,1 GB de repositorio); debe sumarse el estado KV, cuyo tamano no se especifica.
- GPU recomendadas: NVIDIA RTX 4060 8 GB (validada segun la model card, incluso con 600 MB ocupados por DWM en Windows y sin derrame a PCIe); Apple Silicon con 8-16 GB de memoria unificada via Metal.
- Cabe en GPU de consumo: si, en RTX 4060 8 GB y, presumiblemente, cualquier GPU NVIDIA de 8 GB o mas; en Apple Silicon desde 8 GB.
- Opciones de despliegue: runtime lattice-ml (repositorio github.com/neolite/lattice-ml) con backend Metal y CUDA. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-VQ4D-v2-Compact | 26,4B (MoE con bucle) | no disponible | VQ4D y VQ8D (~5,8 GiB) | Apache 2.0 | Requiere runtime lattice-ml |
| thinkingmachines/Inkling-2-Mini | 26,4B (MoE con bucle) | no disponible | pesos completos | no disponible en esta ficha | Modelo base |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos para comparar |

## Limitaciones y advertencias

- Es una cuantizacion agresiva (1,125 y 2,375 bits por peso): aunque la LoRA de recuperacion mitiga la perdida, debe esperarse degradacion en tareas sensibles frente al modelo base.
- Dependencia del runtime lattice-ml: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, por lo que la portabilidad es reducida.
- No se detallan idiomas soportados ni longitud de contexto; no puede asumirse multilingue ni contexto largo sin verificarlo en la model card del modelo base.
- Riesgo de alucinacion: no cuantificado ni evaluado en benchmarks en la informacion disponible.
- Sesgos conocidos: no informados.
- Licencia Apache 2.0: permite uso comercial, pero debe revisarse la licencia del modelo base thinkingmachines/Inkling-2-Mini, que no aparece en esta pagina.
- Repositorio recien creado (0 descargas, 0 likes el dia 2026-12-27): elevada probabilidad de cambios o retirada; conviene fijar la revision concreta antes de integrarlo en produccion.
- Requiere especificamente VQ4D-9b-sgn y VQ8D-u8 con tablas LUT half4 en SRAM; el hardware debe soportar el runtime lattice-ml, no cualquier stack de inferencia CUDA.

## Enlaces

- Hugging Face: https://huggingface.co/ufadev/Inkling-2-Mini-VQ4D-v2-Compact
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime lattice-ml: https://github.com/neolite/lattice-ml
