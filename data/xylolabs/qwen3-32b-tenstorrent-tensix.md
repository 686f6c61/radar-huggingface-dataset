# Xylolabs/Qwen3-32B-Tenstorrent-Tensix

## Resumen

Qwen3-32B-Tenstorrent-Tensix es una exportacion cuantizada del modelo Qwen3-32B de Alibaba Qwen, adaptada especificamente para su ejecucion en NPUs Tensix de Tenstorrent (arquitectura Blackhole). El trabajo lo firma Xylolabs, que aplica su pipeline de cuantizacion post-entrenamiento GPTQ con formato block-floating-point (BFP4, variante `bfloat4_b` de tt-metal) para reducir el peso del modelo de 65,5 GB en BF16 a 20,666 GB empaquetados, manteniendo atencion y MLP cuantizados y el resto de capas en bf16.

El modelo base Qwen3-32B es un transformer denso de 32.000 millones de parametros con 64 capas, atencion GQA y una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante YaRN), entrenado con un esquema de dos fases que combina modo "thinking" y modo "non-thinking" en un mismo checkpoint. Esta exportacion hereda esas capacidades pero las empaqueta para el ecosistema tt-metal/ttnn/tt-forge, de modo que el modelo puede cargarse en hardware Tenstorrent en lugar de GPU convencional.

La relevancia de esta ficha es doble: por un lado demuestra que es viable servir un modelo de 32B en aceleradores de inferencia alternativos a NVIDIA/AMD con perdida de calidad medida (KL medio de 0,0533 frente a BF16 y top-1 del 90,61 % sobre 16.240 posiciones de texto ingles y coreano); por otro, sirve como referencia practica de cuantizacion BFP4 para quienes trabajen con hardware Tensix o quieran evaluar el compromiso precision/espacio en despliegues de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only con atencion GQA (modelo base Qwen3-32B) |
| Parametros totales | 32.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; extensible a 131.072 con YaRN (segun modelo base) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en atencion y MLP; resto en bf16; carpeta `bfp4/` |
| Idiomas soportados | No disponible en la model card (el modelo base Qwen3 soporta multilingue amplio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para Tensix via ttnn); tamano del repo 65,5 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-32B original: un transformer decoder-only denso con 64 capas, normalizacion RMSNorm, activacion SwiGLU y atencion con query-key normalization, disenado para alternar entre razonamiento extendido y respuestas directas. El entrenamiento del modelo base, descrito en el Qwen3 Technical Report (arXiv:2505.09388), combina preentrenamiento a gran escala con un post-entrenamiento en cuatro etapas (long-CoT cold start, RL para razonamiento, mode fusion y RL general) que integra los modos thinking y non-thinking en un solo checkpoint.

Sobre esta base, Xylolabs aplica su herramienta `tensix-bfp-gptq` (v0.4.1) para cuantizar las proyecciones de atencion y MLP a block-floating-point de 4 bits (`bfloat4_b`), manteniendo el resto de tensores en bf16. El resultado se empaqueta con `pack_tensix.py` y se valida con `verify_grid.py`, que comprueban el round-trip de las matrices empaquetadas contra los valores originales. La model card reporta la calidad de la cuantizacion mediante divergencia KL media (0,0533) y top-1 (90,61 %) frente al modelo BF16, evaluados sobre WikiText-2 test y Wikipedia en coreano, tanto en texto plano como con la plantilla de chat.

## Capacidades

