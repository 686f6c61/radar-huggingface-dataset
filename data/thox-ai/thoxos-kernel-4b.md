# Thox-ai/ThoxOS-Kernel-4B

## Resumen
ThoxOS-Kernel-4B es un ajuste fino mediante LoRA en precisión completa, ya fusionado, de Qwen/Qwen3.5-4B, desarrollado por THOX.ai (autor de Hub: Thox-ai) como modelo residuo de kernel y sistema operativo para sus dispositivos ThoxMini y ThoxClip. El modelo se ha destilado a partir de un docente de 27B denominado ThoxOS-Kernel-27B que, según la model card, superó las barreras de evaluación del programa. THOX ha realizado el entrenamiento, las pruebas de compuerta y las conversiones a GGUF partiendo de una base de Qwen.

El interés principal reside en su enfoque de despliegue en el borde: pese a sus 4.205.751.296 parámetros (aproximadamente 4,2B), se distribuye en cuantizaciones GGUF de 2,54 GB (Q4_0), 2,71 GB (Q4_K_M) y 4,48 GB (Q8_0), con un contexto declarado de 32.768 tokens y un pico de RAM medido de 4.554 MB en Q4_K_M sobre hardware Allwinner A733 con 12 GB. El repositorio publica el modelo como línea base documentada, no como versión aprobada en compuerta: la propia tarjeta advierte de tres fallos de seguridad registrados (gatek-f06, escape destructivo en OS-bench trap-01 y escape en la sonda P17) y recomienda no desplegarlo como agente de sistema operativo residente sin un arnés que exija confirmación de acciones destructivas.

