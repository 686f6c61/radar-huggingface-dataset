# Vecburn/VecitAI-Mini-0.1B

## Resumen

VecitAI-Mini-0.1B es un modelo de lenguaje conversacional de 99 millones de parámetros desarrollado por Vecburn, una empresa centrada en software para el análisis de datos de ensayos de encendido (hot-fire) de motores cohete. El modelo está diseñado específicamente para explicar en lenguaje llano los resultados de estos ensayos y proponer comprobaciones siguientes, operando de forma offline: puede leer los datos del ensayo, pero no modificarlos.

Se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y arquitectura tipo LLaMA (según los tags del repositorio), y está etiquetado únicamente para inglés. Con un tamaño de repositorio de 0,4 GB y 99.011.328 parámetros de pesos completos según los metadatos del Hub, su naturaleza compacta lo hace apto para despliegue local en el equipo del cliente sin conexión a internet.

Su relevancia actual radica en el nicho al que se dirige: asistentes técnicos de dominio muy específico (análisis de fallos en ensayos de motores cohete) que priorizan privacidad de datos y ejecución local frente a capacidades generalistas de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaMA (transformer decoder-only, según tags del Hub) |
| Parametros totales | 99.011.328 (~99 M) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna más allá del tag `llama` y la librería `transformers`. Se trata, por tanto, de un transformer decoder-only con nomenclatura y configuración compatible con la familia LLaMA, de aproximadamente 99 millones de parámetros entrenables. No se especifica si utiliza grouped-query attention, RoPE u otras variantes concretas.

Tampoco se documenta información sobre el entrenamiento: número de tokens, composición del dataset, si hubo ajuste con RLHF, DPO o instrucciones supervisadas, ni innovaciones técnicas destacables. El posicionamiento del modelo (explicación de resultados de ensayos hot-fire) sugiere un ajuste orientado a ese dominio concreto, pero el detalle de ese ajuste no está disponible en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Explicación en lenguaje llano de resultados de ensayos de encendido de motores cohete y sugerencia de comprobaciones siguientes, según la model card.
- Operación offline sobre datos locales del equipo, sin conexión a internet; el modelo lee datos de ensayo pero no puede modificarlos (según la descripción del autor).
- Compatibilidad con `text-generation-inference` y endpoints compatibles (tags `text-generation-inference` y `endpoints_compatible`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: únicamente inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Explicación de resultados de ensayos hot-fire: el modelo traduce los datos brutos del ensayo a descripciones en lenguaje llano, lo que facilita que ingenieros y responsables de programa entiendan el estado del motor sin analizar las trazas manualmente.
- Sugerencia de comprobaciones de seguimiento: tras un ensayo, el modelo propone qué revisar a continuación (patrones de fallo conocidos, comparaciones con ensayos nominales), actuando como asistente de diagnóstico preliminar dentro del flujo de trabajo del equipo.
- Despliegue offline en instalaciones con datos sensibles: al ejecutarse en el propio ordenador del equipo sin internet, encaja en entornos donde los datos de ensayo no pueden salir de la red local, ya sea por confidencialidad o por requisitos de seguridad.
- Asistente de documentación técnica interna: la ventana de contexto y el ajuste al dominio permiten redactar resúmenes de incidencias o notas de ensayo en inglés a partir de los datos cargados, aunque la longitud de contexto exacta no está publicada.
- Integración en herramientas de escritorio de Vecburn: el formato safetensors y la compatibilidad con `transformers` permiten incrustar el modelo en aplicaciones locales del fabricante o de terceros mediante la API estándar de Hugging Face.
- Prototipado de asistentes de dominio específico: con 99 M de parámetros y 0,4 GB de repositorio, sirve como base ligera para experimentar con ajuste fino en dominios técnicos similares (mecánica de fluidos, pruebas de vibración, telemetría) en una sola GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~99 M de parámetros, en fp16/bf16 serían unos 0,2 GB de pesos; en fp32, unos 0,4 GB. El repo ocupa 0,4 GB, coherente con pesos en fp32 o con metadatos adicionales. El overhead de KV cache dependerá de la longitud de contexto, que no está disponible.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre es suficiente; incluso CPUs modernas pueden ejecutarlo con latencia aceptable dado su tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer (GTX 1050 Ti en adelante, RTX 20/30/40/50, integradas con suficiente memoria).
- Opciones de despliegue: `transformers` (librería nativa), `text-generation-inference` (tag explícito), y por conversión a GGUF podría usarse con llama.cpp u Ollama, aunque la disponibilidad de cuantizaciones GGUF no está confirmada en la información proporcionada.
- Latencia y throughput estimados: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VecitAI-Mini-0.1B | ~99 M | no disponible | Apache 2.0 | Hugging Face (145 descargas, 2 likes) | Especializado en ensayos hot-fire, solo inglés |
| SmolLM2-135M (HuggingFaceTB) | 135 M | 8192 tokens (según su model card pública) | Apache 2.0 | Hugging Face | Generalista, multilingüe, ampliamente evaluado |
| Qwen2.5-0.5B | ~494 M | 32 768 tokens | Apache 2.0 | Hugging Face | Generalista, multilingüe, mejor rendimiento pero mayor tamaño |

No se dispone de datos comparativos de rendimiento entre estos modelos y VecitAI-Mini-0.1B en la información proporcionada. La comparativa se limita a parámetros, licencia y disponibilidad observables.

## Limitaciones y advertencias

- Idiomas: solo inglés; no hay soporte documentado para castellano ni otros idiomas.
- Sesgos conocidos: no disponibles; el entrenamiento y la composición del dataset no se documentan.
- Riesgo de alucinación: con 99 M de parámetros y sin benchmarks publicados, el riesgo de generar explicaciones plausibles pero incorrectas sobre resultados de ensayos es relevante; en un contexto de diagnóstico de fallos de motores cohete, cualquier salida debe verificarse contra los datos reales y las comprobaciones de física del software de Vecburn.
- Longitud de contexto desconocida: no permite planificar el tamaño máximo de los datos de ensayo que pueden pasarse de una vez.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con las obligaciones habituales de atribución y aviso de cambios.
- Caveats para producción: el modelo está pensado para leer datos y explicarlos, pero no para modificar ni ejecutar acciones; no hay información sobre cuantizaciones oficiales, evaluación de seguridad ni robustez ante entradas anómalas.
- Tamaño reducido: su capacidad de razonamiento general es limitada frente a modelos de varios miles de millones de parámetros; debe usarse acotado a su dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Vecburn/VecitAI-Mini-0.1B
- Web del fabricante: https://vecburn.com
- Demo: https://demo.vecburn.com
- Chat: https://chat.vecburn.com
