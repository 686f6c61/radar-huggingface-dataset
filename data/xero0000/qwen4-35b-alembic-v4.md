# xero0000/Qwen4-35B-Alembic-v4

## Resumen

Qwen4-35B-Alembic-v4 es un ajuste fino (fine-tune) local del modelo MoE Qwen4-35B-A3B, publicado por el usuario xero0000 bajo licencia Apache 2.0. El autor lo describe como una version con 3B parametros activos y 56.4B parametros totales (incluyendo PLE), entrenada integramente en tres GPU de consumo heterogeneas (RTX 3060 Ti de 8 GB, RTX 2080 SUPER de 8 GB y RTX 3080 de 10 GB, 26 GB de VRAM en total) sin coste de entrenamiento en la nube.

El modelo se presenta como especializado en generacion de codigo de kernels GPU (CUDA/Triton), verificacion formal (lenguaje AnTT) y razonamiento matematico, mediante un pipeline de RLVR con doble verificador denominado PivotRL y un sistema de "cartuchos" PLE dispersos que se mantienen en RAM del host en lugar de VRAM. La propuesta principal del autor es reducir la longitud de la cadena de razonamiento (etiquetas think) de forma drastica para abaratar y acelerar la resolucion de tareas, manteniendo precision en verificadores estrictos.

