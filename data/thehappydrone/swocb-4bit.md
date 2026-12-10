# TheHappyDrone/SWOCB-4bit

## Resumen

SWOCB-4bit es la exportación en cuantización GGUF Q4_K_M de SWOCB, un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-0.8B realizado por el usuario TheHappyDrone. Se trata de un chatbot comunitario entrenado sobre las 3.608 entradas no vacías de un registro de actividad de una comunidad, tras un primer ajuste fino de respuestas. El modelo está pensado para reproducir el estilo conversacional y las respuestas de esa comunidad concreta, no como un modelo de propósito general.

Con unos 772,8 millones de parámetros y un repositorio de 1,1 GB, es un modelo pequeño orientado a despliegue local. Su relevancia es limitada y muy específica: sirve como ejemplo de fine-tune comunitario de bajo coste y como base para experimentar con cuantización de 4 bits en llama.cpp o wllama. La licencia Apache 2.0 y la compatibilidad con endpoints facilitan su integración experimental.

No se dispone de información sobre el contexto máximo, los idiomas soportados ni los datos exactos de entrenamiento más allá de la descripción de la model card. El modelo se publicó en diciembre de 2026 y cuenta con 130 descargas y ningún "like" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; detalles no disponibles) |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `SWOCB.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 772,8 millones de parámetros. Sobre esa base se aplicó un ajuste fino de respuestas inicial y, posteriormente, una continuación del entrenamiento sobre las 3.608 entradas no vacías de un registro de actividad comunitaria. Durante el preprocesado se eliminaron los escapes propios de la exportación y se sustituyeron enlaces y direcciones de correo electrónico por marcadores de posición (placeholders), lo que reduce el riesgo de fuga de datos personales en las respuestas.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica la innovación técnica del modelo base más allá de la mención a una plantilla de chat que acepta el parámetro `enable_thinking` para clientes que soportan razonamiento estructurado (etiquetas think). La cuantización Q4_K_M reduce el peso a aproximadamente 1,1 GB, lo que permite su ejecución en hardware modesto.

## Capacidades

- Generación de texto conversacional orientada a un dominio comunitario concreto.
- Soporte de razonamiento estructurado mediante la plantilla de chat con `enable_thinking` (etiquetas think) en clientes compatibles.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia estándar.
- Capacidad multilingüe: no disponible; la model card no especifica idiomas.
- Tool calling / function calling: no disponible; no se menciona en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Chatbot comunitario de bajo coste: el modelo puede desplegarse en local para reproducir el tono y las respuestas de una comunidad concreta, gracias a su ajuste sobre 3.608 registros de actividad real.
- Prototipado rápido de asistentes conversacionales: al ocupar aproximadamente 1,1 GB en Q4_K_M, permite iterar en portátiles y máquinas sin GPU dedicada.
- Experimentación con cuantización de 4 bits: sirve como banco de pruebas para evaluar la pérdida de calidad de Q4_K_M frente al modelo base en tareas conversacionales.
- Integración en aplicaciones web mediante wllama: la model card indica compatibilidad con builds actuales de wllama, lo que permite ejecutar el modelo directamente en el navegador.
- Base para fine-tunes posteriores: al estar bajo Apache 2.0 y ser un modelo pequeño, es adecuado como punto de partida para ajustes específicos de dominio.
- Evaluación de plantillas de chat con razonamiento estructurado: el parámetro `enable_thinking` permite probar flujos de razonamiento en clientes que soportan etiquetas think.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para los pesos en Q4_K_M, más overhead de contexto y caché KV (no cuantificado en los datos disponibles).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; también es viable en CPU.
- Cabe en GPU de consumo: sí, en modelos como GTX 1650, RTX 3050, RTX 4060 y superiores; también en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (build actual), wllama (según la model card), y cualquier runtime compatible con GGUF; Ollama y vLLM no están confirmados en la documentación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SWOCB-4bit | 772,8 M | no disponible | Apache 2.0 | GGUF Q4_K_M | Fine-tune comunitario sobre Qwen3.5-0.8B |
| Qwen3.5-0.8B (base) | ~772,8 M | no disponible | no disponible | safetensors (probable) | Modelo base sin ajuste comunitario |
| Alternativas de ~1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El modelo está ajustado sobre un corpus comunitario muy específico; su comportamiento fuera de ese dominio puede ser errático o irrelevante.
- Riesgo de alucinación: al ser un modelo de menos de 1.000 millones de parámetros, su fiabilidad factual es limitada, especialmente en tareas de conocimiento general.
- Sesgos conocidos: no documentados, pero heredados del modelo base y del corpus comunitario de entrenamiento.
- Idiomas soportados no especificados; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del corpus de entrenamiento.
- Longitud de contexto no documentada; no se recomienda su uso en conversaciones de contexto largo sin verificación previa.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el contenido generado ni sobre la procedencia de los datos de entrenamiento.
- La sustitución de enlaces y correos por placeholders puede provocar respuestas incompletas en consultas que requieran información de contacto o URLs.
- No se han publicado benchmarks ni evaluaciones independientes; cualquier afirmación de rendimiento carece de respaldo verificable.

## Enlaces

- Hugging Face: https://huggingface.co/TheHappyDrone/SWOCB-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- wllama: https://github.com/ngxson/wllama