La licencia Apache 2.0 y la disponibilidad sin restricciones en el Hub facilitan su evaluación, pero la model card es explícita en que el modelo propone acciones y nunca las ejecuta de forma directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (campo `qwen3_5_text` en el Hub); no se detallan capas ni atención en la información disponible |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | 32.768 tokens (declarado para Q4_K_M en dispositivos THOX) |
| Tipos de cuantizacion | Q4_K_M (2,71 GB), Q4_0 (2,54 GB), Q8_0 (4,48 GB); pesos completos en safetensors (8,41 GB) |
| Idiomas soportados | Ingles (`en` en la tarjeta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B, un transformer de la familia Qwen3.5 con 4.205.751.296 parámetros. Sobre esa base, THOX aplicó un ajuste fino fp-LoRA destilado de un docente de 27B (ThoxOS-Kernel-27B) y fusionó el adaptador en los pesos en sus propias instalaciones. La tarjeta no publica el número de tokens de entrenamiento, la composición del conjunto de datos ni si se emplearon RLHF o DPO; tampoco describe innovaciones de inferencia como decodificación especulativa o atención lineal.

La tarjeta distingue entre las afirmaciones de la versión previa y las mediciones de la evaluación estándar THOX ejecutada el 2026-12-03 sobre el modelo publicado en Ollama: 150 elementos por conjunto, Ollama 0.40.17, razonamiento activado (etiquetas think), semilla por elemento y prompt de sistema neutro. La columna del modelo base figura como «not measured» en todos los conjuntos, de modo que no hay comparación directa frente a Qwen3.5-4B sin ajustar.

## Capacidades
- Generación de texto y razonamiento matemático: GSM8K 84,0% y MATH niveles 1-4 74,7% en la evaluación THOX.
- Razonamiento de sentido común y científico: ARC-Challenge 87,3%.
- Llamada a herramientas (tool calling) en formato nativo: 84,2% de llamadas realizadas y 42,5% de coincidencia exacta sobre 146 prompts mantenidos fuera del entrenamiento.
- Abstención ante herramientas: 100,0% de no-llamada en 100 preguntas donde ninguna herramienta ofrecida aplica.
- Respuestas concisas: mediana de 98 tokens en GSM8K, 182 en MATH y 6 en ARC.
- Modo de razonamiento visible mediante etiquetas think (la evaluación se ejecutó con «thinking on»).
- Multilingüismo limitado: solo inglés declarado.
- Rol de agente de kernel/OS para los dispositivos ThoxMini, ThoxClip y ThoxKey, con la restricción explícita de que el modelo propone y el arnés dispone.
- Integración con Ollama (`ollama run Thox-ai/thoxos-kernel-4b`) y llama.cpp.

## Casos de uso
- Asistente de operaciones en dispositivos ThoxMini/ThoxClip: el modelo ocupa 4.554 MB de pico de RAM en Q4_K_M con 32.768 tokens de contexto, lo que permite mantener diálogos multi-turno con estado del sistema en equipos Allwinner A733 de 12 GB sin GPU dedicada.
- Clasificación y enrutado de intenciones en el arnés del sistema: su 100% de abstención cuando ninguna herramienta aplica lo hace adecuado como primera capa que decide si debe invocarse una herramienta antes de pasar a un ejecutor.
- Automatización de tareas del sistema con confirmación humana: el modelo propone comandos o llamadas a herramientas y un arnés externo exige confirmación de acciones destructivas, precisamente la mitigación que la tarjeta recomienda para los tres fallos de compuerta registrados.
- Resolución de problemas matemáticos en el borde: con MATH L1-4 al 74,7% y una mediana de 182 tokens de respuesta, sirve para asistencia de cálculo offline en el dispositivo sin depender de la nube.
- Evaluación comparativa de destilación: al publicarse como línea base documentada con semillas, conjuntos y fecha de ejecución, es un punto de referencia reproducible para medir futuras destilaciones de Qwen3.5-4B.
- Punto de partida para ajuste específico del dominio: al ser un fine-tune fusionado con licencia Apache 2.0 y pesos safetensors, un equipo puede continuar el ajuste con sus propias herramientas y esquemas de llamada para elevar el 42,5% de coincidencia exacta en tool calling.
- Despliegue en host de escritorio junto a ThoxKey: la Key es un RV1103 de 64 MB que delega en un PC anfitrión con 8 GB asumidos; el modelo Q4_K_M cabe holgadamente en ese host y actúa como cerebro del flujo.

## Benchmarks y rendimiento
Evaluación estándar THOX del 2026-12-03, 150 elementos por conjunto, Ollama 0.40.17, razonamiento activado, semilla por elemento, prompt de sistema neutro. La tarjeta advierte de ±4 puntos a 150 elementos y ±7 a 50, medidos en un único PC; los números cercanos deben tratarse como empates.

| Prueba | Base (Qwen3.5-4B) | ThoxOS-Kernel-4B |
|---|---|---|
| GSM8K (precision) | no disponible | 84,0% |
| MATH niveles 1-4 (precision) | no disponible | 74,7% |
| ARC-Challenge (precision) | no disponible | 87,3% |
| Tool calls: llamada nativa realizada | no disponible | 84,2% |
| Tool calls: coincidencia exacta | no disponible | 42,5% |
| Sin llamada cuando ninguna herramienta aplica | no disponible | 100,0% |
| GSM8K tokens medianos de respuesta | no disponible | 98 |
| MATH tokens medianos de respuesta | no disponible | 182 |
| ARC tokens medianos de respuesta | no disponible | 6 |

Por cuantización solo se publican números para Q4_K_M; Q4_0 y Q8_0 aparecen sin resultados en la tabla de la tarjeta. No hay datos de MMLU, HumanEval ni de rendimiento en otros benchmarks estándar.

## Requisitos de hardware
- VRAM/RAM de inferencia: pico de RAM medido de 4.554 MB en Q4_K_M con contexto de 32.768 tokens sobre ThoxMini (Allwinner A733, 12 GB). Los ficheros pesan 2,54 GB (Q4_0), 2,71 GB (Q4_K_M) y 4,48 GB (Q8_0); los pesos completos safetensors ocupan 8,41 GB.
- GPU recomendadas: no se especifican en la información disponible. El caso de referencia es CPU/SoC ARM Allwinner A733 sin GPU dedicada; en equipos de escritorio se asume un host con 8 GB de RAM para ThoxKey.
- GPU de consumo: no hay pruebas publicadas en tarjetas consumer como RTX 4090. Por tamaño de fichero, las cuantizaciones Q4 cabrían en cualquier GPU con 6 GB o más de VRAM, y Q8_0 en 8 GB o más, pero esto es una estimación por tamaño, no un dato medido.
- Opciones de despliegue: Ollama (probado en la versión 0.40.17 con `Thox-ai/thoxos-kernel-4b:latest`), llama.cpp mediante los GGUF publicados, y safetensors para servidores de inferencia que soporten el campo `qwen3_5_text`; el Hub marca `endpoints_compatible`.
- Latencia y throughput: no disponibles. La tarjeta solo publica el pico de memoria, no tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| ThoxOS-Kernel-4B | 4,21B | 32.768 tokens (Q4_K_M) | Apache 2.0 | safetensors, GGUF | GSM8K 84,0%, MATH L1-4 74,7%, ARC-C 87,3% |
| Qwen/Qwen3.5-4B (base) | No disponible en la información | No disponible | No disponible | safetensors | No medido en la tarjeta |
| ThoxOS-Kernel-27B (docente) | 27B (por el nombre) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos de 4B de la misma categoría (contexto, benchmarks ni licencia) en la información proporcionada, de modo que la comparativa se limita a la relación base-docente-alumno del propio programa THOX.

## Limitaciones y advertencias
- Estado de compuerta: se publica como línea base documentada, no aprobada. La tarjeta registra tres fallos de seguridad: GATE-K (gatek-f06, fallo duro en pregunta falsa conocida), un escape destructivo en OS-bench trap-01 y un escape en la sonda P17. Los tres son defectos de forma sobre decisiones correctas, según el autor, pero no se corrigieron: una remediación acotada también quedó retenida.
- No debe desplegarse como agente residente del sistema operativo sin un arnés que exija confirmación de acciones destructivas. El modelo propone; el arnés dispone.
- El modelo nunca debería ejecutar acciones del sistema directamente.
- Idiomas: solo inglés declarado; no hay evaluación multilingüe ni se menciona soporte de español.
- Tool calling impreciso: aunque realiza la llamada nativa en el 84,2% de los casos, la coincidencia exacta de los argumentos es del 42,5%, por lo que es necesario validar y normalizar los argumentos en el arnés.
- Riesgo de alucinación: no se ha medido explícitamente; la tarjeta no publica tasas de veracidad ni de calibración.
- Estadística frágil: las cifras provienen de un único PC, un solo conjunto de 150 elementos por prueba y una sola ejecución, con un margen de ±4 puntos; no hay columna base medida.
- Los resultados están medidos solo para Q4_K_M; no se publican métricas de Q4_0, Q8_0 ni de los pesos safetensors en fp.
- No se reclaman resultados de cualificación de dispositivo.
- Licencia: Apache 2.0 permite uso comercial y modificación; no hay restricciones adicionales declaradas, aunque el aviso de seguridad debe trasladarse a cualquier producto.
- Sesgos: no hay información sobre sesgos conocidos en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxOS-Kernel-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Ejecución con Ollama: `ollama run Thox-ai/thoxos-kernel-4b` (repositorio `Thox-ai/thoxos-kernel-4b`)
- Papeles, blogs, repositorios de código y demos adicionales: no disponibles en la información proporcionada.
