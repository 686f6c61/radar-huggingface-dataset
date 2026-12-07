# nohamouazine/vertigo-4

## Resumen

Vertigo 4 es un modelo de lenguaje en francés de 388 millones de parámetros desarrollado por ParadoxalAI, diseñado específicamente para ejecutarse en local sobre Node.js sin GPU ni dependencias externas. Su propuesta principal es un motor de inferencia propio escrito en TypeScript que carga pesos en formato int8 con una escala por fila, ocupando 389 MB en disco y unos 900 MB de RAM en ejecución. El modelo está entrenado desde cero con código y datos propios, según declara el autor.

La característica diferencial es su integración con un mecanismo de herramienta para consultar Wikipedia en francés: cuando el modelo no dispone de la respuesta, emite una etiqueta `[outil:cherche|…]` que el motor interpreta, recupera la introducción del artículo correspondiente y devuelve la respuesta acompañada de la fuente. Esto convierte a Vertigo 4 en un sistema RAG ligero empaquetado con el propio modelo.

Con 24 capas, contexto de 1024 tokens y vocabulario de 16k, el modelo está claramente orientado a dispositivos de consumo y entornos de borde, no a cargas de producción intensivas. Su relevancia radica en la combinación de licencia Apache 2.0, ausencia de dependencias de Python o CUDA y un pipeline de tool calling integrado, lo que lo hace interesante para prototipos de asistentes en francés ejecutados íntegramente en el navegador o en Node.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (detalles no disponibles) |
| Parametros totales | 388M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | int8 con una escala por fila |
| Idiomas soportados | francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | formato propio del autor (manifest + shards int8), no compatible con `transformers` |
| Capas | 24 |
| Vocabulario | 16k tokens |
| Tamano en disco | 389 MB |
| RAM en ejecucion | ~900 MB |
| Runtime | Node.js 22.6+ (TypeScript, sin dependencias) |

## Arquitectura y entrenamiento

Vertigo 4 es un transformer decoder de 24 capas con 388M de parámetros y un vocabulario de 16k tokens. El autor no especifica la dimensión del modelo, el número de cabezas de atención ni la variante exacta (RMSNorm, RoPE, SwiGLU, etc.), por lo que esos detalles quedan como no disponibles. Los pesos se exportan en un formato propio compuesto por un manifest y shards en int8 con una escala por fila, lo que impide cargarlos con `transformers` o `llama.cpp` y obliga a usar el motor incluido en el repositorio.

El preentrenamiento se realizó sobre Wikipedia en francés y texto web en francés, seguido de un ajuste para conversación y para el uso de la herramienta de búsqueda en Wikipedia. El autor indica que el entrenamiento se llevó a cabo en GPUs gratuitas en la nube, pero no publica el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable no está en la arquitectura sino en el motor: inferencia pura en TypeScript, sin dependencias, con un throughput de aproximadamente 200 ms por token en un MacBook.

## Capacidades

- Generación de texto en francés con foco en preguntas cotidianas y conversación.
- Tool calling integrado mediante la etiqueta `[outil:cherche|…]`, que el motor traduce en una consulta a la API de Wikipedia en francés y devuelve la respuesta con la fuente citada.
- Respuesta aumentada con recuperación: el modelo pide leer cuando no sabe, en lugar de inventar, según el comportamiento descrito por el autor.
- Conversación multi-turno dentro del límite de 1024 tokens de contexto.
- Ejecución en dispositivo (on-device) sin GPU, sin Python y sin dependencias externas.
- No se documentan capacidades de código, matemáticas avanzadas, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de consulta en francés sobre Wikipedia: el modelo detecta cuándo no sabe y emite la etiqueta de búsqueda; el motor recupera la introducción del artículo y la respuesta se devuelve con enlace a la fuente. Adecuado por el tool calling integrado y el bajo coste de despliegue.
- Prototipado de chatbots en francés en Node.js: al no requerir GPU ni dependencias, se puede integrar en un servidor Express o en una CLI para validar flujos conversacionales antes de migrar a un modelo mayor.
- Aplicaciones de escritorio o electrónica de borde: con 389 MB en disco y 900 MB de RAM, cabe en mini-PC, Raspberry Pi de gama alta o portátiles modestos, útil para demos offline en francés.
- Educación y divulgación: respuestas con fuente citada sobre temas enciclopédicos, apropiado para entornos donde la trazabilidad de la información es importante.
- Filtrado y enriquecimiento de contenidos en francés: generación de resúmenes breves o reformulaciones de fragmentos cortos dentro del límite de 1024 tokens.
- Evaluación de pipelines RAG ligeros: sirve como banco de pruebas para medir el comportamiento de un modelo pequeño con recuperación externa antes de escalar a arquitecturas mayores.
- Integración en herramientas de desarrollo: al estar escrito en TypeScript, puede incorporarse a extensiones de VS Code o scripts de build para tareas de texto en francés.

