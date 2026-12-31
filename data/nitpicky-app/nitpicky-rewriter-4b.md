# nitpicky-app/nitpicky-rewriter-4b

## Resumen

Nitpicky Rewriter 4B es un modelo de reescritura de texto en inglés obtenido por ajuste fino (fine-tuning) de Qwen/Qwen3.5-4B, desarrollado por nitpicky-app. Su propósito es reescribir pasajes para que se lean con más claridad manteniendo la voz del autor original, y está pensado para ejecutarse localmente en el ordenador del usuario: el repositorio distribuye exclusivamente pesos en formato GGUF cuantizado a 8 bits, aproximadamente 4,5 GB, ejecutables con llama.cpp sobre CPU. El modelo declarado cuenta con 4.205.751.296 parámetros y una ventana de contexto utilizada de 4096 tokens en la configuración de referencia.

El modelo es relevante porque ataca un caso de uso concreto y poco cubierto por los modelos generalistas: reescritura estilística que preserve la identidad de voz del escritor, sin cambiar nombres, números ni el significado. Solo reescribe cuando se le pide explícitamente mediante una plantilla de prompt concreta, lo que reduce el riesgo de que se active de forma no deseada. Los pesos están publicados con licencia CC BY-SA 4.0 y el modelo base es de quants derivados de Qwen/Qwen3.5-4B.

Su publicación es reciente (creado el 27 de diciembre de 2026, actualizado el 29 de diciembre de 2026) y registra 371 descargas en el Hub. El autor mantiene además un reescritor de 2B de la misma familia y lo considera, en sus propias medidas, como el menor de los dos: aporta aproximadamente tres puntos porcentuales más de reescrituras utilizables a cambio de unas cuatro veces más tiempo por cada 100 palabras en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible en detalle; derivada del modelo base Qwen/Qwen3.5-4B (transformer causal de solo decodificación) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | ventana máxima no publicada; el ejemplo oficial usa `-c 4096` |
| Tipos de cuantización | cuantización GGUF 8 bits (archivo `nitpicky-rewriter-4b-rs4d.Q8_0.gguf`, ~4,5 GB); no se publican otros niveles |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (para llama.cpp); no se publican safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-4B, un modelo denso de aproximadamente 4,2 mil millones de parámetros basado en transformer causal de solo decodificación. Sobre ese modelo base se realizó un ajuste fino específico para reescritura de texto. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia o ausencia de fases de RLHF o DPO.

El autor indica que el modelo se apoya en un profesor denominado Smaug-Humanizer 12B y presenta una comparativa en la que un reescritor propio de 1,7B supera a ese profesor en reescrituras utilizables, lo que sugiere una destilación o uso de datos generados por ese modelo. Tampoco se detalla el procedimiento exacto. El modelo incorpora en su operativa una plantilla de prompt fija (`Change: mid` más una instrucción de reescritura) y la instrucción de detenerse en el primer salto de línea, lo que indica un entrenamiento orientado a salidas de una sola línea. La etiqueta `endpoints_compatible` sugiere compatibilidad con la API de inferencia de Hugging Face.

## Capacidades

- Reescritura de texto en inglés para mejorar la claridad manteniendo la voz y el estilo del autor.
- Preservación de entidades y cifras: el autor comprueba automáticamente nombres, números, negaciones y significado.
- Reescritura condicional: solo reescribe cuando se le solicita mediante la plantilla indicada; no se activa de forma espontánea.
- Ajuste de intensidad mediante el parámetro de prompt (`Change: mid`, con otros niveles no documentados en la información disponible).
- Generación de texto conversacional como clase `pipeline: text-generation`.
- Soporte de tool calling y function calling: no disponible (el modelo no se presenta orientado a ese uso).
- Capacidades multimodales (visión, audio) o agentes multi-paso: no disponible.
- Modo de pensamiento explícito: no disponible.

## Casos de uso

- Edición de manuscritos literarios: un escritor puede seleccionar fragmentos (por ejemplo de ficción en dominio público, como los ejemplos del autor) y obtener una versión más clara sin perder su voz; el modelo solo actúa cuando se le indica la instrucción, por lo que puede integrarse en flujos de revisión por lotes.
- Aplicación de escritorio con reescritura inline: la aplicación oficial Nitpicky (Windows) permite seleccionar texto y elegir "Rewrite"; el modelo 4B se usa cuando se activa la opción "Best quality", que solicita hasta cuatro versiones y muestra la que pasa sus comprobaciones.
- Reescritura de correos y documentación técnica en inglés: conduciendo el modelo con el prompt fijo y `temperature` 0,7, `top_p` 0,8, `top_k` 20, se obtienen versiones más claras de párrafos densos manteniendo nombres propios y cifras.
- Automatización de la corrección de estilo en pipelines editoriales: mediante `llama-server` expuesto por HTTP, el modelo puede atender lotes de pasajes con coste marginal bajo en CPU (unos 44,7 segundos por 100 palabras en la medición del autor; puede mejorar en GPU).
- Despliegue en equipos sin GPU: al distribuirse como GGUF Q8_0 de 4,5 GB, un equipo con 8 GB de RAM puede ejecutar el modelo en CPU con llama.cpp sin hardware acelerador.
- Investigación sobre ajuste fino para preservación de estilo: sirve como punto de partida verificable (modelo base y licencia abiertos) para experimentar con reescritura condicionada a la voz del autor y evaluar con métricas automáticas de preservación de significado.
- Redacción asistida para flujos de trabajo con privacidad estricta: al ejecutarse completamente en local, permite revisar documentos que no pueden salir del entorno del usuario.

