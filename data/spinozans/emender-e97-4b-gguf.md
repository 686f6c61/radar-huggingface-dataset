# spinozans/emender-e97-4b-gguf

## Resumen

EMENDER E97 4B es un modelo de lenguaje de 4.045.972.080 parámetros desarrollado por el usuario spinozans, distribuido en formato GGUF para llama.cpp. Su rasgo más distintivo es que no emplea atención: se trata de una arquitectura híbrida recurrente con estado tanh acotado por capa, 18 capas, dimensión de modelo 3840 y 60 cabezas de 64 dimensiones, con embedding y lm_head atados y un vocabulario de 50.281 tokens basado en p50k_base más 24 extras de space-run para código. Al carecer de atención y de caché KV, el estado está acotado por capa, lo que permite una inferencia eficiente en CPU.

El repositorio incluye dos checkpoints: un modelo base preentrenado desde cero sobre aproximadamente 99,7 mil millones de tokens, que es un modelo de continuación de lenguaje puro sin post-entrenamiento, y un checkpoint agente denominado Pi, post-entrenado para una superficie de herramientas de agente de código y validado mediante un doble filtro de calidad. Ambos se ofrecen en varias cuantizaciones (f32, q8_0 y q4_0) con métricas de degradación medidas frente a la referencia f32.

La relevancia actual del modelo es experimental: explora una alternativa a los transformers con atención para cargas de agente en CPU, con un consumo de memoria predecible y sin crecimiento de caché KV con la longitud de contexto. No obstante, el propio autor lo etiqueta como experimental, sin plantilla de chat embebida y con un protocolo de agente propietario de cinco líneas, lo que limita su uso directo fuera de su entorno de servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida recurrente (recurrencia secuencial con estado tanh acotado por capa), sin atención ni caché KV; 18 capas, d_model 3840, 60 cabezas x 64, MLP SwiGLU con hidden 9600, embedding y lm_head atados |
| Parametros totales | 4.045.972.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f32, q8_0 (v2), q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, arquitectura personalizada `emender_e97`) |

## Arquitectura y entrenamiento

La arquitectura sustituye la atención por una recurrencia secuencial con estado tanh acotado en cada una de las 18 capas. Esto implica que el estado oculto no crece con la longitud de la secuencia, de modo que no existe caché KV y el coste de memoria por token generado es constante. El modelo tiene 3840 dimensiones de modelo, 60 cabezas de 64 dimensiones, un MLP SwiGLU de 9600 unidades ocultas y un vocabulario de 50.281 tokens (p50k_base más 24 extras de space-run orientados a código). Los pesos de embedding y de la cabeza de salida están atados.

El checkpoint base se entrenó desde cero hasta el paso 24.448, equivalente a unos 99,72 mil millones de tokens, y es un modelo de continuación de lenguaje sin post-entrenamiento ni formato conversacional. El checkpoint agente (Pi, v6-u96) se post-entrenó sobre una superficie de herramientas de agente de código con un protocolo estricto de cinco líneas (Analysis/Commentary/Action/Arguments) bajo un system prompt canónico. La conversión a GGUF se verificó tensor a tensor contra los state dicts originales, y la cualificación del port frente a la referencia GPU reportó 32/32 de coincidencia top-1 y KL de 0,0007 en f32. Existe además un checkpoint intermedio E2-u512, publicado el 23 de septiembre de 2026 y no promovido, con datos de retención y NLL de documentos largos.

## Capacidades

- Generación de texto y continuación de lenguaje en el checkpoint base, sin capacidad conversacional.
- Agente de código y uso de herramientas en el checkpoint Pi, con un protocolo de episodio propietario de cinco líneas.
- Razonamiento multi-paso dentro del marco Analysis/Commentary/Action/Arguments del checkpoint agente.
- Ejecución eficiente en CPU gracias a la ausencia de caché KV y al estado acotado por capa.
- Capacidades multilingües: no disponibles según la información proporcionada.
- Sin soporte de visión, audio ni modo de pensamiento explícito documentado.
- Sin plantilla de chat embebida; el wrapper ChatML por defecto de llama.cpp no corresponde al formato entrenado.

