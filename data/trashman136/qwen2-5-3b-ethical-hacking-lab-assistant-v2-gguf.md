# trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-v2-GGUF

## Resumen

Qwen2.5-3B Ethical Hacking Lab Assistant V2 es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-3B-Instruct, desarrollado por el usuario trashman136, instructor de redes y ciberseguridad en un community college. El modelo está orientado a servir como asistente de laboratorio para estudiantes de hacking ético y seguridad defensiva, con la particularidad de que puede ejecutarse de forma local y offline en equipos de aula convencionales, portátiles de estudiantes o entornos de laboratorio aislados, sin depender de servicios en la nube.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con 3.085.938.688 parámetros totales, y se distribuye exclusivamente en formato GGUF con tres cuantizaciones: f16, Q8_0 y Q4_K_M. El ajuste se realizó con LoRA sobre un dataset reconstruido de material estructurado de redes y ciberseguridad, seleccionando el checkpoint de la época 2 (eval_loss = 0.8746) tras detectar sobreajuste en la época 3 (eval_loss = 0.8967).

La relevancia del modelo radica en su enfoque práctico: proporciona explicaciones paso a paso sobre sintaxis de comandos, análisis de tráfico de red y remediación defensiva, evitando entregar respuestas prefabricadas o flags directamente. Es un caso de uso educativo de un modelo pequeño cuantizado, pensado para entornos con recursos limitados y requisitos de aislamiento de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de 3.085.938.688 parámetros. Sobre esta base se aplicó un ajuste fino con LoRA durante 3 épocas, con learning rate de 1e-4 y longitud máxima de secuencia de 512 tokens. El autor reconstruyó los ficheros de entrenamiento y evaluación (v2_train.jsonl y v2_eval.jsonl) para eliminar artefactos de referencia a extractos, como la frase "according to the excerpt", y ruido de formato presentes en la versión V1, centrando el dataset en explicaciones instructivas directas y claras.

La selección del checkpoint se realizó mediante seguimiento automático de validación: se eligió la época 2 con eval_loss = 0.8746, descartando la época 3 por sobreajuste (eval_loss = 0.8967). El adaptador LoRA está publicado en el repositorio trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-lora, bajo la carpeta v2/. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional orientada a explicaciones técnicas de redes y ciberseguridad.
- Explicación paso a paso de conceptos, sintaxis de comandos y análisis de tráfico de red.
- Guía en remediación defensiva y principios de seguridad autorizada.
- Soporte de conversaciones multi-turno, con ajustes recomendados para reducir repeticiones (temperature = 0.5, max_history_turns = 2).
- Capacidad de ejecución local y offline en entornos de laboratorio aislados.
- Compatible con endpoints (tag endpoints_compatible), lo que facilita su integración en herramientas de servidor de inferencia.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Asistente de laboratorio en aulas de ciberseguridad: el modelo se ejecuta en desktops de aula o portátiles de estudiantes sin conexión a internet, permitiendo a los alumnos consultar conceptos y sintaxis de comandos durante ejercicios prácticos sin depender de chatbots en la nube.
- Tutoría de análisis de tráfico de red: el estudiante puede plantear dudas sobre capturas y el modelo explica qué revisar y cómo interpretar el tráfico, reforzando el aprendizaje en lugar de dar la respuesta final.
- Guía de remediación defensiva: ante un hallazgo en un ejercicio, el modelo describe pasos de mitigación y buenas prácticas, adecuado para cursos de seguridad defensiva.
- Entornos de laboratorio aislados: al ser un modelo local en GGUF, encaja en redes segmentadas o air-gapped donde no se permite tráfico hacia servicios externos.
- Apoyo a la resolución de problemas en ejercicios: el modelo ayuda a diagnosticar por qué un comando o configuración no funciona, con explicaciones incrementales adaptadas al nivel del estudiante.
- Despliegue en hardware modesto: con la cuantización Q4_K_M puede ejecutarse en portátiles de estudiante mediante llama.cpp u Ollama, lo que lo hace viable para un aula completa con presupuesto limitado.
- Material de repaso autónomo: los estudiantes pueden mantener sesiones multi-turno para repasar conceptos antes de exámenes o prácticas, con respuestas acotadas por el historial configurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la pérdida de validación del ajuste LoRA: eval_loss = 0.8746 en la época 2 (checkpoint seleccionado) y eval_loss = 0.8967 en la época 3.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, aproximadamente 2 GB de pesos más overhead de contexto; en Q8_0, alrededor de 3,3 GB; en f16, unos 6,2 GB (estimaciones basadas en el número de parámetros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para Q4_K_M; para f16 se recomienda 8 GB o más.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con endpoints; el repositorio incluye el script classroom_chat.py como ayuda de uso.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen2.5-3B Ethical Hacking Lab Assistant V2 | 3.085.938.688 | No disponible | GGUF (f16, Q8_0, Q4_K_M) | No disponible | Asistente educativo de ciberseguridad |
| Qwen/Qwen2.5-3B-Instruct (base) | 3.085.938.688 | Hasta 32.768 tokens (según documentación del modelo base) | Safetensors, GGUF | Apache 2.0 (según el modelo base) | Instrucciones generales |
| Modelos de ciberseguridad de mayor tamano | No disponible | No disponible | No disponible | No disponible | Asistencia en seguridad |

La comparación con alternativas específicas de ciberseguridad del mismo tamaño no está disponible en la información proporcionada. El modelo base Qwen2.5-3B-Instruct es la referencia natural, con licencia Apache 2.0 según su propia model card, aunque la licencia de este ajuste no se declara.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; antes de un uso comercial es necesario verificar los términos del modelo base y del autor del ajuste.
- Modelo de 3B parámetros: capacidad limitada para razonamiento complejo y para mantener coherencia en contextos muy largos en comparación con modelos mayores.
- Riesgo de alucinación en detalles técnicos, como sintaxis de comandos o rutas de configuración; conviene validar las respuestas en entornos reales.
- El ajuste se realizó con secuencias de hasta 512 tokens, lo que puede afectar a la calidad en prompts largos o conversaciones extensas.
- Configuración recomendada de max_history_turns = 2 para evitar repeticiones; historiales más largos pueden degradar la calidad.
- Idiomas soportados no documentados; el material de entrenamiento parece estar en inglés, por lo que el rendimiento en castellano no está garantizado.
- Uso previsto educativo y en entornos autorizados; el modelo no debe emplearse para actividades ofensivas no autorizadas.
- Sin datos publicados de benchmarks que permitan evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-v2-GGUF
- Adaptador LoRA V2: https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
