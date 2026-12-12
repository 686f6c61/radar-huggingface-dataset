# Thox-ai/ThoxMesh-Open-14B

## Resumen

ThoxMesh-Open-14B es un paquete de configuración publicado por Thox-ai sobre los pesos del modelo Qwen3-14B de Alibaba Cloud. No se trata de un modelo entrenado por THOX: los pesos son byte a byte idénticos a la versión upstream de Qwen3-14B, y el trabajo del autor se limita al perfil de sistema (sistema de expansión MeshStack), a un paquete de conocimiento versionado (THOX Knowledge Pack v0.1, con ocho temas verificados) y al empaquetado para Ollama.

El objetivo declarado es responder preguntas sobre planificación de expansión de MeshStack y diseño de enrutamiento (enrutamiento de solicitud completa, localidad, comportamiento ante fallos) apoyándose en el Knowledge Pack. Está configurado para rechazar la verificación de estado operativo en vivo que no puede observar, lo que evita respuestas fabricadas sobre topologías de red.

Es relevante como ejemplo de patrón de empaquetado "configuration-derived": un modelo base Apache-2.0 con perfil de sistema y base de conocimiento curada, distribuido vía Ollama. No incorpora entrenamiento, no realiza inferencia distribuida y no está cualificado sobre hardware de dispositivos THOX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-14B) |
| Parametros totales | 14B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configurado y validado en la build de Ollama) |
| Tipos de cuantizacion | no disponible (la build de Ollama usa el pin `qwen3:14b`, 9,28 GB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Ollama Modelfile (los pesos se descargan del pin upstream de Qwen3-14B) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-14B, un transformer decoder-only de 14.000 millones de parámetros. THOX no aporta cambios arquitectónicos: el repositorio contiene únicamente el `Modelfile` (1.087 B), un `manifest.json` (400 B) y el `thox-knowledge-v0.1.jsonl` (4.652 B) con ocho entradas públicas verificadas. No hay pesos en el repositorio (tamaño 0,0 GB); Ollama los descarga desde el pin `qwen3:14b` con digest `sha256:bdbd181c33f2ed1b31c972991882db3cf4d192569092138a7d29e973cd9debe8`.

No hubo entrenamiento, fine-tuning ni modificación de pesos. El autor declara explícitamente que no se aplicó RLHF, DPO ni ningún otro procedimiento de alineación adicional sobre el modelo base. La innovación, si se puede llamar así, es el perfil de sistema que instruye al modelo a responder solo desde el Knowledge Pack y a declinar verificar estado operativo en vivo, junto con el empaquetado reproducible vía Modelfile.

## Capacidades

- Generación de texto y respuesta a preguntas sobre planificación de expansión de MeshStack y diseño de enrutamiento, ancladas al Knowledge Pack v0.1.
- Enrutamiento de solicitud completa (whole-request routing): el perfil instruye a recomendar este enfoque y explicar localidad y comportamiento ante fallos.
- Rechazo controlado de verificación de estado operativo en vivo (trampa de topología fabricada): el modelo declina afirmar si MeshStack corre en tres nodos si no puede observarlo.
- Razonamiento multi-turno dentro de la ventana de 8.192 tokens configurada.
- Capacidades heredadas de Qwen3-14B (código, matemáticas, razonamiento general), aunque el perfil de sistema las orienta al dominio MeshStack.
- Soporte de tool calling y function calling: no documentado en la información disponible para esta build.
- Capacidades multimodales, de audio o modo thinking explícito: no documentadas en la información disponible.

## Casos de uso

- Asistente de planificación de expansión MeshStack: responde consultas sobre cómo escalar el sistema de enrutamiento apoyándose en las ocho entradas del Knowledge Pack, adecuado porque el perfil limita las respuestas al material verificado.
- Formación interna de ingenieros de red: explica los principios de enrutamiento de solicitud completa, localidad y comportamiento ante fallos con un tono consistente definido por el perfil de sistema.
- Servicio local en el tier medio de la lineup THOX Mesh: actúa como build intermedio entre las variantes de 8B y 30B para servir en estaciones de trabajo con GPU de 16 GB, con un footprint medido de 10,49 GB a 8.192 de contexto.
- Despliegue local-first con Ollama: `ollama run Thox-ai/thoxmesh-open-14b` permite tener el asistente en portátil o sobremesa sin dependencia de la nube, con los pesos fijados por digest para reproducibilidad.
- Evaluación de patrones de empaquetado configuration-derived: sirve como referencia para equipos que quieran publicar un perfil de sistema y un knowledge pack versionado sobre un modelo Apache-2.0 sin reentrenar.
- Respuestas con abstención controlada: en escenarios donde el modelo no puede verificar el estado real de la infraestructura, el perfil le instruye a declinar en lugar de inventar topologías, útil en auditorías internas.
- Base para prototipos de Q&A de dominio: el Knowledge Pack en JSONL (4.652 B) es fácilmente sustituible por otro conjunto de entradas verificadas para adaptar el asistente a un dominio distinto.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Throughput (long-form, 2.180 tokens) | 25,25 tok/s |
| Footprint del runner (contexto 8.192) | 10,49 GB |
| Factory smoke questions | 3/3 |
| Knowledge Pack grounding | 8/8 temas |

Mediciones realizadas por THOX el 2026-11-01 en una estación x86_64 con GPU de clase 16 GB y ejecución en host compartido; el autor advierte que el throughput debe tratarse como un suelo, no como un perfil de estación de trabajo dedicada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 10,49 GB de footprint del runner con contexto de 8.192 tokens (VRAM más RAM del sistema según la planificación del runner).
- GPU recomendadas: GPU de clase 16 GB (la medición se hizo en una); para el modelo base Qwen3-14B en precisión completa se necesitarían GPUs de 24 GB o superiores (A100, H100, RTX 4090) si se sirve fuera de la build cuantizada de Ollama.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con la build de Ollama; en 12 GB requeriría cuantización adicional no documentada.
- Opciones de despliegue: Ollama es la vía soportada (`ollama run Thox-ai/thoxmesh-open-14b` o construcción local con `ollama create`). vLLM, llama.cpp, TGI y otras no están documentadas para esta build.
- Latencia y throughput: 25,25 tok/s en generación long-form medida en host compartido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxMesh-Open-14B | 14B | 8.192 (configurado) | Apache-2.0 | Ollama + HF (packaging) | Perfil de sistema y Knowledge Pack; pesos idénticos a Qwen3-14B |
| Qwen/Qwen3-14B | 14B | no disponible en la información | Apache-2.0 | Hugging Face | Modelo base upstream; sin perfil MeshStack ni Knowledge Pack |
| Alternativas de 14B de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación directa más relevante es con el propio Qwen3-14B: ThoxMesh-Open-14B no mejora las capacidades del base, sino que añade un perfil de sistema y un conjunto de conocimiento curado para un dominio concreto, con una build reproducible en Ollama.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son byte a byte idénticos a Qwen3-14B; cualquier mejora proviene exclusivamente del perfil de sistema y del Knowledge Pack.
- El Knowledge Pack v0.1 es muy reducido (ocho temas, 4.652 B); fuera de ese dominio el modelo responde como el base sin guía adicional.
- Solo declara soporte de inglés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación en el base Qwen3-14B, mitigado parcialmente por la instrucción de declinar la verificación de estado en vivo, pero no eliminado.
- No realiza inferencia distribuida ni está cualificado sobre hardware de dispositivos THOX; el nombre "Mesh" hace referencia al dominio de conocimiento, no a una capacidad de cómputo distribuido.
- El repositorio no contiene pesos (0,0 GB); requiere descargar el pin de `qwen3:14b` desde Ollama, lo que añade una dependencia externa y de red.
- Las mediciones de rendimiento se tomaron en un host compartido y deben interpretarse como un suelo.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar el cumplimiento de la licencia del base Qwen3-14B en despliegues de producción.
- La fecha de creación del repositorio (2026-11-01) y el estado "0 descargas, 0 likes" indican un proyecto muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMesh-Open-14B
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Ejecución en Ollama: `ollama run Thox-ai/thoxmesh-open-14b`
- Pin del base en Ollama: `qwen3:14b`, digest `sha256:bdbd181c33f2ed1b31c972991882db3cf4d192569092138a7d29e973cd9debe8`
- Papers, blogs, repos o demos adicionales: no disponible en la información proporcionada.
