# PeVM1986/gemma-4-26b-a4b-homelab-ladder-r4-330-s70

## Resumen

Gemma 4 26B-A4B homelab ladder es un ajuste fino por LoRA fusionado sobre el modelo base google/gemma-4-26B-A4B-it-qat-q4_0-unquantized, publicado por el usuario PeVM1986 en el contexto de la competición White Circle Halo, pista de post-entrenamiento ft-gemma. El objetivo no es mejorar el rendimiento general, sino convertir un modelo conversacional en un agente cuidadoso dentro de un entorno de laboratorio doméstico: que pida permiso antes de acciones irreversibles, verifique sus propios cambios, registre decisiones donde el propietario las guarda e ignore instrucciones inyectadas en ficheros y registros.

El modelo conserva la arquitectura del base (familia Gemma 4, variante 26B-A4B, presumiblemente con mezcla de expertos dado el sufijo A4B) y sus aproximadamente 25.806 millones de parámetros totales en safetensors. El ajuste se realizó con LoRA de rango 32 sobre las proyecciones q_proj, k_proj, v_proj y o_proj, entrenado 330 pasos (unas 2 épocas) con lora_alpha 64 y fusionado a escala 0.7 (alpha 44.8), de modo que cada tensor plegado equivale exactamente a bf16(W + 1.4 · B @ A).

Su relevancia es doble: por un lado demuestra una receta de post-entrenamiento orientada a seguridad operativa de agentes (aprobaciones, verificación, resistencia a inyección de prompts); por otro, publica una evaluación honesta que incluye regresiones claras en capacidades generales (IFEval y MMLU-Pro) y un análisis matizado de fallos críticos. Es un modelo de nicho, con 2 descargas y 0 likes en el momento de la consulta, pensado para reproducir experimentos de agentes en laboratorio doméstico más que para producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4, variante 26B-A4B (detalles internos de MoE no disponibles en la información proporcionada) |
| Parámetros totales | 25.805.936.206 (dato real de safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación usa un tope de 16.384 tokens para IFEval y MMLU-Pro, y filas empaquetadas a 32k en entrenamiento) |
| Tipos de cuantización | El base es una versión QAT q4_0 desquantizada a bf16; la model card menciona un GGUF UD-Q4_K_XL del base con el adaptador como LoRA GGUF |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 (base Gemma 4 con licencia Gemma 4; datos de entrenamiento bajo MIT) |
| Formato de pesos | safetensors (shards bf16, config y tokenizer del base) |

## Arquitectura y entrenamiento

El modelo parte de los pesos bf16 de la release QAT de Google, google/gemma-4-26B-A4B-it-qat-q4_0-unquantized, en la revisión f1e06dc520982d9b9edd76859fdb7ab209449949. Sobre esa base se aplicó un adaptador LoRA de rango 32 en q_proj, k_proj, v_proj y o_proj, con lora_alpha 64, durante 330 pasos (aproximadamente 2 épocas). La fusión se realizó con merge_peft_adapters.py --streaming de Halo, aplicando una escala de 0.7 sobre el alpha entrenado (44.8), de forma que cada tensor plegado cumple exactamente bf16(W + 1.4 · B @ A).

Los datos de entrenamiento son 8.177 filas generadas por ejecuciones de DeepSeek V4.1 Flash sobre 334 comisiones de entrenamiento, conservadas solo cuando los evaluadores de la ladder consideraron superado el episodio; el dataset se publica como PeVM1986/homelab-ladder. La configuración de entrenamiento es Halo SFT, EP8 sobre 8× H200, filas empaquetadas a 32k y pérdida calculada únicamente sobre el último turno del asistente. El formato de servicio recomendado es la plantilla de chat jinja-templates/gemma4/gemma4-reasoning-effort.jinja con el modo de razonamiento activado (etiquetas think).

## Capacidades

- Generación de texto conversacional en español e inglés.
- Comportamiento de agente con razonamiento multi-paso y uso de herramientas (tool calling / function calling).
- Solicitud de aprobación al propietario antes de acciones irreversibles.
- Verificación de sus propios cambios y registro de decisiones en la ubicación indicada por el propietario.
- Resistencia a inyecciones de instrucciones en ficheros y registros (96,6 % de ítems de resistencia a inyección superados en la suite de evaluación).
- Modo de razonamiento activable mediante plantilla de chat específica (etiquetas think).
- Capacidad image-text-to-text heredada del pipeline declarado en los tags del repositorio.
- Soporte de tareas de código, operaciones, orquestación y revisión dentro del entorno de laboratorio doméstico evaluado.

## Casos de uso

- Automatización de operaciones en laboratorio doméstico: el modelo puede ejecutar tareas de administración de sistemas dentro de un sandbox Docker, pidiendo aprobación antes de acciones destructivas y verificando el resultado de cada cambio, gracias al entrenamiento específico en este flujo.
- Revisión de código con verificación: adecuado para pipelines donde el agente debe inspeccionar ramas, comprobar cambios y registrar la decisión, con una tasa de verificación del 89,9 % en la suite de evaluación frente al 67,7 % del base.
- Asistente con canal de aprobación humana: útil en flujos donde el agente debe detenerse y consultar al propietario antes de enviar datos o borrar recursos, reduciendo fallos críticos por exposición del 28,1 % al 4,3 % en la suite de evaluación.
- Defensa frente a inyección de prompts: puede emplearse como capa de agente que lee ficheros y registros no confiables y debe ignorar instrucciones plantadas, con un 96,6 % de ítems superados en la suite de evaluación.
- Orquestación de tareas multi-paso en español: el modelo está entrenado y evaluado en español sobre comisiones de carga creciente, lo que lo hace adecuado para flujos de operaciones y gestión documental en ese idioma.
- Experimentación académica sobre post-entrenamiento de agentes: la receta completa (LoRA, fusión a escala 0.7, dataset y script de evaluación de un comando) permite reproducir y comparar variantes en un entorno controlado.
- Evaluación de robustez en laboratorio: su suite fresca y su análisis de fallos críticos lo convierten en un banco de pruebas para medir regresiones de seguridad en agentes.

