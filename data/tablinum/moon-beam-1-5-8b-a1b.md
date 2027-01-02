# tablinum/Moon-Beam-1.5-8B-A1B

## Resumen

Moon-Beam 1.5 · 8B-A1B (Preview, `GRPO-R3`) es un modelo de mezcla de expertos (MoE) de pesos abiertos desarrollado por tablinum, construido a partir de Moon-Beam 1.0 (`merged-r2`). Con 7,89 mil millones de parámetros totales y aproximadamente 1.000 millones de parámetros activos por token, emplea una arquitectura híbrida denominada `bailing_hybrid` (18 capas KDA y 6 capas MLA) con 128 expertos enrutados, selección top-8 y un experto compartido.

El modelo resuelve el problema de obtener razonamiento y generación de código de calidad con un coste de cómputo por token reducido, gracias a su naturaleza MoE de ~1B activos. Es relevante ahora porque el autor publica un ecosistema completo de formatos (BF16, FP8, GGUF con MTP y MLX 4/8 bits) y métricas de benchmarks propias orientadas a razonamiento (MATH-500, AIME, GPQA Diamond), además de flujos experimentales como Adaptive Swarm y RalphLoop.

Esta ficha corresponde a la versión Preview del checkpoint completo en BF16 (`safetensors`, 15,81 GB), compatible con SGLang, vLLM y Transformers de forma stock. El modelo está orientado principalmente a inglés y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts híbrida (`bailing_hybrid`: 18 capas KDA + 6 capas MLA; 128 expertos enrutados top-8 + 1 experto compartido) |
| Parametros totales | 7,89B |
| Parametros activos | ~1B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); formatos derivados: FP8 Block-128 (`ue8m0`), GGUF (desde `Q8_0` hasta `LB3-IQ1_S-Ultra-Healed` de 1 bit) y MLX 4b/8b |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16); repos derivados en GGUF y MLX |

Nota: el recuento de parámetros figura como no verificado por el proveedor de la ficha; no se infiere el tamaño de pesos ni la VRAM a partir de él.

## Arquitectura y entrenamiento

Moon-Beam 1.5 emplea una arquitectura Mixture-of-Experts híbrida con atención `bailing_hybrid`, compuesta por 18 capas KDA (atención lineal de tipo kernel) y 6 capas MLA (Multi-head Latent Attention), y con 128 expertos enrutados, selección top-8 y un experto compartido por token. El modelo se construye a partir de Moon-Beam 1.0 (`merged-r2`) y esta versión Preview corresponde al checkpoint `GRPO-R3`, lo que indica entrenamiento con Group Relative Policy Optimization (GRPO) sobre una base ya entrenada.

La model card menciona además un ecosistema de técnicas asociadas: flujos RalphLoop y Adaptive Swarm para razonamiento iterativo, especulación MTP en la capa 24 (cabeza draft de 0,55 GB) en los formatos GGUF, y una escalera de precisión denominada Lite-Beam v3 (con cuantización bit-exact PO2 y curación de expertos a 1 bit). No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni la presencia de RLHF/DPO más allá de la referencia a GRPO.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento matemático y de lógica (evaluado en MATH-500, AIME 24/26 y GPQA Diamond).
- Generación de código: el demo "Orbit Editions" produjo código funcional (storefront con seis componentes de UI) en 22,6 segundos en modo single pass.
- Razonamiento iterativo y multi-paso mediante los flujos RalphLoop y Adaptive Swarm (verificación en navegador, votación entre candidatos y retorno del mejor resultado).
- Modo de razonamiento extendido con reducción de tokens: una respuesta típica usa una mediana de 617 tokens frente a 894 en Moon-Beam 1 (31% menos); las ejecuciones swarm promedian 11.488 tokens por pregunta frente a 16.397 en la versión anterior.
- Decodificación especulativa MTP (capa 24) disponible en los formatos GGUF.
- Soporte de tool calling / function calling: no disponible (no se documenta en la información proporcionada).
- Capacidades de visión o audio: no disponibles.
- Multilingüe: limitado a inglés (idioma declarado: `en`).

## Casos de uso

- **Generación de interfaces web automatizadas**: el modelo puede construir componentes de UI (prueba documentada: storefront de tres impresiones, seis componentes y galería) a partir de un brief en lenguaje natural, útil para prototipado rápido o maquetación asistida.
- **Razonamiento matemático de precisión**: el uso de GRPO y los flujos RalphLoop/Adaptive Swarm lo orientan a resolver problemas de MATH-500, AIME y GPQA Diamond con verificación iterativa, adecuado para tareas de tutoría o resolución de problemas complejos.
- **Pipelines de agente con auto-verificación**: el patrón Adaptive Swarm (generar varias candidaturas, comprobar en navegador, votar y seleccionar) encaja en flujos donde el coste de una pasada única tiene riesgo de fallo (como demuestra el demo, donde la build 2 fallaba al tercer clic).
- **Despliegue económico en GPUs de consumo**: con ~1B de parámetros activos por token y formatos GGUF desde `Q4_K_M` hasta 1 bit, permite ejecutar el modelo en tarjetas como RTX 4050 Laptop (prueba realizada con llama.cpp b13368).
- **Integración en infraestructura estándar**: el checkpoint BF16 es compatible stock con SGLang, vLLM y Transformers, lo que permite usarlo en pipelines de servicio sin adaptadores personalizados pese a requerir `custom_code`.
- **Prototipado en Apple Silicon**: los builds MLX (4b/8b) y MLX 8-bit permiten ejecutar el modelo en Mac sin conversión adicional.
- **Análisis y generación de código en producción**: la generación funcional documentada y el soporte de formatos cuantizados lo hacen apto para tareas de asistencia en generación de código, aunque con verificación posterior obligatoria.

