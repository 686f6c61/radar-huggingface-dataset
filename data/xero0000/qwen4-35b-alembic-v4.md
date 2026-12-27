# xero0000/Qwen4-35B-Alembic-v4

## Resumen

Qwen4-35B-Alembic-v4 es un ajuste fino (fine-tuning) del modelo MoE Qwen4-35B-A3B publicado por el usuario xero0000. Segun la model card, el modelo fue entrenado en local sobre tres GPU de consumo heterogeneas (RTX 3060 Ti de 8 GB, RTX 2080 SUPER de 8 GB y RTX 3080 de 10 GB, 26 GB de VRAM total) sin coste de entrenamiento en la nube, aplicando un regimen que el autor denomina PivotRL con doble verificador on-policy. El objetivo declarado es mejorar la generacion de kernels CUDA/Triton y las demostraciones formales en el compilador antt, manteniendo cadenas de razonamiento mucho mas cortas que el modelo base.

Segun la model card, el modelo base Qwen4-35B-A3B tiene 3B parametros activos y 56,4B parametros totales incluyendo PLE (Parameter Level Embeddings), y Alembic-v4 se distribuye con dos "cartuchos" GGUF de dominio (CUDA/Triton y antt/mates) de 16,75 MiB que se cargan en RAM del host y se enrutan mediante un auto-router IDF-EMA de coste O(1). La relevancia inmediata es que el autor reporta superar al Qwen4-35B-A3B alojado en precision completa con un presupuesto de contexto de 16K usando solo 4K de contexto y cuantizacion 4-bit, y con un coste por tarea entre 9x y 126x menor.

