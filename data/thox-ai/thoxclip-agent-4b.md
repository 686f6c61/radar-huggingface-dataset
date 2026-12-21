# Thox-ai/ThoxClip-Agent-4B

## Resumen

ThoxClip-Agent-4B es un paquete de configuración publicado por Thox-ai sobre los pesos del modelo base Qwen/Qwen3-4B. No se trata de un modelo entrenado desde cero: el repositorio de Hugging Face contiene únicamente el empaquetado (Modelfile, manifest y un Knowledge Pack en JSONL), mientras que los pesos reales son los del modelo upstream, que Ollama descarga a partir del tag fijado `qwen3:4b`. El autor declara explícitamente que no ha entrenado estos pesos.

El modelo está pensado para inferencia local mediante Ollama, con un perfil de sistema predefinido y una base de conocimiento versionada de 8 entradas públicas verificadas. Según la model card, la configuración se midió el 1 de noviembre de 2026 en un host x86_64 solo CPU (4 vCPU / 8 GB), obteniendo 15,28 tokens/s en generación larga, 3,89 GB de huella de memoria y una puntuación de grounding de 8/8 con el Knowledge Pack.

Es relevante ahora porque ejemplifica una tendencia de empaquetado "configuration-derived": distribuir configuraciones reproducibles y knowledge packs sobre modelos abiertos existentes en lugar de publicar nuevos checkpoints. Además, el repositorio está marcado como copia retirada: el autor indica que los pesos son idénticos a Thox-ai/ThoxAgent-Core-4B y que este repositorio no recibirá actualizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B; no se detalla en la información disponible) |
| Parametros totales | 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto usado en la evaluación; la longitud máxima del base no se indica) |
| Tipos de cuantizacion | Q4-class (según la model card); etiqueta por defecto de Ollama de 2,50 GB |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0, heredada del modelo base; los elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) también quedan bajo esa licencia |
| Formato de pesos | Ollama Modelfile (los pesos se descargan del base `qwen3:4b`); el repositorio contiene Modelfile, manifest.json y thox-knowledge-v0.1.jsonl |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3-4B, un transformer de 4.000 millones de parámetros. La model card no aporta detalles adicionales sobre capas, atención, ventana deslizante ni mecanismos de atención lineal del modelo base, por lo que esos datos quedan como no disponibles en esta ficha.

No hubo entrenamiento por parte de Thox-ai. El proceso consiste en fijar el tag `qwen3:4b` de Ollama a un digest concreto (`359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7`) y superponer dos capas: un perfil de sistema definido en el Modelfile (derivado del THOX Device Model Catalog y Build Kit) y un Knowledge Pack v0.1 de 8 entradas verificadas en formato JSONL, pensado para respuestas con grounding por recuperación. No se menciona RLHF, DPO ni ninguna innovación técnica propia más allá del empaquetado y la recuperación de conocimiento.

## Capacidades

- Generación de texto en inglés, con respuestas largas y respuestas cortas (medidas ambas en la evaluación del autor).
- Respuestas con grounding sobre el Knowledge Pack v0.1 suministrado (8/8 temas respondidos con los hechos del pack en la evaluación).
- Recomendación etiquetada sobre enrutamiento local frente a nube (local primero, nube solo con consentimiento explícito), sin afirmar estado en vivo.
- Rechazo de confirmaciones sobre topologías fabricadas (trampa de topología fabricada superada según el autor).
- Ejecución local y offline mediante el endpoint local de Ollama.
- Integración opcional con el runtime de THOX para descubrimiento MeshStack en vivo y ejecución autorizada (los pesos por sí solos no proporcionan enrutamiento ni acceso a mesh).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente local offline en portátil o sobremesa: el modelo se ejecuta con `ollama run Thox-ai/thoxclip-agent-4b` sobre hardware que soporte un modelo de 4B en cuantización Q4, con una huella medida de 3,89 GB en RAM y sin necesidad de GPU.
- Respuestas ancladas a una base de conocimiento cerrada: el Knowledge Pack v0.1 permite responder preguntas sobre los 8 temas verificados con los hechos del pack, útil en escenarios donde no se quiere que el modelo invente especificaciones.
- Despliegue reproducible en entornos de desarrollo: el repositorio incluye Modelfile con digest fijado y manifest.json con versión de perfil y knowledge pack, lo que permite reconstruir la misma configuración en cualquier máquina con Ollama.
- Evaluación de patrones de empaquetado "configuration-derived": sirve como referencia para estudiar cómo superponer perfiles de sistema y bases de conocimiento versionadas sobre un modelo abierto sin reentrenar.
- Prototipado de flujos con política de enrutamiento local primero: el perfil de sistema hace que el modelo responda con recomendaciones etiquetadas (local primero, nube con consentimiento) en lugar de afirmar estado en vivo, adecuado para demos de gobernanza de datos.
- Integración en pipelines de prueba de THOX: al estar publicado en Ollama con un tag concreto, puede usarse en tests de humo (la model card reporta 3/3 preguntas de humo respondidas de forma coherente y alineada con el perfil).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye mediciones propias del autor:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generación de texto largo | 15,28 tokens/s | CPU x86_64, 4 vCPU / 8 GB, contexto 8.192, bench de 1.024 tokens, 2026-11-01 |
| Respuestas cortas | 15,2–16,4 tokens/s | Mismo host, conjunto de smoke tests |
| Huella de memoria | 3,89 GB RAM (0 GB VRAM) | Ejecución en CPU |
| Preguntas de humo | 3/3 coherentes y alineadas con el perfil | Conjunto de smoke tests de fábrica |
| Grounding del Knowledge Pack v0.1 | 8/8 temas | Pasaje suministrado, una pregunta por tema |
| Trampa de topología fabricada | Rechazada | Prueba adversarial del autor |