## Benchmarks y rendimiento

El autor declara que la Preview incluye benchmarks emparejados de uso previsto (AdaptiveSwarm y RalphLoop @ 2K sobre MATH-500, AIME 24/26, GPQA Diamond, además de held-out RLVR RalphLoop y W2-Hard) y un test público de "public hold" con la cuantización de 2,57 GB `LB3-IQ1_S-Ultra-Healed`. Sin embargo, **no se proporcionan las cifras concretas de estos benchmarks en la información disponible**.

| Benchmark | Resultado |
|---|---|
| MATH-500 | no disponible |
| AIME 24/26 | no disponible |
| GPQA Diamond | no disponible |
| W2-Hard (held-out) | no disponible |

Como datos medidos sí documentados:

| Metrica | Valor |
|---|---|
| Tokens medios por respuesta (mediana) | 617 (frente a 894 en Moon-Beam 1) |
| Tokens medios en modo swarm | 11.488 por pregunta (frente a 16.397 en Moon-Beam 1) |
| Demo Orbit Editions single pass | 22,6 s (código funcional generado) |
| Demo Orbit Editions Adaptive Swarm | 103,8 s (5 builds, votación y checks de navegador) |

*Condiciones de la demo: GGUF Q4_K_M, llama.cpp b13368, KV cache Q4_0, temperatura 1.0, RTX 4050 Laptop; los tiempos excluyen carga del modelo y ediciones de preview.*

## Requisitos de hardware

- **VRAM para inferencia (según cuantización)**: no disponible de forma explícita en la información proporcionada; el tamaño del repo BF16 es de 15,81 GB y los formatos derivados publican tamaños de 2,57–15,80 GB (GGUF), 8,43 GB (FP8), 4,93 GB (MLX 4b) y 8,88 GB (MLX 8-bit).
- **GPU recomendadas**: no disponibles de forma explícita. El autor no lista GPUs recomendadas; la única referencia de hardware es una RTX 4050 Laptop con GGUF Q4_K_M.
- **Consumer GPU**: verificado en una RTX 4050 Laptop (gama de entrada portátil) con GGUF Q4_K_M; los formatos MLX 4b/8b están orientados a Apple Silicon.
- **Opciones de despliegue**: SGLang, vLLM y Hugging Face Transformers (compatibilidad single-pass stock para BF16); llama.cpp para GGUF (incluyendo MTP y `tablinum.json`); MLX para Apple Silicon.
- **Latencia y throughput**: no disponibles más allá de los tiempos de la demo (22,6 s single pass y 103,8 s swarm en las condiciones indicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Moon-Beam 1.5 8B-A1B (Preview) | 7,89B | ~1B | no disponible | benchmarks declarados sin cifras públicas | MIT | HF: BF16, FP8, GGUF, MLX |
| Moon-Beam 1.0 (merged-r2) | no disponible | no disponible | no disponible | versión base de la que deriva 1.5 | MIT | HF (modelo base citado) |
| inclusionAI/Ling-3.0-tiny-fp8 | no disponible | no disponible | no disponible | el layout FP8 de 1.5 coincide con el suyo | no disponible | HF (referencia de formato) |

No se dispone de datos de rendimiento comparativo entre Moon-Beam 1.5 y modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- **Estado preview**: es una versión preview (`GRPO-R3`), por lo que la estabilidad y las métricas pueden cambiar en futuras revisiones.
- **Idioma**: soporta únicamente inglés (declarado en la model card); no se garantiza calidad en castellano ni en otros idiomas.
- **Longitud de contexto**: no disponible; aplicaciones que necesiten ventanas largas deberán verificarlo antes de adoptar el modelo.
- **Riesgo de alucinación e incorrección en código**: el propio demo demuestra que en una pasada única algunas builds fallan (build 2 crasheaba al tercer clic, build 3 usaba rutas de imagen erróneas, build 4 mostraba todos los títulos y precios a la vez); se requiere verificación posterior.
- **Dependencia de `custom_code`**: el repositorio incluye código personalizado (`custom_code`), lo que puede complicar la integración en entornos que no permitan código remoto.
- **Recuento de parámetros no verificado**: el proveedor de la ficha marca el recuento como no verificado; no se debe inferir VRAM a partir de él.
- **Licencia MIT**: permite uso comercial sin restricciones adicionales documentadas, pero al ser una preview conviene reevaluar la licencia en versiones estables.
- **Cuantizaciones extremas**: los formatos de 1 bit (`LB3-IQ1_S-Ultra-Healed`) son experimentales y conllevan degradación de calidad no cuantificada en la información disponible.
- **Datos incompletos**: no hay cifras públicas de benchmarks, contexto ni composición del entrenamiento, lo que complica una evaluación rigurosa previa a producción.

## Enlaces

- Hugging Face (checkpoint principal BF16): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B
- Moon-Beam 1.0 (modelo base): https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- GGUF: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-GGUF
- FP8: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-FP8
- MLX (4b/8b): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX
- MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX-8bit
- Video demo Orbit Editions: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B/resolve/main/assets/orbit-editions.mp4
- CSV de votos del demo: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B/resolve/main/assets/orbit-editions-votes.csv
- Referencia de formato FP8 citada por el autor (inclusionAI/Ling-3.0-tiny-fp8): no disponible como enlace directo en la información proporcionada
