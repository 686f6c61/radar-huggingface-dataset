# sallya1c/sally-1.0

## Resumen

Sally 1.0 es un adaptador LoRA publicado por el usuario sallya1c sobre el modelo base Qwen/Qwen3-14B, orientado a salud metabólica, longevidad y salud preventiva. No se trata de un modelo entrenado desde cero, sino de un ajuste fino mediante PEFT (SFT y DPO) que hereda la arquitectura, el tokenizador y la ventana de contexto del modelo Qwen3-14B original. Su propósito es especializar un modelo generalista de 14 000 millones de parámetros en conversación biomédica preventiva, un nicho donde los modelos generalistas tienden a responder con vaguedades o directamente a alucinar.

El repositorio es extremadamente reciente y de escasa tracción: cero descargas y un único like en el momento de redactar esta ficha, con acceso restringido (gated) que obliga a aceptar condiciones en Hugging Face antes de descargar los pesos. El tamaño del repo (0,4 GB) es coherente con un adaptador LoRA y no con un modelo completo, lo que confirma que para usarlo hay que cargar primero Qwen3-14B y aplicar después el adaptador.

La relevancia de esta ficha es doble: por un lado documenta un caso de especialización vertical sobre un modelo abierto con licencia Apache 2.0; por otro, advierte de que la información pública disponible es mínima (sin model card detallada, sin benchmarks, sin dataset documentado), lo que limita seriamente su evaluación rigurosa antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-14B) + adaptador LoRA (PEFT) |
| Parametros totales | 14 000 millones en el modelo base; el adaptador LoRA añade un numero no disponible de parametros entrenables |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-14B; consultar la model card del base) |
| Tipos de cuantizacion | no disponible; al ser un adaptador PEFT, la cuantizacion aplica al modelo base (4-bit/8-bit via bitsandbytes, GGUF no aplicable directamente al adaptador) |
| Idiomas soportados | ingles (en) e indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen3-14B en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-14B, un transformer decoder-only de 14 000 millones de parámetros. El entrenamiento declarado combina SFT (supervised fine-tuning) y DPO (direct preference optimization), una secuencia habitual para primero enseñar el dominio y después alinear las respuestas hacia preferencias humanas. Los tags del repositorio confirman el uso de PEFT y la especialización en salud metabólica, longevidad y salud preventiva.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, la proporción de datos médicos frente a conversacionales, ni los hiperparámetros del LoRA (rango, alpha, módulos objetivo). Tampoco se documenta si hubo revisión por profesionales sanitarios ni filtros de seguridad clínica. Esta ausencia de trazabilidad es el principal caveat técnico del modelo: sin conocer la procedencia de los datos médicos, no es posible evaluar el riesgo de sesgo ni la calidad factual de las respuestas.

## Capacidades

- Generación de texto conversacional multi-turno en inglés e indonesio.
- Especialización declarada en salud metabólica, longevidad y salud preventiva (hábitos, biomarcadores, nutrición, seguimiento).
- Razonamiento general y respuesta a preguntas heredados del modelo base Qwen3-14B.
- Capacidad de código y matemáticas heredada del base, aunque no es el foco del ajuste y puede haberse degradado por el fine-tuning.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para el adaptador; depende de si el entrenamiento preservó estas capacidades del base.
- Modo thinking: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (el base Qwen3-14B es solo texto).

## Casos de uso

