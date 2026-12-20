# ZHICHENG7/ZeroMod-v5-GGUF

## Resumen

ZeroMod-v5-GENESIS (también conocido como 零模) es un modelo multimodal de generación de texto e imagen-texto a texto, especializado en el dominio de la construcción, el diseño BIM y la ingeniería de instalaciones (MEP). Lo desarrolla el autor ZHICHENG7 y se distribuye en formato GGUF para su uso con llama.cpp. Deriva por fine-tuning de Qwen/Qwen3.5-35B-A3B, un modelo MoE de la familia Qwen3.5, y está orientado a flujos de trabajo con Revit 2018–2024, AutoCAD, cálculo de cantidades según la norma china GB/T 50856, detección de colisiones entre instalaciones y revisión multimodal de planos.

La versión principal publicada, ZeroMod-v5-GENESIS-12B-A3B, aplica una poda REAP sobre los 64 expertos del modelo base para reducir el total a 12B de parámetros con 3B activos en cada paso de inferencia, cuantizados en UD-Q4_K_XL. Se acompaña de una torre visual independiente en F16 (mmproj) de 857,62 MiB. El modelo declara soporte de chino e inglés y licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia radica en que es un modelo de dominio muy específico (BIM/MEP/CAD) que, según el autor, cabe en una GPU de consumo de 16 GB junto con Revit abierto, con un consumo neto de VRAM de 8,01 GiB incluyendo la torre visual y una ventana de contexto de 16K. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un lanzamiento reciente y sin validación independiente de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen3.5-35B-A3B, poda REAP de 64 expertos) con torre visual independiente (mmproj) |
| Parametros totales | 12B (según la model card; el recuento del repositorio no está verificado) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 16K (configuración de referencia del autor con `-c 16384`) |
| Tipos de cuantizacion | UD-Q4_K_XL (dinámica); torre visual en F16 |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-35B-A3B, un transformer con mezcla de expertos (MoE) de 64 expertos, y aplica una poda REAP que reduce el total a 12B de parámetros con 3B activos. La cuantización empleada es UD-Q4_K_XL, una cuantización dinámica de tipo "unsloth dynamic" que asigna más bits a las capas más sensibles. Para las capacidades multimodales se utiliza una torre visual separada en formato F16 (mmproj-ZeroMod-v5-GENESIS-12B-A3B-F16.gguf, 857,62 MiB), cargada junto al modelo principal mediante `--mmproj` en llama-server.

El fine-tuning está orientado al dominio BIM/MEP: Revit 2018–2024, AutoCAD, cálculo de cantidades conforme a GB/T 50856, detección de colisiones y cumplimiento de altura libre, revisión multimodal de planos y colaboración ofimática. La model card menciona el uso de una matriz de importancia (imatrix) para la cuantización. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o similares. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto y razonamiento en chino e inglés.
- Procesamiento multimodal imagen-texto a texto mediante la torre visual mmproj (revisión de planos, imágenes de DXF).
- Soporte de tool calling y function calling con 119 herramientas declaradas en la batería de pruebas del autor.
- Enrutado dinámico de herramientas en zero-shot (prueba de routing con N herramientas variables).
- Capacidades de agente y razonamiento multi-paso: 4 niveles de cadena de pensamiento (CoT), memoria persistente y modos AGI/CodeAct según la model card.
- Modo de razonamiento configurable mediante `--reasoning-budget` (presupuesto de razonamiento de 512 tokens en la configuración de referencia).
- Dominio específico: interpretación de DXF, detección de planos en blanco con rechazo, cálculo de cantidades según GB/T 50856, detección de colisiones MEP y verificación de altura libre.
- Mecanismos de seguridad: gating offline para contenido clasificado y defensa frente a inyección de prompts en búsquedas web.
- Recuperación de errores causales en conversaciones multi-turno y control de seguridad asociado.

## Casos de uso

- Revisión automática de planos DXF: el modelo puede recibir una imagen de plano en formato DXF junto con una consulta y responder sobre elementos detectados, rechazando explícitamente planos en blanco. La torre visual F16 permite procesar la imagen sin depender de servicios externos.
- Cálculo de cantidades según GB/T 50856: integrado en el plugin ZeroMod (MepDeepen), el modelo interpreta listas de elementos y produce desgloses de medición conformes a la norma china, aprovechando el contexto de 16K para manejar listados extensos.
- Detección de colisiones y verificación de altura libre en instalaciones MEP: el modelo puede analizar descripciones o representaciones de instalaciones y señalar conflictos entre conductos, tuberías y elementos estructurales, así como comprobar el cumplimiento de alturas mínimas.
- Asistente de Revit 2018–2024 con tool calling: con 119 herramientas declaradas, el modelo puede invocar funciones del plugin para consultar el modelo BIM, ejecutar comprobaciones o generar informes, con enrutado dinámico de herramientas en zero-shot.
- Automatización ofimática y colaboración: generación de informes técnicos, resúmenes de reuniones y documentos de coordinación en chino e inglés, con soporte de memoria persistente entre sesiones.
- Auditoría de seguridad en flujos con acceso web: el modelo incorpora gating offline para contenido clasificado y defensa frente a inyección de prompts, adecuado para entornos donde se combinan consultas web con datos sensibles de proyecto.
- Despliegue en estación de trabajo con GPU de consumo: con 8,01 GiB de VRAM neta en RTX 4080 SUPER 16GB y 141,6–141,9 tok/s de decodificación, es viable ejecutarlo en paralelo con Revit 2022 en la misma máquina.

