# Thox-ai/ThoxRole-125M

## Resumen

ThoxRole-125M es un ajuste fino completo (full fine-tune) del modelo base Thox-ai/thox-micro-125m, desarrollado por THOX.ai. Se trata de un modelo de 125 millones de parámetros especializado en el "rol de dispositivo" de la persona ThoxMini: responde a comandos locales del dispositivo y delega al host cualquier petición que quede fuera de ese ámbito, en lugar de inventar una respuesta. El corpus de entrenamiento es de autoría propia y consta de 1.565 turnos de rol de dispositivo y conversación.

El modelo se distribuye tanto en pesos safetensors como en un GGUF cuantizado Q4_K_M de apenas 84,7 MB, lo que lo sitúa en la categoría de modelos para edge y ejecución local. Su relevancia actual reside en el enfoque "local-first": un modelo pequeño, con licencia Apache-2.0 y pensado para ejecutarse en hardware de gama baja (incluso en dispositivos con presupuestos de memoria de 2 GB), priorizando la ausencia de fabricación sobre la cobertura.

Es importante señalar que el autor lo etiqueta explícitamente como modelo de investigación y que el soporte on-device en ThoxMini está pendiente de una prueba registrada; hoy funciona en un host emparejado. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base thox-micro-125m; detalles internos no disponibles) |
| Parametros totales | 123.587.328 (125M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos completos en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (247.186.968 B) y GGUF Q4_K_M (84.664.768 B) |

## Arquitectura y entrenamiento

ThoxRole-125M es un ajuste fino completo del modelo base Thox-ai/thox-micro-125m, un transformer de 125M de parámetros. La model card no detalla la arquitectura interna del base (número de capas, dimensiones, mecanismo de atención) ni el número total de tokens de entrenamiento del base. El ajuste se realizó sobre un corpus de autoría propia de 1.565 turnos de rol de dispositivo y conversación, orientado a que el modelo aprenda a responder comandos locales, dar respuestas de estado y delegar explícitamente todo lo demás al host.

No se menciona el uso de RLHF, DPO ni técnicas de alineación adicionales. La innovación destacable no es arquitectónica sino de comportamiento: el entrenamiento busca que el modelo prefiera la delegación a la fabricación cuando la pregunta cae fuera de su ámbito (hechos de empresa, identidad, conocimiento general). El autor declara que, en prompts retenidos fuera del corpus de entrenamiento, el modelo delegó en preguntas sobre hechos de empresa con cero fabricaciones y sin filtraciones del scrape de entrenamiento.

## Capacidades

- Generación de texto breve y respuestas de estado para el rol de dispositivo ThoxMini.
- Ejecución de comandos locales del dispositivo dentro del corpus entrenado.
- Delegación explícita al host ante peticiones fuera de ámbito, en lugar de inventar respuestas.
- Conversación multi-turno de chat en el contexto del rol de dispositivo.
- Capacidad de ejecución en edge: funciona con cuantización Q4_K_M en dispositivos con presupuesto de memoria reducido.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (fuera del diseño del modelo).
- Capacidades multilingües: solo inglés.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistente de rol de dispositivo en el host emparejado: el modelo gestiona comandos locales y respuestas de estado del dispositivo ThoxMini, delegando al host todo lo que exceda ese rol. Es adecuado porque su entrenamiento está centrado exactamente en ese dominio.
- Respuestas de estado del sistema: puede responder consultas sobre el estado del dispositivo dentro del corpus entrenado, con la ventaja de que no fabrica datos cuando la consulta queda fuera de su ámbito.
- Enrutamiento con delegación segura: en arquitecturas local-first, actúa como primera capa que atiende lo trivial y deriva lo complejo al host, reduciendo latencia y coste frente a enviar todo a un modelo mayor.
- Despliegue en dispositivos de gama baja: con 84,7 MB en Q4_K_M cabe en presupuestos de memoria de 2 GB (ThoxAir) y superiores, lo que permite ejecución local en hardware muy limitado.
- Prototipado de personas de dispositivo: sirve como base para experimentar con roles de dispositivo y comportamiento de delegación en entornos de investigación, dado su tamaño reducido y su licencia permisiva.
- Integración vía Ollama o llama.cpp en pipelines locales: al distribuirse en GGUF, puede incorporarse a flujos de inferencia local con `ollama run` o `llama-cli` sin infraestructura GPU dedicada.
- Filtro de contención en asistentes de dispositivo: su tendencia a delegar en lugar de fabricar lo hace útil como capa de contención en sistemas donde la precisión factual del dispositivo es crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que no existe un resultado THOX GATE49 publicado para este modelo. La única evaluación cualitativa reportada es que, en prompts retenidos fuera del corpus, el modelo delegó en preguntas sobre hechos de empresa con cero fabricaciones y sin filtraciones del scrape de entrenamiento, y que los comandos de dispositivo dentro del corpus se responden correctamente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_K_M (archivo de 84,7 MB más overhead de contexto y runtime); los pesos completos en safetensors ocupan unos 247 MB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con al menos 1-2 GB de memoria libre; también en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/Thox-ai/ThoxRole-125M:Q4_K_M`), llama.cpp (`llama-cli`), y cualquier runtime compatible con GGUF. Los pesos safetensors permiten su carga con librerías estándar de Hugging Face.
- Latencia y throughput estimados: no disponibles (no medidos en la información proporcionada).
- Ajuste a dispositivos THOX: según la model card, el GGUF Q4_K_M cabe en ThoxAir 4 GB, ThoxMini 12 GB, ThoxClip 12 GB y ThoxUltra 16 GB; en ThoxKey se ejecuta en el host con 4 GB o más de RAM. Estas cifras son calculadas a partir del tamaño del archivo, no medidas en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ThoxRole-125M | 125M | no disponible | en | Apache-2.0 | safetensors, GGUF | Ajuste de rol de dispositivo con delegación |
| Thox-ai/thox-micro-125m (base) | 125M | no disponible | en | no disponible | no disponible | Modelo base del que deriva el ajuste |
| Alternativas de 125M tipo GPT-2 small / distilgpt2 | ~117-124M | 1.024 tokens (GPT-2) | en | MIT / Apache-2.0 | safetensors, GGUF | Modelos generalistas; sin entrenamiento específico de rol de dispositivo |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría. La comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Dos defectos conocidos declarados por el autor: el vocabulario específico del dispositivo es incorrecto en algunos puntos (dice "the key" donde debería decir "the mini") y sobre-delega en preguntas de identidad (si se le pregunta quién es, delega en lugar de nombrarse). Ninguno fabrica datos; ambos son lagunas del corpus con una ruta de corrección registrada.
- Modelo de 125M: por diseño, las respuestas son cortas y superficiales.
- No está cualificado todavía en el hardware del dispositivo ThoxMini; el soporte on-device está pendiente de una prueba registrada.
- Solo idioma inglés; no soporta castellano ni otros idiomas.
- Riesgo de alucinación reducido por diseño en el ámbito de hechos de empresa, pero no eliminado en general; el modelo está pensado para delegar, no para responder conocimiento general.
- Uso previsto restringido: no debe emplearse en decisiones médicas, legales, financieras o de seguridad crítica sin revisión humana, ni en control no supervisado de dispositivos físicos sin paso de confirmación.
- Licencia Apache-2.0: permite uso comercial, pero el autor lo etiqueta como modelo de investigación; conviene validar el comportamiento antes de producción.
- No se publican benchmarks estándar ni mediciones de latencia/throughput, lo que dificulta la evaluación comparativa rigurosa.
- El contexto máximo no está documentado; no debe asumirse una ventana larga.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxRole-125M
- Modelo base: https://huggingface.co/Thox-ai/thox-micro-125m
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Catálogo de modelos con evidencia: https://www.thox.ai/models
- Especificaciones de dispositivos: https://www.thox.ai
- Programa de desarrolladores ThoxDevs: https://www.thox.ai/developers