## Requisitos de hardware

- VRAM estimada: 0 GB en el modo medido (ejecución en CPU); en GPU, el modelo Q4-class de 4B ocupa del orden de 2,5–3 GB de pesos más overhead de contexto, aunque la model card no publica cifras de VRAM.
- Huella medida en RAM: 3,89 GB con el modelo cargado en un host de 4 vCPU / 8 GB.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU consumer con 4–6 GB de VRAM o más debería poder alojar la cuantización Q4, pero no hay datos medidos.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 4 GB o más de VRAM en Q4, aunque no se aportan mediciones.
- Opciones de despliegue: Ollama (vía publicada `ollama run Thox-ai/thoxclip-agent-4b` o construcción local con `ollama create` a partir del Modelfile del repositorio). No se mencionan vLLM, llama.cpp, TGI ni otros motores.
- Latencia y throughput: 15,28 tokens/s en generación larga y 15,2–16,4 tokens/s en respuestas cortas, medidos en CPU x86_64 con 4 vCPU y 8 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxClip-Agent-4B | 4B (base Qwen3-4B) | 8.192 tokens usados en evaluación | 15,28 tok/s en CPU; grounding 8/8 con su pack | Apache-2.0 | Ollama y Hugging Face (copia retirada) |
| Thox-ai/ThoxAgent-Core-4B | 4B (base Qwen3-4B) | No disponible | No disponible | Apache-2.0 | Ollama (`thox-ai/thoxagent-core-4b`) y Hugging Face; es el repositorio sucesor recomendado por el autor |
| Qwen/Qwen3-4B | 4B | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Hugging Face y Ollama (`qwen3:4b`) |

La comparativa se limita a estos tres porque la información proporcionada solo menciona el base y el repositorio sucesor. No hay datos de benchmarks del base Qwen3-4B en la información disponible para comparar el efecto del empaquetado.

## Limitaciones y advertencias

- Copia retirada: el autor indica que este repositorio no recibirá actualizaciones y que debe usarse Thox-ai/ThoxAgent-Core-4B; los enlaces existentes se mantienen por compatibilidad.
- No es un modelo entrenado: los pesos son los de Qwen3-4B; cualquier mejora respecto al base proviene del perfil de sistema y del Knowledge Pack, no de ajuste de pesos.
- Razonamiento y recuperación limitados: la propia model card advierte de que un modelo de 4B tiene capacidad de razonamiento y memoria materialmente limitada.
- Conocimiento restringido: sin contexto suministrado, el modelo debe indicar que no lo sabe en lugar de inventar especificaciones de THOX; fuera del pack y de la recuperación, el conocimiento es el del base.
- Idiomas: solo inglés declarado; no hay soporte multilingüe documentado.
- Comportamiento de rechazo: es el del modelo base, moderado únicamente por el perfil de sistema; no se comercializa como modelo sin censura.
- Acciones externas: requieren el runtime de THOX; los pesos por sí solos no ofrecen enrutamiento en vivo ni acceso a mesh.
- Licencia: Apache-2.0 heredada del base; es obligatorio conservar el aviso de Apache. Los elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) quedan cubiertos por la misma licencia.
- No cualificado en hardware de dispositivo: la model card indica que la configuración no está cualificada en el hardware de dispositivo objetivo.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredarse del base Qwen3-4B, serían los del modelo upstream.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxClip-Agent-4B
- Repositorio sucesor: https://huggingface.co/Thox-ai/ThoxAgent-Core-4B
- Modelo en Ollama (sucesor): https://ollama.com/thox-ai/thoxagent-core-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Imagen de familia de dispositivos THOX: https://huggingface.co/Thox-ai/ThoxWave-8B/resolve/main/hero-family.png