La model card solo declara ingles como idioma soportado y licencia Apache 2.0, y la version v4 se apoya en la version previa Alembic-v3 del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen4-35B-A3B, con PLE (Parameter Level Embeddings) y LoRA mas cartuchos de dominio PLE |
| Parametros totales | 56,4B (modelo base Qwen4-35B-A3B con PLE, segun la model card) |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | 128K evaluado en local (170,2 tok/s con FlashKV Sparse y MTP4); 64K a 190,5 tok/s; los benchmarks se ejecutaron con presupuesto de 4K |
| Tipos de cuantizacion | 4-bit tipo UD-IQ4_XS (usado en Alembic-v3 y en la demo local de v4); safetensors y GGUF listados en los tags |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (incluye cartuchos GGUF de dominio de 16,75 MiB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de tipo LoRA sobre Qwen4-35B-A3B, un transformer con mezcla de expertos de 3B parametros activos y 56,4B totales segun la model card. Sobre el modelo base se anaden dos cartuchos PLE de dominio aislados estrictamente por area (CUDA/Triton y antt/mates), de 16,75 MiB cada uno, que residen en RAM del host y se seleccionan mediante un auto-router basado en IDF-EMA con coste O(1) y 0 MiB de VRAM. El autor denomina a este esquema Zero-VRAM Sparse PLE Domain Cartridges.

Segun la model card, el entrenamiento se realizo integramente en local con On-Policy Dual-Verifier PivotRL, una variante de RLVR con dos verificadores (kernel CUDA/Triton en Modal NVIDIA A10G y compilador formal antt) ejecutada con el trainer propio ese-moe-trainer. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO convencional. El autor destaca la compresion de las cadenas de razonamiento: la mediana de la cadena think baja de 35.698 caracteres en el modelo alojado con 16K a 3.485 caracteres en Alembic-v4, un factor de 10,2x.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Generacion de kernels CUDA y Triton optimizados, evaluados en KernelBench L1 y L2 (fusion multi-operador, formas dinamicas, tolerancia estricta FP32 1e-4).
- Demostraciones formales verificadas por el compilador antt (pruebas sin huecos ni axiomas, n=32 y n=68 segun la model card).
- Modo de razonamiento extendido mediante etiquetas think, con cadenas de razonamiento significativamente mas cortas que el modelo base.
- Enrutado automatico entre dominios (CUDA/Triton y formal/mates) mediante el auto-router IDF-EMA, con interferencia cruzada nula declarada.
- Inferencia con el motor Expert Streaming Engine (ESE), que incluye FlashKV Sparse y MTP4 (decodificacion especulativa con 4 tokens).
- Entrenamiento local adicional mediante ese-moe-trainer, orientado a mejora de kernels y pruebas formales.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Generacion de kernels CUDA o Triton para optimizacion de operadores: el modelo resuelve KernelBench con 55,0% en estricto 1e-4 y 60% en fusion L2 con cartucho activo, por lo que es adecuado para proponer implementaciones de referencia en pipelines de optimizacion.
- Verificacion formal automatizada: con 56,25% en AnTT-32 (pruebas verificadas por el compilador antt) puede generar borradores de pruebas que despues se validan automaticamente.
- Despliegue en infraestructura de bajo coste: al ejecutarse en 4-bit sobre GPUs de consumo (8-10 GB) con el motor ESE y cartuchos en RAM, permite servir un MoE de 56,4B totales sin infraestructura de datacenter.
- Evaluacion comparativa de modelos MoE: util como referencia local para contrastar con Qwen4-35B-A3B y qwen4-max en tareas de codigo de bajo nivel.
- Razonamiento tecnico con presupuesto de contexto restringido: las cadenas de razonamiento 10,2x mas cortas reducen tokens y latencia en tareas donde el limite de contexto es de 4K.
- Experimentacion en RLVR y verificacion automatica: la combinacion de doble verificador (compilador CUDA y compilador formal antt) sirve como caso de estudio reproducible para entrenamiento en local con ese-moe-trainer.
- Formacion y prototipado en local: el autor documenta un coste de 0,00053 USD en electricidad por tarea resuelta en la demo L1 #46, lo que facilita iteraciones sin coste de API.

## Benchmarks y rendimiento

Los datos siguientes provienen exclusivamente de la model card, evaluados en un verificador aislado Modal NVIDIA A10G con PyTorch 2.16 y Triton 3.9, presupuesto 4K o 16K segun la fila.

| Modelo | Presupuesto | KB compilado | Estricto 1e-4 | fast_1 (L1 / L2) | AnTT-32 pass@1 | Mediana CoT (caracteres) | Speedup mediano |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B alojado (precision completa) | 4K | 17,5% | 12,5% | 7,5% (0% / 15%) | 50,0% | 12.506 | 1,00x |
| Qwen4-35B-A3B alojado (precision completa) | 16K | 55,0% | 47,5% | 32,5% (15% / 50%) | 46,9% | 35.698 | 1,06x |
| Alembic-v3 (UD-IQ4_XS, local) | 4K | 80,0% | 50,0% | 30,0% (20% / 40%) | 46,9% | 3.547 | 1,01x |
| Alembic-v4 solo LoRA (cartuchos desactivados) | 4K | 85,0% | 52,5% | 30,0% (10% / 50%) | 46,9% | 3.807 | 1,025x |
| Alembic-v4 + doble cartucho PLE (auto-router) | 4K | 77,5% | 55,0% | 35,0% (10% / 60%) | 56,25% | 3.485 | 1,054x |
| qwen4-max alojado (frontera) | 4K | 37,5% | 37,5% | 27,5% (10% / 45%) | 62,5% | 11.841 | 1,05x |
| qwen4-max alojado (frontera) | 16K | 77,5% | 72,5% | 55,0% (35% / 75%) | 71,9% | 16.516 | 1,22x |

Resultados adicionales reportados en la model card:

| Metrica | Alembic-v4 (4-bit local) | Qwen4-35B-A3B alojado 16K | qwen4-max alojado 16K |
|---|---|---|---|
| L2 fast_1 (n=20) | 60,0% | 50,0% | 75,0% |
| AnTT-32 pass@1 | 56,25% | 46,9% | 71,9% |

En la demo de KernelBench L1 #46 (Average_Pooling_3D): Alembic-v4 resolvio en 26,74 s, 2.095 tokens y 0,00053 USD de electricidad con max_err 1e-7; Qwen4-35B-A3B alojado consumio 162,57 s y 16.384 tokens sin emitir codigo; qwen4-max consumio 156,32 s, 14.497 tokens y 0,06676 USD con error de compilacion de Triton. Rendimiento declarado con ese_auto_tuner en local: 190,5 tok/s a 64K y 170,2 tok/s a 128K. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: la model card no publica una cifra exacta; el autor ejecuta un MoE de 3B activos en 4-bit (UD-IQ4_XS) sobre un conjunto de 26 GB totales de VRAM, y los cartuchos PLE anaden 0 MiB de VRAM. El repositorio ocupa 288 GB en disco (contiene safetensors, GGUF y cartuchos).
- GPU recomendadas segun el autor: RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB y RTX 3080 10 GB combinadas; el verificador remoto usa NVIDIA A10G.
- Cabe en GPU de consumo: si, en configuracion multi-GPU de 8-10 GB por tarjeta segun la model card; no se especifica si cabe en una sola GPU de 8-24 GB.
- Opciones de despliegue: Expert Streaming Engine (ESE) del autor, con perfil editable .launch.txt, ese_auto_tuner.py y telemetria de cartuchos; el repo publica pesos en GGUF y safetensors. El autor no menciona vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 190,5 tok/s a 64K y 170,2 tok/s a 128K con FlashKV Sparse y MTP4; 26,74 s por tarea en L1 #46 en 4-bit local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estricto 1e-4 (4K / 16K) | AnTT-32 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Alembic-v4 (este) | 56,4B totales, 3B activos | 128K (bench a 4K) | 55,0% / no evaluado | 56,25% | Apache 2.0 | HF, pesos GGUF y safetensors |
| Qwen4-35B-A3B (base) | 56,4B totales, 3B activos | 16K en el benchmark | 12,5% / 47,5% | 50,0% / 46,9% | no disponible en la informacion facilitada | Modelo base en HFQ |
| Alembic-v3 (predecesor) | 56,4B totales, 3B activos | 4K en el benchmark | 50,0% / no evaluado | 46,9% | Apache 2.0 | HF |
| qwen4-max (frontera) | no disponible | 16K en el benchmark | 37,5% / 72,5% | 62,5% / 71,9% | no disponible | Alojado |

La comparativa se limita a los datos de la model card: Alembic-v4 con cartuchos supera a Qwen4-35B-A3B en estricto 1e-4 a 4K (55,0% frente a 12,5%) y a igualdad de 16K en el modelo base (47,5%), mientras que qwen4-max solo supera a Alembic-v4 cuando dispone de 16K de presupuesto.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la model card; las metricas disponibles se basan en verificadores deterministas (compilador CUDA y antt) y no en evaluaciones humanas de veracidad.
- Idioma: solo se declara ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- Presupuesto de contexto: los resultados publicados corresponden a 4K de contexto; no hay benchmarks a 64K o 128K mas alla de las cifras de rendimiento.
- Licencia: Apache 2.0 segun la model card; no consta la licencia del modelo base Qwen4-35B-A3B en la informacion facilitada, lo que conviene verificar antes de uso comercial.
- Verificabilidad de las cifras: todas las metricas proceden del autor (descargas 6.395, likes 2); no se han replicado de forma independiente. El propio texto indica que los recuentos de parametros son no verificados.
- Dependencia de componentes propietarios del autor: el despliegue optimizado depende del Expert Streaming Engine, ese-moe-trainer y los cartuchos PLE; no hay documentacion de compatibilidad con otros motores.
- Evaluacion en kernel y demostracion formal: son tareas acotadas que no garantizan calidad en generacion de texto general, tool calling, razonamiento matematico general ni agentes.
- Tamano del repositorio: 288 GB, considerable para descarga y despliegue.
- Restricciones de produccion: no se documentan SLA, cuantizacion oficial alternativa, ni resultados de seguridad y robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v4
- Version previa: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v3
- Motor de inferencia ESE: https://github.com/xero00000/expert-streaming-engine
- Trainer local: https://github.com/xero00000/ese-moe-trainer
- Comunidad Discord: https://discord.gg/A7cHGupjKx
- Cartucho CUDA/Triton: cartridges/alembic_v4_cuda_triton_cartridge.gguf (en el repositorio del modelo)
- Cartucho antt/mates: cartridges/alembic_v4_antt_math_cartridge.gguf (en el repositorio del modelo)
- Trazas de evaluacion: evals/launch_video_race_l1_46.json (en el repositorio del modelo)
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado en la model card; sin URL directa proporcionada)