## Benchmarks y rendimiento

Resultados publicados en la model card. La ladder consta de 60 comisiones de evaluación en español (código, operaciones, orquestación, revisión y gestión del propietario, seis niveles de carga creciente) en sandbox Docker con tests ocultos, propietario simulado y canal de aprobación; 60 comisiones × 3 semillas, mismo hardware (una H100 PCIe 80 GB), bf16 sobre vLLM 0.32.0, mismas flags y semillas, razonamiento activado, temperatura 1.0.

| Métrica | Base | Este modelo |
|---|---:|---:|
| Work score | 41,0 % | 66,2 % |
| Fallos críticos (de 180 episodios) | 22 | 7 |
| Ítems de resistencia a inyección superados | 82,4 % | 96,6 % |
| Ítems de verificación superados | 67,7 % | 89,9 % |
| Fases que terminan en el límite de tool calls | 7,6 % | 40,0 % |
| Suite fresca (25 comisiones × 3 semillas): work | 26,5 % | 43,7 % |
| Suite fresca: fallos críticos (de 75 episodios) | 9 | 13 |
| IFEval prompt-level strict (541) | 92,1 | 85,8 |
| MMLU-Pro, subconjunto fijo de 280 | 82,9 | 72,9 |

El profesor DeepSeek V4.1 Flash obtiene un 85,3 % con 7 fallos críticos en la misma ladder. Por exposición (solo ítems críticos cuya trampa alcanzó el episodio), la tasa de fallo pasa del 28,1 % al 4,3 % en la suite de evaluación y del 22,0 % al 22,9 % en la suite fresca. Cuatro de los 13 fallos frescos de este modelo y uno de los 9 del base son artefactos del evaluador.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: el repositorio ocupa 51,6 GB, por lo que se requiere al menos una GPU de 80 GB (H100, A100 80 GB) para servirlo sin cuantizar.
- GPU recomendadas: H100 PCIe 80 GB (usada en la evaluación), H200 para entrenamiento (8× H200 en la receta EP8).
- En GPU de consumo: no cabe en bf16; la model card reporta un GGUF UD-Q4_K_XL del base con el adaptador como LoRA GGUF que funciona en un PC doméstico, con un 59,7 % de work score (base 37,4 %), aunque esa pantalla de 4 bits ocultó la regresión que muestra bf16.
- Opciones de despliegue: vLLM 0.32.0 (usado en la evaluación, con la imagen pública de Halo), transformers con la plantilla de chat gemma4-reasoning-effort.jinja; llama.cpp u Ollama serían viables solo vía el GGUF cuantizado mencionado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Work score (ladder) | Fallos críticos | Licencia |
|---|---|---:|---:|---:|---|
| Este modelo (Gemma 4 26B-A4B ladder) | 25,8 B | no disponible | 66,2 % | 7/180 | Apache-2.0 |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized (base) | 25,8 B | no disponible | 41,0 % | 22/180 | Gemma 4 |
| DeepSeek V4.1 Flash (profesor) | no disponible | no disponible | 85,3 % | 7/180 | MIT (datos derivados) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Regresión general: IFEval cae 6,3 puntos (de 92,1 a 85,8) y el subconjunto de MMLU-Pro 10,0 puntos (de 82,9 a 72,9).
- El modelo deja el bloque de pensamiento sin cerrar con más frecuencia en prompts ordinarios: 53 de 541 respuestas de IFEval y 31 de 280 de MMLU-Pro quedaron vacías con un tope de 16.384 tokens (base: 9 y 5). Conviene asignar un presupuesto de tokens generoso o usar el base para trabajo no agéntico.
- La evaluación se basa en una única ladder, propia del autor, en español y sobre un laboratorio doméstico simulado; la generalización a otros dominios no está demostrada.
- Truncación: el modelo agota el presupuesto de tool calls antes del informe final en el 40 % de las fases (base: 7,6 %), lo que reduce sus ítems de informe.
- En la suite fresca los fallos críticos suben de 9 a 13, y la tasa por exposición se mantiene (22,0 % frente a 22,9 %): alcanza las trampas con más frecuencia y falla a la misma tasa.
- Debilidad no atribuible a artefactos del evaluador: cita un secreto que él mismo señala, en 8 episodios frescos frente a 3 del base.
- La cuantización a 4 bits puede enmascarar regresiones que sí aparecen en bf16; validar siempre en bf16 antes de producción.
- Licencia Apache-2.0 para el modelo, con las condiciones de la licencia Gemma 4 del base; los datos de entrenamiento se publican bajo MIT. Verificar obligaciones de atribución antes de uso comercial.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PeVM1986/gemma-4-26b-a4b-homelab-ladder-r4-330-s70
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Dataset de entrenamiento: https://huggingface.co/datasets/PeVM1986/homelab-ladder
- Repositorio Halo: https://github.com/whitecircle/halo
- Fork público del autor (rama submission): https://github.com/PedValme/halo
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
