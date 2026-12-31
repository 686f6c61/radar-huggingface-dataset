# Xylolabs/MiMo-V2.6-Distill-Qwen-9B-NPU40

## Resumen

MiMo-V2.6-Distill-Qwen-9B-NPU40 es una compilación cuantizada y empaquetada del decodificador de texto de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo agéntico de 9.000 millones de parámetros desarrollado por Xiaomi MiMo mediante ajuste supervisado (SFT) sobre Qwen3.5-9B. La versión publicada por Xylolabs se distribuye en formato propietario `n40pack` (precisión W8A16 y W6A16 GPTQ) para tarjetas NPU PCIe, compilada con `xylo-npu-compiler`.

El modelo original está orientado a tareas agénticas: programación, tareas generales con uso de herramientas, codificación visual y ciberseguridad. Su relevancia radica en que es un checkpoint SFT liberado como punto de partida para investigación abierta en RL agéntico, con datos de entrenamiento repartidos entre código (29,9%), general (28,5%), visual (27,4%) y cyber (14,2%), sobre un total de 77.400 millones de tokens (27.200 millones con pérdida).

Esta ficha describe la variante NPU40; conviene tener presente que los archivos usan un layout de contenedor anterior que `npu40-rt` solo podrá cargar tras su conversión, y que la licencia de los archivos compilados es propietaria de Xylolabs, distinta de la MIT del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B (tag `gdn`), decodificador de texto; el modelo base incluye componente visual |
| Parametros totales | 9B (según nomenclatura del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (Global8) y W6A16 GPTQ (Global8) |
| Idiomas soportados | en, zh, ko, multilingual |
| Licencia | xylolabs-proprietary-1.0 (archivos compilados); modelo original MIT; upstream Qwen3.5-9B Apache 2.0 |
| Formato de pesos | `.n40pack` (10,08 GB W8A16; 8,11 GB W6A16 GPTQ); repo de 18,2 GB |

## Arquitectura y entrenamiento

El checkpoint original MiMo-V2.6-Distill-Qwen-9B parte de Qwen3.5-9B (licencia Apache 2.0) y se obtiene por SFT sobre datos generados por MiMo, orientados a agentes. La mezcla de entrenamiento suma 77.400 millones de tokens, de los cuales 27.200 millones son tokens con pérdida: 23.200 M en código (7.300 M con pérdida), 11.000 M en ciberseguridad (4.800 M), 22.000 M en tareas generales (5.700 M) y 21.200 M en dominio visual (9.400 M). No se detalla si hubo RLHF o DPO adicionales en este checkpoint; el modelo se presenta como base para RL agéntico posterior.

La variante NPU40 no modifica la arquitectura: recompila el decodificador de texto para una tarjeta NPU PCIe y lo cuantifica con esquema GPTQ Global8 en dos precisiones. El modelo base soporta un modo de razonamiento activable mediante la plantilla de chat (etiquetas think) y un parser de razonamiento específico (`--reasoning-parser mimo`) en SGLang.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable (`enable_thinking: True`).
- Programación y resolución de tareas de software (SWE Verified, SWE Pro, benchmark interno MiMo Code).
- Tareas agénticas generales con uso de herramientas (Toolathlon-Verified, Terminal Bench 2.1, AutomationBench).
- Ciberseguridad: evaluación en MiMo Cyber (mini).
- Codificación visual: el modelo base incorpora dominio visual (MiMo Visual Coding), aunque esta variante solo incluye el decodificador de texto.
- Multilingüe: inglés, chino, coreano y otros idiomas (tag `multilingual`).
- Integración con el stack OpenAI-compatible vía SGLang, con separación de `reasoning_content` y `content`.

## Casos de uso

- Automatización de tareas de desarrollo: el checkpoint obtiene 61,1 en SWE Verified y 44,6 en SWE Pro (avg@3), por lo que es adecuado para resolución de issues y parcheo de código dentro de pipelines de revisión.
- Agentes de terminal y operaciones: con 37,1 en Terminal Bench 2.1, puede ejecutar flujos de shell multi-paso para tareas de administración y diagnóstico.
- Orquestación de herramientas en producción: 35,2 en Toolathlon-Verified lo sitúa como candidato para agentes que encadenan llamadas a APIs y funciones.
- Evaluación de seguridad ofensiva y defensiva en laboratorio: el dominio cyber (31,3 en MiMo Cyber mini) permite construir bancos de pruebas de análisis de vulnerabilidades, siempre respetando las restricciones de uso.
- Investigación en RL agéntico: al ser un checkpoint SFT abierto (MIT en el original), sirve como inicialización para experimentos de refuerzo sobre tareas de código y agentes.
- Despliegue en hardware NPU: los paquetes W8A16 y W6A16 permiten ejecutar el decodificador en tarjetas NPU PCIe con `npu40-rt`, reduciendo el peso a 10,08 GB y 8,11 GB respectivamente.
- Asistentes multilingües: cobertura de inglés, chino y coreano en un único modelo de 9B.

## Benchmarks y rendimiento

Resultados del checkpoint SFT original (según el informe técnico de MiMo-V2.6); no se han publicado mediciones específicas de la versión NPU40 cuantizada.

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---:|---:|
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini)† | avg@3 | 19,5 | 51,6 |
| Cyber | MiMo Cyber (mini)† | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini)† | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini)† | avg@1 | 61,7 | 64,0 |

