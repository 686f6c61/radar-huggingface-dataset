# Xylolabs/Nanbeige4.3-33B-Tensix-BFP4

## Resumen
Nanbeige4.3-33B-Tensix-BFP4 es una version cuantizada del modelo de lenguaje Nanbeige4.3-33B (~33.000 millones de parametros, razonamiento y generacion de texto) publicada por Xylolabs y optimizada para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). La cuantizacion emplea block floating point `bfloat4_b` para las capas de atencion y MLP, manteniendo el resto en `bf16`, y se empaqueta en tiles Tensix bajo la carpeta `bfp4-packed/`. Fue creada el 12 de noviembre de 2026 y actualizada el 24 de diciembre de 2026.

El modelo resuelve la necesidad de ejecutar un LLM de 33B en hardware Tenstorrent con una perdida de fidelidad controlada (KL medio frente a BF16 de 0,0702 sobre 16.220 posiciones) y con niveles de rendimiento documentados: 711,76 tok/s de prefill pp512 y 22,62 tok/s de decode tg128 con un solo chip Blackhole p300c, y hasta 46,05 tok/s con cuatro chips en TP4.

Es relevante por su orientacion a un ecosistema de inferencia alternativo (tt-metal, tt-nn, tt-forge) frente a GPUs NVIDIA/AMD, y por usar una representacion bfloat4_b orientada a NPU. Los idiomas soportados son ingles y chino, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag `llama`), cuantizada en block floating point para atencion y MLP |
| Parametros totales | no disponible (el nombre indica 33B; el recuento no esta verificado) |
| Parametros activos | no aplica (modelo denso; no se indica MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en atencion y MLP); resto en `bf16`; tamano empaquetado 22,092 GB |
| Idiomas soportados | Ingles (`en`) y chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; tiles Tensix empaquetados en `bfp4-packed/`; opcional `bfp4-bf16` tras desempaquetar |

## Arquitectura y entrenamiento
La arquitectura es un transformer Llama (segun el tag `llama` del repositorio) cuantizado con GPTQ sobre representaciones block floating point `bfloat4_b`. Segun la documentacion, las capas de atencion y MLP se almacenan en BFP4 y el resto en `bf16`. Los pesos se empaquetan como tiles Tensix especificos del hardware Tenstorrent (Wormhole y Blackhole) y se ejecutan a traves de `tensix-runner` con kernels compilados (`tensix-kernels`) sobre TT-NN 0.83.0.

No se describe en la documentacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es la metodologia de cuantizacion y su fidelidad: KL medio de 0,0702 frente a BF16 sobre 16.220 posiciones de WikiText-2 y Wikipedia en coreano, y coincidencia en decodificacion greedy a 32 tokens frente a transformers (30+2/32 en 1 o 4 chips y 31+1/32 en 2 chips, con PCC por capa >= 0,999987).

## Capacidades
- Generacion de texto autoregresiva en ingles y chino.
- Ejecucion de inferencia en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-nn y tt-metal.
- Decodificacion greedy (documentada hasta 32 tokens con coincidencia frente a transformers).
- Decodificacion especulativa: la documentacion confirma que el decode trazado usa "MTP off", sin activar decodificacion especulativa en las medias publicadas.
- Compatibilidad con el ecosistema `tensix-runner` y `tensix-bfp-gptq`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso o agentes: no disponible de forma especifica.
- Vision, audio: no disponibles.

## Casos de uso
- Generacion de texto y chat en ingles y chino sobre servidores con NPU Tenstorrent: el modelo se despliega mediante `tensix-runner` sobre uno o varios chips Blackhole p300c, aprovechando el throughput documentado (22,62 tok/s decode con 1 chip, hasta 46,05 tok/s con 4 chips) en escenarios de baja latencia controlada.
- Aplicaciones en vivo con restricciones de energia: el consumo por token documentado es de 3,976 J/tok con 1 chip y 4,350 J/tok con 2 chips, lo que permite planificar presupuestos termicos y de energia para despliegues en edge o planta.
- Servicios de traduccion y generacion bilingue ingles-chino: el modelo cubre ambos idiomas y se beneficia de la fidelidad medida frente a BF16 (KL 0,0702 sobre 16.220 posiciones), lo que minimiza deriva de calidad.
- Investigacion en cuantizacion de bajo bit: el repositorio permite desempaquetar los tiles `bfp4-packed/` a `bfp4-bf16` y comparar con el modelo base Nanbeige4.3-33B para validar pipelines GPTQ en block floating point.
- Prototipado en CI/CD de hardware no-GPU: el modelo sirve para integrar pruebas de generacion en pipelines con Tenstorrent, ya que `tensix-runner` admite prompts en linea de comandos y puede automatizar pruebas de regresion.
- Evaluacion comparativa de hardware: con las cifras publicadas (prefill pp512, decode tg128, d4096 y sostenido por numero de chips) es posible construir tablas de coste por token y comparar configuraciones 1, 2 y 4 chips.
- Entornos con requisitos de cumplimiento Apache 2.0: al mantener la licencia Apache 2.0 del modelo base y documentar las modificaciones en `NOTICE`, el modelo es apto para redistribucion en productos internos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de rendimiento que si se publican son de inferencia en Blackhole p300c (180 W por placa, batch 1, decode trazado con "MTP off"):

