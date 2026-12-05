# Thox-ai/ThoxClip-9M-role

## Resumen

ThoxClip-9M-role es un modelo de lenguaje de generación de texto de 8.917.248 parámetros (aproximadamente 9M) desarrollado por THOX.ai. Se trata de un ajuste fino (fine-tune) del modelo base Thox-ai/ThoxMicro-1bit-9M, que a su vez fue entrenado desde cero sin partir de una base externa. Su función es actuar como "modelo de rol de dispositivo" para la persona ThoxClip: gestiona comandos locales, responde a preguntas sobre su propia identidad y delega explícitamente cualquier consulta fuera de ese ámbito en lugar de inventar una respuesta.

Técnicamente es un modelo BitNet b1.58 ternario, lo que significa que el 76,4% de sus pesos toman valores en {-1, 0, +1}. Esta característica lo sitúa en la categoría de modelos de extrema eficiencia orientados a ejecución local y en el borde (edge), con un tamaño de artefacto GGUF de apenas 5,9 MB. Está publicado bajo licencia Apache-2.0 y solo soporta inglés.

Su relevancia actual es acotada y experimental: demuestra la viabilidad de empaquetar un modelo conversacional de rol en un espacio de almacenamiento mínimo para dispositivos con recursos muy limitados. No obstante, el propio autor lo etiqueta como modelo de investigación y no publica resultados de evaluación, por lo que su utilidad práctica en producción es muy restringida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario BitNet b1.58 (pesos en {-1, 0, +1}); detalles de capas no disponibles |
| Parametros totales | 8.917.248 (aproximadamente 9M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF TQ1_0 (ternario); artefacto propietario TERN1 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (TQ1_0), TERN1 |
| Modelo base | Thox-ai/ThoxMicro-1bit-9M |
| Tamaño del repositorio | 0,0 GB (artefacto GGUF de 5.933.152 bytes) |
| Descargas | 131 |
| Fecha de creacion | 2026-08-11 |

## Arquitectura y entrenamiento

El modelo es un transformer con cuantización ternaria BitNet b1.58, donde el 76,4% de los pesos están restringidos a los valores -1, 0 y +1. Esta aproximación reduce drásticamente el tamaño del modelo y el coste computacional de la inferencia, a cambio de una capacidad de representación limitada. El modelo base ThoxMicro-1bit-9M fue entrenado desde cero por THOX.ai, sin partir de ningún modelo preexistente, y este repositorio es un ajuste fino sobre el mismo con el corpus de rol propio de la persona ThoxClip.

La model card no especifica el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se menciona que el entrenamiento incluyó TinyStories, un dataset distribuido bajo licencia CDLA-Sharing-1.0. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El autor indica explícitamente que no se reclama ningún entrenamiento más allá de lo descrito en la tarjeta.

## Capacidades

- Generación de texto en inglés para conversación de rol de dispositivo.
- Gestión de comandos locales dentro del ámbito del dispositivo ThoxClip.
- Respuesta a preguntas sobre su propia identidad (se nombra a sí mismo cuando se le pregunta).
- Delegación explícita de consultas fuera de su rol, en lugar de inventar respuestas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Soporte multilingüe limitado al inglés; el rendimiento en otros idiomas es inferior según el autor.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Conversación de rol en dispositivo emparejado: el modelo gestiona interacciones de persona para el dispositivo ThoxClip en un host emparejado, respondiendo a comandos locales y preguntas de identidad con un artefacto de apenas 6 MB.
- Demostración de modelos ternarios en el borde: sirve como ejemplo didáctico de despliegue de un modelo BitNet b1.58 en hardware con presupuesto de memoria muy reducido (cabe en dispositivos con 2 GB de presupuesto de modelo).
- Pruebas de integración con llama.cpp: permite validar pipelines de inferencia ternaria GGUF TQ1_0 en entornos de desarrollo sin requerir GPU.
- Prototipado de asistentes de identidad acotada: útil para experimentar con patrones de "delegación en lugar de invención" en asistentes de ámbito restringido.
- Investigación sobre eficiencia extrema: referencia para estudiar el equilibrio entre tamaño, cuantización ternaria y calidad conversacional en modelos de menos de 10M de parámetros.
- Evaluación de runtimes propietarios: el artefacto TERN1 permite probar el runtime de dispositivo de THOX.ai frente a la ruta estándar de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica ningún resultado THOX GATE49 para este modelo y que el rendimiento en hardware objetivo no se ha medido, por lo que no se reclama ninguna cifra de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para el artefacto GGUF TQ1_0 (5,9 MB); no requiere GPU.
- GPU recomendadas: no aplica; el modelo está pensado para ejecución en CPU y en dispositivos de borde.
- Cabe en GPU de consumo: sí, en cualquier GPU, aunque su uso típico es CPU.
- Opciones de despliegue: llama.cpp (ruta recomendada para el GGUF ternario). Ollama y LM Studio no pueden cargar GGUF ternarios según la model card; existe una ruta `ollama run Thox-ai/thoxclip-9m-role` indicada en la tarjeta, en contradicción con esa advertencia.
- Dispositivos compatibles según presupuesto de memoria calculado: ThoxAir 4 GB, ThoxMini 12 GB, ThoxClip 12 GB, ThoxUltra 16 GB y ThoxKey (ejecución en host con 4 GB o más de RAM).
- Latencia y throughput: no disponibles; no medidos en hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxClip-9M-role | 9M | No disponible | Apache-2.0 | Hugging Face, GGUF/TERN1 | Ternario BitNet b1.58, rol de dispositivo |
| ThoxMicro-1bit-9M | 9M | No disponible | Apache-2.0 | Hugging Face | Modelo base del que deriva este fine-tune |
| Modelos BitNet b1.58 de mayor tamano | No disponible | No disponible | Variable | Variable | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Modelo muy pequeño y de ámbito muy estrecho: delega en lugar de responder cualquier consulta fuera de los comandos locales.
- No se han publicado resultados de evaluación (GATE49) ni mediciones de rendimiento en hardware objetivo.
- El comportamiento y los sesgos reflejan los datos de entrenamiento, mayoritariamente en inglés; la calidad en otros idiomas es inferior.
- Solo soporta inglés; no hay soporte multilingüe documentado.
- Aunque la licencia es Apache-2.0, el dataset TinyStories incluido en el entrenamiento está bajo CDLA-Sharing-1.0, licencia que rige el dataset en sí.
- Uso fuera de alcance: decisiones médicas, legales, financieras o de seguridad crítica sin revisión humana; control no supervisado de dispositivos físicos sin paso de confirmación.
- Incompatibilidad de carga de GGUF ternario en Ollama y LM Studio según la model card, pese a la ruta de Ollama indicada en la misma tarjeta.
- Etiquetado por el autor como modelo de investigación; no recomendado para producción sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxClip-9M-role
- Modelo base: https://huggingface.co/Thox-ai/ThoxMicro-1bit-9M
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Catálogo de modelos con evidencia: https://www.thox.ai/models
- Especificaciones de dispositivos: https://www.thox.ai
- Programa de desarrolladores ThoxDevs: https://www.thox.ai/developers
