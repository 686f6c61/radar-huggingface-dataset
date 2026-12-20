# prithivMLmods/NVIDIA-Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de pesos abiertos desarrollado por NVIDIA, con 31.577.940.288 parámetros totales y aproximadamente 3.000 millones activos por token, disenado para programación agéntica y uso complejo de herramientas. Se trata de un modelo híbrido Mixture-of-Experts post-entrenado a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, construido sobre la arquitectura `NemotronHForCausalLM` (`nemotron_h`).

El modelo combina 52 capas (23 Mamba, 23 MoE y 6 de atención), con 128 expertos enrutados con top-6 más un experto compartido, 32 cabezas de consulta y 2 de clave/valor, y una ventana de contexto de 1.048.576 tokens. Se ha entrenado mediante Cascade RL y destilación on-policy multidominio (MOPD) sobre casi un millón de entornos que cubren ingeniería de software, uso de terminal, desarrollo front-end, ciberseguridad y creación 3D.

La ficha corresponde a la cuantización GGUF publicada por el usuario prithivMLmods, que ofrece el modelo en una amplia gama de niveles de cuantización (de Q2_K a Q6_K) para ejecución con llama.cpp. El modelo se distribuye bajo la licencia OpenMDW License Agreement v1.1 y soporta harnesses como mini-swe-agent, Claude Code, OpenCode y OpenHands.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mixture-of-Experts (`NemotronHForCausalLM`, `nemotron_h`): 52 capas (23 Mamba, 23 MoE, 6 de atención) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | ~3B por token (128 expertos enrutados, top-6, más 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement v1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base se distribuye en BF16 |

## Arquitectura y entrenamiento

Cascade-3-30B-A3B emplea una arquitectura híbrida que mezcla capas Mamba (modelos de espacio de estados), capas MoE y capas de atención clásica en un total de 52 capas. El bloque MoE utiliza 128 expertos enrutados con enrutamiento top-6 y un experto compartido adicional, lo que permite un modelo de 31.6B parámetros con solo unos 3B activos por token. La configuración de atención usa 32 cabezas de consulta y 2 de clave/valor, y la ventana de contexto alcanza 1.048.576 tokens.

El entrenamiento se basa en Cascade RL y destilación on-policy multidominio (MOPD) sobre casi un millón de entornos que abarcan ingeniería de software, uso de terminal, programación front-end, ciberseguridad y creación 3D. El modelo parte de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16. Para despliegue en BF16 en GPUs NVIDIA Hopper y Blackwell se recomienda vLLM (>=0.25.1) con el parser de razonamiento `nano_v3` y el parser de tool-call `qwen3_coder`.

## Capacidades

- Generación de texto y razonamiento complejo, con modo de razonamiento (etiquetas think) gestionado mediante el parser `nano_v3`.
- Programación agéntica: resolución de tareas de ingeniería de software, parcheo de repositorios y trabajo con entornos de terminal.
- Uso de herramientas (tool calling / function calling) mediante el parser `qwen3_coder`.
- Razonamiento multi-paso y soporte de agentes, compatible con harnesses como mini-swe-agent, Claude Code, OpenCode y OpenHands.
- Capacidades matemáticas y de razonamiento científico (evaluado en AIME26 y GPQA-Diamond).
- Ciberseguridad y análisis de entornos (evaluado en CyberGym).
- Creación 3D y desarrollo front-end.
- Capacidades multilingües: no disponible (no se detallan idiomas soportados).

## Casos de uso

- Resolución automática de incidencias en repositorios (SWE-bench style): el modelo puede recibir un problema de un repositorio y generar un parche, aprovechando su ventana de 1.048.576 tokens para cargar contexto amplio del código y su entrenamiento específico en ingeniería de software.
- Agentes de terminal autónomos: integrado en harnesses como mini-swe-agent u OpenHands, el modelo ejecuta comandos, interpreta salidas y encadena pasos multi-paso para tareas de administración y desarrollo.
- Asistentes de programación en IDE: con soporte de tool calling y contexto de 1M tokens, puede integrarse en flujos tipo Claude Code u OpenCode para autocompletado, refactorización y generación de código en proyectos grandes.
- Análisis de seguridad y ciberseguridad: su entrenamiento en CyberGym lo hace adecuado para tareas de auditoría, análisis de vulnerabilidades y razonamiento sobre entornos de seguridad.
- Desarrollo front-end asistido: generación y modificación de componentes de interfaz dentro de pipelines de desarrollo, con capacidad de razonamiento sobre el estado del proyecto.
- Automatización de tareas de razonamiento matemático y científico: con resultados en AIME26 y GPQA-Diamond, puede emplearse en entornos educativos o de investigación para resolver problemas complejos paso a paso.
- Creación de contenido 3D y escenas: el modelo cubre dominios de creación 3D en su entrenamiento, útil para generar descripciones, scripts o configuraciones de escenas.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| SWE Pro V2 | 95.3 |
| SWE Pro V2 (Hard) | 79.2 |
| SWE Verified | 75.7 |
| SWE Multilingual | 73.1 |
| Terminal Bench 2.1 | 85.3 |
| NL2Repo | 55.6 |
| CyberGym | 74.5 |
| BrowseComp | 70.5 |
| Tau3 | 72.9 |
| AIME26 | 93.8 |
| LiveCodeBench v6 | 84.2 |
| GPQA-Diamond | 84.8 |

No se han publicado en la información disponible resultados comparativos con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización GGUF: Q2_K ~17.9 GB, Q3_K_S ~17.9 GB, Q3_K_M ~19.8 GB, Q3_K_L ~20.7 GB, Q4_0 ~18 GB, Q4_1 ~19.9 GB, Q4_K_S ~21.9 GB, Q4_K_M ~24.5 GB, Q5_0 ~21.9 GB, Q5_1 ~23.8 GB, Q5_K_S ~23.8 GB, Q5_K_M ~26 GB, Q6_K ~33.5 GB. Hay que sumar overhead de contexto KV (la ventana de 1M tokens incrementa sustancialmente la memoria con contextos largos).
- GPUs recomendadas: en BF16, NVIDIA Hopper y Blackwell según la model card (vLLM >=0.25.1). Para cuantizaciones GGUF, GPUs consumer de 24 GB (RTX 4090) pueden ejecutar Q4_K_M o Q5_K_M con contextos moderados; Q6_K requiere ~33.5 GB, apto para A100 40GB, H100 o RTX 5090/6000 Ada.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) con cuantizaciones Q4_K_M o inferiores y contextos moderados; Q2_K/Q3_K caben en GPUs de 16-20 GB.
- Opciones de despliegue: llama.cpp (cuantizaciones GGUF), vLLM (>=0.25.1 en BF16 para Hopper/Blackwell), text-generation-inference (etiqueta del repo), Ollama (formato GGUF compatible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada para establecer una comparativa con alternativas de la misma categoría. Los modelos comparables serían otros MoE de ~30B con ~3B activos y contexto largo, pero no hay cifras disponibles en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; como modelo generativo, es esperable en tareas fuera de sus dominios de entrenamiento.
- Limitaciones de contexto o idioma: la ventana de 1M tokens requiere memoria considerable; los idiomas soportados no están detallados, por lo que el rendimiento multilingüe no está verificado.
- Restricciones de licencia: OpenMDW License Agreement v1.1; revisar los términos de uso comercial en el enlace de la licencia antes de desplegar en producción.
- Caveats para producción: las cuantizaciones de 2 y 3 bits degradan la calidad (la propia model card las describe como de calidad baja o muy baja); las cuantizaciones Q4_K_M, Q5_K_M y Q6_K son las recomendadas. El despliegue en BF16 requiere vLLM >=0.25.1 y GPUs Hopper/Blackwell. El repositorio GGUF tiene 5 descargas y 1 like en el momento de la consulta, por lo que su validación comunitaria es limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/NVIDIA-Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor de la cuantización: https://huggingface.co/prithivMLmods
