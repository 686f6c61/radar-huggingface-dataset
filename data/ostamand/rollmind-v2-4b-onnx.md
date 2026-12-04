# ostamand/RollMind-v2-4b-ONNX

## Resumen

RollMind v2 · 4B es un ajuste fino (fine-tune) del modelo multimodal google/gemma-4-E4B-it, desarrollado por el usuario ostamand y publicado en Hugging Face. Está especializado en ser un compañero de mesa para la quinta edición de Dungeons & Dragons, concretamente para el Manual del Jugador de 2024 (D&D 2024). El modelo conoce la hoja de personaje del usuario, resuelve conjuros y acciones de combate aplicando sus estadísticas exactas y devuelve fórmulas de dados listas para tirar. La versión aquí descrita es la conversión ONNX orientada a transformers.js y WebGPU, pensada para ejecutarse de forma privada en el navegador.

El modelo parte de una arquitectura Gemma 4 E4B (aproximadamente 4B parámetros) y se distribuye en formato ONNX con cuantización q4f16 para pesos de atención y MLP, manteniendo las proyecciones Per-Layer Embedding (PLE) en FP16 sin pérdida. El repositorio ocupa 5,1 GB y está etiquetado con licencia Apache 2.0, lo que permite uso comercial. Su relevancia radica en que integra las reglas de 2024 directamente en los pesos, sin necesidad de recuperación externa (RAG) ni de un system prompt, y en que ofrece una experiencia de juego offline y privada en el navegador.

