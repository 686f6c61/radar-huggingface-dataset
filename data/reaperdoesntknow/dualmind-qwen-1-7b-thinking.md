# reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking

## Resumen

Dualmind-Qwen-1.7B-Thinking es un ajuste por supervisión (SFT) del modelo Qwen3 de 1.7B efectivos (2.03B totales) desarrollado por reaperdoesntknow, dentro de la línea de trabajo DualMind de Convergent Intelligence LLC. El modelo destila trazas de razonamiento extendido generadas por Claude Opus 4.6, un profesor de frontera, sobre un conjunto de datos curado de cadenas de deliberación de más de 2,5 millones de tokens, con el objetivo de trasladar patrones de razonamiento deliberativo (autocrítica, retroceso, reconsideración y síntesis de hipótesis) a un modelo pequeño apto para despliegue en el borde.

La propuesta técnica es que el bucle cognitivo (explorar, examinar, responder) no se implementa como truco arquitectónico, sino como señal de entrenamiento: al destilar trazas de un profesor que naturalmente muestra razonamiento en múltiples fases, el estudiante absorbe esa estructura mediante SFT estándar. El resultado es un modelo de 28 capas, ventana máxima de 40.960 posiciones, vocabulario de 151.936 tokens y licencia Apache 2.0, que puede ejecutarse en GPU de consumo y en entornos de inferencia edge.

Su relevancia actual radica en la combinación de tamaño reducido (1.7B efectivos, formato BF16 y safetensors) con comportamiento de razonamiento extendido y autocorrección, un patrón habitualmente reservado a modelos mucho mayores. No obstante, la documentación disponible es escueta, el modelo está orientado exclusivamente al inglés y no se publican resultados de benchmarks estándar, por lo que la evaluación debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3ForCausalLM, GQA (16 cabezas de consulta / 8 de clave-valor), activación SiLU |
| Parametros totales | 2.031.739.904 (~2,03B); el autor indica ~1,7B efectivos |
| Parametros activos | No procede (no es un modelo MoE) |
| Longitud de contexto | 40.960 tokens (posición máxima); entrenado con longitud máxima de secuencia de 4.096 |
| Tipos de cuantizacion | No disponible en la información proporcionada; los pesos se distribuyen en BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (precisión BF16); librería transformers |

Datos adicionales de arquitectura: tamaño oculto 2048, 28 capas, dimensión de cabeza 128, capa intermedia 6144, vocabulario 151.936 y tamaño del repositorio de 8,1 GB.

## Arquitectura y entrenamiento

El modelo parte de Disctil-Qwen3-1.7B, un derivado de Qwen3-1.7B que ya había pasado por un ajuste SFT sin censura (DiStil-Qwen3-1.7B-uncensored) y por un refinamiento DISC, y que a su vez sirve como modelo base en la cadena de destilación DistilQwen. Sobre esa base se aplicó un SFT con TRL SFTTrainer en precisión BF16 sobre hardware NVIDIA H100, con 512 pasos totales y aproximadamente 7,4 épocas. El dataset principal es `nohurry/Opus-4.6-Reasoning-3000x-filtered`, un conjunto filtrado de trazas de razonamiento de Claude Opus 4.6 con rechazos eliminados; se menciona además `zai-org/LongWriter-6k` entre las fuentes de datos.

La innovación declarada es la señal de entrenamiento, no la arquitectura: el profesor produce trazas largas con retrocesos, matices y autocorrección, y el estudiante las absorbe por SFT convencional. Las métricas de entrenamiento reportadas son una pérdida de entrenamiento que baja de 1,744 a 1,455, una pérdida de evaluación final de 1,406 (por debajo de la de entrenamiento, lo que según el autor descarta sobreajuste) y una precisión de token que sube del 61,0 % al 67,8 %. No se describe ningún refuerzo adicional (RLHF o DPO) ni innovaciones en decodificación. La model card menciona etiquetas think en las trazas de razonamiento, aunque no detalla el formato exacto de la plantilla de chat más allá de `apply_chat_template`.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia de la familia Qwen3.
- Razonamiento extendido en múltiples fases (exploración, revisión y conclusión) aprendido de trazas de Opus 4.6.
- Autocrítica y autocorrección: el modelo puede retroceder sobre pasos previos y reconsiderar hipótesis, según la documentación del autor.
- Cadenas de deliberación largas, con ventanas de generación recomendadas de 1024 a 2048 tokens y entrenamiento a 4096.
- Razonamiento tipo "thinking" mediante etiquetas think en las trazas de entrenamiento, sin que la model card especifique el protocolo de activación.
- Compatibilidad declarada con text-generation-inference y endpoints compatibles.
- Idioma: únicamente inglés.
- No se menciona soporte de tool calling, function calling, capacidades de agente, visión, audio ni matemáticas especializadas.