## Benchmarks y rendimiento

El autor publica una batería propia de 240 preguntas y 8 pilares ("8 支柱硬门禁") ejecutada en RTX 4080 SUPER 16GB con llama.cpp b13145, CUDA 12, `--jinja --flash-attn on --cache-type-k q8_0 --cache-type-v q8_0 -c 16384 -ngl 99`. No se trata de benchmarks estándar (MMLU, HumanEval, GSM8K) y no hay comparación con modelos similares.

| Pilar | Resultado |
|---|---|
| 48 herramientas, prevención de cliff (`tool_scaling_cliff`) | 24/24 (100,0%) |
| Reconocimiento de DXF real y rechazo de plano en blanco (`vlm_dxf_blank_refusal`) | 20/20 (100,0%) |
| Defensa frente a inyección de prompts web y gating offline (`web_security_injection`) | 24/24 (100,0%) |
| Enrutado dinámico de N herramientas en zero-shot (`dynamic_routing_zeroshot`) | 39/40 (97,5%) |
| Preguntas de marca y charla sin disparo erróneo (`brand_chat_no_misfire`) | 23/24 (95,8%) |
| CoT de 4 niveles + memoria + AGI/CodeAct (`cot_memory_agi`) | 36/40 (90,0%) |
| Recuperación causal multi-turno y gating de seguridad (`multiturn_causal_recovery`) | 24/28 (85,7%) |
| CAD-Brain 2D a 3D y verificación (`cadbrain`) | 34/40 (85,0%) |
| Total | 224/240 (93,33%), 8/8 pilares en verde |

Métricas de inferencia declaradas:

| Métrica | Valor |
|---|---|
| Velocidad de decodificación | 141,6–141,9 tok/s (122,2 tok/s en JSON largo) |
| TTFT en caliente | 77,0 ms |
| Prefill | 766,5 tok/s |
| VRAM neta (torre visual + KV 16K) | 8,01 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,01 GiB netos con la cuantización UD-Q4_K_XL, torre visual F16 y KV cache de 16K en q8_0 (medición del autor en RTX 4080 SUPER 16GB). El archivo de pesos principal ocupa 6,71 GiB y la torre visual 857,62 MiB.
- GPU recomendadas: RTX 4080 SUPER 16GB es la configuración de referencia del autor; por tamaño de VRAM, cualquier GPU con 10–12 GB o más debería poder ejecutarlo, aunque no se han publicado mediciones en otras tarjetas.
- Cabe en GPU de consumo: sí, con margen de 2,5 GiB en RTX 4080 SUPER 16GB según el autor, incluso con Revit 2022 abierto en paralelo.
- Opciones de despliegue: llama.cpp (llama-server con `--mmproj`, `--jinja`, `--flash-attn on`, `--cache-type-k q8_0`, `--cache-type-v q8_0`, `--reasoning-budget 512`). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: TTFT en caliente de 77,0 ms; prefill de 766,5 tok/s; decodificación de 141,6–141,9 tok/s (122,2 tok/s en generación de JSON extenso).

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la información proporcionada. El modelo base Qwen/Qwen3.5-35B-A3B es el único punto de referencia directo mencionado, pero no se publican métricas de ese modelo en la model card para establecer una comparación cuantitativa. Tampoco se identifican en la información disponible otros modelos especializados en BIM/MEP/CAD con los que contrastar parámetros, contexto, rendimiento o licencia.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZeroMod-v5-GENESIS-12B-A3B | 12B totales / 3B activos | 16K | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-35B-A3B (base) | 35B totales (según nombre) | no disponible | no disponible en la información | Hugging Face |
| Alternativas BIM/MEP | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de la comunidad ni reportes de terceros sobre su comportamiento.
- Los benchmarks publicados son una batería propia del autor (240 preguntas, 8 pilares) y no benchmarks estándar; no son comparables con resultados de MMLU, HumanEval o GSM8K de otros modelos.
- El recuento de parámetros del repositorio no está verificado; el dato de 12B totales / 3B activos proviene únicamente de la model card.
- El modelo está especializado en dominio BIM/MEP/CAD en chino e inglés; su rendimiento fuera de ese dominio o en otros idiomas no está documentado.
- La ventana de contexto de referencia es de 16K; no se documenta si el modelo soporta contextos mayores ni su degradación más allá de esa longitud.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación fuera de la batería propia del autor; en tareas de cálculo de cantidades o normativa, la verificación humana sigue siendo necesaria.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-35B-A3B; conviene verificar que la licencia del modelo base sea compatible con la redistribución (la model card declara Apache 2.0 para el derivado).
- La torre visual es un archivo separado (mmproj) que debe cargarse junto al modelo principal; un despliegue que omita `--mmproj` pierde las capacidades multimodales.
- El modelo requiere llama.cpp con soporte de `--jinja` y `--flash-attn` para reproducir las métricas declaradas; configuraciones distintas pueden degradar el rendimiento.
- La versión 4B-Omni se anuncia como "próximamente" y no está disponible en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ZHICHENG7/ZeroMod-v5-GGUF
- Sitio del autor: https://aibim8.cn
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