Es relevante ahora porque propone una metodologia reproducible de ajuste fino y despliegue de un MoE de gran tamano en hardware de consumo con coste cero de nube. No obstante, el repositorio no registra descargas ni valoraciones, el autor es individual y las cifras de rendimiento provienen exclusivamente de la model card y del codigo del propio autor, sin evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con PLE, segun la model card |
| Parametros totales | 56.4B (incluyendo PLE), segun la model card; el ID indica 35B |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 128K segun las pruebas de velocidad del autor (64K y 128K) |
| Tipos de cuantizacion | 4 bits UD-IQ4_XS citado para la variante v3; GGUF como formato de distribucion adicional |
| Idiomas soportados | Ingles (campo language: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF (tamano del repositorio: 1.4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE con 3B parametros activos, y de la version previa xero0000/Qwen4-35B-Alembic-v3. Sobre esa base, el autor aplica un ajuste fino LoRA y un esquema de refuerzo on-policy denominado PivotRL con dos verificadores: uno para compilacion y correccion numerica de kernels (CUDA/Triton, comprobacion FP32 con tolerancia 1e-4, cebado con NaN y formas dinamicas) y otro para demostraciones formales verificadas con el compilador AnTT (sin huecos ni axiomas).

La innovacion tecnica declarada son los "cartuchos" PLE (Parametric LoRA Extension) dispersos por dominio: dos ficheros GGUF de 16.75 MiB cada uno, uno para CUDA/Triton y otro para AnTT y matematicas, cargados en RAM del host con 0 MiB de VRAM y seleccionados mediante un enrutador IDF-EMA de coste O(1) que se activa con la opcion `--ple-router auto`. El autor afirma que este diseno evita interoperabilidad cruzada entre dominios. El entrenamiento se realizo con el propio stack del autor (ese-moe-trainer) y la inferencia con su Expert Streaming Engine (ESE). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto tecnico, razonamiento y codigo.
- Generacion y depuracion de kernels CUDA y Triton (benchmark KernelBench L1 y L2, incluida fusion multi-operacion).
- Verificacion formal: produccion de pruebas AnTT compilables sin huecos ni axiomas.
- Razonamiento matematico y resolucion de problemas de ingenieria de kernels.
- Modo de razonamiento con etiquetas think, comprimido segun el autor (mediana de 3,485 caracteres frente a 35,698 en el modelo base alojado).
- Enrutado automatico por dominio mediante el auto-router IDF-EMA y cartuchos PLE, con telemetria en `/v1/ese/telemetry`.
- Inferencia local fragmentada entre GPU de distintas capacidades (streaming de expertos).
- Generacion de codigo en streaming con salida GGUF compatible con runners estandar.
- No se documentan capacidades multimodales (vision, audio) ni tool calling o function calling en la informacion disponible.

## Casos de uso

- Generacion de kernels CUDA o Triton en local: el modelo esta ajustado sobre KernelBench con verificador de compilacion, por lo que resulta adecuado para iterar prototipos de kernels en una estacion de trabajo sin depender de nube; el autor reporta 55.0% en estricto 1e-4 con presupuesto de 4K tokens.
- Aprendizaje y demostraciones de refinamiento matemático: la modalidad de razonamiento corta y verificada permite aplicar extraccion de codigo o compilacion directa en tutoriales y pruebas automaticas.
- Verificacion formal asistida: la integracion con el compilador AnTT y el cartucho especifico (56.25% pass@1 en n=32, militarmente reproducible por el autor) permite esbozar pruebas formales y comprobarlas con el compilador real, util en entornos de documentacion de seguridad y aulas.
- Automatizacion de laboratorios de evaluacion de kernels: con salida estructurada y telemetria del auto-router, el modelo sirve para montar un banco de pruebas local que compare propuestas de kernels frente a verificarores estrictos.
- Despliegue en estaciones de trabajo con GPU de consumo heterogéneas: el streaming de expertos de ESE permite servir el MoE con 3B activos en 26 GB de VRAM, escenario util para equipos de investigacion con presupuesto limitado.
- Investigacion sobre entrenamiento RLVR local: el repositorio del autor incluye trainer y scripts; el modelo como checkpoint intermedio de la serie Alembic puede servir de referencia para reproducir el pipeline.
- Nodos de desarrollo personales: el formato GGUF facilita la carga con llama.cpp u otros runners para tareas de generacion de codigo de forma totalmente offline.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor (verificador aislado en Modal NVIDIA A10G y compilador antt). No se han obtenido evaluaciones independientes.

| Modelo | Presupuesto | Estricto 1e-4 | fast_1 L1/L2 | AnTT-32 pass@1 | Mediana CoT (caracteres) |
|---|---|---|---|---|---|
| Qwen4-35B-A3B alojado (full precision) | 4K | 12.5% | 7.5% (0% / 15%) | 50.0% | 12,506 |
| Qwen4-35B-A3B alojado (full precision) | 16K | 47.5% | 32.5% (15% / 50%) | 46.9% | 35,698 |
| Alembic-v3 (UD-IQ4_XS, local) | 4K | 50.0% | 30.0% (20% / 40%) | 46.9% | 3,547 |
| Alembic-v4 sin cartuchos | 4K | 52.5% | 30.0% (10% / 50%) | 46.9% | 3,807 |
| Alembic-v4 con cartuchos PLE | 4K | 55.0% | 35.0% (10% / 60%) | 56.25% | 3,485 |
| Qwen4-Max alojado (frontier) | 4K | 37.5% | 27.5% (10% / 45%) | 62.5% | 11,841 |
| Qwen4-Max alojado (frontier) | 16K | 72.5% | 55.0% (35% / 75%) | 71.9% | 16,516 |

Nota: la tabla agrupa resultados de KernelBench L1+L2 con estricto 1e-4, fusion multi-operacion L2 (`fast_1`) y pruebas AnTT (n=32), segun lo publicado en la model card. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

El autor tambien reporta throughput autoreportado de 190.5 tok/s a 64K y 170.2 tok/s a 128K en sus tres GPU de consumo, con FlashKV Sparse y MTP4.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor ejecuta en tres GPU de consumo con 26 GB totales (8 + 8 + 10 GB) mediante streaming de expertos; no se publica un minimo de VRAM unico. El modelo base MoE de 3B activos y 56.4B totales no encaja en una unica GPU de consumo si se carga completo en VRAM.
- GPU recomendadas: las reportadas por el autor son RTX 3060 Ti (8 GB), RTX 2080 SUPER (8 GB) y RTX 3080 (10 GB); una GPU profesional (>24 GB) reduce la fragmentacion, aunque no se dan cifras especificas.
- GPU de consumo: encaja en configuraciones multi-GPU de consumo mediante el motor ESE; no hay datos de que quepa en una unica GPU de consumo en VRAM completa.
- Despliegue: Expert Streaming Engine (ESE) del autor (incluye interfaz Studio y perfiles .launch.txt); existe distribucion en formato GGUF, por lo que es compatible con runners GGUF estandar; no se detallan vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: 190.5 tok/s a 64K y 170.2 tok/s a 128K con auto-tuner del autor; en la prueba destacada de KernelBench L1 #46, 26.74 s y 2,095 tokens en local frente a 162.57 s y 16,384 tokens en el modelo alojado.
- Los cartuchos PLE anaden 16.75 MiB por dominio en RAM del host con 0 MiB de VRAM adicional segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alembic-v4 (este modelo) | 56.4B totales / 3B activos | hasta 128K | 55.0% estricto 1e-4; 56.25% AnTT (n=32), segun autor | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B (A3B) | 16K citado en pruebas | 47.5% estricto 1e-4; 46.9% AnTT, segun autor | Apache 2.0 | Publicado por Qwen |
| Qwen4-Max | no disponible | 16K citado | 72.5% estricto 1e-4; 71.9% AnTT, segun autor | no disponible | Modelo alojado |
| Alembic-v3 | 3B activos | no disponible | 50.0% estricto; 46.9% AnTT | Apache 2.0 | Hugging Face |

Todas las cifras de esta comparativa proceden de la model card del autor; no existen evaluaciones independientes que confirmen la comparacion.

## Limitaciones y advertencias

- Los resultados de benchmarks son autoreportados por un autor individual y se miden con su propio verificador; no se han publicado evaluaciones independientes.
- Repositorio recien creado con 0 descargas y 0 valoraciones en el momento de la ficha: no hay validacion comunitaria.
- El campo de idiomas declara solo ingles; no se documenta soporte multilingue ni calidad garantizada en otros idiomas.
- La ficha no documenta comportamiento en tool calling, function calling, agentes o razonamiento multi-paso; no asumir esas capacidades.
- No se especifica la composicion del dataset de entrenamiento, lo que impide evaluar riesgos de sobreajuste a los verificadores utilizados por el autor.
- Riesgo de alucinacion en codigo y demostraciones formales: aunque haya verificadores, el filtrado solo se aplica en entrenamiento; se recomienda ejecutar siempre el codigo generado y recompilar las pruebas.
- Requisitos de hardware no estandar: el autor utiliza su propio motor (ESE) y su propio trainer para reproducir las velocidades citadas; con otros motores de inferencia el rendimiento puede diferir.
- Los cartuchos PLE requieren comprobar su compatibilidad con el runner GGUF elegido; los datos publicados sobre telemetria dependen de ESE.
- Licencia Apache 2.0: uso comercial permitido, pero la licencia del modelo base Qwen4-35B-A3B debe verificarse por separado antes de produccion.
- La model card incluye terminos y referencias del ecosistema del autor (ESE, PivotRL, AnTT) cuya madurez no se documenta en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v3
- Modelo base: Qwen/Qwen4-35B-A3B (no se incluye URL directa en la informacion proporcionada)
- Repositorio del motor de inferencia: https://github.com/xero00000/expert-streaming-engine
- Repositorio del trainer: https://github.com/xero00000/ese-moe-trainer
- Trazas de evaluacion y verificador: carpeta `evals/` del repositorio del modelo (citada en la model card)
- Cartuchos PLE: `cartridges/alembic_v4_cuda_triton_cartridge.gguf` y `cartridges/alembic_v4_antt_math_cartridge.gguf` (en el repositorio del modelo)
- Video de comparacion: `media/alembic_v4_launch.mp4` (en el repositorio del modelo)