El modelo está entrenado y evaluado únicamente en inglés y su dominio es muy específico: resolución de conjuros, ataques, salvaciones y reglas de D&D 2024. No es un modelo de propósito general, sino una herramienta vertical para la mesa de juego. La versión ONNX es la más ligera de las tres distribuciones disponibles (frente a los 15,88 GB en BF16 y los 7,95 GB en GGUF Q8_0) y la única que corre en WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Gemma 4 E4B (image-text-to-text) |
| Parametros totales | no disponible (el nombre comercial indica 4B; la model card no detalla el recuento exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX q4f16 para atención y MLP, con proyecciones PLE en FP16 sin pérdida; también existen BF16 (safetensors) y GGUF Q8_0 en otros repositorios |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

RollMind v2 se construye sobre google/gemma-4-E4B-it, un modelo multimodal de tipo image-text-to-text. La versión ONNX emplea cuantización q4f16 en las capas de atención y MLP, pero conserva en FP16 las 85 proyecciones estrechas de Per-Layer Embedding (PLE) propias de Gemma 4 E4B, lo que añade unos 117 MB y evita el colapso de la aritmética de conjuros que se produce con 4 bits puros. Según la model card, esta configuración pasa 6 de 6 comprobaciones de verificación de D&D 2024 directamente en @huggingface/transformers.

El ajuste fino está orientado a incrustar el Manual del Jugador de 2024 en los pesos del modelo, de modo que no requiere búsqueda externa ni system prompt. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documenta que el modelo se evaluó en modo closed-book con temperatura 0.0 y que incorpora un formato de perfil de personaje de dos líneas que se antepone al mensaje del usuario para acciones de juego. No se especifican innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional especializada en reglas de D&D 2024.
- Conocimiento de la hoja de personaje: aplica clase, nivel, puntuaciones de característica, CD de salvación de conjuros y bonificador de ataque a cada acción.
- Lanzamiento de conjuros con upcasting: gestiona el uso de espacios de nivel superior y verifica espacios y reglas de clase.
- Generación de fórmulas de dados listas para tirar en el formato `[ROLL]XdY+Z[/ROLL]`.
- Detección de movimientos ilegales: rechaza conjuros imposibles (clase incorrecta, espacio insuficiente o conjuro inexistente) y explica el motivo.
- Respuestas de reglas concisas, de una frase por línea, sin muros de texto.
- Soporte multimodal de entrada image-text-to-text heredado del modelo base (la model card no detalla casos de uso de visión).
- Capacidad de responder preguntas de reglas de 2024 sin perfil de personaje (modo standalone).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso genérico.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Asistente de mesa para Dungeons & Dragons 2024: el modelo recibe el perfil de personaje y resuelve conjuros, ataques y salvaciones con las estadísticas exactas del jugador, devolviendo fórmulas de dados listas para tirar.
- Resolución de upcasting de conjuros: un jugador indica que lanza Fireball con un espacio de 4.º nivel y el modelo calcula el daño correcto (9d6) y la CD de salvación correspondiente.
- Validación de legalidad de acciones: antes de permitir un lanzamiento, el modelo comprueba clase, nivel y espacios disponibles, y rechaza con explicación los movimientos imposibles, lo que reduce errores en mesa.
- Consulta rápida de reglas de 2024: preguntas standalone sobre tiempos de lanzamiento, rangos, tablas de clase, dotes y diferencias entre 2014 y 2024, respondidas en formato de una frase por línea.
- Partidas privadas y offline en el navegador: al ejecutarse con transformers.js y WebGPU, permite jugar sin enviar datos a la nube, útil para mesas que priorizan la privacidad.
- Herramienta de apoyo para dungeon masters: consulta de conjuros y efectos concretos durante la partida sin buscar en el manual físico.
- Integración en aplicaciones web de fichas de personaje: el formato de perfil de dos líneas facilita inyectar el estado del personaje en cada consulta desde una interfaz web.

## Benchmarks y rendimiento

Los datos de la model card corresponden a la versión BF16 salvo que se indique lo contrario, y comparan con Gemma 4 E4B base y RollMind v1 (12B).

| Capacidad (temperatura 0.0, closed-book) | Gemma 4 E4B base | RollMind v1 (12B) | RollMind v2 · 4B (BF16) |
|---|---|---|---|
| Aritmética de dados de conjuros y armas (237 tests) | 10,5% | 42,1% | 100,0% (237/237) |
| Legalidad, rechazo y guardrails (240 tests) | 74,4% | 44,2% | 99,6% (239/240) |
| Suite de mesa de cola larga no vista (96 tests) | no disponible | no disponible | 94,8% (91/96) |
| Precisión de actualización de conjuros 2024 | no disponible | no disponible | 72,0% |
| Auditoría exhaustiva de 382 entradas del Manual 2024 | 1,0x baseline | 1,5x (slice v1) | 2,1x recall, 9,2x full-pass (+24,3 pp, t = +15,1) |
| Voz de una frase por línea (955 salidas) | 88,0% | 21,1% | 100,0% (955/955) |

Notas de cuantización según la model card: la versión Q8_0 GGUF conserva aproximadamente el 99% de la precisión mecánica de BF16 (99,2% en dados, 98,8% en rechazos, 92,7% en la suite no vista). La versión ONNX q4f16 con PLE en FP16 pasa 6 de 6 comprobaciones de verificación de D&D 2024 en @huggingface/transformers, aunque no se publican métricas completas para esta cuantización.

## Requisitos de hardware

- VRAM estimada para la versión ONNX: el repositorio ocupa 5,1 GB; en WebGPU la memoria requerida depende del navegador y de la GPU, pero el tamaño de pesos q4f16 con PLE en FP16 sugiere un consumo en torno a 5-6 GB de memoria gráfica.
- GPU recomendadas: la model card menciona Chrome, Edge, Pixel y Safari con WebGPU; no especifica modelos de GPU concretos.
- Compatibilidad con GPU de consumo: el tamaño de 5,06 GB permite su ejecución en GPUs de consumo con al menos 6 GB de VRAM efectiva en WebGPU, aunque no se detallan modelos exactos.
- Opciones de despliegue: transformers.js con WebGPU (formato ONNX); para otras cuantizaciones existen BF16 en vLLM/PyTorch y GGUF Q8_0 en Ollama, LM Studio y llama.cpp, según la tabla de formatos de la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| RollMind v2 · 4B (ONNX) | ~4B (según nombre) | no disponible | Apache 2.0 | ONNX (transformers.js) | D&D 2024, navegador |
| RollMind v2 · 4B (BF16) | ~4B (según nombre) | no disponible | Apache 2.0 | safetensors | D&D 2024, GPU cloud |
| RollMind v1 (12B) | 12B | no disponible | no disponible | no disponible | D&D, versión anterior |
| Gemma 4 E4B-it (base) | ~4B | no disponible | no disponible | safetensors, ONNX, GGUF | Propósito general multimodal |

La comparativa se limita a las variantes del propio modelo y a su base, ya que la model card no ofrece comparaciones con otros modelos especializados en juegos de mesa. No se dispone de datos de contexto ni de parámetros exactos para alternativas de la misma categoría.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta inglés, lo que limita su uso en mesas en castellano.
- Dominio restringido: está especializado en D&D 2024; su rendimiento fuera de ese ámbito no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación en reglas: aunque la model card reporta alta precisión en su suite de evaluación, la auditoría del Manual 2024 obtiene un 72,0% en precisión de actualizaciones de conjuros 2024, lo que indica que aún hay margen de error en reglas concretas.
- Dependencia del formato de perfil: para acciones de juego requiere el encabezado de perfil de personaje de dos líneas; sin él, el comportamiento puede degradarse.
- Cuantización: la versión ONNX q4f16 puede perder precisión frente a BF16; la model card solo reporta 6 de 6 comprobaciones de verificación, sin métricas completas.
- Sesgos: no se documentan sesgos específicos, pero al derivar de un modelo base de propósito general puede heredar sesgos de este.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base google/gemma-4-E4B-it puede tener sus propias condiciones que conviene verificar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción ni de validación por parte de la comunidad.

## Enlaces

- Repositorio ONNX: https://huggingface.co/ostamand/RollMind-v2-4b-ONNX
- Repositorio BF16: https://huggingface.co/ostamand/RollMind-v2-4b
- Repositorio GGUF: https://huggingface.co/ostamand/RollMind-v2-4b-GGUF
- Demo en el navegador: https://huggingface.co/spaces/ostamand/RollMind
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