- Asistente conversacional de educación sanitaria preventiva: el modelo puede mantener diálogos multi-turno sobre hábitos, sueño, nutrición y factores de riesgo metabólico, apoyándose en la ventana de contexto del base Qwen3-14B para recordar el historial del usuario.
- Triaje informativo no diagnóstico: orientar al usuario sobre qué biomarcadores conviene revisar (glucosa en ayunas, HbA1c, perfil lipídico) y cuándo consultar a un profesional, siempre como capa de información y nunca como sustituto clínico.
- Generación de contenido divulgativo: redactar borradores de artículos o newsletters sobre longevidad y prevención para blogs de salud, con revisión editorial humana obligatoria.
- Prototipado de chatbots de bienestar corporativo: integrar el adaptador en un pipeline interno para empleados, con filtros de seguridad y derivación a servicios médicos cuando se detecten síntomas de alarma.
- Investigación en NLP clínico: usar el adaptador como baseline especializado para comparar con modelos generalistas en tareas de comprensión de texto preventivo, dado su bajo coste de despliegue al ser un LoRA.
- Extracción y resumen de información metabólica: procesar notas o informes de laboratorio en inglés o indonesio y resumir tendencias, siempre con validación humana y sin emitir juicios diagnósticos.
- Localización de contenido sanitario para el mercado indonesio: el soporte nativo de indonesio permite adaptar materiales de prevención metabólica a esa audiencia, un caso poco cubierto por modelos especializados occidentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,4 GB, pero requiere cargar el modelo base Qwen3-14B completo para funcionar.
- VRAM estimada en FP16/BF16 para el base: aproximadamente 28 GB solo en pesos, más overhead de activaciones y KV cache; en la práctica, 32-40 GB según longitud de contexto y batch.
- VRAM estimada en cuantización 4-bit (bitsandbytes NF4): aproximadamente 8-10 GB de pesos, más overhead; viable en GPUs de 16-24 GB.
- GPUs recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) o RTX A6000 (48 GB) para 4-bit u 8-bit.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantización 4-bit y contextos moderados; en 16 GB (RTX 4080, 4060 Ti 16 GB) solo con cuantización agresiva y secuencias cortas.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), vLLM (requiere fusionar el adaptador o usar soporte LoRA multi-adapter), TGI con adaptadores, y llama.cpp/Ollama solo si se fusiona y convierte el modelo completo a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sally 1.0 (este) | 14B (base) + LoRA | no disponible | Salud metabolica y longevidad | Apache 2.0 | Gated en Hugging Face |
| Qwen3-14B (base) | 14B | no disponible en esta ficha | Generalista, multilingue | Apache 2.0 | Abierto |
| Meditron-7B | 7B | 4K aprox. | Medico general | Llama 2 (uso restringido) | Abierto con aceptacion |
| BioMistral-7B | 7B | 8K aprox. | Biomedico | Apache 2.0 | Abierto |

La comparación directa es limitada: Sally 1.0 no publica métricas y su nicho (salud metabólica y longevidad) es más estrecho que el de Meditron o BioMistral, centrados en medicina clínica general. Frente al Qwen3-14B base, Sally 1.0 gana especialización pero pierde generalidad y capacidades potencialmente preservadas del base (código, tool calling) si el fine-tuning no las cuidó.

## Limitaciones y advertencias

- No es un dispositivo médico ni sustituye el criterio de un profesional sanitario; cualquier uso en salud debe incluir derivación clínica y revisión humana.
- Ausencia total de documentación sobre el dataset de entrenamiento: no se puede evaluar sesgo, procedencia de datos médicos ni posible contaminación.
- Riesgo elevado de alucinación en afirmaciones clínicas concretas (dosis, rangos de referencia, interacciones), agravado por la falta de benchmarks publicados.
- Idiomas limitados a inglés e indonesio; el castellano no está declarado como soportado, por lo que su rendimiento en español es incierto.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede bloquear despliegues automatizados o en CI.
- Tracción mínima (0 descargas, 1 like) y autor sin historial verificable: no hay evidencia de comunidad, mantenimiento ni auditorías externas.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base Qwen3-14B debe cumplir también su propia licencia; verificar compatibilidad antes de producción.
- Al ser un adaptador PEFT, el despliegue añade complejidad: hay que gestionar dos artefactos (base + adaptador) y fusionarlos para servir con llama.cpp u Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sallya1c/sally-1.0
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación de Qwen: https://qwen.readthedocs.io
