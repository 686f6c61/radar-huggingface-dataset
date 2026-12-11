# teragron/Qwen4-35B-A3B-Heretic-LowVRAM-Laptop-GGUF

## Resumen

Qwen4-35B-A3B Heretic LowVRAM Laptop es una cuantización GGUF personalizada del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen (Alibaba). Esta variante concreta la publica el usuario teragron y parte de la versión "Heretic" (abliterated, con el comportamiento de rechazo eliminado) que distribuye synthetic0x. El objetivo del autor es hacer viable un modelo de aproximadamente 55.500 millones de parámetros totales en un portátil de 2019 con solo 6 GB de VRAM y 16 GB de RAM, mediante una recuantización selectiva de los expertos enrutados.

La innovación no está en el modelo base sino en la receta de cuantización: solo se recuantizan los expertos de las capas intermedias (4 a 35), dejando el resto de tensores intactos. Esto reduce el archivo a 24,4 GB (3,77 bits por peso) y permite que una parte mayor del modelo resida en RAM en lugar de leerse desde el SSD. El autor reporta 20-25 tok/s en caliente sobre una GTX 1660 Ti Max-Q de 6 GB, con una ventana de contexto de 64k tokens usando caché KV en q8_0.

Es relevante porque demuestra que un MoE de 35B activos (3B activos por token) puede ejecutarse en hardware de gama baja mediante una combinación de offload selectivo de expertos a CPU, mmap de la tabla de embeddings y cuantización diferenciada por tensor. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parámetros totales | 55.518.065.792 (~55,5B) |
| Parámetros activos | ~3B (según nombre A3B) |
| Longitud de contexto | 64k tokens (configurado con caché KV q8_0 en 6 GB) |
| Tipos de cuantización | Q3_K_M-slim (3,77 bpw); recuantización selectiva Q2_K/Q3_K en expertos de capas 4-35 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 55,5B de parámetros totales y unos 3B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. Esta variante GGUF no reentrena el modelo: parte de la versión Heretic de synthetic0x, que a su vez deriva de Qwen4-35B-A3B y a la que se le ha eliminado el comportamiento de rechazo (abliteration). No se dispone de detalles sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF/DPO en la información proporcionada.

La contribución técnica de esta ficha es la receta de cuantización "slim": se recuantizan únicamente los expertos enrutados (`ffn_gate_exps`, `ffn_up_exps` a Q2_K y `ffn_down_exps` a Q3_K) de las capas 4 a 35, manteniendo el resto de tensores (atención, expertos compartidos, embeddings, salida) en su tipo original. Se usa una importance matrix y llama.cpp b12977. El autor señala que recuantizar un archivo ya cuantizado añade error de redondeo frente a partir de BF16, y que una versión basada en BF16 sería probablemente algo mejor. El proceso es reproducible byte a byte desde fuentes públicas.

## Capacidades

- Generación de texto y conversación multi-turno.
- Generación de código: el autor reporta 90,2% en HumanEval con thinking desactivado.
- Razonamiento con modo thinking (se puede activar con `--reasoning on` y acotar con `--reasoning-budget`).
- Soporte de agentes y tool calling mediante plantilla Jinja (`--jinja`), orientado a harness tipo opencode.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Al estar abliterated, sigue instrucciones que el modelo original rechazaría.

## Casos de uso

- Asistente de código en portátil de gama baja: con 6 GB de VRAM y 16 GB de RAM se puede ejecutar un modelo de 35B MoE a 20-25 tok/s en caliente, suficiente para autocompletado y generación de funciones en un IDE local.
- Agente de terminal (opencode): la configuración con `--jinja` y tool calling permite integrarlo en un harness de agente que ejecuta comandos y edita archivos, con presupuesto de razonamiento acotado para evitar bucles.
- Prototipado offline sin GPU dedicada: al usar mmap y offload de expertos a CPU, se puede trabajar sin conexión en un equipo con 16 GB de RAM.
- Evaluación de cuantizaciones: la receta reproducible y el script `make_slim_types.py` sirven para experimentar con recuantización selectiva por capas en otros MoE.
- Generación de código en pipelines de CI/CD de bajo presupuesto: el rendimiento en HumanEval (90,2%) permite usarlo como generador de parches o tests en máquinas sin aceleradores de gama alta.
- Investigación sobre alineación y abliteration: al ser una variante sin rechazo, permite estudiar el comportamiento del modelo base frente a instrucciones sensibles en entornos controlados.