| Configuracion | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 711,76 | 22,62 | 21,18 | 22,92 | 91,1 | 3,976 |
| `bfp4-packed/` | 2 | 702,24 | 37,48 | 34,59 | 38,51 | 167,5 | 4,350 |
| `bfp4-packed/` | 4 | 627,00 | 46,05 | 42,48 | 48,29 | 285,8 | 5,918 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (no se aplica al estar orientado a NPU; el modelo empaquetado ocupa 22,092 GB de almacenamiento).
- GPU recomendadas: no aplica. El formato `bfp4-packed/` esta destinado a NPU Tenstorrent Tensix (Wormhole y Blackhole).
- Hardware Tenstorrent soportado: Wormhole y Blackhole. Las cifras publicadas se refieren a Blackhole p300c con limite de placa de 180 W y a TT-QuietBox 2 con 1, 2 o 4 chips en TP2/TP4.
- Cabe en GPU consumer: no, su ejecucion esta ligada a tiles Tensix y a la libreria `tensix-runner`; para usar en GPU habria que despaquetar a BF16 con `tensix-bfp-gptq` y convertir a un formato de GPU.
- Opciones de despliegue: `tensix-runner` con kernels `tensix-kernels` sobre TT-NN 0.83.0 (documentado); vLLM, llama.cpp, Ollama o TGI no se mencionan como soportados.
- Latencia y throughput estimados: ver tabla de benchmarks. Prefill pp512 entre 627,00 y 711,76 tok/s; decode tg128 entre 22,62 y 46,05 tok/s segun numero de chips; decode d4096 entre 21,18 y 42,48 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-Tensix-BFP4 | no disponible (nombre 33B) | no disponible | Tenstorrent Wormhole/Blackhole | Apache 2.0 | Prefill 627,00-711,76 tok/s; decode 22,62-46,05 tok/s (1-4 chips) |
| Nanbeige/Nanbeige4.3-33B (modelo base) | no disponible | no disponible | No especificado (BF16 general) | Apache 2.0 | KL medio 0,0702 frente al cuantizado |
| Otros cuantizados BFP4 de modelos de 33B | no disponible | no disponible | Tenstorrent | no disponible | no disponible |

No se dispone de modelos comparables con datos publicados en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no detallados por el autor; al ser un modelo bilingue ingles-chino hereda los sesgos del modelo base Nanbeige4.3-33B.
- Riesgo de alucinacion: no cuantificado en la documentacion; la cuantizacion introduce una deriva de KL 0,0702 frente a BF16, lo que puede agravar errores en tareas de razonamiento.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; la longitud de contexto no esta indicada, por lo que debe evitarse usarlo en tareas de contexto largo sin validacion previa.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales conocidas; las modificaciones deben reflejarse en el archivo `NOTICE`.
- Hardware muy especifico: no es ejecutable directamente en GPUs; requiere Tenstorrent Wormhole/Blackhole, TT-NN 0.83.0 y `tensix-runner`. Las cifras se midieron con versiones concretas de los repositorios (2026-12-14, 2026-12-15 y 2026-12-16).
- Decodificacion especulativa: las cifras publicadas son con "MTP off"; no representan configuraciones con especulacion activada.
- Proyecto independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; la sostenibilidad del soporte comunitario es un riesgo de produccion.
- Uso de benchmarks: no hay resultados de calidad estandar (MMLU, HumanEval, GSM8K), por lo que la evaluacion debe hacerse con pruebas propias sobre el modelo base.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tensix-BFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-33b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Herramienta BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: ./BENCHMARKS.md en el repositorio
- Licencia: ./LICENSE y ./NOTICE en el repositorio
