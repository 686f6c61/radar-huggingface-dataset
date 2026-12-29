# RogueWeights/LoomCore-TML-d24-varloop

## Resumen

LoomCore-TML-d24-varloop es un derivado de RogueWeights sobre el modelo de investigacion thinkingmachines/TML-d24-varloop-research, un MoE de 26,4B parametros con arquitectura de transformer "looped" de bucle variable. El repositorio no contiene el checkpoint completo, sino un "core OS" extraido en BF16 de 3,22 GB (646 tensores) que conserva la maquinaria de atencion y enrutamiento del Prelude (L00-L05), el Variable-Loop Core (L06-L17) y el Exit (L18-L23), descartando el codificador de vision y todos los expertos MoE enrutados en NVFP4/MXFP8.

El objetivo es servir como punto de control verificado de separabilidad del bucle variable: con "cartuchos" de glue y especialistas montados encima, el modelo demuestra mejoras drasticas de perplejidad en dominios concretos (ingles, Linux, fines) y escalado elastico k=1..5 sin colapso. Es relevante para investigadores de interpretabilidad mecanicista y para quienes quieran experimentar con inferencia parcial de un MoE grande en memoria de consumo.

La extraccion se realizo por streaming HTTP-206 (42,7 s a 76,0 MB/s) sin descargar el checkpoint completo (19,53 GB), y la carga en MLX tarda 0,39 s con 3,27 GB de RAM. El modelo es solo texto y, por su naturaleza de core vacio de expertos, no genera texto fluido por si solo sin los cartuchos correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped con bucle variable y nucleo MoE (extraccion: solo mecanismos de atencion y enrutamiento de L00-L23) |
| Parametros totales | 26,4B en el modelo base; nucleo extraido de 3,22 GB en BF16 (646 tensores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Modelo base con expertos en NVFP4 y MXFP8; este derivado se distribuye en BF16 |
| Idiomas soportados | no disponible (evaluado en ingles, Linux/ebpf y fines con cartuchos) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (libreria `mlx`), BF16 |

## Arquitectura y entrenamiento

TML-d24-varloop es un MoE de 26,4B parametros con una arquitectura de transformer en bucle variable: el mismo bloque de capas se ejecuta un numero variable de veces (k) entre un Prelude (L00-L05) y un Exit (L18-L23). Segun la model card, el modelo tiene n_shared_experts = 0, igual que gpt-oss-120b o SU-01, lo que implica que el nucleo desnudo no tiene expertos compartidos y necesita cartuchos de "base-glue" o especialistas (con shrinkage_renorm, lambda=0,15, max_gain=1,6) para generar texto coherente.

LoomCore-TML-d24-varloop es una extraccion parcial del checkpoint base: conserva la atencion y el enrutamiento de las 24 capas citadas y elimina el vision encoder y todos los expertos MoE enrutados en NVFP4/MXFP8. Los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card reporta verificacion del harness con `gather_qmm` disperso en MLX puro para nvfp4/mxfp8, y que la integracion en el CLI `loom serve` esta pendiente.

## Capacidades

- Extraccion y carga rapida del nucleo en BF16 (3,22 GB, 646 tensores, 0,39 s en MLX).
- Evaluacion de separabilidad causal en bucle variable (doble disociacion 2x2, k=3, shrinkage_renorm).
- Escalado elastico k=1..5 sin colapso en k=4 y 5.
- Montaje de cartuchos de especialista (base_glue_k384, linux_ebpf, finnish_prose) para obtener generacion fluida y mejora de perplejidad por dominio.
- Analisis de interpretabilidad mecanicista sobre atencion y enrutamiento.
- No incluye vision (vision_config descartado en la extraccion).
- Capacidades de tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion de interpretabilidad mecanicista: usar el nucleo congelado para analizar como las rutas de atencion y enrutamiento cambian con k, comparando activaciones entre dominios.
- Evaluacion de metodos de extraccion de nucleos ("Core OS"): el checkpoint sirve como referencia reproducible para medir cuanta capacidad del MoE base se conserva tras eliminar expertos de vision y MoE.
- Pruebas de cartuchos de especialista: montar `linux_ebpf` (+256E) o `finnish_prose` (+256E) y medir la caida de perplejidad frente a control (16x y 113,5x respectivamente).
- Punto de partida para inferencia parcial: usarlo con `loom serve` cuando se publique la integracion primero-clase, para servir un subconjunto del MoE en memoria reducida.
- Estudio de escalado elastico de computo: mediante k=1..5, medir el compromiso entre coste y perplejidad sin cambiar pesos.
- Base para experimentos de re-cuanticion: al estar en BF16 y ser solo texto, se puede cuantizar a formatos de consumo sin depender de NVFP4/MXFP8.
- Evaluacion comparativa de perplejidad multi-dominio (ingles, Linux, fines) bajo el mismo harness MLX.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad ingles con base_glue_k384 | 51,5x de reduccion (4.721 -> 91,7) |
| Perplejidad Linux con linux_ebpf (+256E) | 16,0x frente a control (35,6) |
| Perplejidad fines con finnish_prose (+256E) | 113,5x frente a control (26,2); cloze 7/10 frente a 1/10 del control |
| Apilado a 2 vias | EN 46,8; Linux 28,1; fines 23,9 (mejora simultanea en los 3 dominios) |
| Escalado Linux k=1 -> 3 | -8,2% de perplejidad |
| Escalado fines k=1 -> 5 | -8,6% de perplejidad; -1,00 nat en cloze |
| Nucleo desnudo | Perplejidad 4.721 (sin cartuchos) |
| Descarga | 42,7 s a 76,0 MB/s (HTTP-206, streaming) |
| Carga | 0,39 s, 3,27 GB de RAM MLX |

No se publican MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 3,27 GB en MLX para el nucleo BF16 de 3,22 GB; el modelo base completo ocupa 19,53 GB.
- GPU recomendadas: no disponibles de forma explicita; al usar MLX, hardware Apple Silicon es el entorno verificado.
- Cabe en GPU de consumo: si, el nucleo en BF16 cabe en tarjetas con 4 GB o mas (ram que no VRAM en MLX); el modelo base completo no.
- Opciones de despliegue: harness MLX puro (`mlx`), CLI `loom` pendiente de integracion; no se indican vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: solo se reporta tiempo de carga (0,39 s) y de descarga (42,7 s); throughput de inferencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoomCore-TML-d24-varloop | Nucleo 3,22 GB BF16 (base 26,4B) | no disponible | PPL 4.721 sin cartuchos; 91,7 / 35,6 / 26,2 con cartuchos | Apache-2.0 | Hugging Face, MLX |
| thinkingmachines/TML-d24-varloop-research | 26,4B | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo base) |
| gpt-oss-120b (mencionado como similar por n_shared_experts=0) | 120B | no disponible | no disponible | no disponible | no disponible |
| SU-01 (mencionado como similar por n_shared_experts=0) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el nucleo desnudo (PPL 4.721) no genera texto fluido; sin cartuchos el riesgo de salida incoherente es alto.
- Dependencia de cartuchos: requiere montar base-glue o especialistas con shrinkage_renorm (lambda=0,15, max_gain=1,6) para un funcionamiento util.
- Solo texto: el vision_config se elimino en la extraccion.
- Sin expertos compartidos (n_shared_experts=0), lo que limita la calidad del nucleo en solitario.
- Cobertura idiomatica no declarada; las pruebas reportadas son ingles, Linux/ebpf y fines.
- Licencia Apache-2.0: se permite uso comercial, pero el modelo es un derivado independiente de RogueWeights y no esta afiliado ni respaldado por Thinking Machines; conviene verificar la atribucion al modelo base.
- Integracion en `loom serve` aun no disponible; el despliegue verificado es el harness MLX.
- Los resultados de benchmarks son de perplejidad/cloze en dominios especificos, no de tareas estandar; no hay datos de MMLU/HumanEval/GSM8K.
- Descargas y likes en Hugging Face a fecha de creacion: 0; el modelo es recien publicado.

## Enlaces

- Hugging Face: https://huggingface.co/RogueWeights/LoomCore-TML-d24-varloop
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Herramienta scry: https://github.com/rogueweights/scry
- Herramienta loom: https://github.com/rogueweights/loom
- Sitio: https://rogueweights.com/
- Paper: https://doi.org/10.5281/zenodo.25676413
