# prathamkode/goldfish-1-1B-chat

## Resumen
Goldfish-1 1B Chat es un modelo de lenguaje conversacional en inglés de 1,04 mil millones de parámetros, desarrollado por el usuario prathamkode y publicado en Hugging Face. Se trata de un ajuste fino supervisado (SFT) del modelo base `prathamkode/goldfish-1-1B-base`, orientado a conversación cotidiana, redacción de correos electrónicos y escritura creativa de formato corto y medio.

El modelo emplea la arquitectura `Olmo2ForCausalLM`, con 16 capas, tamaño oculto de 2.048 y atención con GQA (16 cabezas de consulta y 4 de clave/valor). Su ventana de contexto es de 2.048 tokens y el vocabulario personalizado de 32.768 tokens utiliza BPE a nivel de bytes. La relevancia actual radica en que ofrece un modelo conversacional ligero, con licencia Apache 2.0 y pesos en `safetensors`, adecuado para demostraciones locales y prototipos de bajo coste, aunque con capacidades limitadas por su tamaño y presupuesto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo2ForCausalLM (RoPE, GQA, QK-Norm, SwiGLU, RMSNorm posterior a capa, embeddings atados) |
| Parametros totales | 1.040.257.024 (1,04B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se especifican formatos cuantizados en la model card) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer causal de tipo Olmo2, con 16 capas, tamaño oculto de 2.048, 16 cabezas de consulta y 4 cabezas de clave/valor (GQA), tamaño intermedio de MLP de 8.192 con activación SwiGLU, normalización RMS posterior a cada capa, QK-Norm y embeddings atados. El vocabulario es un BPE personalizado a nivel de bytes de 32.768 tokens, con el token de fin de texto `<|endoftext|>` en el ID 0. La longitud máxima de secuencia durante el entrenamiento fue de 2.048 tokens.

El ajuste fino supervisado se realizó sobre 44.379 conversaciones de entrenamiento (22,05 millones de tokens totales, 15,28 millones de tokens del asistente, con una media de 344,3 tokens del asistente) y 1.520 conversaciones de validación reservadas, procedentes de SmolTalk, UltraChat 200k, Tulu-3, OpenHermes-2.5, TinyStories-Instruct y ejemplos curados de saludos y correos. Se entrenaron 2 épocas completas (1.386 pasos, 30,72 millones de tokens activos del asistente), con tamaño de lote global de 64, pesos maestros en FP32 con autocast BF16, pérdida de entropía cruzada solo en tokens del asistente ponderada por tokens activos (preservando la supervisión del token de parada `<|endoftext|>`) y tasa de aprendizaje coseno de 2e-5 a 2e-6. La pérdida de validación mejoró de forma monótona desde 2,2805 (perplejidad 9,78) en el modelo base hasta 1,8423 (perplejidad 6,31) al final. No se aplicaron técnicas de ajuste de preferencias (DPO/RLHF) ni alineación de seguridad dedicada.

## Capacidades
- Generación de texto en inglés para conversación cotidiana multi-turno.
- Redacción de correos electrónicos y mensajes profesionales sencillos.
- Escritura creativa de historias cortas y medias.
- Tareas de reescritura, resumen y seguimiento de restricciones sencillas.
- Plantilla de chat integrada con bloques `### System`, `### User` y `### Assistant` terminados en `<|endoftext|>`.
- Soporte de system prompt para definir el rol del asistente.
- No dispone de capacidades de visión, audio ni tool calling/función.
- No dispone de modo de razonamiento explícito ni de etiquetas think.
- Capacidad multilingüe limitada al inglés.

## Casos de uso
- Asistente de redacción de correos: el modelo puede generar borradores de correos profesionales (solicitudes de reunión, agradecimientos tras entrevistas, etc.) a partir de una instrucción breve, aprovechando su entrenamiento específico en ejemplos de correo.
- Chat conversacional local de bajo coste: con 1,04B parámetros y pesos en bfloat16, puede ejecutarse en equipos de consumo para demostraciones y prototipos de diálogo multi-turno dentro de su ventana de 2.048 tokens.
- Generación de historias cortas: su ajuste con TinyStories-Instruct y datos conversacionales lo hace adecuado para narrativa breve en inglés en aplicaciones de ocio o educativas.
- Reescritura y resumen de textos breves: puede reformular párrafos o resumir documentos cortos en inglés, útil en herramientas de productividad personal.
- Generación de respuestas con restricciones sencillas: permite seguir instrucciones como tono, longitud o formato en tareas de escritura acotadas.
- Evaluación de técnicas de SFT: sirve como caso de estudio reproducible de ajuste supervisado sobre un modelo base de 1B, con métricas de validación documentadas paso a paso.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de validación durante el SFT:

| Paso | Perdida de validacion | Perplejidad de validacion |
|---:|---:|---:|
| 0 (base) | 2,2805 | 9,78 |
| 250 | 1,9434 | 6,98 |
| 500 | 1,8902 | 6,62 |
| 750 | 1,8666 | 6,47 |
| 1.000 | 1,8527 | 6,38 |
| 1.250 | 1,8446 | 6,33 |
| 1.386 (final) | 1,8423 | 6,31 |

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 2,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 3 y 4 GB según longitud de contexto y tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; GPU de datacenter como A100 o H100 no son necesarias, aunque pueden usarse.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) y similares; también puede ejecutarse en CPU con cuantización, aunque no se documentan formatos cuantizados oficiales.
- Opciones de despliegue: transformers (biblioteca declarada en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados oficialmente para este modelo, aunque el formato safetensors es compatible con pipelines estándar de transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos de benchmarks del modelo que permitan una comparación cuantitativa fiable. A continuación se comparan características estructurales con alternativas de tamaño similar:

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Goldfish-1 1B Chat | 1,04B | 2.048 | Apache 2.0 | inglés | SFT sobre Goldfish-1 1B Base; sin benchmarks publicados |
| SmolLM2-1.7B-Instruct | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Alternativa de tamaño similar; datos no verificados aquí |
| Llama-3.2-1B-Instruct | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Alternativa de tamaño similar; datos no verificados aquí |

Los datos de los modelos comparables no están disponibles en la información proporcionada; se recomienda consultar sus model cards oficiales antes de tomar decisiones.

## Limitaciones y advertencias
- Riesgo de alucinación: entrenado con aproximadamente 5.000 millones de tokens de preentrenamiento, puede inventar hechos con facilidad.
- Contexto limitado a 2.048 tokens: pierde coherencia en conversaciones o documentos largos.
- Razonamiento, matemáticas y programación limitados: la propia model card advierte de un rendimiento débil en estas tareas.
- Sesgos: no se documentan evaluaciones de sesgo; el entrenamiento con datasets conversacionales puede heredar sesgos de dichas fuentes.
- Sin alineación de seguridad: no ha pasado por DPO, RLHF ni alineación dedicada, por lo que puede generar contenido inapropiado.
- Idioma: centrado en inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las licencias de los datasets de entrenamiento (SmolTalk, UltraChat, Tulu-3, OpenHermes-2.5, TinyStories-Instruct) para usos en producción.
- Sin benchmarks públicos: no hay evidencia cuantitativa de calidad fuera de la pérdida de validación del SFT.

## Enlaces
- Hugging Face: https://huggingface.co/prathamkode/goldfish-1-1B-chat
- Modelo base: https://huggingface.co/prathamkode/goldfish-1-1B-base
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
