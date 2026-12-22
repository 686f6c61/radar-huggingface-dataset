# Paultimate/Mistral-5-Nano-Coder-Bastet-Cal4Tier-512

## Resumen

Mistral-5-Nano-Coder-Bastet-Cal4Tier-512 es un pack cuantizado y orientado a código del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario Paultimate. Se trata de una adaptación de un modelo MoE de 95B de parámetros totales y 7B activos, reempaquetada para ejecutarse en una GPU de consumo de 12 GB (RTX 5070) mediante el motor Bastet, un fork de Basalt.

El pack conserva los 512 expertos por capa principal en precisión mixta (MXFP4, Q3 y Q2), con el drafter MTP recortado a 256 expertos, y ocupa 42,41 GiB en disco. No es un formato estándar: no son safetensors ni GGUF, y no carga en llama.cpp, vLLM ni Transformers. Solo funciona con Bastet, lo que limita enormemente su portabilidad frente a otras distribuciones del mismo modelo base.

Su relevancia es experimental: demuestra que un MoE de 95B puede servirse a unos 36 tok/s en una GPU consumer de 12 GB recurriendo a lectura parcial de expertos desde SSD (3,0-4,4 % de las consultas de experto en el equipo de pruebas). Está pensado para desarrolladores que quieran probar modelos grandes en hardware doméstico, no para despliegues de producción estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), según el modelo base; detalles de capas no disponibles |
| Parametros totales | 95B (heredados del modelo base) |
| Parametros activos | 7B (heredados del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta: MXFP4, Q3 y Q2 para expertos; dense-quant iq4_nl en la configuración de ejecución |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con condiciones adicionales) |
| Formato de pesos | Propietario de Bastet (.basalt + .prof); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 95B parámetros totales con 7B activos por token, lo que permite una huella de cómputo por token propia de un modelo de 7B. Este pack no reentrena el modelo: aplica selección de expertos y recuantización. Concretamente, mantiene los 512 expertos por capa principal a precisión mixta (MXFP4, Q3, Q2) y reduce el drafter MTP (multi-token prediction) a 256 expertos.

No hay información disponible sobre el dataset de entrenamiento, número de tokens, composición ni si el modelo base usó RLHF o DPO. La innovación técnica de este pack es el esquema de cuantización mixta combinado con el motor Bastet, que permite cargar un modelo de 95B en 12 GB de VRAM leyendo un pequeño porcentaje de expertos desde SSD en tiempo de inferencia. El autor reporta decodificación especulativa desactivada (`--spec 0`) en las mediciones de velocidad.

## Capacidades

- Generación de texto orientada a código, con especial énfasis en lenguajes como Rust, Python, TypeScript/React, Godot y PowerShell según las pruebas del autor.
- Razonamiento y chat general, aunque el pack está optimizado para código (la suite de código tiene mejor fidelidad que el texto general).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Visión: el autor indica explícitamente que no se probó en este pack.

## Casos de uso

- Asistencia de código en local en una GPU de 12 GB: el pack está diseñado y probado para ejecutarse en una RTX 5070 con 12 GB, permitiendo autocompletado y generación de código sin depender de la nube, a unos 36,8 tok/s en cargas de código.
- Experimentación con modelos MoE de gran tamaño en hardware doméstico: útil para investigadores que quieran estudiar el comportamiento de un MoE de 95B/A7B sin acceso a GPUs de datacenter, aceptando la lectura parcial desde SSD.
- Prototipado de herramientas de desarrollo en Rust y Python: la fidelidad reportada frente al original es alta en estos lenguajes (98,4 % y 97,6 % de acuerdo top-1), lo que lo hace adecuado para generar fragmentos y refactorizaciones en proyectos personales.
- Evaluación de motores de inferencia alternativos: sirve como banco de pruebas para comparar Bastet frente a Basalt u otros motores en términos de velocidad y calidad tras cuantización agresiva.
- Generación de código para proyectos Godot y TypeScript/React: el autor reporta 97,2 % y 97,3 % de acuerdo top-1 respectivamente, por lo que es viable para prototipos de videojuegos y front-end en entornos locales.
- Investigación sobre cuantización mixta de expertos: el pack documenta métricas de perplejidad, divergencia KL y acuerdo top-1 que pueden usarse como referencia para estudiar el impacto de MXFP4/Q3/Q2 en MoE.
- Automatización de scripts de PowerShell: con divergencia KL de 0,019 frente al original, es razonable para generar y revisar scripts administrativos en Windows.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona métricas internas comparando el pack con el modelo original MXFP4:

| Test | Cambio de perplejidad | Divergencia KL | Acuerdo top-1 |
|---|---:|---:|---:|
| Texto general | +3,61 % | 0,082 | 83,5 % |
| Suite de código | +0,59 % | 0,0135 | 97,1 % |
| Chat casual (held out) | +2,82 % | 0,0561 | 86,8 % |

| Perplejidad | Original | Este pack |
|---|---:|---:|
| Texto general | 5,2652 | 5,4555 |
| Suite de código | 1,5804 | 1,5897 |
| Chat casual | 8,5109 | 8,7513 |

| Test de código | Resultado |
|---|---|
| Tauri / Rust, acuerdo top-1 | 98,4 % |
| Python, acuerdo top-1 | 97,6 % |
| TypeScript / React, acuerdo top-1 | 97,3 % |
| Godot, acuerdo top-1 | 97,2 % |
| PowerShell, divergencia KL | 0,019 |
| Godot, divergencia KL | 0,012 |

| Carga de trabajo | tok/s |
|---|---:|
| Código | 36,8 |
| Chat | 35,8 |

Condiciones de medición: prompts cortos, `--spec 0`, `--dense-quant iq4_nl`, motor `misteral.13`, entre 3,0 y 4,4 % de consultas de experto desde SSD. Equipo de pruebas: RTX 5070 12 GB, Ryzen 5 7600X, 32 GB DDR5-6000, NVMe SK hynix P41, Windows 11. El autor advierte que estas pruebas son pequeñas (1.855 tokens puntuados para general y código, 319 para chat) y no equivalen a benchmarks públicos.

## Requisitos de hardware

- VRAM estimada: 12 GB (probado en RTX 5070 de 12 GB); el pack de 42,41 GiB exige lectura parcial de expertos desde SSD.
- GPU recomendadas: RTX 5070 12 GB como mínimo probado; no hay datos para otras GPU.
- Cabe en GPU consumer: sí, en RTX 5070 12 GB según el autor; no hay información sobre otras tarjetas.
- Almacenamiento: SSD NVMe rápido recomendado (el autor usó SK hynix P41) por la lectura de expertos en tiempo de inferencia.
- Opciones de despliegue: exclusivamente Bastet (fork de Basalt). No es compatible con llama.cpp, vLLM, TGI, Ollama ni Transformers.
- Latencia y throughput: 36,8 tok/s en código y 35,8 tok/s en chat en el equipo de pruebas, con decodificación especulativa desactivada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-Coder-Bastet-Cal4Tier-512 | 95B totales / 7B activos (MoE) | no disponible | 36,8 tok/s en RTX 5070; acuerdo top-1 97,1 % en código frente al original | mistral-5-ecosystem-open-weight-license | Solo motor Bastet |
| Mistral-5-Nano-Coder-Bastet-Cal-446 | 95B totales / 7B activos (MoE, menos expertos) | no disponible | Aproximadamente el doble de rápido según el autor | mistral-5-ecosystem-open-weight-license | Solo motor Bastet |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos (MoE) | no disponible | Referencia original MXFP4 | licencia de Mistral (no detallada aquí) | Formatos estándar del modelo base |

## Limitaciones y advertencias

- Formato propietario: los pesos solo cargan en Bastet; no funcionan en llama.cpp, vLLM, TGI, Ollama ni Transformers, lo que impide su uso en la mayoría de pipelines de producción.
- Dependencia de SSD: entre el 3,0 y el 4,4 % de las consultas de experto se leen del disco, por lo que el rendimiento depende críticamente de la velocidad del almacenamiento.
- Cuantización agresiva: los expertos están en MXFP4, Q3 y Q2, con degradación medible frente al original (+3,61 % de perplejidad en texto general, +2,82 % en chat).
- Evaluación limitada: las métricas provienen de pruebas internas pequeñas (1.855 y 319 tokens) y no de benchmarks públicos; no hay datos de MMLU, HumanEval ni GSM8K.
- Visión no probada: el autor indica explícitamente que no se evaluó la capacidad de visión en este pack.
- Idiomas no documentados: no hay información sobre cobertura multilingüe.
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License incluye condiciones adicionales para empresas de model-as-a-service y compañías muy grandes; hay que leerla antes de un uso comercial.
- Sin soporte de la comunidad: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un particular, no Mistral AI.
- Riesgo de alucinación: no hay datos específicos; al ser una cuantización de un modelo base sin evaluación pública, el riesgo es el habitual de un modelo de lenguaje sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Paultimate/Mistral-5-Nano-Coder-Bastet-Cal4Tier-512
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Bastet: https://github.com/Quest79/Bastet
- Motor Basalt (origen del fork): https://github.com/jesdga95/basalt
- Pack alternativo Cal-446 Coder: https://huggingface.co/Paultimate/Mistral-5-Nano-Coder-Bastet-Cal-446