- Generacion de texto en modo thinking y non-thinking, heredadas del Qwen3-32B base.
- Razonamiento multi-paso, matematicas y resolucion de problemas con cadena de pensamiento.
- Generacion y comprension de codigo en multiples lenguajes (capacidad del modelo base).
- Soporte de tool calling y function calling (heredado del modelo base Qwen3).
- Capacidades de agente y razonamiento multi-turno con contexto largo (hasta 32K tokens nativos).
- Multilingue: el modelo base Qwen3 cubre decenas de idiomas; la model card solo documenta evaluacion en ingles y coreano.
- Ejecucion en hardware Tenstorrent Blackhole mediante `tensix-runner`; no esta pensado para GPU convencional como destino primario, aunque los pesos pueden cargarse con transformers.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo esta empaquetado para NPUs Tensix Blackhole, por lo que encaja en entornos que ya operan con tarjetas Tenstorrent y quieren servir un 32B sin depender de NVIDIA.
- Razonamiento y analisis tecnico en produccion: el modo thinking del Qwen3-32B permite resolver problemas de varios pasos (diagnostico de errores, planificacion) con contexto de 32K tokens.
- Generacion de codigo asistida: integrable en pipelines de CI/CD o asistentes de IDE usando tool calling para consultar documentacion o ejecutar tests.
- Atencion al cliente multilingue: la ventana de 32K tokens y el soporte multilingue del modelo base permiten conversaciones multi-turno con historial largo.
- Evaluacion de cuantizacion BFP4: util como referencia para investigadores que quieran medir el impacto de block-floating-point de 4 bits en calidad (KL 0,0533, top-1 90,61 %) frente a BF16.
- Investigacion en aceleradores alternativos: sirve para comparar throughput y latencia de Tensix frente a GPU en cargas de 32B y validar pipelines tt-metal/ttnn/tt-forge.
- Procesamiento de documentos largos: con extension YaRN hasta 131K tokens (segun modelo base) puede resumir o extraer informacion de contratos, informes o transcripciones extensas.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo reporta metricas de fidelidad de la cuantizacion frente al modelo BF16:

| Metrica | bfp4 | BF16 (referencia) |
|---|---|---|
| Tamano empaquetado (GB) | 20,666 | 65,52 |
| KL medio a BF16 | 0,0533 | 0 |
| Top-1 (%) | 90,61 | 100 |
| Cobertura de evaluacion | 16.240 posiciones (WikiText-2 test + Wikipedia coreano, plano y chat) | - |

No se han publicado resultados de benchmarks de tareas estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 20,666 GB empaquetados en formato bfp4; el modelo BF16 de referencia ocupa 65,52 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix, arquitectura Blackhole (unica soportada por `tensix-runner` en esta release).
- GPU consumer: los pesos pueden cargarse con transformers en bf16 (requiere ~64 GB de VRAM, fuera del alcance de RTX 4090 de 24 GB); no es el destino previsto.
- Despliegue: `tensix-runner` para Tensix; `transformers` con `device_map="auto"` para carga en GPU/CPU; herramientas de empaquetado `pack_tensix.py` y `verify_grid.py` incluidas en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-32B-Tenstorrent-Tensix (este) | 32B | 32K (131K con YaRN) | BFP4 + bf16 | Apache 2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3-32B (base) | 32B | 32K (131K con YaRN) | BF16 | Apache 2.0 | GPU/CPU generico |
| Qwen3-30B-A3B | 30B totales / 3B activos (MoE) | 32K (131K con YaRN) | BF16, GPTQ, AWQ | Apache 2.0 | GPU/CPU generico |
| Llama-3.3-70B-Instruct | 70B | 128K | BF16, GPTQ, AWQ | Llama 3.3 Community License | GPU/CPU generico |

La comparativa se limita a caracteristicas estructurales; no hay datos de benchmarks de tareas en la informacion disponible para contrastar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: top-1 del 90,61 % frente a BF16 implica que aproximadamente 1 de cada 10 predicciones top-1 cambia respecto al modelo original; el KL medio de 0,0533 es bajo pero no nulo.
- Hardware restringido: `tensix-runner` solo soporta Blackhole en esta release; no hay soporte documentado para Wormhole u otras generaciones Tensix.
- Cobertura de evaluacion limitada: la validacion de calidad se hizo solo sobre ingles y coreano (WikiText-2 y Wikipedia coreano), sin benchmarks de tareas ni otros idiomas.
- Riesgo de alucinacion: inherente al modelo base Qwen3-32B; la cuantizacion puede amplificarlo en dominios especializados no cubiertos por la evaluacion.
- Idiomas: la model card no declara lista de idiomas soportados; el multilingue se hereda del modelo base pero no esta verificado en esta exportacion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE` y las licencias por carpeta (`bfp4/LICENSE`, `bfp4/NOTICE`) antes de redistribuir.
- Fecha de creacion futura (2026-12-04) y cero descargas/likes: la version es muy reciente y no hay evidencia de uso en produccion ni reportes de la comunidad.
- La model card no documenta throughput, latencia ni consumo energetico en Tensix, por lo que no se puede estimar coste operativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-32B-Tenstorrent-Tensix
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramienta tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Licencia Apache 2.0 del modelo: https://huggingface.co/Xylolabs/Qwen3-32B-Tenstorrent-Tensix/blob/main/LICENSE