† Conjuntos de evaluación internos.

## Requisitos de hardware

- Hardware objetivo: tarjeta NPU PCIe compatible con el formato `n40pack` y el runtime `npu40-rt`; no está pensado para GPU convencional.
- Tamaño en disco/memoria de los pesos: 10,08 GB (W8A16 Global8) y 8,11 GB (W6A16 GPTQ Global8); el repositorio completo ocupa 18,2 GB.
- No se especifican requisitos mínimos de memoria del sistema, ni VRAM equivalente, ni modelos de NPU concretos.
- No se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI para estos paquetes; el modelo base original se sirve con una build reciente de SGLang con soporte Qwen3.5.
- Latencia y throughput: no disponibles.
- Advertencia de despliegue: los archivos actuales emplean un layout de contenedor anterior y `npu40-rt` solo podrá cargarlos después de que copias convertidas los sustituyan en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-NPU40 | 9B | no disponible | No medido en versión NPU | Xylolabs propietaria 1.0 (compilados) | HF, formato n40pack |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B | no disponible | SWE Verified 61,1; Terminal Bench 37,1 | MIT | HF, pesos originales |
| Qwen/Qwen3.5-9B | 9B | no disponible | SWE Verified 60,0; Terminal Bench 27,0 | Apache 2.0 | HF |
| MiMo-V2.6-Pro-RL | no disponible | no disponible | Referencia del informe técnico | no disponible | HF |

## Limitaciones y advertencias

- La licencia de los archivos compilados es propietaria (xylolabs-proprietary-1.0), con restricciones comerciales que deben revisarse antes de cualquier uso en producción; el modelo original es MIT y el upstream Qwen3.5-9B es Apache 2.0.
- Los paquetes actuales requieren conversión previa para cargarse con `npu40-rt`; no son directamente utilizables.
- Solo se distribuye el decodificador de texto: las capacidades visuales del modelo base no están disponibles en esta variante.
- Riesgo de alucinación inherente a modelos de 9B en tareas agénticas; los benchmarks son avg@1/avg@3 y no garantizan fiabilidad en producción.
- Idiomas soportados limitados a inglés, chino, coreano y multilingüe genérico; el rendimiento en castellano no está evaluado.
- Restricciones de uso del modelo original: prohibido uso ilegal, militar, actividades cibernéticas maliciosas, vulneración de derechos de terceros o tratamiento de datos personales sin base legal.
- No hay datos de latencia, throughput ni degradación por cuantización W8/W6 en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-NPU40
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Revisión del modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B/tree/4ebd5043501b335f24e4968767f3995ab43e60a4
- Upstream Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Compilador NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de SGLang: https://docs.sglang.io/get_started/install.html
- Referencia del informe técnico: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