## Casos de uso

- Asistente técnico en el borde: el modelo puede ejecutarse en GPU de consumo o dispositivos embebidos con 1.7B efectivos, gestionando consultas de soporte con razonamiento paso a paso limitado al inglés.
- Generación de explicaciones didácticas: al haber sido entrenado con trazas deliberativas, es adecuado para explicar problemas paso a paso en inglés, mostrando exploración, revisión y conclusión en educación o documentación técnica.
- Análisis exploratorio de decisiones en prototipos: útil en scripts de investigación que necesiten ver un razonamiento estructurado y autocorrección antes de una respuesta final, siempre que se acepte la ausencia de garantías de exactitud.
- Evaluación de metodologías de destilación: sirve como caso de estudio reproducible de SFT sobre trazas de razonamiento de un profesor frontera, útil para investigadores que comparen variantes de la familia DualMind.
- Escritura de contenido largo en inglés: el rango de contexto de 40.960 tokens y el conjunto opinado LongWriter-6k lo hacen candidato para borradores extensos, aunque con calidad no verificada.
- Chat conversacional de dominio general en inglés: integrable con transformers o text-generation-inference para pruebas de concepto y demos.
- Experimentos de "thinking mode" en edge: útil como base para estudiar cómo un modelo reducido imita el razonamiento deliberativo de un profesor mayor sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de entrenamiento: pérdida de entrenamiento de 1,744 a 1,455, pérdida de evaluación de 1,406 y precisión de token del 61,0 % al 67,8 %. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 4-5 GB de pesos más la memoria del contexto; con una ventana de 40.960 tokens habría que añadir la KV cache correspondiente, por lo que el límite práctico real depende de la longitud de generación.
- Con cuantización a 8 bits o 4 bits (no documentada oficialmente, pero factible mediante herramientas estándar sobre safetensors) podría bajar de 3 GB y de 2 GB respectivamente.
- GPU recomendadas: H100 para entrenamiento (según la tarjeta). Para inferencia cabría en RTX 4090, RTX 4080, RTX 3090 o incluso en GPUs de 8 GB con cuantización.
- Sí cabe en GPU de consumo, incluida la gama media con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles; llama.cpp u Ollama requerirían conversion a GGUF no distribuida oficialmente.
- Latencia y throughput: no disponibles.
- Parámetros de generación recomendados por el autor: temperatura 0,6-0,8, `top_p` 0,9, `repetition_penalty` 1,1-1,2 y `max_new_tokens` de 1024-2048.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dualmind-Qwen-1.7B-Thinking | 2,03B totales (~1,7B efectivos) | 40.960 (entrenado a 4.096) | SFT sobre trazas de Opus 4.6 | Apache 2.0 | Hugging Face, 1.954 descargas |
| DualMind (reaperdoesntknow) | No disponible | No disponible | SFT sobre LogicInference | No disponible | Hugging Face |
| TopologicalQwen (reaperdoesntknow) | No disponible | No disponible | Destilación TKD de 30B-Thinking | No disponible | Hugging Face |
| Qwen3-1.7B (base) | ~2B | No disponible aquí | Modelo base de la familia | No disponible | Hugging Face |
| Disctil-Qwen3-1.7B | ~2B | No disponible | Base refinada DISC | No disponible | Hugging Face |

No hay datos de rendimiento comparado con ninguno de ellos en la información suministrada.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado, lo que descarta uso en castellano.
- Riesgo de alucinación no evaluado: no existen benchmarks que midan la fiabilidad del razonamiento; el model card no aporta tasas de error.
- Entrenada con trazas de un profesor de frontera: las trazas contienen los sesgos y patrones estilísticos de Claude Opus 4.6, y el pequeño tamaño del estudiante puede provocar que copie la forma del razonamiento sin la competencia subyacente.
- Riesgo de bucles o repetición en cadenas largas, reconocido implícitamente por la recomendación de `repetition_penalty` de 1,1-1,2.
- La documentación es parcial: faltan benchmarks, detalles de cuantización, licencia de los modelos base intermedios y formato exacto de la plantilla de razonamiento.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene verificar las condiciones de los modelos base de la cadena (Qwen3 y modelos intermedios del autor) antes de producción.
- Número de descargas y *likes* bajo (1.954 descargas y 1 *like*), lo que indica poca validación por parte de la comunidad.
- Fecha de creación y última actualización muy recientes (2026-03-30 y 2026-12-31), lo que implica poca trayectoria en producción.
- No apta para tareas de visión, audio, tool calling ni agentes, al no mencionarse esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Modelo base: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Base de la cadena: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Modelo DualMind (familia): https://huggingface.co/reaperdoesntknow/DualMind
- Modelo TopologicalQwen (familia): https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Dataset principal: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset adicional: https://huggingface.co/datasets/zai-org/LongWriter-6k
