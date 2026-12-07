# Tom09S/wikimind-4-100M-completion-v2

## Resumen

WikiMind 4 100M Completion v2 es un modelo de lenguaje de tipo Llama entrenado desde cero por Tom09S, un autor individual, sobre corpus en francés (Wikipédia FR y FineWeb-2 FR). Con 101.026.560 parámetros, está diseñado específicamente para completado de texto (sugerencia del siguiente token, aceptada con TAB), no como modelo conversacional generalista. Su ventana de contexto es de 512 tokens y emplea un tokenizador SentencePiece BPE con un vocabulario de 24.000 tokens.

El modelo se entrenó primero sobre datos web y enciclopédicos y posteriormente se afinó sobre Wikipédia FR limpia y French Instruct, lo que le aporta cierta familiaridad con formatos de conversación aunque su objetivo declarado sea la completación de texto. Es relevante para quienes necesitan un modelo pequeño, rápido y desplegable en CPU o GPU modesta, con licencia CC BY-SA 4.0 y pesos en safetensors y GGUF.

Dado su tamaño reducido, no compite en benchmarks de razonamiento o código con modelos de miles de millones de parámetros; su utilidad está en tareas de autocompletado, edición asistida y generación de texto corto en francés con baja latencia (69,5 ms en GPU y 144,0 ms en CPU para 4 tokens).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parámetros totales | 101.026.560 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | fp16 (safetensors), GGUF f16 y q8_0 |
| Idiomas soportados | francés (fr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama, un transformer decoder-only con atención causal estándar. No se dispone de detalles sobre el número de capas, dimensión oculta ni número de cabezas de atención en la información proporcionada. El tokenizador es un SentencePiece BPE con vocabulario de 24.000 tokens, adecuado para francés.

El entrenamiento se realizó desde cero ("from-scratch") sobre Wikipédia FR y FineWeb-2 FR, seguido de un ajuste sobre Wikipédia FR limpia y French Instruct (conversaciones y prompts). No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor reporta perplejidad de 9,99 en Wikipédia y 6,55 en conversación, lo que indica un ajuste razonable al dominio de destino.

## Capacidades

- Generación de texto y completado de texto en francés (sugerencia del siguiente token, aceptada con TAB).
- Completado de palabra: tasa de acierto exacto del siguiente token de 0,3862 y de fin de palabra exacta (con 2 letras de contexto) de 0,0363.
- Cierta capacidad de seguir formatos conversacionales gracias al ajuste sobre French Instruct, aunque no es su función principal.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento explícito.
- Multilingüismo limitado al francés.

## Casos de uso

- Autocompletado en editores de código o texto en francés: el modelo sugiere el siguiente token o palabra con latencia baja (69,5 ms en GPU para 4 tokens), integrable en plugins de editor que acepten sugerencias con TAB.
- Asistencia a la escritura en francés: completado de frases en documentos, correos o artículos, aprovechando su perplejidad de 6,55 en dominio conversacional.
- Generación de texto corto en aplicaciones web: respuestas breves o continuaciones de párrafo en un chatbot ligero, con contexto de 512 tokens suficiente para turnos cortos.
- Prototipado y experimentación educativa: modelo pequeño entrenado desde cero, útil para estudiar el comportamiento de un Llama de 100M parámetros y comparar curvas de perplejidad.
- Despliegue en entornos con recursos limitados: al caber en CPU y GPU modesta, sirve para demos locales o dispositivos sin acelerador dedicado.
- Filtrado y normalización de texto francés: tareas de completado o predicción de tokens en pipelines de preprocesamiento lingüístico.
- Investigación sobre tokenizadores BPE para francés: el vocabulario de 24.000 tokens y las métricas de completado permiten analizar el rendimiento de la tokenización en este idioma.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Siguiente token exacto | 0,3862 |
| Fin de palabra exacta (2 letras dadas) | 0,0363 |
| Perplejidad Wikipédia | 9,99 |
| Perplejidad web | no disponible (None) |
| Perplejidad conversación | 6,55 |
| Latencia 4 tokens (GPU) | 69,5 ms |
| Latencia 4 tokens (CPU) | 144,0 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en fp16 (101M parámetros × 2 bytes), alrededor de 0,1 GB en q8_0.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo y también en CPU: la latencia reportada de 144,0 ms en CPU para 4 tokens lo confirma.
- Opciones de despliegue: transformers, llama.cpp (por los GGUF f16 y q8_0), Ollama si se convierte el GGUF, y text-generation-inference (el tag endpoints_compatible sugiere compatibilidad con TGI).
- Latencia y throughput: 69,5 ms en GPU y 144,0 ms en CPU para 4 tokens según el autor; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| WikiMind 4 100M Completion v2 | 101M | 512 | fr | CC BY-SA 4.0 | safetensors, GGUF |
| Modelos Llama pequeños de 100M-150M (p. ej. variantes TinyLlama) | ~100M-1,1B | variable | en principalmente | variable | safetensors, GGUF |
| Modelos de completado francés de tamaño similar | no disponible | no disponible | fr | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de 101M parámetros: capacidad de razonamiento, conocimiento factual y coherencia limitadas en comparación con modelos de miles de millones de parámetros.
- Riesgo elevado de alucinación en preguntas factuales, especialmente fuera del dominio de Wikipédia FR.
- Contexto de solo 512 tokens: insuficiente para conversaciones largas o documentos extensos.
- Entrenado únicamente en francés; no se garantiza un rendimiento aceptable en otros idiomas.
- La licencia CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; revisar implicaciones para uso comercial.
- Perplejidad web no disponible (None), lo que impide evaluar su comportamiento en texto web general.
- Sin datos publicados sobre sesgos, filtrado de datos o evaluaciones de seguridad.
- El ajuste sobre French Instruct puede inducir respuestas conversacionales no deseadas en tareas de completado puro.

## Enlaces

- Hugging Face: https://huggingface.co/Tom09S/wikimind-4-100M-completion-v2