## Casos de uso

- Agente de código en local: el checkpoint Pi puede ejecutar acciones de herramienta siguiendo el protocolo de cinco líneas, adecuado para entornos de desarrollo sin GPU donde el coste de memoria constante es una ventaja.
- Servicio OpenAI-compatible en CPU: mediante `llama-server` o el servidor del repositorio Emender, se puede exponer el modelo como endpoint para pipelines internos de generación de código con presupuesto de hardware mínimo.
- Continuación de texto y autocompletado de código: el checkpoint base, sin post-entrenamiento, sirve para tareas de continuación pura sobre fragmentos de código o documentación técnica.
- Experimentación en arquitecturas recurrentes: útil para investigadores que quieran comparar recurrencia acotada frente a atención en tareas de modelado de lenguaje, con métricas de NLL y retención publicadas.
- Prototipado de agentes con herramientas en entornos con poca VRAM: las cuantizaciones q4_0 (2,94 GB) y q8_0 (4,87 GB) permiten desplegar el modelo en máquinas modestas, aceptando la degradación medida.
- Evaluación de protocolos de agente: el marco estricto de cinco líneas y el system prompt canónico permiten estudiar el comportamiento de agentes con formatos de episodio cerrados y verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de cualificación de cuantización frente a la referencia f32:

| Modelo | Cuantizacion | Top-1 vs f32 | KL medio | Tamano | Decodificacion (tok/s) | Veredicto |
|---|---|---|---|---|---|---|
| agente | q8_0-v2 | 32/32 (100%) | 0,0020 | 4,87 GB | 19,4 | cualificada, recomendada |
| agente | q4_0 | 31/32 (96,9%) | 0,0371 | 2,94 GB | 25,4 | opción de huella reducida, falla un prompt |
| base-99B | q4_0 | 27/32 (84,4%) | 0,0186 | 2,94 GB | 25,0 | opción de huella reducida |

Las velocidades se midieron con 32 hilos de CPU en un host compartido; f32 rinde a unos 7-8 tok/s.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 2,94 GB para q4_0, 4,87 GB para q8_0 y un tamaño mayor para f32 (el repo completo ocupa 52,9 GB).
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU y no requiere GPU.
- Cabe en cualquier equipo de consumo con al menos 3-5 GB de memoria libre para las cuantizaciones q4_0 y q8_0.
- Opciones de despliegue: llama.cpp con la arquitectura `emender_e97` registrada (requiere el parche del repositorio Emender), `llama-cli`, `llama-server` y el servidor OpenAI-compatible del repositorio Emender.
- Latencia y throughput: 19,4 tok/s en q8_0-v2 y 25,4 tok/s en q4_0 con 32 hilos de CPU; f32 a 7-8 tok/s.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (recurrentes sin atención orientados a agentes de código) con datos de rendimiento verificables.

## Limitaciones y advertencias

- Modelo experimental según sus propias etiquetas; no apto para producción sin validación adicional.
- Sin plantilla de chat embebida: el wrapper ChatML de llama.cpp no es el formato entrenado, lo que degrada el comportamiento fuera de distribución.
- El checkpoint base es un modelo de continuación de lenguaje y no conversa.
- El checkpoint agente es un agente estrecho de código y herramientas, no un asistente general; la model card reporta llamadas a herramientas fantasma y marcos malformados en prompts de chat plano.
- La decodificación greedy colapsa en repeticiones en ambos checkpoints; es necesario muestrear con temperatura en torno a 0,7, min-p o penalizaciones DRY.
- El checkpoint E2-u512 es un candidato intermedio no promovido, con gate de calidad incompleto en el momento de su publicación.
- Idiomas soportados no disponibles; no se documenta cobertura multilingüe.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo depende de una arquitectura personalizada no estándar en llama.cpp, lo que puede complicar el mantenimiento.
- Riesgo de alucinación no cuantificado en la información disponible; la naturaleza de continuación del modelo base lo hace especialmente propenso a generar texto plausible sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/spinozans/emender-e97-4b-gguf
- Repositorio Emender (parche de arquitectura y servidor): no disponible como URL explícita en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
