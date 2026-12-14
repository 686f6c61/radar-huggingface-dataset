# Thox-ai/ThoxMini-125M-role

## Resumen

ThoxRole-125M es un ajuste fino completo del modelo base Thox-ai/thox-micro-125m, desarrollado por THOX.ai, orientado a funcionar como modelo de rol de dispositivo ("device-role") para la persona ThoxMini. Con 125 millones de parámetros, está diseñado para ejecutarse en entornos locales y de borde, respondiendo a comandos locales del dispositivo y delegando al host cualquier petición que exceda su ámbito, en lugar de inventar respuestas. Se distribuye con pesos en safetensors y una cuantización GGUF Q4_K_M, lo que permite su despliegue en hardware de consumo y en dispositivos con presupuestos de memoria reducidos.

El modelo se entrenó mediante un ajuste fino completo sobre un corpus autoría de THOX compuesto por 1.565 turnos de rol de dispositivo y conversación. Su relevancia actual radica en la tendencia hacia asistentes "local-first" y "on-device", donde la privacidad y la latencia importan más que la amplitud de conocimiento: el modelo está calibrado explícitamente para deferir (derivar al host) en lugar de fabricar información, una propiedad valiosa para sistemas embebidos y asistentes de dispositivo.

Se trata de un modelo de investigación publicado, no de un producto cualificado para producción: el propio autor indica que el soporte on-device en ThoxMini está pendiente de una prueba registrada y que existen defectos conocidos en el corpus de entrenamiento. La licencia Apache-2.0 facilita su uso comercial y su modificación, aunque con las advertencias técnicas que se detallan más abajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (según tags y librería GGUF); detalles de capas y atención no disponibles |
| Parámetros totales | 123.587.328 (≈125M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M; pesos completos en safetensors (probablemente FP16/BF16, no confirmado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 247.186.968 B) y GGUF Q4_K_M (84.664.768 B) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un transformer de tipo llama, tal como se desprende de los tags (`llama`) y del formato GGUF, con 123,5 millones de parámetros. No se detallan en la model card el número de capas, la dimensión oculta, el número de cabezas de atención ni la longitud de contexto nativa. El modelo base es Thox-ai/thox-micro-125m, del que tampoco se especifican los datos de preentrenamiento (número de tokens, composición del dataset).

El ajuste fino es un full fine-tune sobre un corpus autoría de THOX de 1.565 turnos de rol de dispositivo y conversación. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación posteriores al ajuste supervisado. La innovación técnica destacable no es arquitectónica sino de comportamiento: el modelo está entrenado para responder comandos locales y deferir explícitamente al host cuando la petición excede su rol, con el objetivo de minimizar fabricaciones. La model card reporta que, en prompts retenidos fuera del corpus, el modelo defirió ante preguntas sobre hechos de la empresa con cero fabricaciones y sin filtración del corpus de entrenamiento.

## Capacidades

- Generación de texto conversacional breve y de baja profundidad, adecuada para respuestas de dispositivo.
- Respuesta a comandos locales del dispositivo (status, comandos de rol) dentro del corpus de entrenamiento.
- Deferencia controlada: deriva al host las peticiones que exceden el rol del dispositivo, en lugar de inventar respuestas.
- Conversación multi-turno de rol de dispositivo, según el corpus de 1.565 turnos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente de rol de dispositivo en un host emparejado: el modelo responde a comandos locales de estado y configuración del dispositivo ThoxMini, y deriva al host las consultas que exceden ese ámbito, lo que encaja con su entrenamiento específico de rol.
- Respuestas de estado y telemetría local: con 125M parámetros y Q4_K_M de 0,08 GB, puede ejecutarse en dispositivos con presupuesto de memoria de 2 GB o más (ThoxAir) para ofrecer respuestas de estado sin depender de la nube.
- Asistente local-first con privacidad por diseño: al ejecutarse en el dispositivo o en el host, los comandos y datos del usuario no salen del entorno, lo que resulta adecuado para escenarios donde la confidencialidad es prioritaria.
- Enrutador de intenciones con deferencia: el modelo puede actuar como primera capa que clasifica si una petición es local o debe escalarse al host, reduciendo llamadas innecesarias a modelos mayores.
- Prototipado de personas de dispositivo: sirve como base para experimentar con ajustes finos de rol en hardware de borde, gracias a su licencia Apache-2.0 y a su reducido tamaño.
- Pruebas de integración en pipelines de CI para asistentes embebidos: su formato GGUF y su compatibilidad con Ollama y llama.cpp permiten validar flujos de conversación de dispositivo en entornos automatizados con requisitos mínimos de hardware.
- Demostraciones educativas de modelos pequeños: útil para ilustrar el comportamiento de deferencia y los límites de un modelo de 125M en cursos y talleres de IA en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que no hay resultado THOX GATE49 publicado para este modelo y que la evaluación se limita a observaciones cualitativas sobre prompts retenidos (cero fabricaciones en preguntas de hechos de empresa y respuestas correctas en comandos de dispositivo dentro del corpus).

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 0,08 GB (84,7 MB); los pesos safetensors completos ocupan 0,25 GB (247,2 MB).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1 GB de memoria libre es suficiente. No se detallan modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en CPU; el modelo base de 125M es trivial para hardware actual.
- Opciones de despliegue: Ollama (`ollama run hf.co/Thox-ai/ThoxRole-125M:Q4_K_M`), llama.cpp (`llama-cli`), y descarga directa del GGUF o de los safetensors desde Hugging Face. No se documentan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. La model card no reporta mediciones en dispositivo; el soporte on-device en ThoxMini está pendiente de una prueba registrada.
- Compatibilidad con dispositivos THOX: según la tabla del autor, el GGUF Q4_K_M cabe en ThoxAir 4 GB, ThoxMini 12 GB, ThoxClip 12 GB y ThoxUltra 16 GB, y en ThoxKey con host de 4 GB+ de RAM. Estas cifras son calculadas a partir del tamaño del archivo, no medidas en dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| ThoxRole-125M | 125M | No disponible | Inglés | Apache-2.0 | Rol de dispositivo y deferencia |
| Thox-ai/thox-micro-125m (base) | 125M | No disponible | Inglés | No disponible en la información | Modelo base del que deriva el ajuste |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 tokens (versión base) | Inglés | Apache-2.0 | Modelo pequeño generalista |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Multilingüe | Apache-2.0 | Modelo pequeño generalista |

La comparativa con SmolLM-135M y Qwen2.5-0.5B se ofrece como referencia de categoría (modelos pequeños para borde), pero no se dispone de datos de rendimiento comparables publicados para ThoxRole-125M, por lo que no es posible establecer una comparación cuantitativa de benchmarks. El modelo base thox-micro-125m figura como origen del ajuste, pero sus especificaciones completas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Defectos conocidos del corpus: el modelo usa ocasionalmente "the key" donde debería decir "the mini" (redacción específica del dispositivo incorrecta) y sobre-defiere en preguntas de identidad (no se nombra a sí mismo). El autor indica que ninguno de los dos defectos fabrica información y que ambos tienen una ruta de corrección registrada.
- Modelo de 125M: por diseño ofrece respuestas cortas y poco profundas; no es adecuado para razonamiento complejo, matemáticas avanzadas ni generación de código de calidad.
- No cualificado en hardware ThoxMini: el soporte on-device está pendiente de una prueba registrada; las cifras de compatibilidad con dispositivos son calculadas, no medidas.
- Riesgo de alucinación: aunque el entrenamiento busca la deferencia, un modelo de este tamaño puede fabricar respuestas fuera de su distribución de entrenamiento; no se han publicado evaluaciones cuantitativas de tasas de alucinación.
- Limitación de idioma: solo inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Contexto: longitud de contexto no documentada; no debe asumirse una ventana amplia para conversaciones largas.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, pero el modelo se publica como modelo de investigación y el autor excluye explícitamente decisiones médicas, legales, financieras o de seguridad crítica sin revisión humana, así como el control no supervisado de dispositivos físicos sin paso de confirmación.
- Sin soporte documentado de tool calling ni de agentes: no debe integrarse en pipelines que dependan de function calling sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxRole-125M
- Modelo base: https://huggingface.co/Thox-ai/thox-micro-125m
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Catálogo de modelos con evidencia: https://www.thox.ai/models
- Especificaciones de dispositivos: https://www.thox.ai
- Programa de desarrolladores: https://www.thox.ai/developers