## Benchmarks y rendimiento

| Modelo | HumanEval | HumanEval+ | Configuración |
|---|---|---|---|
| Esta cuantización (3,77 bpw) | 90,2 | 87,8 | thinking off, greedy, prompt chat EvalPlus |
| Qwen4-35B-A3B BF16 (Gamb3) | 86,3 | no disponible | completion-style, greedy |
| Q4 (Gamb3) | 83,5 | no disponible | completion-style, greedy |
| IQ2 (Gamb3) | 72,9 | no disponible | completion-style, greedy |

Rendimiento medido por el autor en GTX 1660 Ti Max-Q 6 GB, i7-9750H, 16 GB RAM: 20-25 tok/s en caliente, 13 tok/s de media en benchmark en frío. La primera respuesta de una sesión es más lenta (~6 tok/s) mientras el sistema carga el modelo en RAM. En batería la GPU se limita a 300 MHz y la velocidad cae a 1-7 tok/s.

## Requisitos de hardware

- VRAM: 6 GB es el mínimo probado (GTX 1660 Ti Max-Q). El archivo pesa 24,4 GB y reside mayoritariamente en RAM y SSD.
- RAM: 16 GB de sistema; el autor recomienda cerrar aplicaciones que consuman RAM porque cada GB libre reduce la lectura desde SSD.
- GPU recomendadas: GTX 1660 Ti 6 GB (probada); cualquier GPU con 6 GB o más debería funcionar, aunque no se han publicado pruebas en otras.
- Consumer GPU: sí, cabe en GPUs de 6 GB mediante offload de expertos a CPU (`--n-cpu-moe 31`).
- Despliegue: llama.cpp (llama-server, b12977), con `--load-mode mmap`, `-ot per_layer_token_embd=CPU`, `-fa on`, `-ctk/-ctv q8_0`, `--cache-ram 1024`.
- Latencia y throughput: 20-25 tok/s en caliente; 13 tok/s de media en frío; ~6 tok/s en la primera respuesta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este GGUF (Q3_K_M-slim) | 55,5B totales / ~3B activos | 64k | 90,2 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B BF16 (Gamb3) | 55,5B totales / ~3B activos | no disponible | 86,3 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B Q4 (Gamb3) | 55,5B totales / ~3B activos | no disponible | 83,5 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B IQ2 (Gamb3) | 55,5B totales / ~3B activos | no disponible | 72,9 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado el comportamiento de rechazo, por lo que puede producir contenido que el modelo original bloquearía. La responsabilidad de uso recae en el usuario.
- La recuantización parte de un archivo ya cuantizado, lo que añade error de redondeo; una versión basada en BF16 sería probablemente mejor.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de fiabilidad en esta variante.
- Con thinking activado y sin límite, problemas algorítmicos difíciles pueden consumir 30k+ tokens sin responder; se recomienda `--reasoning-budget 12000`.
- El rendimiento depende fuertemente del hardware: en batería la velocidad cae a 1-7 tok/s.
- Idiomas soportados no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza uncensored puede implicar obligaciones legales según jurisdicción.
- Solo se ha probado en un portátil concreto (GTX 1660 Ti Max-Q, i7-9750H, 16 GB); el comportamiento en otros equipos no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/teragron/Qwen4-35B-A3B-Heretic-LowVRAM-Laptop-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión Heretic de origen: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Cuantizaciones de referencia (Gamb3): https://huggingface.co/Gamb3/Qwen4-35B-A3B-GGUF
- llama.cpp: no disponible en la información proporcionada (se menciona la versión b12977)