## Benchmarks y rendimiento

El autor publica una batería propia (no estándar) sobre 250 pasajes de desarrollo. Una reescritura cuenta como "utilizable" si cambia de verdad la redacción y pasa comprobaciones automáticas de nombres, números, negación, significado, estilo y frases de IA sobreusadas.

| Sobre 250 pasajes de desarrollo | 2B | 4B |
|---|---:|---:|
| Utilizables, mejor de hasta cuatro intentos | 80,0 % | 82,4 % |
| Utilizables, un intento y un reintento | 72,8 % | 75,6 % |
| Segundos por 100 palabras (CPU) | 10,8 | 44,7 |
| Tamaño de descarga | 2,0 GB | 4,5 GB |

| Preservación de significado (dos jueces LLM, 920 pasajes) | Juez 1 | Juez 2 | Muestra |
|---|---:|---:|---|
| Rewriter 2B | 6,8 % | 7,6 % | 920 pasajes |
| Rewriter 4B | 5,6 % | 6,6 % | muestra más pequeña |

| Comparativa con otros modelos (test antiguo de 200 pasajes, reescritor 1,7B del autor) | Utilizables | Fallos en comprobaciones de significado | Segundos por 100 palabras |
|---|---:|---:|---:|
| Nuestro 1,7B (con un reintento) | 68,0 % | 13,5 % | 12,2 |
| Smaug-Humanizer 12B (profesor) | 37,5 % | 18,5 % | 61,7 |
| Qwen3-1.7B sin ajuste fino | 36,5 % | 16,5 % | 8,7 |
| Gemma 4 26B-A4B instruct | 35,5 % | 5,5 % | 24,3 |
| Qwen3.5-2B sin ajuste fino | 18,5 % | 10,0 % | no cronometrado |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte que sus comprobaciones favorecen a sus propios modelos y que la elección de versiones se hizo con estos mismos pasajes, por lo que cabe esperar un rendimiento algo menor en texto nuevo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con cuantización Q8_0 de ~4,5 GB, la inferencia requiere entorno de 5-6 GB de memoria (RAM o VRAM) como mínimo orientativo.
- GPU recomendadas: no disponibles en la información; el autor indica que el caso de referencia es la ejecución en CPU con llama.cpp.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más de VRAM (por ejemplo RTX 3060/4060/4070 y superiores), aunque no publicado.
- Cumple en CPU: sí, con aproximadamente 44,7 segundos por 100 palabras según la medición del autor.
- Despliegue: llama.cpp (`llama-server` de build 12855 o superior), compatible con el formato GGUF; no se documentan otros motores como vLLM, Ollama o TGI.
- Latencia y throughput: 44,7 segundos por 100 palabras en CPU (4B) frente a 10,8 segundos del 2B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| nitpicky-rewriter-4b | 4,2B | 4096 en uso | 82,4 % utilizables (mejor de 4 intentos) | CC BY-SA 4.0 | GGUF en HF |
| nitpicky-rewriter-2b | ~2B | no disponible | 80,0 % utilizables | no disponible | GGUF en HF |
| Smaug-Humanizer 12B (profesor) | 12B | no disponible | 37,5 % utilizables | no disponible | no disponible |
| Gemma 4 26B-A4B instruct | 26B totales, 4B activos | no disponible | 35,5 % utilizables | no disponible | no disponible |
| Qwen3.5-2B sin ajuste | 2B | no disponible | 18,5 % utilizables | no disponible | no disponible |

Las cifras comparativas provienen de un test antiguo del autor sobre 200 pasajes y con su reescritor de 1,7B, no con el 4B; deben tomarse como referencia aproximada.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado exclusivamente para textos en inglés; no hay evidencia de soporte multilingüe.
- Riesgo de errores semánticos: las comprobaciones automáticas del autor detectan un 5,6 % y 6,6 % de reescrituras con cambio de significado según dos jueces LLM; el autor recomienda leer cada reescritura antes de usarla.
- Riesgo de alucinación de detalle: aunque el propio autor verifica nombres y números, no hay garantía fuera de la aplicación; el modelo crudo no incorpora las comprobaciones de la app.
- Sesgo de evaluación: los benchmarks son propios y usan comprobaciones cercanas a las del filtrado de datos de entrenamiento; los pasajes de desarrollo influyeron en la selección de versiones, por lo que el rendimiento en texto nuevo será inferior.
- Sin evaluaciones humanas: no hay comparativas con revisores humanos; las métricas provienen de jueces LLM.
- Licencia CC BY-SA 4.0: permite uso comercial pero impone compartir bajo la misma licencia las obras derivadas; conviene revisar el cumplimiento en productos propietarios.
- Sin documentación de arquitectura ni de entrenamiento: no se publica información sobre dataset, tokens de entrenamiento ni si hubo RLHF/DPO; dificulta reproducir o auditar sesgos.
- Prompt y formato rígidos: requiere la plantilla `Change: mid` y detenerse en el primer salto de línea; usos fuera de esa plantilla no están garantizados.
- Volumen de adopción bajo (371 descargas, 0 likes) y publicación muy reciente; pocas señales independientes de estabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/nitpicky-app/nitpicky-rewriter-4b
- Repositorio de la aplicación Nitpicky: https://github.com/nitpicky-app/nitpicky
- Descargas de la aplicación: https://github.com/nitpicky-app/nitpicky/releases/latest
- Colección de reescritores: https://huggingface.co/collections/nitpicky-app/rewriting-6b328166162a2412661f5516
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