## Benchmarks y rendimiento

| Benchmark | Vertigo 4 | Vertigo 3 | Referencia |
|---|---|---|---|
| 150 preguntas en francés, 6 categorías, corrección por reglas | 66,1 / 100 | 54,7 / 100 | no disponible |
| Duelo ciego contra Llama 3.2 1B (40 mensajes cotidianos, juez Qwen 3.5 9B, dos órdenes) | 57 % de victorias | no disponible | Llama 3.2 1B |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores proceden del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU.
- RAM: aproximadamente 900 MB en ejecución.
- Disco: 389 MB de pesos más el código del motor.
- GPU: no necesaria; el motor no usa aceleración por GPU.
- Cabe en cualquier equipo de consumo con Node.js 22.6 o superior, incluido un MacBook, un portátil con 2 GB de RAM libre o una Raspberry Pi de gama alta.
- Despliegue: únicamente mediante el motor incluido en el repositorio (`engine/`); no es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato de pesos propio.
- Latencia: aproximadamente 200 ms por token en un MacBook según el autor; el throughput exacto en otras plataformas no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|---|
| Vertigo 4 | 388M | 1024 | fr | Apache 2.0 | propio (int8), Node.js | Tool calling a Wikipedia integrado, sin GPU |
| Vertigo 3 | no disponible | no disponible | fr | Apache 2.0 | propio, Node.js | Versión anterior, 54,7/100 en el bench del autor |
| Llama 3.2 1B | 1,2B | 128k | multilingüe | Llama 3.2 Community License | safetensors, GGUF, múltiples runtimes | Mayor tamaño y ecosistema; requiere runtime estándar |
| Qwen 2.5 0.5B | 494M | 32k | multilingüe | Apache 2.0 | safetensors, GGUF | Alternativa pequeña con soporte estándar de `transformers` |

La comparación directa es limitada: Vertigo 4 compite en el nicho de modelos franceses ultraligeros con ejecución en CPU, mientras que Llama 3.2 1B y Qwen 2.5 0.5B ofrecen mayor contexto y compatibilidad con el ecosistema estándar. El autor solo reporta un duelo ciego frente a Llama 3.2 1B con un 57 % de victorias, sin datos frente a Qwen.

## Limitaciones y advertencias

- Contexto muy corto (1024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Entrenado exclusivamente en francés; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinación en temas fuera de Wikipedia o cuando el modelo no activa la herramienta de búsqueda; el propio autor reconoce que el modelo "pide leer" cuando no sabe, lo que sugiere que sin la herramienta puede fallar.
- Formato de pesos propietario: no es un checkpoint de `transformers` ni convertible directamente a GGUF, lo que limita la portabilidad y el uso de herramientas estándar.
- Benchmarks reportados por el autor, sin verificación independiente ni comparación con métricas estándar (MMLU, HumanEval, GSM8K).
- Sesgos no documentados; al entrenarse sobre Wikipedia y web en francés, puede heredar sesgos de esas fuentes.
- Sin datos sobre el número de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO), lo que dificulta evaluar la robustez en producción.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el contacto indicado es contact@weareparis.eu.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto muy reciente y sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nohamouazine/vertigo-4
- Vertigo 3: https://huggingface.co/nohamouazine/vertigo-3
- Código fuente y bench: https://github.com/nohamouazine/vertigo
- Sitio del autor: https://paradoxalai.com
- Contacto: contact@weareparis.eu
